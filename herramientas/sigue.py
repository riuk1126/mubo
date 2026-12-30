# La mascota va pegada al lápiz y al cursor
from playwright.sync_api import sync_playwright
import math
R=[]
def ok(n,c,x=''):R.append(bool(c));print('ok ' if c else 'MAL',n,x)
h=open('/home/claude/muro/MUBO.html',encoding='utf8').read().replace('<script>','<script>localStorage["mubo-elegida"]=\'["local"]\';localStorage["mubo-sincuenta"]=1</script><script>',1);open('/tmp/ext.html','w',encoding='utf8').write(h)
SIM="""async([tipo,f,T,tool])=>{const F=new Function('t','return '+f),M=[];S.tool=tool;const go=(k,x,y)=>cv.dispatchEvent(new PointerEvent(k,{pointerId:7,pointerType:tipo,clientX:x,clientY:y,bubbles:true,buttons:k==='pointermove'&&tool==='pen'?1:0}));const t0=performance.now();let[a,b]=F(0);go('pointermove',a,b);await new Promise(r=>setTimeout(r,900));const t1=performance.now();if(tool==='pen')go('pointerdown',a,b);let sent=0;return new Promise(r=>{const q=()=>{const t=(performance.now()-t1)/1000;if(t>T){if(tool==='pen')go('pointerup',...F(T));r(M);return}const[x,y]=F(t);go('pointermove',x,y);requestAnimationFrame(q);const u=PET.s/48,pen=pet.pen;M.push([t,pet.x-x-(pen?-40:27)*u,pet.y-y-(pen?20:36)*u,pet.st,pet.x,pet.y,!!pet.leap])};q()})}"""
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport=dict(width=1200,height=800));g.on('pageerror',lambda e:ok('error '+str(e),0));g.goto('file:///tmp/ext.html');g.wait_for_timeout(700)
  if g.locator('#intro').count():g.mouse.click(600,250);g.wait_for_selector('#intro',state='detached',timeout=14000)
  g.click('[data-h=nuevo]');g.click('[data-n="-1"]');g.wait_for_timeout(500);g.evaluate("setPet({k:'gato'});petOn()")
  for n,tp,f,T,tool,lim in(('cursor lento','mouse','[300+t*200,400]',2.5,'sel',14),('cursor rápido en curva','mouse','[600+Math.cos(t*2.6)*280,400+Math.sin(t*2.6)*200]',4,'sel',45),('lápiz dibujando curva','pen','[600+Math.cos(t*2.6)*260,400+Math.sin(t*2.6)*180]',4,'pen',45),('trazos cortos','pen','[600+Math.sin(t*9)*40,400+Math.cos(t*7)*22]',3,'pen',42)):
    M=g.evaluate(SIM,[tp,f,T,tool]);D=[math.hypot(m[1],m[2]) for m in M if m[0]>.8];ok(n,sum(D)/len(D)<lim,'distancia media %.0f px, máxima %.0f, cuadros %d, estados %s'%(sum(D)/len(D),max(D),len(M),set(m[3] for m in M)))
    if tool=='pen':ok(n+': no da saltos',not any(m[6] for m in M))
  for i in range(6):
    g.evaluate("([a])=>{pet.movedAt=0}",[0]);
  x=[]
  for i,k in enumerate(['gato','serpiente','zorro','llama','conejo','perrito']):
    g.evaluate("k=>setPet({k})",k);g.evaluate(SIM,['mouse','[600+Math.cos(t*3)*260,420+Math.sin(t*3)*190]',1.1+i*.25,'sel']);g.screenshot(path=f'/tmp/g{i}.png',clip=dict(x=250,y=120,width=700,height=600))
print(sum(R),'/',len(R))
