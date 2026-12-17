#!/bin/bash
# Markdown -> PDF (A4 横向，中文字体，宽表格缩小字号)。用法：scripts/md_to_pdf.sh <输入.md> [输出.pdf]
# 依赖：pandoc + 本机 Google Chrome（无头打印）。不联网。
set -euo pipefail
IN="$1"; OUT="${2:-${IN%.md}.pdf}"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
cat > "$TMP/style.html" <<'CSS'
<style>
@page { size: A4 landscape; margin: 12mm 11mm; }
body { font-family: -apple-system, "PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", sans-serif; font-size: 10.5pt; line-height: 1.55; color: #1c1b19; max-width: none; margin: 0; padding: 0; }
h1 { font-size: 19pt; margin: 0 0 8pt; } h2 { font-size: 14pt; margin: 16pt 0 6pt; border-bottom: 1px solid #ccc; padding-bottom: 3pt; break-after: avoid; }
h3 { font-size: 11.5pt; margin: 11pt 0 4pt; break-after: avoid; }
table { border-collapse: collapse; width: 100%; font-size: 8pt; line-height: 1.4; margin: 6pt 0 10pt; table-layout: auto; }
th, td { border: 1px solid #bbb; padding: 3pt 4pt; vertical-align: top; text-align: left; word-break: break-word; overflow-wrap: anywhere; }
th { background: #eee; } tr { break-inside: avoid; }
code { font-family: Menlo, monospace; font-size: 0.88em; background: #f2f1ed; padding: 0 2pt; }
a { color: #1a4f8b; text-decoration: none; overflow-wrap: anywhere; }
blockquote { margin: 6pt 0; padding: 2pt 10pt; border-left: 3px solid #bbb; color: #444; }
</style>
CSS
pandoc "$IN" -f gfm -t html5 -s --metadata title=" " -H "$TMP/style.html" -o "$TMP/doc.html"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$OUT" "file://$TMP/doc.html" >/dev/null 2>&1
echo "written: $OUT"
