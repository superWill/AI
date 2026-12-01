"""Watch section of the status page: one stock's daily bars plus a hand-kept check file.

Prices come from Yahoo daily bars (cached under data/cache/). News, key dates and condition status
come from state/watch/<TICKER>.json, which the daily check rewrites. Nothing here is advice.
"""
from __future__ import annotations

import html
import json
import subprocess
import sys
import time
from pathlib import Path
from typing import Optional

import pandas as pd

HERE = Path(__file__).resolve().parent.parent
CACHE = HERE / "data" / "cache"
WATCH_DIR = HERE / "state" / "watch"
COLS = ["High", "Low", "Close", "Volume"]
REFRESH_SECS = 2 * 3600  # daily bars: no point asking Yahoo every hour
STALE_DAYS = 3
DATA_BRANCH = "data/ant-watch"  # the cloud routine commits the check file here; nothing else lives on it
REPO_PREFIX = "investment-research/rule-lab"


def load_prices(ticker: str, refresh: bool = True) -> pd.DataFrame:
    f = CACHE / f"watch_{ticker}.csv"
    fresh = f.exists() and time.time() - f.stat().st_mtime < REFRESH_SECS
    if refresh and not fresh:
        try:
            import yfinance as yf
            h = yf.Ticker(ticker).history(period="1y", auto_adjust=False)[COLS]
            if len(h):
                h.index = pd.to_datetime(h.index).tz_localize(None).normalize()
                CACHE.mkdir(parents=True, exist_ok=True)
                h.to_csv(f)
                return h
        except Exception as ex:  # network, rate limit, schema change: fall back to cache
            print(f"watch {ticker}: price refresh failed ({type(ex).__name__}), using cache", file=sys.stderr)
    return pd.read_csv(f, index_col=0, parse_dates=True) if f.exists() else pd.DataFrame(columns=COLS)


def summarize(px: pd.DataFrame) -> Optional[dict]:
    """Pure: last close, 1- and 5-day change, distance from the high/low of the window, volume vs prior average."""
    if px is None or px.empty:
        return None
    c, v = px["Close"], px["Volume"]
    last, hi, lo = float(c.iloc[-1]), float(px["High"].max()), float(px["Low"].min())
    prior = v.iloc[-21:-1]
    return {
        "date": px.index[-1], "last": last, "n": len(c),
        "d1": float(c.iloc[-1] / c.iloc[-2] - 1) if len(c) >= 2 else None,
        "d5": float(c.iloc[-1] / c.iloc[-6] - 1) if len(c) >= 6 else None,
        "hi": hi, "lo": lo, "from_hi": last / hi - 1, "from_lo": last / lo - 1,
        "vol_ratio": float(v.iloc[-1] / prior.mean()) if len(prior) and prior.mean() > 0 else None,
        "closes": [float(x) for x in c.iloc[-60:]],
    }


def load_check(ticker: str) -> dict:
    f = WATCH_DIR / f"{ticker.lower()}.json"
    try:
        return json.loads(f.read_text()) if f.exists() else {}
    except ValueError:
        print(f"watch {ticker}: {f.name} is not valid JSON, ignoring", file=sys.stderr)
        return {}


def sync_check(ticker: str, timeout: int = 25) -> bool:
    """Pull the check file the cloud routine pushes to DATA_BRANCH. Overwrites the local copy only when the
    remote one is strictly newer. Never raises: a failed fetch leaves the local file as it is."""
    rel = f"{REPO_PREFIX}/state/watch/{ticker.lower()}.json"
    try:
        subprocess.run(["git", "-C", str(HERE), "fetch", "-q", "origin", DATA_BRANCH], check=True, timeout=timeout, capture_output=True)
        raw = subprocess.run(["git", "-C", str(HERE), "show", f"FETCH_HEAD:{rel}"], check=True, timeout=timeout,
                             capture_output=True, text=True).stdout
        remote = json.loads(raw)
    except (subprocess.SubprocessError, OSError, ValueError) as ex:
        print(f"watch {ticker}: sync from {DATA_BRANCH} failed ({type(ex).__name__})", file=sys.stderr)
        return False
    if not isinstance(remote, dict) or str(remote.get("updated", "")) <= str(load_check(ticker).get("updated", "")):
        return False
    WATCH_DIR.mkdir(parents=True, exist_ok=True)
    (WATCH_DIR / f"{ticker.lower()}.json").write_text(json.dumps(remote, ensure_ascii=False, indent=2) + "\n")
    return True


def _pct(x: Optional[float]) -> str:
    return "—" if x is None else format(x, "+.1%")


def _spark(closes: list) -> str:
    if len(closes) < 2:
        return ""
    w, h, pad = 600.0, 70.0, 6.0
    lo, hi = min(closes), max(closes)
    span = (hi - lo) or 1.0
    step = (w - 2 * pad) / (len(closes) - 1)
    pts = " ".join("{:.1f},{:.1f}".format(pad + i * step, h - pad - (x - lo) / span * (h - 2 * pad)) for i, x in enumerate(closes))
    last = pts.split(" ")[-1].split(",")
    return ('<svg viewBox="0 0 600 70" role="img" aria-label="收盘价走势" style="width:100%;height:70px;display:block">'
            '<polyline points="{}" fill="none" stroke="currentColor" stroke-width="1.6"/>'
            '<circle cx="{}" cy="{}" r="3" fill="currentColor"/></svg>').format(pts, last[0], last[1])


