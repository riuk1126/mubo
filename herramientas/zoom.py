import sys
from playwright.sync_api import sync_playwright
h=open('/home/claude/muro/MUBO.html',encoding='utf8').read().replace('<script>','<script>localStorage["mubo-elegida"]=\'["local"]\';localStorage["mubo-sincuenta"]=1</script><script>',1);open('/tmp/ext.html','w',encoding='utf8').write(h)
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport=dict(width=1700,height=1560));g.on('pageerror',lambda e:print('ERR',e,(e.stack or '')[:400]));g.goto('file:///tmp/ext.html');g.wait_for_timeout(700)
  ks=g.evaluate('Object.keys(SP)')
  for o,K in(('/tmp/z1.png',ks[:7]),('/tmp/z2.png',ks[7:])):
    g.evaluate("""K=>{document.querySelector('#hh')?.remove();const c=document.createElement('canvas');c.id='hh';c.width=1700;c.height=1560;c.style='position:fixed;inset:0;z-index:9999;background:#dfe5e8';document.body.append(c);const x=c.getContext('2d'),V=[['quieto',1.35],['quieto',.75],['corre',0],['corre',.5],['corre',-1.2],['duerme',1.1]];const B=1560/K.length,A=1700/6;K.forEach((k,j)=>V.forEach(([s,th],i)=>{const m=new Mascota(),L=VS[k].L[0],p={k,v:0,fur:L[1],acc:'nada',s:48};m.th=m.hy=th;m.vx=s==='corre'?300*Math.cos(th):0;m.vy=s==='corre'?300*Math.sin(th):0;for(let q=0;q<40;q++){posar(m,s,.55);m.step(.03,p)}m.x=A*(i+.5);m.y=B*(j+.84);m.draw(x,p,m.x,m.y,B/64)}))}""",K);g.screenshot(path=o)
  print(ks)
