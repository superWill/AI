import pathlib

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1200px;background:#f6f4ee;color:#1c1b19;font-family:-apple-system,"PingFang SC","Helvetica Neue",Arial,sans-serif;padding:44px 48px 36px;line-height:1.5}
h1{font-size:44px;line-height:1.2;font-weight:800;letter-spacing:-.5px}
.sub{font-size:21px;color:#5d5a52;margin-top:10px}
.key{margin-top:22px;background:#1c1b19;color:#f6f4ee;border-radius:14px;padding:18px 24px;font-size:24px;font-weight:700}
.sec{margin-top:30px}
.lab{display:flex;align-items:center;gap:12px;margin-bottom:14px}
.num{width:38px;height:38px;border-radius:50%;background:#c2410c;color:#fff;font-weight:800;font-size:20px;display:flex;align-items:center;justify-content:center}
.lab h2{font-size:28px;font-weight:800}
.lab span{font-size:18px;color:#7a766c}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.card{background:#fff;border:1.5px solid #dedad0;border-radius:14px;padding:18px 20px}
.card h3{font-size:22px;font-weight:800;margin-bottom:4px}
.tag{display:inline-block;font-size:15px;font-weight:700;border-radius:6px;padding:2px 9px;margin-bottom:10px}
.pub{background:#dcfce7;color:#166534}.sec2{background:#fee2e2;color:#991b1b}
.card li{font-size:18.5px;margin-left:20px;margin-top:5px}
.tl{background:#fff;border:1.5px solid #dedad0;border-radius:14px;padding:8px 20px}
.row{display:grid;grid-template-columns:118px 1fr;gap:14px;padding:10px 0;border-bottom:1px solid #ece8de;font-size:19px}
.row:last-child{border-bottom:0}
.row b{color:#c2410c;font-weight:800}
.row.open b{color:#7a766c}
table{width:100%;border-collapse:separate;border-spacing:0;background:#fff;border:1.5px solid #dedad0;border-radius:14px;overflow:hidden;font-size:18.5px}
th{background:#ebe7dc;text-align:left;padding:10px 16px;font-size:17px;color:#5d5a52}
td{padding:11px 16px;border-top:1px solid #ece8de;vertical-align:top}
td:first-child{font-weight:700;width:25%}
td:nth-child(2){width:21%;font-weight:700}
.g{color:#166534}.y{color:#a16207}.r{color:#b91c1c}
.three{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}
.three .card h3{font-size:20px;margin-bottom:8px}
.three .card li{font-size:17.5px}
.kn{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:26px}
.kn .card{background:#fffdf7}
.kn h3{font-size:20px}
.foot{margin-top:22px;font-size:15px;color:#7a766c;line-height:1.55}
"""

ZH = dict(
 lang="zh", title="「密码学风波」复盘", sub="2026 年 11 月 30 日 – 12 月 3 日 · 读原文整理",
 key="一句话：市场把两件互相隔离的事，当成了一件。",
 s=[("起因","两件事，不是一件"),("经过","时间线（美国日期）"),("影响","谁受影响，谁不受"),("应对","现在该做什么")],
 a=("事件 A：格密码论文","已公开 · 可核对",[
   "11/30，Anthropic 公开四篇论文，由未发布的 Claude 模型发现",
   "针对后量子标准（ML-KEM、ML-DSA）背后的数学",
   "需要量子计算机；论文写明对现行参数不实用",
   "不涉及 RSA，不涉及椭圆曲线"]),
 b=("事件 B：未公开的披露","细节未公开",[
   "12/2，美国三机构：AI 公司（复数）披露了影响部分在用密码的发现",
   "官方评估：不构成「即时且广泛」的威胁",
   "没点名公司、算法、细节",
   "Cloudflare CEO：这和论文是「完全不同的两件事」"]),
 tl=[("11/16","Anthropic 把格论文结果先交给密码事件评审组（CIRG）"),
     ("11/23 前后","「某实验室破解 RSA-2048」的传言开始流传，至今未获证实"),
     ("11/30","格论文公开；CIRG 初步评估：攻击规模是「星系级」，不威胁在用密钥"),
     ("12/2","三机构联合声明 + 国安局通告：立即加速迁移；八家科技公司联署支持"),
     ("12/3","Cloudflare CEO：「被通报了大事」；「比破解 RSA-2048 更糟」一帖随后删除，改口「没完蛋，还有时间，但不再是演习」"),
     ("12/3","比特币约四小时从 5.9 万跌到 5.6 万美元下方（BlockBeats 统计；同日有美联储加息预期）"),
     ("待定","事件 B 的技术细节：尚未公布")],
 th=("对象","现状","说明"),
 tb=[("后量子标准（格密码）","g","理论进展","攻击不实用；长期信心下降，建议用最高安全等级和混合方案"),
     ("RSA、椭圆曲线","y","未知","事件 B 指向这里。有密码工程师推断是对 256 位椭圆曲线的经典攻击，未经证实，也有人反驳"),
     ("AES、哈希函数","g","未见涉及","官方药方是换公钥算法；如果对称密码出事，这个药方没用"),
     ("券商、银行账户","g","结构上安全","所有权记在账本上，密码学只保护通信，转出要过核验、可追查"),
     ("自托管加密货币","y","需要关注","私钥就是所有权；比特币用 256 位椭圆曲线。目前没有任何一方声称签名已被破解")],
 act=[("机构和开发者",["清点在用的公钥算法","上 TLS 1.3 和混合密钥交换","过渡期用 RSA-3072 或 P-384","目标：ML-KEM、ML-DSA"]),
      ("普通用户",["浏览器和应用保持更新","两步验证用验证器应用","开出金白名单和登录提醒","真正的风险仍是钓鱼"]),
      ("持币者",["不重复使用地址","等项目方的正式升级方案","任何「紧急迁移工具」要你输入助记词的，都是骗局"])],
 known=("已知",["格论文是理论结果，不威胁在用密钥","美国政府要求加速迁移，没有新截止日期","没有公开证据显示 RSA、椭圆曲线或比特币签名已被破解"]),
 unknown=("未知",["事件 B 是哪几家公司的什么发现","攻击是经典的还是量子的，离实用有多远","细节何时公布"]),
 foot="来源：CISA 联合声明 · CIRG 初步评估 · Anthropic formal-math 仓库 · Scott Aaronson 博客 · Filippo Valsorda 博客 · The Record · VentureBeat · BlockBeats。国安局通告内容来自转述。<br>整理方式：本人与 AI 对话、逐份核对原文。细节公布之前，说得很确定的人都在猜。不构成投资建议。",
)

EN = dict(
 lang="en", title="The \"Cryptography Scare\": A Recap", sub="Nov 30 – Dec 3, 2026 · compiled from primary documents",
 key="In one line: the market treated two separate events as one.",
 s=[("Cause","Two events, not one"),("Timeline","US dates"),("Impact","Who is affected, who is not"),("Response","What to do now")],
 a=("Event A: lattice papers","Public · verifiable",[
   "Nov 30: Anthropic published four papers, found by an unreleased Claude model",
   "Targets the math behind the post-quantum standards (ML-KEM, ML-DSA)",
   "Needs a quantum computer; papers say it is not practical at real parameters",
   "RSA and elliptic curves are not involved"]),
 b=("Event B: undisclosed findings","Details not public",[
   "Dec 2: three US agencies said AI companies (plural) disclosed discoveries affecting some cryptography in use",
   "Official assessment: no \"immediate and widespread\" threat",
   "No companies, algorithms or details named",
   "Cloudflare's CEO: \"two completely separate things\""]),
 tl=[("Nov 16","Anthropic shares the lattice results with the Cryptography Incident Review Group (CIRG)"),
     ("~Nov 23","Rumors that \"a lab cracked RSA-2048\" begin to circulate; still unsubstantiated"),
     ("Nov 30","Papers published; CIRG initial assessment: attack cost is \"galactic\", no key in use is at risk"),
     ("Dec 2","Joint agency statement + NSA advisory: accelerate migration now; eight tech companies sign in support"),
     ("Dec 3","Cloudflare's CEO: \"we were briefed on something big\"; his \"things worse than RSA-2048\" reply is deleted and replaced with \"not doomed, we have time, but no longer a drill\""),
     ("Dec 3","Bitcoin falls from above $59K to below $56K in about four hours (per BlockBeats; Fed hike talk the same day)"),
     ("Pending","Technical details of Event B: not yet published")],
 th=("What","Status","Notes"),
 tb=[("Post-quantum standards (lattices)","g","Theoretical","Attack is impractical; long-term confidence is lower. Use top security levels and hybrids"),
     ("RSA, elliptic curves","y","Unknown","Event B points here. One cryptography engineer infers a classical attack on 256-bit curves; unconfirmed and disputed"),
     ("AES, hash functions","g","Not implicated","The prescribed fix is new public-key algorithms; that fix would not help if symmetric crypto were broken"),
     ("Brokerage, bank accounts","g","Safe by structure","Ownership lives on ledgers. Cryptography protects the connection; transfers are verified and traceable"),
     ("Self-custodied crypto","y","Watch closely","The key is the ownership, and Bitcoin uses a 256-bit curve. No one has claimed its signatures are broken")],
 act=[("Organizations, developers",["Inventory public-key algorithms in use","Move to TLS 1.3 with hybrid key exchange","Stopgap: RSA-3072 or P-384","Target: ML-KEM, ML-DSA"]),
      ("Everyday users",["Keep browsers and apps updated","Use an authenticator app for 2FA","Turn on withdrawal allow-lists and login alerts","Phishing is still the real risk"]),
      ("Crypto holders",["Do not reuse addresses","Wait for official upgrade plans","Any \"urgent migration tool\" that asks for your seed phrase is a scam"])],
 known=("Known",["The lattice result is theoretical; no key in use is at risk","The US government wants faster migration; no new deadline","No public evidence that RSA, elliptic curves or Bitcoin signatures are broken"]),
 unknown=("Unknown",["Which companies found what in Event B","Whether the attack is classical or quantum, and how far from practical","When details will be published"]),
 foot="Sources: CISA joint statement · CIRG initial assessment · Anthropic formal-math repository · Scott Aaronson's blog · Filippo Valsorda's blog · The Record · VentureBeat · BlockBeats. NSA advisory contents are from secondary reports.<br>Method: I worked through the primary documents in conversation with an AI. Until details are published, anyone who sounds certain is guessing. Not investment advice.",
)

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def lab(n, d): return f'<div class="lab"><div class="num">{n}</div><h2>{d[0]}</h2><span>{d[1]}</span></div>'

def page(d):
    rows = "".join(f'<div class="row{" open" if i == len(d["tl"]) - 1 else ""}"><b>{t}</b><div>{x}</div></div>' for i, (t, x) in enumerate(d["tl"]))
    trs = "".join(f'<tr><td>{a}</td><td class="{c}">{s}</td><td>{n}</td></tr>' for a, c, s, n in d["tb"])
    acts = "".join(f'<div class="card"><h3>{h}</h3>{ul(i)}</div>' for h, i in d["act"])
    return f"""<!doctype html><html lang="{d['lang']}"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<h1>{d['title']}</h1><div class="sub">{d['sub']}</div><div class="key">{d['key']}</div>
<div class="sec">{lab(1, d['s'][0])}<div class="two">
<div class="card"><h3>{d['a'][0]}</h3><span class="tag pub">{d['a'][1]}</span>{ul(d['a'][2])}</div>
<div class="card"><h3>{d['b'][0]}</h3><span class="tag sec2">{d['b'][1]}</span>{ul(d['b'][2])}</div></div></div>
<div class="sec">{lab(2, d['s'][1])}<div class="tl">{rows}</div></div>
<div class="sec">{lab(3, d['s'][2])}<table><tr><th>{d['th'][0]}</th><th>{d['th'][1]}</th><th>{d['th'][2]}</th></tr>{trs}</table></div>
<div class="sec">{lab(4, d['s'][3])}<div class="three">{acts}</div></div>
<div class="kn"><div class="card"><h3 class="g">{d['known'][0]}</h3>{ul(d['known'][1])}</div><div class="card"><h3 class="r">{d['unknown'][0]}</h3>{ul(d['unknown'][1])}</div></div>
<div class="foot">{d['foot']}</div>
<script>document.title = document.body.scrollHeight</script></body></html>"""

here = pathlib.Path(__file__).parent
for d in (ZH, EN):
    (here / f"recap-{d['lang']}.html").write_text(page(d), encoding="utf-8")
print("written")
