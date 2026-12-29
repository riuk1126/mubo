from playwright.sync_api import sync_playwright
ok=[]
def T(n,c):ok.append(bool(c));print('✓' if c else '✗ FALLO',n)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':800},accept_downloads=True);g=c.new_page();er=[];g.set_default_timeout(7000)
  g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:400]));J=g.evaluate
  g.goto('file:///home/claude/muro/MUBO.html');g.wait_for_timeout(400);g.mouse.click(500,300);g.wait_for_timeout(1200);T('login al inicio',g.locator('#lc').count());g.click('.box button.w[data-x]');g.click('#elok');g.wait_for_selector('#elige',state='detached')
  g.wait_for_timeout(2200);T('mascota espera junto a la nube',J("Math.abs(pet.x-(innerWidth-100))<20"))
  g.click('[data-hv=aprender]');T('6 lecciones',g.locator('[data-le]').count()==6);g.click('[data-le="1"]');g.click('#lgo');g.wait_for_timeout(500);T('lección abre Componer',J("tab")=='componer' and J("HM.hidden"))
  g.keyboard.press('Escape');g.wait_for_timeout(200)
  for t in['fotos','materiales','colores','textos','formas','plantillas']:
    g.click(f'[data-tab={t}]');g.wait_for_timeout(350);T('bandeja '+t,J("$('#panel').children.length")>0)
  n=J("els().length");g.click('[data-tab=materiales]');g.wait_for_timeout(400);q=g.locator('[data-mat=roble]').bounding_box();g.mouse.move(q['x']+30,q['y']+30);g.mouse.down();g.mouse.move(600,250,steps=8);g.mouse.up();T('arrastrar material',J("els().length")==n+1)
  g.set_input_files('#fimg',[f'/tmp/f{k}.jpg' for k in range(4)]+['/tmp/silla.jpg']);g.wait_for_timeout(2500);T('subir 5 fotos',J("els().length")==n+6)
  g.click('[data-tab=componer]');g.wait_for_timeout(200)
  for m in['mosaico','columnas','collage','editorial']:g.click(f'[data-arr={m}]');g.wait_for_timeout(150)
  h=J("hist.length");g.keyboard.press('Control+z');T('deshacer',J("hi")==h-2);g.keyboard.press('Control+Shift+z');T('rehacer',J("hi")==h-1)
  a=J("canon(flat())");[g.keyboard.press('Control+z') for _ in range(40)];T('deshacer todo',J("hi")==-1 and J("els().length")==n);[g.keyboard.press('Control+Shift+z') for _ in range(40)];T('rehacer todo igual',J("canon(flat())")==a)
  J("S.sel=new Set([els().find(e=>e.asset&&A[e.asset].name==='silla').id]);refreshSel()");g.click('#ctx [data-a=adj]');g.click('[data-a=nobg]');g.wait_for_timeout(1500);T('quitar fondo',J("A[selected()[0].asset].alpha"));g.click('[data-a=xside]')
  g.keyboard.press('Escape');g.keyboard.press('Escape');g.wait_for_timeout(300)
  xy=J("(()=>{const e=els()[els().length-4];return[e.x*S.v.z+S.v.x,e.y*S.v.z+S.v.y]})()");g.mouse.click(*xy,button='right');g.wait_for_timeout(200);T('clic derecho',J("!$('#cm').hidden"));g.click('#cm [data-a=back]');g.wait_for_timeout(200);T('atrás del todo',J("S.sel.has(els()[0].id)"))
  J("juguete('bed')");g.wait_for_timeout(2600);T('duerme en su camita',J("pet.st")=='duerme');bx=J("[TOY.bed.x,TOY.bed.y-12]");g.mouse.click(*bx);g.wait_for_timeout(200);T('un clic la despierta',J("TOY.bed===null"))
  g.click('[data-a=menu]');g.click('#menu [data-a=cursor]')
  bad=[]
  for k in J("Object.keys(SP)"):
    g.click(f'[data-pk={k}]')
    for i in range(J(f"VS['{k}'].L.length")):g.click(f'[data-pv="{i}"]')
    for ac in J("ACCS.map(a=>a[0])"):g.click(f'[data-pa={ac}]')
    if J("PET.k")!=k:bad.append(k)
  T('12 mascotas, estilos y accesorios',not bad);g.keyboard.press('Escape')
  g.click('[data-a=projects]');g.wait_for_timeout(500);g.click('[data-h=nuevo]');g.wait_for_timeout(1800);g.click('[data-n="8"]');g.wait_for_timeout(500);T('línea de tiempo nueva',J("els().some(e=>e.type==='timeline')"));g.wait_for_timeout(200)
  xy=J("(()=>{const e=els().find(e=>e.type==='timeline'),f=tlLayout(e).F[1];return[(e.x+f.x+20)*S.v.z+S.v.x,(e.y+f.y+f.h/2)*S.v.z+S.v.y]})()");g.mouse.dblclick(*xy);g.wait_for_timeout(100);g.keyboard.type('Nace MUBO');g.keyboard.press('Escape');T('escribir hito',J("els().find(e=>e.type==='timeline').items[0].t")=='Nace MUBO')
  g.click('[data-a=addpage]');g.wait_for_timeout(500);g.click('[data-n="0"]');g.wait_for_timeout(400);T('segundo tablero',J("S.proj.pages.length")==2)
  g.keyboard.press('Control+s') if False else None
  with g.expect_download() as d:g.keyboard.press('Control+s')
  d.value.save_as('/tmp/o.mubo');T('archivo .mubo',d.value.suggested_filename.endswith('.mubo'))
  g.click('[data-a=export]');g.wait_for_timeout(200);g.click('[data-v=pdf]');g.check('#exa input')
  with g.expect_download() as d:g.click('#exgo')
  d.value.save_as('/tmp/o.pdf');g.keyboard.press('Escape');g.wait_for_timeout(1900)
  g.click('[data-a=projects]');g.wait_for_timeout(700);nd=g.locator('.doc').count();T('inicio muestra documentos',nd==2);g.set_input_files('#fproj','/tmp/o.mubo');g.wait_for_timeout(1200);T('abrir archivo',J("S.proj.pages.length")==2);g.click('[data-a=projects]');g.wait_for_timeout(700);T('queda como copia',g.locator('.doc').count()==3)
  g.locator('.doc [data-mo]').first.click();g.click('[data-k=dup]');g.wait_for_timeout(500);T('duplicar',g.locator('.doc').count()==4);g.screenshot(path='/tmp/r1.png')
  g.locator('.doc [data-po]').nth(1).click();g.wait_for_timeout(500);g.click('[data-a=present]');g.wait_for_timeout(300);T('presentar',g.locator('#pres').count());g.keyboard.press('Escape')
  g.reload();g.wait_for_timeout(400);g.mouse.click(500,300);g.wait_for_timeout(900);T('al reabrir va directo al inicio',J("!HM.hidden") and g.locator('#lc').count()==0 and g.locator('.doc').count()==4)
  for nm,w,h in[('tab',1280,800),('tabv',800,1280),('cel',390,800)]:
    cc=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=True);q=cc.new_page();q.on('pageerror',lambda e:er.append(nm+str(e)));q.goto('file:///home/claude/muro/MUBO.html');q.wait_for_timeout(2700);q.screenshot(path=f'/tmp/{nm}1.png');q.touchscreen.tap(w/2,h/3);q.wait_for_timeout(1200);q.locator('.box button.w[data-x]').tap();q.locator('#elok').tap();q.wait_for_selector('#elige',state='detached');q.wait_for_timeout(400);q.locator('[data-po]').tap();q.wait_for_timeout(500);k=q.evaluate("(()=>{const e=els()[1];return[e.x*S.v.z+S.v.x-10,e.y*S.v.z+S.v.y-20]})()");q.touchscreen.tap(*k);q.wait_for_timeout(900);T(nm+' toque selecciona y la mascota salta',q.evaluate("S.sel.size==1&&Math.hypot(pet.x-%f,pet.y-%f)<90"%tuple(k)));q.screenshot(path=f'/tmp/{nm}2.png');cc.close()
  print('errores',er);print(sum(ok),'de',len(ok));b.close()
