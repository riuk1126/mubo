from playwright.sync_api import sync_playwright
import json,re
N=open('MUBO.html',encoding='utf8').read();ok=[]
def T(n,c):ok.append(bool(c));print('✓' if c else '✗ FALLO',n)
nueva=N.replace("VERSION='1.1.0'","VERSION='1.1.1'");rota='<html><body>rota</body></html>'
CAP="""window.LOG=JSON.parse(localStorage.LOG||'[]');const lg=x=>{LOG.push(x);localStorage.LOG=JSON.stringify(LOG)};window.Capacitor={getPlatform:()=>'android',Plugins:{ProtopNative:{async info(){return{version:localStorage.BASE||'1.1.0'}},async downloadBundle(o){lg('baja '+o.url);return{path:'/b/'+o.version}},async installUpdate(o){lg('apk '+o.url);return{status:'installing'}}},WebView:{async setServerBasePath(o){lg('usa '+o.path);localStorage.SRV=o.path;setTimeout(()=>location.reload(),50)},async persistServerBasePath(){lg('fija '+(localStorage.SRV||'apk'));localStorage.FIJO=localStorage.SRV||''}}}}"""
with sync_playwright() as p:
  b=p.chromium.launch()
  def eq(ver,nat=True,base=None,pag=nueva):
    c=b.new_context(viewport={'width':1200,'height':760});st={'v':ver,'srv':''};er=[]
    c.route('https://raw.githubusercontent.com/**',lambda r:r.fulfill(json=st['v']) if st['v'] else r.fulfill(status=404,body='no'))
    def app(r):r.fulfill(body=pag if st['srv'] else N,content_type='text/html')
    c.route('https://localhost/**',app);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)))
    # como Android: la ruta activa decide qué paquete se sirve
    g.on('console',lambda m:None)
    if nat:g.add_init_script(CAP)
    c.expose_function('__srv',lambda s:st.__setitem__('srv',s))
    g.add_init_script("(()=>{const o=window.Capacitor?.Plugins.WebView.setServerBasePath;if(o)Capacitor.Plugins.WebView.setServerBasePath=async a=>{await __srv(a.path);return o(a)}})()")
    g.goto('https://localhost/');g.wait_for_timeout(500);g.mouse.click(600,300);g.wait_for_timeout(1100)
    if g.locator('.box button.w[data-x]').count():g.click('.box button.w[data-x]');g.wait_for_timeout(300)
    if g.locator('#elok').count():g.click('#elok');g.wait_for_selector('#elige',state='detached')
    return c,g,st,er
  v2={'version':'1.1.1','base':'1.1.0','paquete':'app-1.1.1.zip'}
  c,g,st,er=eq(None);g.wait_for_timeout(2500);T('sin repositorio no molesta ni falla',g.locator('#toast').count()==0 and not er);g.click('[data-h=ajustes]');g.click('#aupd');g.wait_for_timeout(300);T('buscar a mano avisa',g.locator('#toast').count()==1);c.close()
  c,g,st,er=eq({**v2,'version':'1.1.0'});g.click('[data-h=ajustes]');g.wait_for_timeout(2700);g.click('#aupd');g.wait_for_timeout(300);T('misma versión: ya estás al día','última' in g.inner_text('#toast'));c.close()
  c,g,st,er=eq(v2);g.wait_for_selector('#toast button',timeout=6000);T('descarga sola y avisa','1.1.1 está lista' in g.inner_text('#toast'));g.screenshot(path='/tmp/u1.png');n=g.locator('.doc').count();g.click('#toast button');g.wait_for_timeout(1500);T('se actualiza con un toque',g.evaluate("VERSION")=='1.1.1');T('queda fija',g.evaluate("LOG.at(-1)")=='fija /b/1.1.1');g.wait_for_timeout(300);g.mouse.click(600,300);g.wait_for_timeout(1200);T('los documentos siguen',g.locator('.doc').count()==n and not er);c.close()
  c,g,st,er=eq(v2);g.wait_for_selector('#toast button',timeout=6000);g.reload();g.wait_for_timeout(1500);T('si no tocas, entra sola al reabrir',g.evaluate("VERSION")=='1.1.1');c.close()
  c,g,st,er=eq(v2,pag=rota);g.wait_for_selector('#toast button',timeout=6000)
  for i in range(3):st['srv']='';g.goto('https://localhost/');g.wait_for_timeout(900)
  T('una versión rota se descarta y vuelve la buena',g.evaluate("typeof VERSION!=='undefined'&&VERSION")=='1.1.0');c.close()
  c,g,st,er=eq({**v2,'base':'1.1.1'});g.wait_for_selector('#toast button',timeout=6000);g.click('#toast button');g.wait_for_timeout(500);T('si cambia la base, abre el instalador',any('MUBO.apk' in x for x in g.evaluate("LOG")));c.close()
  c,g,st,er=eq(v2,nat=False);g.wait_for_selector('#toast button',timeout=6000);T('en computadora avisa',"nueva" in g.inner_text('#toast'));print(er);c.close();b.close()
print(sum(ok),'de',len(ok))