def section(ticker: str, name: str, now: pd.Timestamp, refresh: bool = True) -> str:
    e = html.escape
    if refresh:
        sync_check(ticker)
    s, chk = summarize(load_prices(ticker, refresh)), load_check(ticker)
    today = now.tz_localize(None).normalize() if now.tzinfo else now.normalize()
    out = [f"<h2>{e(ticker)} · {e(name)} 盯盘</h2>"]

    upd = pd.Timestamp(chk["updated"]) if chk.get("updated") else None
    age = (today - upd).days if upd is not None else None
    if not chk:
        out.append("<div class=card><div class='state wait'>还没有检查记录</div><div class=mut>每日检查写入 state/watch/ 后这里才有内容。</div></div>")
    else:
        stale = age is not None and age > STALE_DAYS
        out.append("<div class=card><div class='state {}'>{}</div><div class=mut>{} 检查 · 判决：{}</div>{}</div>".format(
            e(chk.get("level", "off")), e(chk.get("headline", "")), e(str(chk.get("updated", ""))), e(chk.get("verdict", "")),
            "<div class='mut wait'>检查记录已 {} 天没更新，下面的消息和条件状态可能过期。</div>".format(age) if stale else ""))

    if s is None:
        out.append("<div class=card><div class=mut>还没有行情数据。</div></div>")
    else:
        cards = [
            ("最新价（{}）".format(s["date"].strftime("%m-%d")), "${:,.2f}".format(s["last"]), "日涨跌 " + _pct(s["d1"])),
            ("近 5 个交易日", _pct(s["d5"]), "共 {} 个交易日的数据".format(s["n"])),
            ("距区间高点", _pct(s["from_hi"]), "高 ${:,.2f} · 低 ${:,.2f}".format(s["hi"], s["lo"])),
            ("成交量", "—" if s["vol_ratio"] is None else "{:.1f} 倍".format(s["vol_ratio"]), "对比此前最多 20 日均量"),
        ]
        out.append("<div class=grid>" + "".join(
            "<div class=card><div class=mut>{}</div><div class=state>{}</div><div class=mut>{}</div></div>".format(e(a), e(b), e(c))
            for a, b, c in cards) + "</div>")
        out.append("<div class=card style='margin-top:12px'>{}</div>".format(_spark(s["closes"])))

    if chk.get("dates"):
        rows = ""
        for d in chk["dates"]:
            left = ""
            if d.get("date"):
                n = (pd.Timestamp(d["date"]) - today).days
                left = "已过 {} 天".format(-n) if n < 0 else ("今天" if n == 0 else "还有 {} 天".format(n))
            rows += "<tr><td>{}</td><td>{}</td><td class=n>{}</td><td>{}</td></tr>".format(
                e(d.get("when") or d.get("date") or ""), e(d.get("what", "")), left, e(d.get("result", "") or "未出结果"))
        out.append("<h2>要等的日期</h2><div class='card tw'><table><tr><th>日期</th><th>事件</th><th>倒计时</th><th>结果</th></tr>" + rows + "</table></div>")

    if chk.get("conditions"):
        rows = ""
        for c in chk["conditions"]:
            status, cls = c.get("status", ""), c.get("cls", "off")
            if c.get("px_below") is not None and s is not None:
                hit = s["last"] <= float(c["px_below"])
                status = "已到：现价 ${:,.2f}".format(s["last"]) if hit else "未到：现价高出 {:.0%}".format(s["last"] / float(c["px_below"]) - 1)
                cls = "on" if hit else "off"
            rows += "<tr><td>{}</td><td>{}</td><td>{}</td><td class={}>{}</td></tr>".format(
                e(c.get("what", "")), e(c.get("threshold", "")), e(c.get("due", "")), e(cls), e(status))
        out.append("<h2>事先写下的条件</h2><div class='card tw'><table><tr><th>读数</th><th>阈值</th><th>何时</th><th>状态</th></tr>" + rows + "</table></div>")

    if chk.get("news"):
        items = ""
        for n in chk["news"][:8]:
            text = e(n.get("text", ""))
            url = n.get("url", "")
            if url.startswith("https://") or url.startswith("http://"):
                text = '<a href="{}" target="_blank" rel="noopener">{}</a>'.format(e(url, quote=True), text)
            items += "<div style='margin:6px 0'><span class=mut>{}</span> {} <span class=mut>{}</span></div>".format(
                e(n.get("date", "")), text, e(n.get("grade", "")))
        out.append("<h2>最近的消息</h2><div class=card>" + items + "</div>")

    if chk.get("note"):
        out.append("<p class=mut>{}</p>".format(e(chk["note"])))
    return "".join(out)
