"""Explotar y plantillas"""
from playwright.sync_api import sync_playwright
h=open('/home/claude/muro/MUBO.html',encoding='utf8').read().replace('<script>','<script>localStorage["mubo-elegida"]=\'["local"]\';localStorage["mubo-sincuenta"]=1</script><script>',1);open('/tmp/ext.html','w',encoding='utf8').write(h);ok=[]
def T(n,c,x=''):ok.append(bool(c));print('✓' if c else '✗ FALLO',n,x)
FOTO="(async()=>{const c=mkCanvas(300,200),x=c.getContext('2d');x.fillStyle='#3377aa';x.fillRect(0,0,300,200);x.fillStyle='#ffcc33';x.fillRect(60,50,90,90);A.fotoa={src:c.toDataURL('image/png'),w:300,h:200,name:'f',alpha:false};await ensureImages()})()"
DIF="""()=>{const im=()=>{const c=pageCanvas(page(),.8),x=c.getContext('2d');return[x.getImageData(0,0,c.width,c.height).data,c]},[a]=im();S.sel=new Set(els().filter(e=>['timeline','palette','color','note'].includes(e.type)).map(e=>e.id));const n0=els().length;explotar();const[b]=im();let d=0;for(let i=0;i<a.length;i+=4)if(Math.abs(a[i]-b[i])+Math.abs(a[i+1]-b[i+1])+Math.abs(a[i+2]-b[i+2])>60)d++;return{d:d/(a.length/4)*100,n0,n:els().length,tl:els().some(e=>e.type==='timeline')}}"""
with sync_playwright() as p:
  b=p.chromium.launch();g=b.new_page(viewport=dict(width=1280,height=800));er=[];g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(str(e)));E=g.evaluate;g.goto('file:///tmp/ext.html');g.wait_for_timeout(700)
  if g.locator('#intro').count():g.mouse.click(600,250);g.wait_for_selector('#intro',state='detached',timeout=14000)
  g.click('[data-h=nuevo]');g.wait_for_timeout(2500);T('categorías en orden',E("[...document.querySelectorAll('.box h3')].map(h=>h.textContent).join()").startswith('Vision boards,Líneas de tiempo,Mood boards'));T('27 plantillas',g.locator('[data-nc]').count()==27);g.screenshot(path='/tmp/x0.png')
  n=E("TEMPLATES.findIndex(t=>t.n==='Historia de un negocio')");g.click(f'[data-n="{n}"]');g.wait_for_timeout(900);E(FOTO)
  E("(()=>{const e=els().find(e=>e.type==='timeline');e.items[1].img='fotoa';e.items[2].img='fotoa';draw()})()")
  for nm,js in(('línea',"e.style='linea'"),('camino con fondo',"e.style='camino';e.fondo='#17324D';e.ink='#EAF1F5'"),('etapas',"e.style='bloques';e.fondo='none';e.ink='#20262B'"),('vertical',"e.style='linea';e.w=500;e.h=900;"),('girada',"e.style='bloques';e.w=1400;e.h=500;e.r=12;e.o=.8")):
    E("(()=>{const e=els().find(e=>e.type==='timeline');"+js+"})()");base=E("JSON.stringify(page().els)")
    r=E(DIF);T('se ve igual: '+nm,r['d']<.9 and r['n']>20 and not r['tl'],r);g.wait_for_timeout(120);g.screenshot(path='/tmp/x_%s.png'%nm.split()[0]);E("s=>{page().els=JSON.parse(s);S.sel.clear();refreshSel()}",base)
  E("(()=>{page().els=[];for(const[e,x]of[[mk('palette',{colors:['#24463C','#CDA79C','#F2E6CF']}),500],[mk('color',{color:'#B8965A',sh:0}),1000],[mk('note',{text:'Hola nota con varias palabras',sh:0,r:6}),1300]]){e.x=x;e.y=500;page().els.push(e)}})()");r=E(DIF);T('paleta, ficha y nota',r['d']<.6 and r['n']==3*2+4+2,r)
  # con el dedo: plantilla, tocar la línea, botón, tocar solo un título, agrandar, escribir
  E("applyTpl(TEMPLATES.find(t=>t.n==='Camino con metas'));fit()");g.wait_for_timeout(500);E("(()=>{S.sel=new Set([els().find(e=>e.type==='timeline').id]);refreshSel()})()");g.wait_for_timeout(200);g.screenshot(path='/tmp/x1.png')
  g.click('#ctx [data-a=adj]');T('también en ajustes',g.locator('#insp [data-a=explotar]').is_visible());g.click('#ctx [data-a=explotar]');g.wait_for_timeout(300)
  q=E("(()=>{const e=els().find(e=>e.text==='Primer cliente');return[(e.x-e.w/2+20)*S.v.z+S.v.x,e.y*S.v.z+S.v.y,e.size]})()");g.mouse.click(q[0],q[1]);g.wait_for_timeout(500);T('toca solo el título',E("selected().length===1&&selected()[0].text")=='Primer cliente');g.click('#ctx [data-a=bigger]');T('lo agranda',E("selected()[0].size")>q[2]);g.wait_for_timeout(300)
  g.mouse.dblclick(q[0],q[1]);g.wait_for_timeout(300);T('doble toque escribe',E("!!S.edit"));g.keyboard.press('Control+A');g.keyboard.type('Cliente nuevo');g.keyboard.press('Escape');g.wait_for_timeout(200);T('queda escrito',E("els().some(e=>e.text==='Cliente nuevo')"));g.screenshot(path='/tmp/x2.png')
  T('se guarda y se abre igual',E("(()=>{const a=page().els,b=JSON.parse(JSON.stringify(a)).map(saneEl);return a.length===b.length&&b.some(e=>e.type==='ink'&&e.dash>0)&&a.every((e,i)=>e.shape===b[i].shape&&e.x===b[i].x)})()"))
  for _ in range(12):
    if E("els().some(e=>e.type==='timeline')"):break
    g.keyboard.press('Control+z');g.wait_for_timeout(60)
  T('deshacer la vuelve a armar',E("els().some(e=>e.type==='timeline')"))
  E("(()=>{const L=els().slice(0,2);L.forEach(e=>e.g='abc');S.sel=new Set(L.map(e=>e.id));refreshSel();explotar()})()");T('un grupo se suelta',E("els().every(e=>e.g!=='abc')"))
  g.click('[data-tab=plantillas]');g.wait_for_timeout(1500);g.screenshot(path='/tmp/x3.png');T('sin errores',not er,er[:2]);print(sum(ok),'de',len(ok))
