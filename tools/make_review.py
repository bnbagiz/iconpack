#!/usr/bin/env python3
"""Erzeugt tools/konzept-review.html: Vorschau aller Icons (schwarz/weiß) aus icons/*/*.svg.
Skalierung und Strichstärke wie im Build (SCALE, STROKE_WIDTH aus build_pack.py)."""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import build_pack as bp

data = []
for key, title in bp.APPS:
    items = []
    for n, svg in enumerate(sorted((bp.ICONS / key).glob("*.svg")), 1):
        t = svg.read_text(encoding="utf-8")
        inner = t.split(">", 1)[1].rsplit("</svg>", 1)[0].strip()
        label = svg.stem[3:].replace("_", " ").title()
        items.append({"n": n, "name": label, "inner": inner})
    data.append({"key": key, "title": title, "items": items})

page = """<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Icon Pack · Vorschau</title><style>
:root{--bg:#121212;--card:#1c1c1e;--line:#2c2c2e;--tx:#f2f2f2;--mu:#9a9a9f;--ac:#D9A441}*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--tx);font-family:Roboto,-apple-system,'Segoe UI',sans-serif;padding:20px 14px 60px}
h1{font-size:20px;margin:0 0 14px}.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}
.tab{border:1px solid var(--line);background:var(--card);color:var(--tx);padding:8px 14px;border-radius:999px;font-size:14px;cursor:pointer}
.tab.on{background:var(--ac);color:#1a1a1a;border-color:var(--ac);font-weight:700}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:10px}
.pair{display:flex;gap:8px}.t{flex:1;aspect-ratio:1;border-radius:22%;display:flex;align-items:center;justify-content:center}
.t.l{background:#f4f1ec}.t.d{background:#0b0b0b;border:1px solid #2a2a2a}.t svg{width:96%;height:96%}
.lb{font-size:12px;margin-top:8px;display:flex;justify-content:space-between}.lb b{color:var(--mu);font-weight:600}
</style></head><body><h1>Icon Pack · Vorschau</h1><div class="tabs" id="tabs"></div><div class="grid" id="grid"></div>
<script>
const DATA=__DATA__,SC=__SC__,SW=__SW__;let cur=0;
const svg=(i,c)=>`<svg viewBox="0 0 24 24" fill="none" stroke="${c}" stroke-width="${SW}" stroke-linecap="round" stroke-linejoin="round"><g transform="translate(12 12) scale(${SC}) translate(-12 -12)">${i}</g></svg>`;
function render(){document.getElementById('tabs').innerHTML=DATA.map((d,i)=>`<button class="tab ${i==cur?'on':''}" onclick="cur=${i};render()">${d.title}</button>`).join('');
document.getElementById('grid').innerHTML=DATA[cur].items.map(it=>`<div class="card"><div class="pair"><div class="t l">${svg(it.inner,'#000')}</div><div class="t d">${svg(it.inner,'#fff')}</div></div><div class="lb"><span>${it.name}</span><b>${String(it.n).padStart(2,'0')}</b></div></div>`).join('')}
render();</script></body></html>"""
page = page.replace("__DATA__", json.dumps(data, ensure_ascii=False)).replace("__SC__", str(bp.SCALE)).replace("__SW__", bp.STROKE_WIDTH)
out = bp.ROOT / "tools" / "konzept-review.html"
out.write_text(page, encoding="utf-8")
print("geschrieben:", out)
