from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1440,'height':860},accept_downloads=True);g=c.new_page();er=[];g.set_default_timeout(6000)
  g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:400]));g.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
  g.goto('file:///home/claude/muro/Muro.html');g.wait_for_timeout(3500);J=g.evaluate
  try:
    g.screenshot(path='/tmp/1.png')
    for t in['materiales','colores','textos','formas','plantillas','componer','fotos']:
      g.click(f'[data-tab={t}]');g.wait_for_timeout(1500 if t in('materiales','plantillas') else 500);g.screenshot(path=f'/tmp/q_{t}.png')
    g.set_input_files('#fimg',[f'/tmp/f{k}.jpg' for k in range(4)]);g.wait_for_timeout(1500);print('fotos',J("els().length"))
    g.click('[data-tab=materiales]');g.wait_for_timeout(400);q=g.locator('[data-mat=terrazo]').bounding_box();n=J("els().length")
    g.mouse.move(q['x']+40,q['y']+40);g.mouse.down();g.mouse.move(700,500,steps=6);g.mouse.move(500,250,steps=4);g.screenshot(path='/tmp/2.png');g.mouse.up();print('arrastre',n,J("els().length"),J("toB(500,250)"),J("[selected()[0].x,selected()[0].y,selected()[0].mat]"))
    g.locator('[data-mat=roble]').click();print('clic',J("els().length"));g.wait_for_timeout(200);g.screenshot(path='/tmp/3.png')
    g.click('[data-tab=componer]');g.click('[data-arr=mosaico]');g.wait_for_timeout(300)
    g.keyboard.press('Escape');g.keyboard.press('Escape');g.click('[data-a=menu]');g.wait_for_timeout(100);g.screenshot(path='/tmp/4.png');g.click('#menu [data-a=nuevo]');g.wait_for_timeout(3500);g.screenshot(path='/tmp/5.png')
    g.click('[data-n="8"]');g.wait_for_timeout(700);g.screenshot(path='/tmp/6.png')
    xy=J("(()=>{const e=els().find(e=>e.type==='timeline'),f=tlLayout(e).F[1];return[(e.x+f.x+20)*S.v.z+S.v.x,(e.y+f.y+f.h/2)*S.v.z+S.v.y]})()")
    g.mouse.dblclick(*xy);g.wait_for_timeout(100);g.keyboard.type('Nace Arquizo');g.keyboard.press('Tab');g.wait_for_timeout(60);g.keyboard.type('Dos arquitectos y una laptop');g.keyboard.press('Escape');print(J("els().find(e=>e.type==='timeline').items[0]"))
    g.click('#ctx [data-a=addhito]');g.wait_for_timeout(60);g.keyboard.type('Año 3');g.keyboard.press('Escape');g.wait_for_timeout(100);g.click('#ctx [data-a=adj]');g.wait_for_timeout(100)
    with g.expect_file_chooser() as fc:g.click('[data-hf="1"]')
    fc.value.set_files('/tmp/f1.jpg');g.wait_for_timeout(700)
    with g.expect_file_chooser() as fc:g.click('[data-hf="4"]')
    fc.value.set_files('/tmp/f0.jpg');g.wait_for_timeout(700);g.screenshot(path='/tmp/7.png')
    g.click('[data-a=xside]');g.click('[data-a=addpage]');g.wait_for_timeout(2500);g.click('[data-n="9"]');g.wait_for_timeout(500);g.screenshot(path='/tmp/8.png')
    g.click('[data-a=addpage]');g.wait_for_timeout(300);g.click('[data-f=a3v]');g.click('[data-n="10"]');g.wait_for_timeout(500);g.screenshot(path='/tmp/9.png')
    with g.expect_download() as d:g.keyboard.press('Control+s')
    d.value.save_as('/tmp/o.muro');g.set_input_files('#fproj','/tmp/o.muro');g.wait_for_timeout(1500);print('abrir',J("[S.proj.pages.length,S.proj.pages[0].els.find(e=>e.type==='timeline').items.map(i=>!!i.img)]"))
    g.click('[data-a=menu]');g.click('#menu [data-a=layers]');g.wait_for_timeout(200);g.keyboard.press('Control+z')
    g.click('[data-a=menu]');g.click('#menu [data-a=board]');g.wait_for_timeout(200);g.screenshot(path='/tmp/10.png')
    g.click('[data-a=export]');g.wait_for_timeout(200);g.click('[data-v=pdf]')
    with g.expect_download() as d:g.click('#exgo')
    g.keyboard.press('Escape')
  except Exception as x: print('FALLO',str(x)[:600]);g.screenshot(path='/tmp/fail.png')
  for n,w,hh in[('tab',1000,700),('cel',390,800)]:
    q=b.new_context(viewport={'width':w,'height':hh},has_touch=True).new_page();q.on('pageerror',lambda e:er.append(str(e)));q.goto('file:///home/claude/muro/Muro.html');q.wait_for_timeout(3000);q.screenshot(path=f'/tmp/{n}.png');q.click('[data-tab=materiales]');q.wait_for_timeout(1500);k=q.evaluate("(()=>{const e=els()[3];return[e.x*S.v.z+S.v.x,e.y*S.v.z+S.v.y]})()");q.touchscreen.tap(*k);q.wait_for_timeout(300);q.screenshot(path=f'/tmp/{n}2.png')
  print('ERR',er);b.close()
