"""Kalshi as the data source for the event gate (v4). Same gate as rulelab/gate.py, different feed.

Why a second feed: Polymarket was unreachable from this machine on the day v3 started, and Kalshi
was not. v4 keeps v3's hypothesis, keyword table, move threshold and timing rules unchanged; only
what has to differ between the two venues differs:

- Which markets exist is found by scanning Kalshi's open events (it has no text search). The scan
  is slow (minutes), so it runs at most once every UNIVERSE_DAYS and its result, the list of series
  per symbol, is cached. A failed or incomplete scan leaves the previous list in place.
- Price is the midpoint of the best bid and ask, and a market is only read when that spread is at
  most MAX_SPREAD. Kalshi's last-trade price on a thin market can be days old.
- Liquidity is counted in contracts (each pays at most $1): a market needs MIN_CONTRACTS traded.

Read-only: public market-data endpoints, no keys, no orders. Thresholds fixed 2026-12-09, after
looking at how liquid these markets are and before any v4 result existed.
"""
from __future__ import annotations

import json
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Dict, Iterable, List, Optional

import pandas as pd

from . import gate

API = "https://api.elections.kalshi.com/trade-api/v2"
SNAP = gate.PM_DIR / "kalshi_snapshots.csv"
UNIVERSE = gate.PM_DIR / "kalshi_universe.json"

# --- thresholds, fixed 2026-12-09 ---------------------------------------------------------------
MIN_CONTRACTS = 10_000  # traded contracts on the market itself
MAX_SPREAD = 0.10       # best ask minus best bid, in dollars; wider than this the midpoint means little
UNIVERSE_DAYS = 7       # rescan the event list this often
SCAN_PAGES = 200        # 200 events a page; stop here even if Kalshi has more
SCAN_BUDGET_S = 420     # one scan may take this long; it runs once a week, after the accounts are booked
SNAP_BUDGET_S = 120     # one hourly snapshot may take this long
WORKERS = 2  # four at once gets rate limited

# Whole categories with nothing to say about a listed company or a coin.
SKIP_CATEGORIES = {"Elections", "Sports", "Entertainment", "Mentions", "Climate and Weather"}

# Kalshi's own ways of wrapping a price, on top of gate.PRICE_DERIVED.
PRICE_DERIVED = re.compile(
    r"\bat \d{1,2}:\d{2}\s?[ap]m\b|how (low|high)|\bend today\b|outperform|annual return|net worth|\bvs\.?\b",
    re.I)

_session = gate._session  # same User-Agent and, if RULELAB_PM_PROXY is set, the same proxy


def _get(path: str, params: dict) -> dict:
    """One GET, up to three attempts, backing off when rate limited. Raises on failure."""
    for attempt in range(3):
        try:
            r = _session.get(API + path, params=params, timeout=20)
            if r.status_code == 200:
                return r.json()
            if r.status_code == 429:
                time.sleep(2 * (attempt + 1))
                continue
        except Exception:
            pass
        time.sleep(1)
    raise RuntimeError(f"kalshi request failed: {path}")


def match_events(events: Iterable[dict]) -> Dict[str, List[str]]:
    """symbol -> sorted series tickers whose open events are about that name."""
    pats = {sym: [re.compile(p, re.I) for _, p in kws] for sym, kws in gate.KEYWORDS.items()}
    out: Dict[str, set] = {}
    for e in events:
        if e.get("category") in SKIP_CATEGORIES or not e.get("series_ticker"):
            continue
        title = f"{e.get('title', '')} {e.get('sub_title') or ''}"
        if gate.PRICE_DERIVED.search(title) or PRICE_DERIVED.search(title):
            continue
        for sym, ps in pats.items():
            if any(p.search(title) for p in ps):
                out.setdefault(sym, set()).add(e["series_ticker"])
    return {sym: sorted(v) for sym, v in out.items()}


