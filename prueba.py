import subprocess as S,json,time,os,re,requests,websocket,traceback
os.makedirs('res',exist_ok=True);LOG=open('res/log.txt','w')
def P(*a):print(*a,flush=True);print(*a,file=LOG,flush=True)
def adb(c,**k):return S.run('adb '+c,shell=True,capture_output=True,text=True,**k).stdout
def foto(n):open(f'res/{n}.png','wb').write(S.run('adb exec-out screencap -p',shell=True,capture_output=True).stdout)
PK='com.arquizo.mubo'
def conecta():
  for _ in range(30):
    pid=adb(f'shell pidof {PK}').strip()
    if pid:
      adb('forward --remove-all');adb(f'forward tcp:9222 localabstract:webview_devtools_remote_{pid}')
      try:return requests.get('http://127.0.0.1:9222/json',timeout=5).json()
      except Exception:pass
    time.sleep(2)
  return []
def pag(f):
  for q in conecta():
    if f(q['url']):return q
def js(q,e):
  w=websocket.create_connection(re.sub(r'ws://[^/]+','ws://127.0.0.1:9222',q['webSocketDebuggerUrl']),suppress_origin=True,timeout=40);w.send(json.dumps(dict(id=1,method='Runtime.evaluate',params=dict(expression=e,awaitPromise=True,returnByValue=True))))
  while 1:
    r=json.loads(w.recv())
    if r.get('id')==1:w.close();r=r['result'];return r['result'].get('value',r.get('exceptionDetails',r['result']))
APP=lambda u:'localhost' in u
PINT=lambda u:'pinterest.' in u
def toca(x,y):adb(f'shell input tap {int(x)} {int(y)}')
try:
  adb('shell settings put system accelerometer_rotation 0');adb('shell settings put system user_rotation 0');P(adb('shell wm size'),adb('shell wm density'))
  adb('shell settings put secure immersive_mode_confirmations confirmed');adb('shell settings put global hide_error_dialogs 1');adb('shell am force-stop com.google.android.apps.nexuslauncher')
  P('instala 1.2.0',adb('install viejo.apk'));adb(f'shell monkey -p {PK} 1');time.sleep(12);q=pag(APP);P(q and q['url'],js(q,"localStorage['mubo-elegida']='[\"local\"]';localStorage['mubo-sincuenta']='1';localStorage['prueba']='sigue';VERSION"));foto('0-vieja');adb(f'shell am force-stop {PK}')
  P('actualiza a 1.3.0',adb('install -r nuevo.apk'));adb(f'shell monkey -p {PK} 1');time.sleep(12);q=pag(APP);P(js(q,"JSON.stringify([VERSION,localStorage['prueba'],PIN.app(),innerWidth,innerHeight,devicePixelRatio])"))
  P(js(q,"(async()=>{const w=t=>new Promise(r=>setTimeout(r,t));$('#intro')?.click();await w(2500);$('[data-h=nuevo]').click();await w(400);$('[data-n=\"-1\"]').click();await w(900);setPet({k:'gato'});petOn();$('[data-tab=fotos]').click();await w(400);$('#pinq').value='sala de estar moderna';$('#pin button').click();return HM.hidden})()"))
  time.sleep(18);foto('1-busqueda');k=pag(PINT);P('pinterest',k and k['url'])
  E="JSON.stringify({u:location.href,mas:document.querySelectorAll('.mubo-mas').length,img:document.images.length,t:document.body.innerText.slice(0,500),w:innerWidth,h:innerHeight})"
  P(js(k,E));time.sleep(6);P(js(k,E))
  a=json.loads(js(pag(APP),"JSON.stringify([PIN.caja(),devicePixelRatio])"));L=json.loads(js(k,"JSON.stringify([...document.images].filter(i=>i.src.includes('i.pinimg.com')&&i.getBoundingClientRect().width>110).slice(0,3).map(i=>i.src))"));P(L)
  js(pag(APP),"PINP.ir({url:'"+L[0]+"'})");time.sleep(8);k=pag(lambda u:'pinimg.com' in u);P('foto sola',k and k['url'],js(k,"typeof MuboPuente"))
  js(k,"document.body.innerHTML="+json.dumps(''.join(f'<div style="position:relative;width:236px;margin:10px"><a href="#x"><img src="{u}" width=236></a></div>' for u in L))+";document.body.style='margin:0;display:block;background:#fff'");js(k,"delete window.__mubo;0");js(k,js(pag(APP),"PINJS"));time.sleep(3)
  for n in range(len(L)):
    r=json.loads(js(k,"JSON.stringify([...document.querySelectorAll('.mubo-mas')].map(b=>{b.closest('div').scrollIntoView&&0;const r=b.getBoundingClientRect();return[r.left+22,r.top+22]}))"));P(r)
    if n<len(r) and r[n][1]<a[0]['h']:toca((a[0]['x']+r[n][0])*a[1],(a[0]['y']+r[n][1])*a[1]);time.sleep(5);P('fotos en el tablero',js(pag(APP),"JSON.stringify(els().filter(q=>q.asset).map(q=>[Math.round(q.x),Math.round(q.y),A[q.asset].w,A[q.asset].h]))"))
  foto('2-agregadas');x=int((a[0]['x']+100)*a[1]);y=int((a[0]['y']+120)*a[1]);adb(f'shell input swipe {x} {y} {x} {y} 1200');time.sleep(5);P('con toque largo',js(pag(APP),"els().filter(q=>q.asset).length"));foto('3-largo')
  # pantalla de entrada con teclado
  js(pag(APP),"PINP.ir({url:'https://www.pinterest.com/login/'})");time.sleep(12);foto('4-entrar');k=pag(PINT);r=json.loads(js(k,"JSON.stringify((()=>{const i=document.querySelector('input[type=password],input[type=email]');if(!i)return null;const r=i.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height/2]})())") or 'null');P('campo',r,k['url'])
  if r:toca((a[0]['x']+r[0])*a[1],(a[0]['y']+r[1])*a[1]);time.sleep(5);foto('5-teclado');P('campo con teclado',js(pag(PINT),"JSON.stringify([innerHeight,document.activeElement.tagName,document.activeElement.getBoundingClientRect().bottom])"));adb('shell input keyevent 111')
  js(pag(APP),"PIN.cerrar()");time.sleep(2);foto('6-cerrada');P('cerrada',js(pag(APP),"JSON.stringify([innerWidth,document.body.getBoundingClientRect().width,VERSION])"))
  # vertical
  adb('shell settings put system user_rotation 1');time.sleep(4);js(pag(APP),"PIN.abrir('cocina verde')");time.sleep(12);foto('7-girada')
except Exception:P(traceback.format_exc());foto('error')
P(adb('logcat -d -b crash')[-3000:])
