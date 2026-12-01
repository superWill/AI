"""Render state/signals.html: what the v2 rules say right now, plus both paper accounts.
A status page for an experiment — not advice, and nothing here places an order."""
from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Dict, List

import pandas as pd

from . import rules, watch
from .engine import MIN_TRADES

D = pd.Timedelta(days=1)
CSS = """
:root{--bg:#f6f5f1;--card:#fff;--ink:#1c1b19;--mut:#6b6860;--line:#e3e0d8;--on:#b3261e;--off:#5d6b5e;--wait:#8a6d1a}
@media (prefers-color-scheme:dark){:root{--bg:#161614;--card:#1f1f1c;--ink:#ecebe6;--mut:#9a978e;--line:#33322e;--on:#ff8a80;--off:#9fb3a1;--wait:#e0c060}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 -apple-system,"PingFang SC",sans-serif}
main{max-width:880px;margin:0 auto;padding:24px 16px 48px}h1{font-size:22px;margin:0 0 4px}h2{font-size:16px;margin:28px 0 10px}
.mut{color:var(--mut);font-size:13px}.warn{border:1px solid var(--wait);border-radius:8px;padding:10px 14px;margin:16px 0;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:12px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 16px}
.state{font-size:20px;font-weight:600;margin:4px 0}.on{color:var(--on)}.off{color:var(--off)}.wait{color:var(--wait)}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:13.5px}th,td{text-align:left;padding:6px 10px;border-bottom:1px solid var(--line);white-space:nowrap}
th{color:var(--mut);font-weight:500}td.n{font-variant-numeric:tabular-nums}
td{white-space:normal}th,td.n{white-space:nowrap}a{color:inherit}.card svg{color:var(--mut)}
"""


def _r10(kr: pd.DataFrame, now: pd.Timestamp) -> dict:
    day = now.normalize()
    if day.weekday() >= 5:
        return {"cls": "off", "state": "今天韩股休市", "detail": "周一到周五 00:00–07:00 UTC 才有读数。"}
    t0, t1 = day, day + pd.Timedelta(hours=6)
    seg = kr[(kr.index >= t0) & (kr.index <= t1)]
    if seg.empty:
        return {"cls": "wait", "state": "等数据", "detail": "今天韩股时段的行情还没到。"}
    ret = seg["close"].iloc[-1] / seg["open"].iloc[0] - 1
    done = now >= day + pd.Timedelta(hours=7) and t1 in kr.index
    if not done:
        return {"cls": "wait", "state": f"韩股时段进行中 {ret:+.1%}",
                "detail": "07:00 UTC 收完才定。跌到 −2% 或更多才触发。"}
    if ret <= -0.02:
        ex = rules._ny(day.tz_localize(None) + pd.Timedelta(hours=16))
        live = now < ex
        return {"cls": "on" if live else "off", "state": f"触发：做空美光（海力士 {ret:+.1%}）" if live else f"今天触发过，已到平仓时间（{ret:+.1%}）",
                "detail": f"07:00 UTC 开，{ex:%m-%d %H:%M} UTC（美股收盘）平。"}
    return {"cls": "off", "state": f"无信号（海力士 {ret:+.1%}）", "detail": "跌幅不到 2%。涨了也不动。"}


def _r04(data: Dict[tuple, pd.DataFrame], now: pd.Timestamp) -> List[dict]:
    out = []
    for s in rules.TREND:
        c = data[(s, "1d")]["close"]
        c = c[c.index + D <= now]  # completed daily bars only
        if len(c) < 201:
            continue
        last, hi, ma = c.iloc[-1], c.iloc[-61:-1].max(), c.iloc[-200:].mean()
        hit = last > hi and last > ma
        recent = [t for t in c.index[-5:] if c[t] > c[:t].iloc[-61:-1].max() and c[t] > c[:t].iloc[-200:].mean()]
        out.append({"sym": s.replace("USDT", ""), "last": last, "gap": last / hi - 1, "bull": last > ma, "hit": hit,
                    "held": bool(recent), "since": recent[-1] if recent else None})
    return out


def _account(sdir: Path) -> dict:
    st = json.loads((sdir / "paper.json").read_text()) if (sdir / "paper.json").exists() else {"equity": 100.0, "open": {}, "started": None}
    j = pd.read_csv(sdir / "journal.csv") if (sdir / "journal.csv").exists() else pd.DataFrame(columns=["action", "rule", "pnl"])
    return {"st": st, "closed": j[j["action"] == "close"], "journal": j}


WATCHED = (("ANT", "Anthropic"),)