def discover(now: pd.Timestamp) -> Optional[dict]:
    """Scan every open event and rebuild the universe. Returns it, or None if the scan did not reach
    the end (network error, page cap or time budget): an incomplete list must not replace a full one."""
    events, cursor, t0 = [], "", time.monotonic()
    try:
        for _ in range(SCAN_PAGES):
            if time.monotonic() - t0 > SCAN_BUDGET_S:
                return None
            d = _get("/events", {"status": "open", "limit": 200, **({"cursor": cursor} if cursor else {})})
            events += d.get("events") or []
            cursor = d.get("cursor") or ""
            if not cursor:
                break
        else:
            return None
    except Exception:
        return None
    uni = {"scanned": now.isoformat(), "events": len(events), "symbols": match_events(events)}
    UNIVERSE.parent.mkdir(parents=True, exist_ok=True)
    UNIVERSE.write_text(json.dumps(uni, indent=1))
    return uni


def universe(now: pd.Timestamp, allow_scan: bool = True) -> dict:
    """The cached universe, rescanned when it is missing or older than UNIVERSE_DAYS. Never raises."""
    cached = None
    try:
        cached = json.loads(UNIVERSE.read_text())
    except Exception:
        pass
    stale = cached is None or now - pd.Timestamp(cached["scanned"]) > pd.Timedelta(days=UNIVERSE_DAYS)
    if stale and allow_scan:
        try:
            cached = discover(now) or cached
        except Exception:
            pass
    return cached or {"scanned": None, "events": 0, "symbols": {}}


def _num(x) -> Optional[float]:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def qualifying(markets: Iterable[dict]) -> List[dict]:
    """Log rows from one series' open markets: enough contracts traded and a two-sided, tight quote."""
    rows = []
    for m in markets:
        bid, ask, vol = _num(m.get("yes_bid_dollars")), _num(m.get("yes_ask_dollars")), _num(m.get("volume_fp"))
        if bid is None or ask is None or vol is None or vol < MIN_CONTRACTS:
            continue
        if bid <= 0 or ask <= 0 or ask - bid > MAX_SPREAD:  # a missing side is quoted as 0
            continue
        title = f"{m.get('title') or ''} | {m.get('yes_sub_title') or m.get('subtitle') or ''}"
        if gate.PRICE_DERIVED.search(title) or PRICE_DERIVED.search(title):
            continue
        rows.append({"market": str(m.get("ticker")), "price": round((bid + ask) / 2, 4),
                     "volume": round(vol), "title": title[:160]})
    return rows


def _series_markets(series: str) -> Optional[List[dict]]:
    try:
        return _get("/markets", {"series_ticker": series, "status": "open", "limit": 1000}).get("markets") or []
    except Exception:
        return None


def snapshot(now: pd.Timestamp, uni: dict = None) -> int:
    """Append one snapshot per symbol to the Kalshi log. A symbol with any series that could not be
    read gets no rows this hour, which later reads as "unknown". Symbols the universe has nothing
    for are recorded as read-and-empty: no market there means no evidence of news, not a gap.
    Returns the number of symbols recorded. Never raises."""
    try:
        uni = uni or universe(now)
        by_sym = uni.get("symbols") or {}
        if not uni.get("scanned"):
            return 0  # no universe yet: everything is unknown
        series = sorted({s for v in by_sym.values() for s in v})
        t0 = time.monotonic()

        def fetch(s):
            return s, (None if time.monotonic() - t0 > SNAP_BUDGET_S else _series_markets(s))

        with ThreadPoolExecutor(WORKERS) as ex:
            got = dict(ex.map(fetch, series))
        if series and all(v is None for v in got.values()):
            return 0  # endpoint unreachable
        stamp, out, done = now.floor("s").isoformat(), [], 0
        for sym in gate.KEYWORDS:
            mine = by_sym.get(sym, [])
            if any(got.get(s) is None for s in mine):
                continue
            done += 1
            out.append({"time": stamp, "symbol": sym, "market": "_ok", "price": "", "volume": "", "title": ""})
            seen = {}
            for s in mine:
                for r in qualifying(got[s]):
                    seen[r["market"]] = r
            out += [{"time": stamp, "symbol": sym, **r} for r in seen.values()]
        return done if out and gate.append_log(out, now, SNAP) else 0
    except Exception:
        return 0
