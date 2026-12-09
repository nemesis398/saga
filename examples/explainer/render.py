#!/usr/bin/env python3
"""Render an explainer at 390 and 1280 px and assert the layout width.

Usage: nix shell nixpkgs#chromium -c python3 render.py dns-resolution.html OUTDIR

Headless Chrome ignores --window-size for layout, so each width is measured
inside an iframe of that width. The page is passed as srcdoc, which keeps the
frame same-origin so the script can read its clientWidth and scrollWidth.
"""
import html, json, pathlib, re, subprocess, sys

WIDTHS = (390, 1280)
page = pathlib.Path(sys.argv[1]).read_text()
out = pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
failed = False
for w in WIDTHS:
    harness = f"""<!doctype html><meta charset=utf-8>
<style>html,body{{margin:0;background:#000}}iframe{{display:block;border:0;width:{w}px;height:1400px}}</style>
<iframe id=f srcdoc="{html.escape(page, quote=True)}"></iframe>
<pre id=r></pre>
<script>
f.onload=()=>{{const d=f.contentDocument.documentElement;
r.textContent=JSON.stringify({{client:d.clientWidth,scroll:d.scrollWidth}});}};
</script>"""
    h = out / f"harness-{w}.html"
    h.write_text(harness)
    base = ["chromium", "--headless", "--no-sandbox", "--disable-gpu",
            "--allow-file-access-from-files", "--virtual-time-budget=3000"]
    dom = subprocess.run(base + ["--dump-dom", h.as_uri()], capture_output=True, text=True, check=True).stdout
    m = re.search(r'<pre id="r">(\{.*?\})</pre>', dom)
    res = json.loads(html.unescape(m.group(1))) if m else {}
    ok = res.get("client") == w and res.get("scroll") <= w
    failed |= not ok
    print(f"{w}px: {res} {'ok' if ok else 'FAIL'}")
    shot = out / f"explainer-{w}.png"
    subprocess.run(base + [f"--window-size={w},1400", f"--screenshot={shot}", h.as_uri()],
                   capture_output=True, check=True)
    print(f"  screenshot {shot}")
sys.exit(1 if failed else 0)
