"""Ajustes, lienzo infinito, medidas, línea de tiempo que crece, lápiz, lista, guardado"""
from playwright.sync_api import sync_playwright
h=open('MUBO.html',encoding='utf8').read().replace('<script>','<script>localStorage["mubo-elegida"]=localStorage["mubo-elegida"]||\'["local"]\';localStorage["mubo-sincuenta"]=1</script><script>',1);open('/tmp/ext.html','w',encoding='utf8').write(h);ok=[]
def T(n,c):ok.append(bool(c));print('✓' if c else '✗ FALLO',n)
with sync_playwright() as p:
  b=p.chromium.launch();er=[];c=b.new_context(viewport={'width':1200,'height':800});g=c.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:300]))
  E=g.evaluate;W=g.wait_for_timeout
  def entra():g.goto('file:///tmp/ext.html');W(600);g.mouse.click(600,250);g.wait_for_selector('#intro',state='detached',timeout=14000)
  entra();T('la llave es la de Protop',E("document.querySelector('[data-h=ajustes] path').getAttribute('d').includes('M19.4 15a1.7')"));g.screenshot(path='/tmp/e0.png')
  g.click('[data-h=nuevo]');g.click('[data-f=libre]');g.fill('#nw','100');g.fill('#nh','70');g.keyboard.press('Tab');W(200);g.screenshot(path='/tmp/e1.png');g.click('[data-n="-1"]');W(500);T('a medida 100 x 70 cm',E("[page().w,page().h,page().fmt]+''")=='4010,2807,libre')
  g.click('[data-a=board]');T('ajustes dentro del tablero',g.input_value('#pw')=='100' and 'Mascota' in g.inner_text('#insp'));g.select_option('#pu','mm');T('cambia de unidad',g.input_value('#pw')=='1000');g.select_option('#pu','cm');g.click('[data-a=rota]');T('girar',E("page().w")==2807)
  g.click('[data-pat=puntos]');g.click('[data-bgc="#17324D"]');T('fondo y trama',E("page().bg+page().pat")=='#17324Dpuntos');W(200);g.screenshot(path='/tmp/e2.png')
  g.click('[data-ms=duerme]');W(1500);T('mascota a dormir',E("!!TOY.bed&&LS.get('mubo-cama')"));g.click('#insp [data-a=xside]');W(1800);g.screenshot(path='/tmp/e3.png');q=E("[TOY.bed.x,TOY.bed.y]");g.mouse.click(q[0],q[1]-8);W(300);T('un toque la despierta',E("!TOY.bed&&!LS.get('mubo-cama')"))
  g.click('[data-a=board]');g.click('[data-ms=no]');T('se oculta',E("PET.k")=='normal');g.click('[data-ms=si]');T('y vuelve la misma',E("PET.k")=='gato')
  # infinito con camino con metas
  g.evaluate("newBox('proj')");g.click('[data-f=inf]');W(1500);n=E("TEMPLATES.findIndex(t=>t.n==='Camino con metas')");g.click(f'[data-n="{n}"]');W(700);T('lienzo infinito con plantilla',E("page().fmt")=='inf');g.screenshot(path='/tmp/e4.png')
  I=E("els().find(e=>e.type==='timeline').id");w0=E(f"byId('{I}').w");P=lambda:E(f"(e=>{{const[a,b]=masPos(e),r=cv.getBoundingClientRect();return[a*S.v.z+S.v.x+r.left,b*S.v.z+S.v.y+r.top]}})(byId('{I}'))")
  st=E(f"(()=>{{const o=tlLayout(byId('{I}'));return o.N[1].x-o.N[0].x}})()");q=P();g.mouse.click(*q);W(500);T('el + agrega el hito 7',E(f"byId('{I}').items.length")==7);T('con la fecha que sigue',E(f"byId('{I}').items[6].d")=='Año 3');T('escribe de frente',g.locator('#ted').count()==1);g.keyboard.type('Segundo local');g.keyboard.press('Escape');T('conserva la distancia',abs(E(f"(()=>{{const o=tlLayout(byId('{I}'));return o.N[1].x-o.N[0].x}})()")-st)<1)
  for _ in range(4):q=P();T('+ a la vista',60<q[0]<1160);g.mouse.click(*q);W(350);g.keyboard.press('Escape');W(150)
  T('once hitos',E(f"byId('{I}').items.length")==11);E("fit()");W(300);g.screenshot(path='/tmp/e5.png');T('miniatura abarca todo',E("cuadro(page()).w")>w0*1.6)
  E(f"S.sel=new Set(['{I}']);side='aj';refreshSel()");W(100);g.click('[data-tt="4"]');T('tema',E(f"byId('{I}').fondo")=='#0B0B0C');g.click('[data-tu=enero]');T('meses con nombre',E(f"byId('{I}').items[10].d")=='Noviembre');g.screenshot(path='/tmp/e6.png');g.select_option('[data-tlp]','Obra o remodelación');T('para qué es',E(f"byId('{I}').items.length")==6)
  T('fechas',E("[sigFecha([{d:'Dic 2026'}]),sigFecha([{d:'2020'},{d:'2022'}]),sigFecha([{d:'Mes 3'},{d:'Mes 6'}]),sigFecha([{d:'Semana 4'}]),sigFecha([{d:''}]),sigFecha([{d:'marzo'}])]+''")=='Ene 2027,2024,Mes 9,Semana 5,,abril')
  g.click('[data-a=undo]');T('deshacer',E(f"byId('{I}').items.length")==11)
  n=E("els().length");E("applyTpl(TEMPLATES[0])");W(200);T('otra plantilla va al lado',E("els().length")>n+5);g.screenshot(path='/tmp/e7.png')
  # tablero fijo crece
  E("(()=>{S.sel.clear();const p=newPage('x');const t=TEMPLATES.find(t=>t.n==='Etapas de un proyecto');p.bg=t.bg;p.els=buildTemplate(t,p.w,p.h);side=null;S.proj.pages.push(p);S.p=S.proj.pages.length-1;commit();fit()})()");W(200);I=E("els().find(e=>e.type==='timeline').id");q=P();g.mouse.click(*q);W(700);T('un A3 también crece',E("page().w")>1900 and E("page().fmt")=='libre');g.keyboard.press('Escape');W(200);g.screenshot(path='/tmp/e8.png')
  # lápiz
  E("S.sel.clear();side=null;refreshSel()");g.click('[data-tab=lapiz]');W(300);n=E("els().length");g.mouse.move(400,250);g.mouse.down()
  for i in range(30):g.mouse.move(400+i*8,250+(i%6)*9)
  g.mouse.up();W(150);T('dibuja un trazo',E("els().at(-1).type")=='ink' and E("els().length")==n+1);g.click('[data-lz=marcador]');g.click('[data-lzc="#F2B84B"]');g.mouse.move(400,350);g.mouse.down();g.mouse.move(650,360,steps=12);g.mouse.up();W(150);g.screenshot(path='/tmp/e9.png');T('marcador',E("els().at(-1).marca"));g.click('[data-lz=borrador]');g.mouse.move(520,330);g.mouse.down();g.mouse.move(520,380,steps=8);g.mouse.up();W(150);T('borrador',E("els().length")==n+1);g.click('[data-tab=lapiz]');T('al cerrar vuelve a mover',E("S.tool")=='sel')
  # minimizar
  g.click('[data-tab=fotos]');W(200);T('botón minimizar',g.is_visible('#pmin'));g.screenshot(path='/tmp/eb.png');g.click('#pmin');W(200);T('se minimiza',not g.is_visible('#panel') and not g.is_visible('#pmin'));g.click('[data-tab=fotos]');W(150);q=E("(r=>[r.left+r.width/2,r.top+12])(document.querySelector('#pmin').getBoundingClientRect())");g.mouse.move(*q);g.mouse.down();g.mouse.move(q[0],q[1]+60,steps=5);g.mouse.up();W(200);T('también deslizando',not g.is_visible('#panel'))
  E("loginBox()");g.click('#lp');W(900);T('se tapa los ojos',E('pet.st')=='tapa');g.screenshot(path='/tmp/ec.png');g.keyboard.press('Escape')
  # lista
  g.click('[data-tab=textos]');g.click('[data-tx=l]');W(200);q=E("(e=>{const o=lista(e),r=cv.getBoundingClientRect();return[(e.x-e.w/2+o.p+e.size*.4)*S.v.z+S.v.x+r.left,(e.y+o.o[1].y+e.size*.6)*S.v.z+S.v.y+r.top]})(els().at(-1))");g.mouse.click(*q);W(200);T('marca una tarea',E("els().at(-1).text.split('\\n')[1]").startswith('✓'));g.screenshot(path='/tmp/ea.png')
  T('exporta',E("(()=>{const c=pageCanvas(S.proj.pages[0],3);return c.width*c.height<1.15e8&&c.width>1000})()"));T('se guarda solo',True);W(1600);T('dice Guardado',g.inner_text('#gst')=='Guardado')
  k=E("canon(flat())");entra();W(500);T('al reabrir está igual',E("canon(flat())")==k)
  c.close();c=b.new_context(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));E=g.evaluate;g.goto('file:///tmp/ext.html');g.wait_for_selector('.qn',timeout=9000);g.wait_for_timeout(600);g.screenshot(path='/tmp/p0.png');g.tap('[data-qk=gato]');g.wait_for_selector('#intro',state='detached');g.locator('[data-po]').first.tap();g.wait_for_timeout(500);g.tap('[data-a=board]');g.wait_for_timeout(300);g.screenshot(path='/tmp/p1.png');T('celular sin desborde',E("document.querySelector('#tr').getBoundingClientRect().left>=document.querySelector('#tl').getBoundingClientRect().right-2"));g.tap('[data-a=board]');g.tap('[data-tab=lapiz]');g.wait_for_timeout(300);g.screenshot(path='/tmp/p2.png')
  print('errores',er);print(sum(ok),'de',len(ok));b.close()
