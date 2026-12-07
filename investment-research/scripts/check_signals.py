#!/usr/bin/env python3
"""算力周期信号检查：读看板数据，按写死的阈值出告警，新告警弹 macOS 通知。

每天由 fetch_dashboard.py 抓完数据后自动调用；也可单独跑：
    .venv/bin/python scripts/check_signals.py            # 检查 + 新告警通知
    .venv/bin/python scripts/check_signals.py --no-notify

输出 data/dashboard/alerts.json（看板页顶部「信号告警」读它）。
阈值来源：周复盘 skill「领先读数」规则（2026-10-21）+ 2026-12-07 持有人要求「盯紧这些信号」。
告警是读数，不是动作：黄灯只把动作梯级别写死，红灯按 portfolios/ 的四级动作梯在周复盘窗口执行。
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "dashboard"
OUT = DATA / "alerts.json"
LOOKBACK = 20  # 约一个月的交易日


def _daily() -> list[dict]:
    p = DATA / "daily.csv"
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _quarterly(series: str) -> list[tuple[str, float]]:
    p = DATA / "quarterly.csv"
    if not p.exists():
        return []
    with p.open(newline="", encoding="utf-8") as f:
        pts = [(r["period"], float(r["value"])) for r in csv.DictReader(f) if r["series"] == series]
    return sorted(pts)


def _col(rows: list[dict], key: str) -> list[tuple[str, float]]:
    out = []
    for r in rows:
        v = r.get(key, "")
        if v not in ("", None):
            try:
                out.append((r["date"], float(v)))
            except ValueError:
                pass
    return out


def _change(series: list[tuple[str, float]], back: int = LOOKBACK) -> tuple[float, str] | None:
    """最新值相对 back 个读数之前（不足则取最早，至少隔 5 个读数）的变化 %。"""
    if len(series) < 6:
        return None
    ref = series[-1 - min(back, len(series) - 1)]
    if ref[1] == 0:
        return None
    return (series[-1][1] / ref[1] - 1) * 100, ref[0]


def evaluate() -> list[dict]:
    rows = _daily()
    alerts: list[dict] = []

    def add(aid: str, level: str, title: str, detail: str):
        alerts.append({"id": aid, "level": level, "title": title, "detail": detail})

    # 1. 新卡按需可租占比（Shadeform）：0% = 售罄；回升 = 新卡也开始松
    for gpu in ("B200", "B300"):
        s = _col(rows, f"SH_{gpu}_AVAIL")
        if s:
            d, v = s[-1]
            if v >= 20:
                add(f"avail_{gpu}_red", "red", f"{gpu} 按需可租占比 {v:.0f}%", f"{d}：新一代卡按需大面积可租 = 核心供给松动（≥20%）")
            elif v > 0:
                add(f"avail_{gpu}_yellow", "yellow", f"{gpu} 按需开始可租（{v:.0f}%）", f"{d}：此前售罄（0%）；新卡开始松动的第一个直接证据")
    s = _col(rows, "SH_H100_AVAIL")
    if s and s[-1][1] >= 50:
        add("avail_H100", "yellow", f"H100 可租占比 {s[-1][1]:.0f}%", f"{s[-1][0]}：上一代卡过半可租（≥50%）")

    # 2. 多家云中位价一个月变化
    for gpu in ("H100", "H200", "B200", "B300"):
        c = _change(_col(rows, f"SH_{gpu}"))
        if c:
            pct, ref = c
            if pct <= -20:
                add(f"px_{gpu}_red", "red", f"{gpu} 中位价 {pct:+.0f}%", f"自 {ref} 起；一个月跌超 20%")
            elif pct <= -10:
                add(f"px_{gpu}_yellow", "yellow", f"{gpu} 中位价 {pct:+.0f}%", f"自 {ref} 起；一个月跌超 10%")

    # 3. SemiAnalysis 合约价（手填，月度）
    sa = _quarterly("SA_BLACKWELL_CONTRACT_MOM")
    if sa:
        if len(sa) >= 2 and sa[-1][1] < 0 and sa[-2][1] < 0 and ((1 + sa[-1][1] / 100) * (1 + sa[-2][1] / 100) - 1) * 100 <= -20:
            add("sa_red", "red", "合约价连续两月累计跌超 20%", f"{sa[-2][0]} {sa[-2][1]:+.0f}%、{sa[-1][0]} {sa[-1][1]:+.0f}%：红灯判据（周复盘按动作梯执行）")
        elif sa[-1][1] < 0:
            add("sa_yellow", "yellow", f"B300/GB300 合约价环比 {sa[-1][1]:+.0f}%", f"{sa[-1][0]}（SemiAnalysis，手填）：黄灯；连续两月累计 −20% 转红")

    # 3b. 边际买家信用：CoreWeave 5Y CDS（手填 quarterly.csv）
    cds = _quarterly("CRWV_CDS_5Y")
    if cds:
        d, v = cds[-1]
        if v >= 1500:
            add("crwv_cds_red", "red", f"CoreWeave 5Y CDS {v:.0f}bp", f"{d}：≥1,500bp，借债云融资接近关门（2027 capex 缺口由它们填）")
        elif v >= 1000:
            add("crwv_cds_yellow", "yellow", f"CoreWeave 5Y CDS {v:.0f}bp", f"{d}：≥1,000bp 困境水平；信号 ⑥ 承压（SPCX 同属借债补缺口的买家）")

    # 4. 需求：OpenRouter 前十 token 一个月变化
    c = _change(_col(rows, "OR_TOP10_TOKENS_T"))
    if c and c[0] < 0:
        add("tokens_down", "yellow", f"OpenRouter 前十 token {c[0]:+.0f}%", f"自 {c[1]} 起一个月转负：需求用量代理走弱")

    # 5. 信用：HYG/LQD 一个月变化
    hl = [(d, h / l) for (d, h), (_, l) in zip(_col(rows, "HYG"), _col(rows, "LQD")) if l]
    c = _change(hl)
    if c and c[0] <= -2:
        add("credit", "yellow", f"HYG/LQD {c[0]:+.1f}%", f"自 {c[1]} 起：高收益相对走弱，融资条件收紧")

    # 6. 背景读数
    sx = _col(rows, "SOXX")
    if len(sx) >= 20:
        hi = max(v for _, v in sx[-60:])
        dd = (sx[-1][1] / hi - 1) * 100
        if dd <= -20:
            add("soxx_dd", "info", f"SOXX 距 60 日高点 {dd:.0f}%", f"{sx[-1][0]}：半导体处在熊市区间（背景，不是触发器）")
    y = _col(rows, "US10Y")
    if y and y[-1][1] >= 5.1:
        add("us10y", "info", f"10 年期 {y[-1][1]:.2f}%", f"{y[-1][0]}：高于 5.1%（9/15 三档基准档上沿）")
    return alerts


def _notify(title: str, msg: str) -> None:
    if sys.platform != "darwin":
        return
    t = title.replace('"', "'")
    m = msg.replace('"', "'")
    subprocess.run(["osascript", "-e", f'display notification "{m}" with title "算力信号" subtitle "{t}"'],
                   capture_output=True, timeout=10)


def run(notify: bool = True) -> list[dict]:
    prev = {}
    if OUT.exists():
        try:
            prev = {a["id"]: a for a in json.loads(OUT.read_text(encoding="utf-8")).get("alerts", [])}
        except Exception:  # noqa: BLE001
            prev = {}
    today = date.today().isoformat()
    alerts = evaluate()
    new = []
    for a in alerts:
        a["first_seen"] = prev.get(a["id"], {}).get("first_seen", today)
        if a["id"] not in prev:
            new.append(a)
    OUT.write_text(json.dumps({"generated": today, "alerts": alerts}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for a in alerts:
        print(f"  [{a['level']}] {a['title']} — {a['detail']}{'  (新)' if a in new else ''}")
    if notify and new:
        rank = {"red": 0, "yellow": 1, "info": 2}
        new.sort(key=lambda a: rank.get(a["level"], 3))
        _notify(f"{len(new)} 条新告警", "；".join(a["title"] for a in new[:3]))
    return alerts


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-notify", action="store_true")
    run(notify=not ap.parse_args().no_notify)
