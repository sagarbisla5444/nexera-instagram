"""Render Instagram carousel slides (1080x1350 JPEG) from a JSON spec.
Usage: python3 make_carousel.py spec.json outdir
Spec: {"slides":[{"dark":true,"kicker":"..","swipe":true,"title":"..","cards":[["20 Dec","text"]],"badge":"..","list":["**bold** ok"],"text":"..","cta":"..","small":".."}]}"""
import sys, json, html, re, pathlib
from playwright.sync_api import sync_playwright
CSS = """*{margin:0;padding:0;box-sizing:border-box}body{width:1080px}
.s{width:1080px;height:1350px;padding:96px 88px 70px;display:flex;flex-direction:column;font-family:Inter,sans-serif;background:#F7F4EC;color:#0F1E3D}
.s.d{background:#0F1E3D;color:#F7F4EC}.k{display:flex;justify-content:space-between;font:700 28px Poppins;letter-spacing:.14em;text-transform:uppercase;color:#A87F22}.d .k{color:#C9A54C}
.k i{font:400 28px Inter;color:#F7F4EC;opacity:.8}h1{font:700 82px/1.15 Poppins;margin-top:34px}.d h1{font-size:92px}
.c{display:flex;gap:28px;margin-top:64px}.c div{flex:1;border:3px solid #C9A54C;border-radius:22px;padding:34px 26px;font-size:34px;line-height:1.35}.c b{display:block;font:700 54px Poppins;color:#C9A54C;margin-bottom:14px}
.b{align-self:flex-start;background:#0F1E3D;color:#F7F4EC;font:600 42px Poppins;padding:22px 34px;border-radius:16px;margin-top:48px}
ul{list-style:none;margin-top:60px}li{font-size:43px;line-height:1.42;padding-left:56px;position:relative;margin-bottom:38px}li:before{content:'';position:absolute;left:0;top:20px;width:22px;height:22px;border-radius:50%;background:#B8923A}
.t{font-size:43px;line-height:1.45;margin-top:48px}.q{font:600 44px/1.4 Poppins;margin-top:50px;padding-top:44px;border-top:5px solid #C9A54C}.m{font-size:30px;line-height:1.45;opacity:.7;margin-top:36px}
.f{margin-top:auto;display:flex;justify-content:space-between;font-size:28px;opacity:.9}.f b{font-family:Poppins;letter-spacing:.14em}.d .f{color:#C9A54C}"""
e = lambda s: re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', html.escape(str(s)))
def slide(i, s):
    h = f'<div class="s {"d" if s.get("dark") else ""}" id="s{i}"><div class="k"><span>{e(s.get("kicker",""))}</span>{"<i>SWIPE →</i>" if s.get("swipe") else ""}</div><h1>{e(s["title"])}</h1>'
    if s.get('cards'): h += '<div class="c">' + ''.join(f'<div><b>{e(a)}</b>{e(b)}</div>' for a, b in s['cards']) + '</div>'
    if s.get('badge'): h += f'<div class="b">{e(s["badge"])}</div>'
    if s.get('list'): h += '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in s['list']) + '</ul>'
    for key, cls in (('text', 't'), ('cta', 'q'), ('small', 'm')):
        if s.get(key): h += f'<div class="{cls}">{e(s[key])}</div>'
    return h + '<div class="f"><b>NEXERA</b><span>Financial Services · Rohtak | Haldwani</span></div></div>'
spec = json.load(open(sys.argv[1])); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    pg.set_content(f'<meta charset="utf-8"><style>{CSS}</style>' + ''.join(slide(i, s) for i, s in enumerate(spec['slides'])))
    pg.wait_for_timeout(300)
    for i in range(len(spec['slides'])):
        el = pg.locator(f'#s{i}')
        if el.evaluate('x => x.scrollHeight > 1350 || x.scrollWidth > 1080'): raise SystemExit(f'slide {i+1} overflows: cut words')
        el.screenshot(path=str(out / f'slide{i+1}.jpg'), type='jpeg', quality=93)
    b.close()
print('ok', len(spec['slides']))
