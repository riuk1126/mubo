from playwright.sync_api import sync_playwright
import base64
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1440,'height':860},accept_downloads=True);g=c.new_page();er=[]
  g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
  g.goto('file:///home/claude/muro/Muro.html');g.wait_for_timeout(4500)
  J=g.evaluate;xy=lambda i:J(f"(()=>{{const e=els()[{i}],r=cv.getBoundingClientRect();return[e.x*S.v.z+S.v.x+r.left,e.y*S.v.z+S.v.y+r.top,e.w,e.h,e.r,e.x]}})()")
  # mover
  a=xy(5);g.mouse.move(a[0],a[1]);g.mouse.down();g.mouse.move(a[0]+40,a[1]+30,steps=5);g.mouse.up();print('move',a[5],xy(5)[5]);g.wait_for_timeout(150);g.screenshot(path='/tmp/1.png')
  # redimensionar esquina girada
  h=J("handles(selBox()).filter(h=>h.hx==1&&h.hy==1).map(h=>{const r=cv.getBoundingClientRect();return[h.x*S.v.z+S.v.x+r.left,h.y*S.v.z+S.v.y+r.top]})[0]")
  g.mouse.move(*h);g.mouse.down();g.mouse.move(h[0]+30,h[1]+30,steps=4);g.mouse.up();print('size',xy(5)[2:5])
  h=J("handles(selBox()).filter(h=>h.rot).map(h=>{const r=cv.getBoundingClientRect();return[h.x*S.v.z+S.v.x+r.left,h.y*S.v.z+S.v.y+r.top]})[0]")
  g.mouse.move(*h);g.mouse.down();g.mouse.move(h[0]+50,h[1]+20,steps=4);g.mouse.up();print('rot',xy(5)[4])
  g.keyboard.press('Control+z');g.keyboard.press('Control+z');g.keyboard.press('Control+z');print('undo',xy(5)[2:6])
  # texto
  i=J("els().findIndex(e=>e.type==='text')");a=xy(i);g.mouse.dblclick(a[0]-100,a[1]);g.wait_for_timeout(100);g.keyboard.type('Refugio verde');g.screenshot(path='/tmp/2.png');g.keyboard.press('Escape');print('texto',J(f"els()[{i}].text"))
  g.keyboard.press('Control+d');print('dup',J("els().length"));g.keyboard.press('Delete');print('del',J("els().length"))
  # fotos
  g.click('[data-tab=fotos]');g.set_input_files('#fimg',[f'/tmp/f{k}.jpg' for k in range(5)]);g.wait_for_timeout(2500);print('fotos',J("[els().length,S.proj.lib.length]"))
  g.keyboard.press('Escape')
  for m in['editorial','mosaico','columnas','collage']:
    g.click(f'[data-arr={m}]');g.wait_for_timeout(300)
    open(f'/tmp/m_{m}.png','wb').write(base64.b64decode(J("pageCanvas(page(),.45).toDataURL().split(',')[1]")))
  # plantilla
  g.click('[data-tab=plantillas]');g.wait_for_timeout(2500);g.click('[data-tpl="0"]');g.wait_for_timeout(400);g.screenshot(path='/tmp/3.png')
  # quitar fondo
  J("S.sel.clear()");g.set_input_files('#fimg','/tmp/silla.jpg');g.wait_for_timeout(700)
  g.click('[data-a=nobg]');g.wait_for_timeout(1500);print('alpha',J("A[selected()[0].asset].alpha"))
  J("(()=>{const r=I.querySelector('[data-p=\"flt.s\"]');r.value=-80;r.dispatchEvent(new Event('input',{bubbles:true}));r.dispatchEvent(new Event('change',{bubbles:true}))})()");g.click('[data-a=palsel]');g.wait_for_timeout(300);g.screenshot(path='/tmp/4.png')
  # tableros y exportar
  g.click('[data-a=addpage]');g.click('[data-tpl="4"]');g.wait_for_timeout(300)
  g.click('[data-a=export]');g.wait_for_timeout(300);g.click('[data-v=pdf]');g.check('#exa input');g.screenshot(path='/tmp/5.png')
  with g.expect_download() as d:g.click('#exgo')
  d.value.save_as('/tmp/o.pdf');g.wait_for_timeout(300);g.click('[data-v=png]')
  g.uncheck('#exa input')
  with g.expect_download() as d:g.click('#exgo')
  d.value.save_as('/tmp/o.png');g.keyboard.press('Escape')
  with g.expect_download() as d:g.keyboard.press('Control+s')
  d.value.save_as('/tmp/o.muro');g.wait_for_timeout(1800)
  for t in['colores','textos','formas','capas']:
    g.click(f'[data-tab={t}]');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/p_{t}.png',clip={'x':0,'y':48,'width':316,'height':812})
  g.reload();g.wait_for_timeout(4500);print('persist',J("[S.proj.pages.length,Object.keys(A).length]"))
  g.click('[data-a=projects]');g.wait_for_timeout(1200);g.click('#pnew');g.wait_for_timeout(500);print('nuevo',J("[S.proj.pages.length,els().length]"));g.set_input_files('#fproj','/tmp/o.muro');g.wait_for_timeout(2500);print('abrir',J("[S.proj.name,S.proj.pages.length,els().length]"))
  g.click('[data-a=present]');g.wait_for_timeout(500);g.keyboard.press('ArrowRight');g.keyboard.press('Escape');g.wait_for_timeout(300)
  for n,w,hh in[('tab',1000,700),('cel',390,800)]:
    q=b.new_context(viewport={'width':w,'height':hh},has_touch=True).new_page();q.on('pageerror',lambda e:er.append(str(e)));q.goto('file:///home/claude/muro/Muro.html');q.wait_for_timeout(4500);k=q.evaluate("(()=>{const e=els()[3],r=cv.getBoundingClientRect();return[e.x*S.v.z+S.v.x+r.left,e.y*S.v.z+S.v.y+r.top]})()");q.touchscreen.tap(*k);q.wait_for_timeout(300);q.screenshot(path=f'/tmp/{n}.png');q.click('#adj');q.wait_for_timeout(200);q.screenshot(path=f'/tmp/{n}2.png')
  print('ERR',er);b.close()
