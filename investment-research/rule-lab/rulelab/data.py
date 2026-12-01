"""Market data: Binance USDⓈ-M futures public klines (no API key), cached on disk.

Bars are indexed by their UTC *open* time. A bar that opens at T covers [T, T+interval).
Only closed bars are returned.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import pandas as pd
import requests

BASE = "https://fapi.binance.com"
CACHE = Path(__file__).resolve().parent.parent / "data" / "cache"
INTERVAL_MS = {"1h": 3_600_000, "4h": 14_400_000, "1d": 86_400_000}
COLS = ["open", "high", "low", "close", "volume"]
_session = requests.Session()


RETRY_WAIT = (2, 5, 10, 20)  # seconds between attempts after a network error


def _get(path: str, params: dict) -> list:
    for attempt in range(5):
        try:
            r = _session.get(BASE + path, params=params, timeout=20)
        except requests.exceptions.RequestException:  # timeout, SSL EOF, connection reset
            if attempt == 4:
                raise
            time.sleep(RETRY_WAIT[attempt])
            continue
        if r.status_code == 200:
            return r.json()
        if r.status_code in (418, 429):  # rate limited: back off
            time.sleep(10 * (attempt + 1))
            continue
        r.raise_for_status()
    raise RuntimeError(f"gave up on {path} {params}")


def _fetch(symbol: str, interval: str, start_ms: int) -> pd.DataFrame:
    step, rows = INTERVAL_MS[interval], []
    now_ms = int(time.time() * 1000)
    while start_ms < now_ms:
        batch = _get("/fapi/v1/klines", {"symbol": symbol, "interval": interval,
                                          "startTime": start_ms, "limit": 1500})
        if not batch:
            break
        rows += batch
        start_ms = batch[-1][0] + step
        if len(batch) < 1500:
            break
        time.sleep(0.25)
    if not rows:
        return pd.DataFrame(columns=COLS, index=pd.DatetimeIndex([], tz="UTC", name="time"))
    df = pd.DataFrame(rows).iloc[:, :6]
    df.columns = ["time"] + COLS
    df["time"] = pd.to_datetime(df["time"], unit="ms", utc=True)
    df = df.set_index("time").astype(float)
    # drop the bar that is still forming
    return df[df.index + pd.Timedelta(milliseconds=step) <= pd.Timestamp.now(tz="UTC")]


def klines(symbol: str, interval: str = "1h", start: str = "2020-01-01", refresh: bool = True) -> pd.DataFrame:
    """Closed bars for `symbol` since `start`, reading/updating the on-disk cache."""
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"{symbol}_{interval}.csv"
    start_ts = pd.Timestamp(start, tz="UTC")
    old = None
    if f.exists():
        old = pd.read_csv(f, index_col="time", parse_dates=["time"])
        if old.index.tz is None:
            old.index = old.index.tz_localize("UTC")
    # refetch from scratch if the cache starts later than requested
    if old is not None and len(old) and old.index[0] <= start_ts + pd.Timedelta(days=3):
        if not refresh:
            return old[old.index >= start_ts]
        try:
            new = _fetch(symbol, interval, int(old.index[-1].timestamp() * 1000))
        except requests.exceptions.RequestException as e:
            # Still down after the retries: carry on with the cache. Rules only see closed bars, so
            # stale data delays fills (they are booked on a later run), it never invents them.
            print(f"warn: {symbol} {interval} not refreshed, using cache ({type(e).__name__})", file=sys.stderr)
            return old[old.index >= start_ts]
        df = pd.concat([old, new])
    else:
        df = _fetch(symbol, interval, int(start_ts.timestamp() * 1000))
        if old is not None and len(old):
            df = pd.concat([df, old])
    df = df[~df.index.duplicated(keep="last")].sort_index()
    df.to_csv(f)
    return df[df.index >= start_ts]


def top_usdt_perps(n: int = 40) -> list:
    """Largest crypto USDT perpetuals by 24h quote volume *today* (survivorship-biased universe)."""
    info = _get("/fapi/v1/exchangeInfo", {})
    crypto = {s["symbol"] for s in info["symbols"]
              if s["status"] == "TRADING" and s["contractType"] == "PERPETUAL"
              and s["quoteAsset"] == "USDT" and s.get("underlyingType") == "COIN"}
    tick = _get("/fapi/v1/ticker/24hr", {})
    ranked = sorted((t for t in tick if t["symbol"] in crypto), key=lambda t: -float(t["quoteVolume"]))
    return [t["symbol"] for t in ranked[:n]]
