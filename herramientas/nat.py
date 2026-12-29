from playwright.sync_api import sync_playwright
import zipfile,base64
open('/tmp/apk.html','wb').write(zipfile.ZipFile('/home/claude/apk/out/MUBO.apk').read('assets/public/index.html'))
with sync_playwright() as p:
  g=p.chromium.launch().new_context(viewport={'width':1280,'height':800},has_touch=True).new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
  g.add_init_script("window.OUT={};window.Capacitor={getPlatform:()=>'android',Plugins:{ProtopNative:{async saveStart(o){OUT[o.name]='';window.CUR=o.name;return{id:'1'}},async saveChunk(o){OUT[CUR]+=o.data},async saveEnd(o){OUT.fin=o;return{where:'Descargas/MUBO'}}}}}")
  g.goto('file:///tmp/apk.html');g.wait_for_timeout(500);g.touchscreen.tap(600,300);g.wait_for_timeout(1200);g.locator('.box button.w[data-x]').tap();g.locator('#elok').tap();g.wait_for_selector('#elige',state='detached');g.wait_for_timeout(300);g.locator('[data-po]').tap();g.wait_for_timeout(500)
  g.locator('[data-a=export]').tap();g.wait_for_timeout(300);g.locator('#exgo').tap();g.wait_for_timeout(2500);n=g.evaluate("OUT.fin");d=base64.b64decode(g.evaluate("OUT[OUT.fin.name]"));print(n,len(d),d[:4],er)
