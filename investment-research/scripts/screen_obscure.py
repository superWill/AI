#!/usr/bin/env python3
"""冷门公司候选筛选（每周阅读用，不是买入信号）。

三类候选，全部来自 SEC 公开数据：
  netnet  —— 烟蒂股：市值 < 净流动资产（流动资产 − 全部负债）。数据：XBRL frames API + yfinance 收盘价。
  events  —— 特殊事件：最近 N 个交易日的要约收购、合并代理、分拆登记。数据：EDGAR daily index。
  distress —— 被吓坏的债券：最近 N 天 8-K 里提到破产保护、宽限期、豁免 / 宽容协议的发行人。数据：EDGAR 全文检索。

用法：
  .venv/bin/python scripts/screen_obscure.py              # 三类全跑
  .venv/bin/python scripts/screen_obscure.py --only netnet
  .venv/bin/python scripts/screen_obscure.py --days 14

输出：data/reading/screens/YYYY-MM-DD-<类>.csv 和 notes/reading/screens/YYYY-MM-DD.md
请求头不含任何个人信息（只用通用客户端名）；对 SEC 的请求间隔 ≥ 0.15 秒，失败重试 3 次。
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import os
import subprocess
import time
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# SEC 主站（www.sec.gov、efts.sec.gov）要求请求头带联系方式，否则 403。
# 联系方式由持有人在自己的 shell 里设置 SEC_CONTACT_UA（例如「名字 邮箱」），脚本和仓库里都不写死。
# 没设置时用通用名称：data.sec.gov 的 XBRL 接口可用，company_tickers / 每日索引 / 全文检索会失败。
UA = os.environ.get("SEC_CONTACT_UA", "personal-research-script")
_last = [0.0]


def get(url: str, as_json: bool = True, tries: int = 4):
    for i in range(tries):
        wait = 0.15 - (time.time() - _last[0])
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        # 用系统 curl：本机 Python 的 SSL 连 SEC 会被断开（EOF in violation of protocol），curl 可用
        p = subprocess.run(["curl", "-s", "-m", "90", "-A", UA, "-w", "\n%{http_code}", url],
                           capture_output=True)
        body, _, code = p.stdout.rpartition(b"\n")
        if p.returncode == 0 and code == b"200":
            try:
                return json.loads(body) if as_json else body.decode("latin-1")
            except json.JSONDecodeError as e:
                err = e
        elif code == b"404":
            return None
        else:
            err = f"curl rc={p.returncode} http={code.decode(errors='ignore')}"
        time.sleep(1.5 * (i + 1))
    raise RuntimeError(f"请求失败：{url}：{err}")


# ---------------------------------------------------------------- netnet
def _frame(concept: str, period: str, unit: str = "USD", taxonomy: str = "us-gaap") -> dict[int, float]:
    d = get(f"https://data.sec.gov/api/xbrl/frames/{taxonomy}/{concept}/{unit}/{period}.json")
    return {} if not d else {row["cik"]: row["val"] for row in d["data"]}


def _latest_instant_period(today: dt.date) -> list[str]:
    """最近两个已大体申报完的季末（季末后约 50 天才算齐）。"""
    out, q_end = [], []
    for y in (today.year, today.year - 1):
        for q, (m, d) in enumerate([(12, 31), (9, 30), (6, 30), (3, 31)]):
            q_end.append((dt.date(y, m, d), f"CY{y}Q{4 - q}I"))
    q_end.sort(reverse=True)
    for day, label in q_end:
        if (today - day).days >= 50:
            out.append(label)
        if len(out) == 2:
            break
    return out


def screen_netnet(today: dt.date) -> list[dict]:
    periods = _latest_instant_period(today)
    tick = get("https://www.sec.gov/files/company_tickers.json")
    cik2 = {}
    for v in tick.values():
        cik2.setdefault(v["cik_str"], (v["ticker"], v["title"]))

    data: dict[int, dict] = {}
    for period in reversed(periods):  # 新季度覆盖旧季度
        ac = _frame("AssetsCurrent", period)
        li = _frame("Liabilities", period)
        lse = _frame("LiabilitiesAndStockholdersEquity", period)
        se = _frame("StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest", period) or {}
        se2 = _frame("StockholdersEquity", period)
        cash = _frame("CashAndCashEquivalentsAtCarryingValue", period)
        sh = _frame("CommonStockSharesOutstanding", period, unit="shares")
        for cik, a in ac.items():
            liab = li.get(cik)
            how = "Liabilities"
            if liab is None and cik in lse:
                eq = se.get(cik, se2.get(cik))
                if eq is not None:
                    liab, how = lse[cik] - eq, "总资产−权益（含少数股东）"
            if liab is None or cik not in sh or cik not in cik2:
                continue
            data[cik] = dict(period=period, ac=a, liab=liab, liab_src=how, cash=cash.get(cik), shares=sh[cik])

    cands = {cik: v for cik, v in data.items() if v["ac"] - v["liab"] > 5e6}
    tickers = {cik2[c][0]: c for c in cands}
    prices = _prices(list(tickers))
    rows = []
    for t, cik in tickers.items():
        p = prices.get(t)
        if not p:
            continue
        v = cands[cik]
        ncav = v["ac"] - v["liab"]
        mcap = p * v["shares"]
        if mcap < 5e6:
            continue
        ratio = mcap / ncav
        if ratio >= 1.0:
            continue
        name = cik2[cik][1]
        flags = [k for k, words in FLAG_WORDS.items() if any(w in name.lower() for w in words)]
        rows.append(dict(ticker=t, name=name, cik=cik, period=v["period"], price=round(p, 4),
                         shares=int(v["shares"]), mcap_m=round(mcap / 1e6, 1), ncav_m=round(ncav / 1e6, 1),
                         mcap_to_ncav=round(ratio, 2), cash_m=round((v["cash"] or 0) / 1e6, 1),
                         liab_src=v["liab_src"], flags="、".join(flags),
                         edgar=f"https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={cik}&type=10-&dateb=&owner=include&count=10"))
    rows.sort(key=lambda r: r["mcap_to_ncav"])
    return rows


FLAG_WORDS = {
    "疑似壳或SPAC": ["acquisition corp", "acquisition co", "capital corp i", "spac", "merger corp"],
    "基金或信托": [" fund", " trust", "bdc"],
    "生物科技（现金燃烧型）": ["therapeutic", "pharma", "bio", "oncology", "genetic"],
    "中概（核实注册地）": ["china", "sino", "hong kong", "holdings ltd"],
}


def _prices(tickers: list[str]) -> dict[str, float]:
    import yfinance as yf  # 项目 .venv 已装
    out: dict[str, float] = {}
    for i in range(0, len(tickers), 200):
        chunk = [t.replace(".", "-") for t in tickers[i:i + 200]]
        try:
            df = yf.download(chunk, period="5d", interval="1d", progress=False, auto_adjust=False, threads=True)
        except Exception:
            continue
        close = df["Close"] if "Close" in df else None
        if close is None:
            continue
        last = close.ffill().iloc[-1]
        for t in chunk:
            try:
                v = float(last[t]) if len(chunk) > 1 else float(last)
            except Exception:
                continue
            if v == v and v > 0:
                out[t.replace("-", ".")] = v
    return out


# ---------------------------------------------------------------- events
EVENT_FORMS = {
    "SC TO-I": "发行人自己要约回购",
    "SC TO-T": "第三方要约收购",
    "SC 14D9": "目标公司对要约的回应",
    "DEFM14A": "合并 / 出售的最终代理",
    "PREM14A": "合并 / 出售的初步代理",
    "10-12B": "分拆登记（Form 10）",
    "SC 13E3": "私有化（关联方收购）",
}


def screen_events(today: dt.date, days: int) -> list[dict]:
    rows = []
    d = today
    seen = 0
    while seen < days:
        d -= dt.timedelta(days=1)
        if d.weekday() >= 5:
            continue
        seen += 1
        q = (d.month - 1) // 3 + 1
        txt = get(f"https://www.sec.gov/Archives/edgar/daily-index/{d.year}/QTR{q}/form.{d:%Y%m%d}.idx", as_json=False)
        if not txt:
            continue
        for line in txt.splitlines():
            form = line[:17].strip()
            if form not in EVENT_FORMS:
                continue
            parts = line[17:].rsplit(None, 3)
            if len(parts) < 4:
                continue
            company, cik, date, fname = parts[0].strip(), parts[1], parts[2], parts[3]
            rows.append(dict(date=date, form=form, meaning=EVENT_FORMS[form], company=company, cik=cik,
                             url=f"https://www.sec.gov/Archives/{fname}"))
    rows.sort(key=lambda r: (r["form"], r["date"]), reverse=False)
    return rows


# ---------------------------------------------------------------- distress
DISTRESS_QUERIES = {
    '"Chapter 11"': "破产保护",
    '"grace period" "interest payment"': "利息宽限期",
    '"forbearance agreement"': "宽容 / 暂缓协议",
    '"restructuring support agreement"': "重组支持协议",
}


def screen_distress(today: dt.date, days: int) -> list[dict]:
    start = today - dt.timedelta(days=days * 7 // 5 + 2)
    rows, seen = [], set()
    for q, meaning in DISTRESS_QUERIES.items():
        url = ("https://efts.sec.gov/LATEST/search-index?" + urllib.parse.urlencode(
            {"q": q, "forms": "8-K", "dateRange": "custom", "startdt": f"{start}", "enddt": f"{today}"}))
        d = get(url)
        if not d:
            continue
        for h in d.get("hits", {}).get("hits", []):
            s = h.get("_source", {})
            name = (s.get("display_names") or ["?"])[0]
            key = (name, meaning)
            if key in seen:
                continue
            seen.add(key)
            adsh = h.get("_id", "").split(":")[0]
            cik = (s.get("ciks") or [""])[0]
            rows.append(dict(date=s.get("file_date"), signal=meaning, company=name, cik=cik,
                             url=f"https://www.sec.gov/Archives/edgar/data/{int(cik) if cik else ''}/{adsh.replace('-', '')}/"))
    rows.sort(key=lambda r: r["date"] or "", reverse=True)
    return rows


# ---------------------------------------------------------------- output
def _write(rows: list[dict], path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("")
        return
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", choices=["netnet", "events", "distress"])
    ap.add_argument("--days", type=int, default=10, help="特殊事件和困境信号回看的交易日数")
    a = ap.parse_args()
    today = dt.date.today()
    md = [f"# 冷门公司候选 {today}", "",
          "> 由 `scripts/screen_obscure.py` 生成。**这是阅读候选，不是买入名单。** 数据来自 SEC 公开接口，未经人工核对；",
          "> 净流动资产用季报 XBRL 标签计算，标签缺失或口径不一时会出错，挑中的公司必须回到 10-Q 原文核对。", ""]
    data_dir = ROOT / "data" / "reading" / "screens"

    if a.only in (None, "netnet"):
        rows = screen_netnet(today)
        _write(rows, data_dir / f"{today}-netnet.csv")
        md += [f"## 一、烟蒂股：市值低于净流动资产（{len(rows)} 家）", "",
               "| 代码 | 公司 | 季末 | 市值 $M | 净流动资产 $M | 市值 ÷ 净流动资产 | 现金 $M | 提示 |", "|---|---|---|---|---|---|---|---|"]
        for r in rows[:40]:
            md.append(f"| {r['ticker']} | {r['name']} | {r['period']} | {r['mcap_m']} | {r['ncav_m']} | {r['mcap_to_ncav']} | {r['cash_m']} | {r['flags']} |")
        md.append("")
    if a.only in (None, "events"):
        rows = screen_events(today, a.days)
        _write(rows, data_dir / f"{today}-events.csv")
        md += [f"## 二、特殊事件：最近 {a.days} 个交易日（{len(rows)} 条）", "",
               "| 日期 | 公告类型 | 含义 | 公司 | 链接 |", "|---|---|---|---|---|"]
        for r in rows[:80]:
            md.append(f"| {r['date']} | {r['form']} | {r['meaning']} | {r['company']} | [EDGAR]({r['url']}) |")
        md.append("")
    if a.only in (None, "distress"):
        rows = screen_distress(today, a.days)
        _write(rows, data_dir / f"{today}-distress.csv")
        md += [f"## 三、困境发行人：8-K 信号（{len(rows)} 条）", "",
               "> 债券价格不在公开免费数据里；挑中后用券商的债券查询或 FINRA 市场数据看报价与到期收益率。", "",
               "| 日期 | 信号 | 公司 | 链接 |", "|---|---|---|---|"]
        for r in rows[:60]:
            md.append(f"| {r['date']} | {r['signal']} | {r['company']} | [EDGAR]({r['url']}) |")
        md.append("")
    out = ROOT / "notes" / "reading" / "screens" / f"{today}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md))
    print(f"写入 {out}")


if __name__ == "__main__":
    main()
