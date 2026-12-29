import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  b=p.chromium.launch();g=b.new_page(viewport={'width':1440,'height':860});er=[]
  g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
  g.goto('file:///home/claude/muro/Muro.html');g.wait_for_timeout(5000);g.screenshot(path='/tmp/a.png')
  open('/tmp/b.png','wb').write(__import__('base64').b64decode(g.evaluate("pageCanvas(page(),1).toDataURL().split(',')[1]")))
  print(er);b.close()
