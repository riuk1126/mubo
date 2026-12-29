"""Primera vez, elegir mascota, saludo al volver, cuenta en otro equipo"""
from playwright.sync_api import sync_playwright
import subprocess,time,json
h=open('MUBO.html',encoding='utf8').read();i=h.index('<script>');j=h.index('</script>',i);h=h[:i]+'<script>'+open('mock.js',encoding='utf8').read()+h[j:];open('prueba.html','w',encoding='utf8').write(h)
sv=subprocess.Popen(['python3','-m','http.server','8133'],stdout=-3,stderr=-3);time.sleep(1);ok=[]
def T(n,c):ok.append(bool(c));print('✓' if c else '✗ FALLO',n)
U='http://127.0.0.1:8133/prueba.html'
with sync_playwright() as p:
  b=p.chromium.launch();er=[]
  def ctx(w=1200,h=760,**k):
    c=b.new_context(viewport={'width':w,'height':h},**k);g=c.new_page();g.set_default_timeout(9000);g.on('pageerror',lambda e:er.append(str(e)));return c,g
  c,g=ctx();g.goto(U);g.wait_for_timeout(2600);g.screenshot(path='/tmp/m0.png');g.wait_for_selector('#lc',timeout=12000);T('primera vez: todos saludan y pide cuenta',1);g.screenshot(path='/tmp/m1.png')
  g.fill('#lc','ana@x.pe');g.fill('#lp','clave123');g.click('#lb');g.wait_for_selector('#elige');T('al entrar pide elegir mascota',1);g.wait_for_timeout(700);g.keyboard.press('Escape');T('no se salta con Escape',g.is_visible('#elige'))
  g.click('[data-ek=serpiente]');g.click('[data-ev="1"]');g.fill('#eln','Kira');g.wait_for_timeout(900);g.screenshot(path='/tmp/m2.png');T('botón con su nombre','Empezar con Kira'==g.inner_text('#elok'));g.click('#elok');g.wait_for_selector('#elige',state='detached');T('guardada',g.evaluate("PET.k+PET.v+PET.nom")=='serpiente1Kira')
  g.wait_for_timeout(1200);T('va con la cuenta',g.evaluate("JSON.parse(localStorage.MM)['ana@x.pe'].mubo_mascota.nom")=='Kira');T('la nube no guarda de más',g.evaluate("JSON.stringify(JSON.parse(localStorage.MM)['ana@x.pe']).length")<260)
  g.reload(wait_until='commit')
  for k,ms in enumerate((900,600,700,500,900)):g.wait_for_timeout(ms);g.screenshot(path=f'/tmp/n{k}.png')
  g.wait_for_timeout(700);T('pregunta con quién trabajar','con quién' in g.inner_text('.qn').lower());g.screenshot(path='/tmp/n5.png');g.wait_for_selector('#intro',state='detached',timeout=15000);g.wait_for_timeout(500);T('al volver no pregunta otra vez',not g.locator('#elige').count() and not g.locator('.modal').count());g.screenshot(path='/tmp/m3.png')
  g.click('[data-h=ajustes]');g.click('#apet');g.click('[data-pk=panda]');T('cada mascota con su nombre',g.input_value('#petn')=='');g.fill('#petn','Bambú');g.keyboard.press('Tab');g.wait_for_timeout(200);g.click('[data-pk=serpiente]');T('y lo recuerda',g.input_value('#petn')=='Kira' and 'Bambú' in g.inner_text('[data-pk=panda]'));g.keyboard.press('Escape');g.wait_for_timeout(1200)
  g.reload(wait_until='commit');g.wait_for_selector('.qn',timeout=9000);g.wait_for_timeout(400);g.screenshot(path='/tmp/n6.png');g.click('[data-qk=panda]');g.wait_for_selector('#intro',state='detached');T('elige a Bambú para hoy',g.evaluate('PET.k+PET.nom')=='pandaBambú')
  g.reload(wait_until='commit');t=time.time();g.wait_for_selector('#intro canvas');g.wait_for_timeout(1300);g.mouse.click(600,300);g.wait_for_selector('#intro',state='detached',timeout=2500);T(f'un toque la salta ({time.time()-t:.1f} s)',1)
  g.click('[data-h=ajustes]');g.click('#apet');g.click('[data-pk=llama]');g.fill('#petn','Pancho');g.keyboard.press('Tab');g.wait_for_timeout(1300);T('se cambia después y sube',g.evaluate("(m=>m.k+m.nom)(JSON.parse(localStorage.MM)['ana@x.pe'].mubo_mascota)")=='llamaPancho');g.screenshot(path='/tmp/m4.png');g.keyboard.press('Escape')
  MM=g.evaluate("localStorage.MM");c.close()
  # otro equipo, misma cuenta
  c,g=ctx(390,844,has_touch=True);g.add_init_script(f"if(!localStorage.MM)localStorage.MM={json.dumps(MM)}");g.goto(U);g.wait_for_timeout(1000);g.screenshot(path='/tmp/c0.png');g.wait_for_selector('#lc',timeout=12000);g.fill('#lc','ana@x.pe');g.fill('#lp','clave123');g.click('#lb');g.wait_for_timeout(900);T('en otro equipo vuelve sola, y las otras con su nombre',g.evaluate("PET.k+PET.nom+PET.skins.serpiente.nom")=='llamaPanchoKira' and not g.locator('#elige').count())
  # otra persona en el mismo equipo
  g.evaluate("SY.salir()");g.wait_for_timeout(300);g.evaluate("loginBox()");g.fill('#lc','beto@x.pe');g.fill('#lp','clave123');g.click('#lb');g.wait_for_selector('#elige');T('otra cuenta elige la suya',1);g.wait_for_timeout(1000);g.screenshot(path='/tmp/c1.png');T('sin desborde en celular',g.evaluate("document.querySelector('.els').scrollWidth<=document.querySelector('.els').clientWidth"));g.click('[data-ek=gallito]');g.click('#elok');g.wait_for_selector('#elige',state='detached');g.reload(wait_until='commit');g.wait_for_timeout(3300);g.screenshot(path='/tmp/c2.png');c.close()
  # sin cuenta
  c,g=ctx(820,1180);g.goto(U);g.wait_for_selector('.login [data-x]',timeout=12000);g.click('.login button[data-x]');g.wait_for_selector('#elige');T('sin cuenta también elige',1);g.wait_for_timeout(700);g.screenshot(path='/tmp/t0.png');g.click('#elok');g.wait_for_timeout(1500);T('queda en este equipo',g.evaluate("ELG.ya()&&!LS.get('mubo-mascota-pend')"));c.close()
  # quien ya usaba MUBO con cuenta
  c,g=ctx();g.add_init_script("if(!localStorage['mubo-cuenta']){localStorage['mubo-cuenta']=JSON.stringify({email:'ana@x.pe',nombre:'Ana'});sessionStorage.ME='ana@x.pe';localStorage['mubo-sincuenta']=1;localStorage['mubo-mascota']=JSON.stringify({k:'zorro',v:2,fur:'#4B4E58',acc:'nada',s:54})}");g.goto(U);g.wait_for_selector('#elige',timeout=12000);T('quien ya la usaba elige una vez, con la suya marcada',g.get_attribute('[data-ek=zorro]','aria-pressed')=='true');c.close()
  # movimiento reducido
  c,g=ctx(reduced_motion='reduce');g.add_init_script("localStorage['mubo-elegida']='[\"local\"]';localStorage['mubo-sincuenta']=1");g.goto(U);g.wait_for_selector('#intro',state='detached',timeout=14000);T('con movimiento reducido',1);c.close()
  print('errores',er);print(sum(ok),'de',len(ok));b.close()
sv.kill()
