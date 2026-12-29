from playwright.sync_api import sync_playwright
import re
h=open('MUBO.html',encoding='utf8').read();i=h.index('<script>')
j=h.index('</script>',i);h=h[:i]+'<script>'+open('mock.js',encoding='utf8').read()+h[j:]
# dos "equipos" en el mismo navegador: bases locales separadas
h=h.replace("indexedDB.open('muro',1)","indexedDB.open('muro'+(sessionStorage.EQ||''),1)").replace("const LS={get(k){try{return JSON.parse(localStorage.getItem(k))}","const LS={get(k){k+=(sessionStorage.EQ||'');try{return JSON.parse(localStorage.getItem(k))}").replace("set(k,v){try{v==null","set(k,v){k+=(sessionStorage.EQ||'');try{v==null")
h=h.replace('<script>','<script>["","a","b","c"].forEach(q=>{try{localStorage["mubo-elegida"+q]=localStorage["mubo-elegida"+q]||JSON.stringify(["local","ana@x.pe","beto@x.pe"])}catch{}});</script><script>',1)
open('prueba.html','w',encoding='utf8').write(h)
import subprocess,time
sv=subprocess.Popen(['python3','-m','http.server','8130'],stdout=-3,stderr=-3);time.sleep(1)
ok=[]
def T(n,c):ok.append(bool(c));print('✓' if c else '✗ FALLO',n)
with sync_playwright() as p:
  b=p.chromium.launch();c=b.new_context(viewport={'width':1200,'height':760});er=[]
  def eq(n):
    g=c.new_page();g.set_default_timeout(8000);g.on('pageerror',lambda e:er.append(n+': '+str(e)+(e.stack or '')[:400]));g.add_init_script(f"sessionStorage.EQ='{n}'");g.goto('http://127.0.0.1:8130/prueba.html');g.wait_for_timeout(500);g.mouse.click(600,300);g.wait_for_timeout(1500);return g
  def login(g,m,k='clave123'):
    g.fill('#lc',m);g.fill('#lp',k);g.click('#lb');g.wait_for_timeout(500)
  A=eq('a');login(A,'ana@x.pe','mala');T('clave mala avisa','incorrectos' in A.inner_text('#le'));login(A,'ana@x.pe');T('entra',A.evaluate("SY.user.email")=='ana@x.pe')
  A.click('[data-po]');A.wait_for_timeout(600);T('abre el editor',A.evaluate("HM.hidden"));T('sin cambios no sube',A.evaluate("!S.proj.sy"))
  A.evaluate("add(mk('text',{text:'Hola equipo'}))");A.wait_for_timeout(1600);T('primer cambio sube a la nube',A.evaluate("S.proj.sy&&!S.proj.sy.dirty.length&&SY.vivo"));n=A.evaluate("JSON.parse(localStorage.MOCK).z.length");T('todas las piezas arriba',n==A.evaluate("Object.keys(last).length"))
  A.click('[data-a=share]');A.wait_for_timeout(500);A.fill('#sc','beto@x.pe');A.click('#sf button');A.wait_for_timeout(600);T('invitado en la lista','beto@x.pe' in A.inner_text('.gente'));A.screenshot(path='/tmp/v1.png');A.keyboard.press('Escape')
  B=eq('b');login(B,'beto@x.pe');B.wait_for_timeout(500);T('compartido contigo','Compartidos contigo' in B.inner_text('#hmain'));B.screenshot(path='/tmp/v2.png');pid=A.evaluate("S.proj.id");B.click(f'[data-po="{pid}"]');B.wait_for_timeout(1200)
  T('B ve lo mismo',A.evaluate("canon(flat())")==B.evaluate("canon(flat())"));T('se ven entre sí',A.evaluate("peers.size")==1 and B.evaluate("peers.size")==1)
  igual=lambda:(A.wait_for_timeout(500),A.evaluate("canon(flat())")==B.evaluate("canon(flat())"))[1]
  A.evaluate("(()=>{const e=els()[3];S.sel=new Set([e.id]);e.x+=100;commit()})()");T('mover llega al otro',igual())
  B.evaluate("(()=>{const e=els()[5];S.sel=new Set([e.id]);act.back()})()");T('mandar atrás llega',igual() and A.evaluate("els()[0].id")==B.evaluate("els()[0].id"))
  A.evaluate("(()=>{els()[2].color&&0;const e=els()[4];e.w+=50;commit()})()");B.evaluate("(()=>{const e=els()[8];e.x+=77;commit()})()");T('a la vez, piezas distintas',igual())
  x=B.evaluate("els()[8].x");A.evaluate("act.undo()");T('deshacer de A no toca lo de B',igual() and B.evaluate("els()[8].x")==x)
  A.set_input_files('#fimg','/tmp/f1.jpg');A.wait_for_timeout(2500);T('foto aparece en B',B.evaluate("els().some(e=>e.type==='image'&&e.asset&&IMG.has(e.asset))") and igual())
  A.evaluate("(()=>{S.proj.pages.push(newPage('Dos'));commit()})()");T('tablero nuevo llega',igual() and B.evaluate("S.proj.pages.length")==2)
  B.evaluate("window.OFF=1");B.evaluate("(()=>{add(mk('note',{text:'sin internet'}))})()");A.evaluate("(()=>{add(mk('color',{color:'#FF0000'}))})()");A.wait_for_timeout(1200);T('sin conexión B queda aparte',A.evaluate("!els().some(e=>e.text==='sin internet')"));B.evaluate("window.OFF=0;SY.pull().then(()=>SY.push())");B.wait_for_timeout(1500);A.evaluate("SY.pull()");A.wait_for_timeout(700);T('al volver se juntan los dos',igual() and A.evaluate("els().some(e=>e.text==='sin internet')") and B.evaluate("els().some(e=>e.color==='#FF0000')"))
  B.mouse.move(500,300);B.mouse.move(650,380,steps=5);A.wait_for_timeout(1500);A.bring_to_front();B.mouse.move(700,400,steps=5);A.wait_for_timeout(1200);A.screenshot(path='/tmp/v3.png')
  B.reload();B.wait_for_timeout(400);B.mouse.click(600,300);B.wait_for_timeout(1200);T('B recarga y conserva sesión',B.evaluate("SY.user?.email")=='beto@x.pe');B.click(f'[data-po="{pid}"]');B.wait_for_timeout(1200);T('tras recargar igual',igual())
  A.click('[data-a=projects]');A.wait_for_timeout(600);T('vuelve al inicio',A.evaluate("!HM.hidden"));A.click('[data-h=nuevo]');A.wait_for_timeout(400);A.click('[data-n="9"]');A.wait_for_timeout(800);T('documento nuevo',A.evaluate("HM.hidden&&els().length>0&&S.proj.id")!=pid);A.click('[data-a=projects]');A.wait_for_timeout(800);A.click(f'[data-mo="{pid}"]');A.click('[data-k=del]');A.click('[data-k=del]');A.wait_for_timeout(700);T('eliminado',A.locator(f'[data-po="{pid}"]').count()==0);A.screenshot(path='/tmp/v4.png')
  A.click('[data-h=ajustes]');A.click('#asal');A.wait_for_timeout(700);T('salir de la cuenta',A.evaluate("SY.user===null"))
  print('errores',er);b.close()
sv.kill();print(sum(ok),'de',len(ok))
