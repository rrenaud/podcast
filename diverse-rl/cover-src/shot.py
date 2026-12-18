import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/home/rrenaud/.cache/ms-playwright/chromium_headless_shell-1248/chrome-headless-shell-linux64/chrome-headless-shell'); pg = b.new_page(viewport={"width": 1400, "height": 1400})
    pg.goto("file://" + sys.argv[1]); pg.wait_for_function("document.title==='ready'", timeout=60000)
    pg.wait_for_timeout(800); pg.screenshot(path=sys.argv[2]); b.close()
