import sys
from playwright.sync_api import sync_playwright
h=open('/home/claude/muro/MUBO.html',encoding='utf8').read().replace('<script>','<script>localStorage["mubo-elegida"]=\'["local"]\';localStorage["mubo-sincuenta"]=1</script><script>',1);open('/tmp/ext.html','w',encoding='utf8').write(h)
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport=dict(width=1700,height=1500));g.on('pageerror',lambda e:print('ERR',e,(e.stack or '')[:300]));g.goto('file:///tmp/ext.html');g.wait_for_timeout(700)
  def hoja(ks,ss,o,v=0):
    g.evaluate("""([K,S,v])=>{document.querySelector('#hh')?.remove();const c=document.createElement('canvas');c.id='hh';c.width=1700;c.height=1500;c.style='position:fixed;inset:0;z-index:9999;background:#dfe5e8';document.body.append(c);const x=c.getContext('2d'),A=1700/S.length,B=1500/K.length;K.forEach((k,j)=>S.forEach((s,i)=>{const m=new Mascota(),V=VS[k].L[v],p={k,v,fur:V[1],acc:'nada',s:48};m.th=m.hy=s==='corre'?.3:1.15;m.vx=s==='corre'?300:0;const u=Math.min(A/75,B/72);for(let q=0;q<40;q++){posar(m,s,.55);m.step(.03,p)}m.x=A*(i+.5);m.y=B*(j+.8);m.draw(x,p,m.x,m.y,u);efectos(x,m,s,.55,u)}))}""",[ks,ss,v]);g.screenshot(path=o)
  hoja(['gato','chihuahua','perrito','capibara','zorro'],['quieto','corre','salta','saluda','baila','tapa','asombro'],'/tmp/h1.png')
  hoja(['serpiente','conejo','cuy','llama','panda','rana','tortuga','pinguino','gallito'],['quieto','corre','feliz','duerme','lame','cola'],'/tmp/h2.png',1)
