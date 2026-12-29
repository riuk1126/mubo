from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport={'width':1440,'height':860});g.goto('file:///home/claude/muro/Muro.html');g.wait_for_timeout(3000);g.hover('[data-tab=formas]');g.wait_for_timeout(200);g.screenshot(path='/tmp/h.png')
