from playwright.sync_api import sync_playwright
import base64
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1440,'height':860});g=c.new_page();g.goto('file:///home/claude/muro/Muro.html');g.wait_for_timeout(4000);g.click('[data-tab=fotos]');g.fill('#pinq','sala nórdica & luz')
  c.route('**pinterest.com/**',lambda r:r.fulfill(body='ok'))
  with g.expect_popup() as q:g.click('#pin button')
  print(q.value.url);n=g.evaluate("els().length")
  s=base64.b64encode(open('/tmp/silla.jpg','rb').read()).decode()
  g.evaluate("s=>{const d=new DataTransfer();d.setData('text/html','<a href=x><img src=\"data:image/jpeg;base64,'+s+'\"></a>');d.setData('text/uri-list','https://www.pinterest.com/pin/1/');stage.dispatchEvent(new DragEvent('drop',{dataTransfer:d,clientX:700,clientY:400,bubbles:true,cancelable:true}))}",s);g.wait_for_timeout(1000);print(n,g.evaluate("els().length"));g.screenshot(path='/tmp/pin.png');b.close()