def _watch(now: pd.Timestamp, refresh: bool) -> str:
    parts = []
    for ticker, name in WATCHED:
        try:
            parts.append(watch.section(ticker, name, now, refresh))
        except Exception as ex:  # the rule signals below must still render
            parts.append(f"<h2>{html.escape(ticker)} 盯盘</h2><div class=card><div class=mut>这一块出错了：{html.escape(type(ex).__name__)}</div></div>")
    return "".join(parts)


def render(data: Dict[tuple, pd.DataFrame], accounts: Dict[str, tuple], now: pd.Timestamp, out: Path, refresh: bool = True) -> None:
    e = html.escape
    watched = _watch(now, refresh)
    r10, r04 = _r10(data[(rules.KR, "1h")], now), _r04(data, now)
    acc = {n: _account(sdir) for n, (sdir, _) in accounts.items()}
    v2c = acc["v2"]["closed"]
    n10 = int((v2c["rule"] == "R10").sum()) if len(v2c) else 0
    rows04 = "".join(
        f"<tr><td>{x['sym']}</td><td class=n>{format(x['last'], ',.2f' if x['last'] >= 1 else '.4g')}</td><td class=n>{x['gap']:+.1%}</td>"
        f"<td>{'是' if x['bull'] else '否'}</td><td class={'on' if x['hit'] else ('wait' if x['held'] else 'off')}>"
        f"{'昨天收盘触发：做多 5 天' if x['hit'] else (x['since'].strftime('%m-%d') + ' 触发，持有中' if x['held'] else '无信号')}</td></tr>" for x in r04)
    cards = ""
    for n, a in acc.items():
        st, cl = a["st"], a["closed"]
        pos = "".join(f"<div class=mut>{e(p['rule'])} {e(p['symbol'])} {'多' if p['side'] > 0 else '空'} @ {p['entry_px']}，{p['exit'][:16]} 平</div>"
                      for p in st["open"].values()) or "<div class=mut>无持仓</div>"
        cards += (f"<div class=card><div class=mut>纸面账户 {n} · {e('、'.join(sorted(accounts[n][1])))}</div>"
                  f"<div class=state>{st['equity']:.2f} U</div><div class=mut>起始 100 U · 已平仓 {len(cl)} 笔 · "
                  f"{(st['started'] or '')[:10]} 启动</div>{pos}</div>")
    j = pd.concat([a["journal"].assign(acct=n) for n, a in acc.items()]) if any(len(a["journal"]) for a in acc.values()) else pd.DataFrame()
    log = "".join(f"<tr><td>{e(str(r.time)[:16])}</td><td>{r.acct}</td><td>{e(str(r.action))}</td><td>{e(str(r.rule))}</td><td>{e(str(r.symbol))}</td>"
                  f"<td>{'多' if r.side > 0 else '空'}</td><td class=n>{'' if pd.isna(r.pnl) else format(r.pnl, '+.3f')}</td></tr>"
                  for r in j.sort_values("time", ascending=False).head(20).itertuples()) if len(j) else ""
    page = f"""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="refresh" content="600"><title>盯盘与规则信号</title><style>{CSS}</style><main>
<h1>盯盘与规则信号</h1><div class=mut>更新于 {now:%Y-%m-%d %H:%M} UTC · 每小时自动重算 · 只读，不下单，不是买卖建议</div>
{watched}
<h1 style="margin-top:40px">规则信号</h1><div class=mut>纸面实验</div>
<div class=warn>这两条规则还没有被证实。R10 在纸面账户里成交 <b>{n10} / {MIN_TRADES}</b> 笔，满 {MIN_TRADES} 笔之前，这页显示的是「规则说了什么」，不是「该做什么」。回测 t 值都在 2 上下，没算资金费率。</div>
<h2>R10 · 韩股跌 → 做空美光</h2>
<div class=card><div class="state {r10['cls']}">{e(r10['state'])}</div><div class=mut>{e(r10['detail'])}</div></div>
<h2>R04 · 创 60 日新高 → 做多 5 天</h2>
<div class="card tw"><table><tr><th>标的</th><th>昨收</th><th>距 60 日高点</th><th>在 200 日线上</th><th>状态</th></tr>{rows04}</table></div>
<h2>纸面账户</h2><div class=grid>{cards}</div>
<h2>最近成交</h2><div class="card tw">{'<table><tr><th>时间 (UTC)</th><th>账户</th><th>动作</th><th>规则</th><th>标的</th><th>方向</th><th>盈亏 (U)</th></tr>' + log + '</table>' if log else '<div class=mut>还没有成交。</div>'}</div>
<p class=mut>规则来历与回测见 RULES.md。成交按小时线或日线开盘价模拟，真实滑点会更差。</p></main></html>"""
    out.write_text(page)
