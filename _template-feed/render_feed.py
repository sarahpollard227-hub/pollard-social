"""Render feed posts (1080x1350 carousel slides and cards) in the Pollard social template.
Usage: python3 render_feed.py <spec.json> <outdir>
spec: [{"file":"mon-carousel-01.png","theme":"black"|"white","html":"..."}]
Fonts: fetch them into ../_template-9x16/ first (see that folder's README)."""
import json, sys, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).parent.resolve()
spec = json.loads(pathlib.Path(sys.argv[1]).read_text())
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
    pg.goto((here / "feed.html").as_uri())
    for s in spec:
        pg.evaluate("([t,h]) => renderStatic(t,h)", [s["theme"], s["html"]])
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(150)
        pg.screenshot(path=str(out / s["file"])); print("wrote", s["file"])
    b.close()
