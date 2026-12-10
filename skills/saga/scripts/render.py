#!/usr/bin/env python3
"""Render an explainer at 390 and 1280 px, assert the layout, take screenshots.

Usage: python3 render.py PAGE.html OUTDIR
Browser: the command in $SAGA_BROWSER, else the first of chromium,
chromium-browser, google-chrome on the PATH.

Headless Chrome ignores --window-size for layout, so each width is measured
inside an iframe of that width. The page is passed as srcdoc, which keeps the
frame same-origin so the script can read it. The iframe is sized to the page's
scrollHeight, so the whole page is measured and shown and no vertical
scrollbar narrows the frame. Checks per width: clientWidth equals the width,
scrollWidth does not exceed it, and the smallest inline SVG text renders at
MIN_TEXT px or more.
"""
import html, json, os, pathlib, re, shutil, subprocess, sys

WIDTHS = (390, 1280)
MIN_TEXT = 11.0

if len(sys.argv) != 3:
    sys.exit("usage: python3 render.py PAGE.html OUTDIR")
browser = os.environ.get("SAGA_BROWSER") or next(
    (b for b in ("chromium", "chromium-browser", "google-chrome") if shutil.which(b)), None)
if not browser:
    sys.exit("no headless Chrome found (set SAGA_BROWSER); say 'not measured', do not claim 'checked'")
page = pathlib.Path(sys.argv[1]).read_text()
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
base = [browser, "--headless", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
        "--allow-file-access-from-files", "--virtual-time-budget=3000"]
failed = False
for w in WIDTHS:
    harness = f"""<!doctype html><meta charset=utf-8>
<style>html,body{{margin:0;background:#000}}iframe{{display:block;border:0;width:{w}px;height:600px}}#r{{display:none}}</style>
<iframe id=f srcdoc="{html.escape(page, quote=True)}"></iframe>
<pre id=r></pre>
<script>
f.onload=()=>{{const D=f.contentDocument,d=D.documentElement;
f.style.height=d.scrollHeight+'px';f.style.height=d.scrollHeight+'px';
let min=null;
for(const t of D.querySelectorAll('svg text')){{const m=t.ownerSVGElement.getScreenCTM();
const s=parseFloat(f.contentWindow.getComputedStyle(t).fontSize)*(m?m.a:1);
if(min===null||s<min)min=s;}}
r.textContent=JSON.stringify({{client:d.clientWidth,scroll:d.scrollWidth,height:d.scrollHeight,
svgtext:min===null?null:Math.round(min*10)/10}});}};
</script>"""
    h = out / f"harness-{w}.html"
    h.write_text(harness)
    dom = subprocess.run(base + ["--dump-dom", h.as_uri()], capture_output=True, text=True, check=True).stdout
    m = re.search(r'<pre id="r"[^>]*>(\{.*?\})</pre>', dom)
    res = json.loads(html.unescape(m.group(1))) if m else {}
    ok = (res.get("client") == w and res.get("scroll", w + 1) <= w
          and (res.get("svgtext") is None or res["svgtext"] >= MIN_TEXT))
    failed |= not ok
    print(f"{w}px: {res} {'ok' if ok else 'FAIL'}")
    shot = out / f"explainer-{w}.png"
    subprocess.run(base + [f"--window-size={w},{res.get('height', 1000)}", f"--screenshot={shot}", h.as_uri()],
                   capture_output=True, check=True)
    print(f"  screenshot {shot}")
sys.exit(1 if failed else 0)
