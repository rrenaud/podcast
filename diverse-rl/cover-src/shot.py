"""Render the cover: python shot.py settings.json out.png (uses editor.html's #s= clean mode)."""
import sys, json, urllib.parse, pathlib
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).resolve().parent
s = urllib.parse.quote(json.dumps(json.loads(pathlib.Path(sys.argv[1]).read_text())))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/home/rrenaud/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell'); pg = b.new_page(viewport={"width": 1400, "height": 1400})
    pg.goto(f"file://{here}/editor.html#s={s}"); pg.wait_for_function("document.title==='ready'", timeout=60000)
    pg.wait_for_timeout(800); pg.screenshot(path=sys.argv[2]); b.close()
