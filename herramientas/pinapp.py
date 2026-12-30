# Pinterest dentro de la app, con el lado nativo simulado
from playwright.sync_api import sync_playwright
import base64
h=open('/home/claude/muro/MUBO.html',encoding='utf8').read()
M='''localStorage["mubo-elegida"]='["local"]';localStorage["mubo-sincuenta"]=1;window.LOGP=[];const L={},f=n=>(a)=>{LOGP.push([n,a]);return Promise.resolve({})};window.Capacitor={getPlatform:()=>'android',Plugins:{ProtopNative:{info:async()=>({version:'1.3.0'})},WebView:{persistServerBasePath:async()=>{}},MuboPin:{abrir:f('abrir'),mover:f('mover'),ir:f('ir'),atras:f('atras'),cerrar:f('cerrar'),addListener:(k,g)=>{L[k]=g}}}};window.EMI=(k,d)=>L[k](d);'''
open('/tmp/pa.html','w',encoding='utf8').write(h.replace('<script>','<script>'+M+'</script><script>',1))
R=[]
def ok(n,c):R.append(c);print('ok ' if c else 'MAL',n)
IMG=base64.b64encode(open('/tmp/silla.jpg','rb').read()).decode()
with sync_playwright() as p:
  b=p.chromium.launch()
  for nm,vw,vh in(('tablet',1280,800),('cel',412,860)):
    g=b.new_page(viewport=dict(width=vw,height=vh));g.on('pageerror',lambda e:ok('sin errores: '+str(e),False));g.goto('file:///tmp/pa.html');g.wait_for_timeout(900)
    g.set_default_timeout(8000)
    if g.locator('#intro').count():g.mouse.click(vw/2,vh/3);g.wait_for_selector('#intro',state='detached',timeout=14000)
    g.click('[data-h=nuevo]');g.click('[data-n="-1"]');g.wait_for_timeout(500);g.evaluate("setPet({k:'gato'});petOn()")
    g.click('[data-tab=fotos]');g.wait_for_timeout(200);g.fill('#pinq','sala nórdica & luz');g.click('#pin button');g.wait_for_timeout(400)
    a=g.evaluate("LOGP.find(q=>q[0]==='abrir')[1]");ok(nm+' abre adentro con la búsqueda',a['url'].endswith('?q=sala%20n%C3%B3rdica%20%26%20luz') and a['ir'])
    ok(nm+' la ventana cabe en pantalla',a['x']>=0 and a['x']+a['w']<=vw+.5 and a['y']+a['h']<=vh+.5 and a['w']>=300 and a['h']>=200);print(a['x'],a['y'],a['w'],a['h'])
    ok(nm+' el tablero se encoge',g.evaluate("cv.getBoundingClientRect().right<=document.body.getBoundingClientRect().right+1&&Math.abs(cv.width/DPR-cv.getBoundingClientRect().width)<2"))
    ok(nm+' los botones no quedan debajo',g.evaluate("(()=>{const r=$('#pinv').getBoundingClientRect();return [...document.querySelectorAll('#tr button,#rail')].every(b=>{const q=b.getBoundingClientRect();return innerWidth>720?q.right<=r.left+1:q.bottom<=r.top+1})})()"))
    n=g.evaluate('els().filter(q=>q.asset).length')
    for i in range(4):g.evaluate("d=>EMI('foto',{que:'foto',data:d,mime:'image/jpeg'})",IMG);g.wait_for_timeout(350)
    ok(nm+' las fotos entran',g.evaluate('els().filter(q=>q.asset).length')==n+4)
    g.wait_for_timeout(500);g.screenshot(path=f'/tmp/pa1_{nm}.png')
    g.fill('#pinb','cocina verde');g.press('#pinb','Enter');ok(nm+' busca de nuevo',g.evaluate("LOGP.at(-1)[1].url")=='https://www.pinterest.com/search/pins/?q=cocina%20verde')
    g.click('#pinx');g.wait_for_timeout(200);ok(nm+' cierra y vuelve el espacio',g.evaluate("LOGP.at(-1)[0]==='cerrar'&&document.body.getBoundingClientRect().width===innerWidth"))
  # el + sobre las fotos
  g=b.new_page();g.set_content('<div style="position:relative;width:236px"><a href="#no"><div><img src="https://i.pinimg.com/236x/aa/bb/cc.jpg" srcset="https://i.pinimg.com/236x/aa/bb/cc.jpg 1x, https://i.pinimg.com/736x/aa/bb/cc.jpg 4x" width=236 height=300></div></a></div><img src="https://i.pinimg.com/75x75_RS/a.jpg" width=200 height=200>');js=b.new_page();js.goto('file:///tmp/pa.html');S=js.evaluate('PINJS');g.evaluate("window.A=[];window.MuboPuente={agregar:u=>A.push(u)}");g.evaluate(S);g.wait_for_timeout(400);ok('un + por foto, no en avatares',g.locator('.mubo-mas').count()==1);g.click('.mubo-mas');ok('manda la foto grande y no navega',g.evaluate('A')==['https://i.pinimg.com/736x/aa/bb/cc.jpg'] and '#no' not in g.url)
print(sum(R),'/',len(R))
