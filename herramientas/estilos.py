from playwright.sync_api import sync_playwright
h=open('/home/claude/muro/MUBO.html',encoding='utf8').read().replace('<script>','<script>localStorage["mubo-elegida"]=\'["local"]\';localStorage["mubo-sincuenta"]=1</script><script>',1);open('/tmp/ext.html','w',encoding='utf8').write(h)
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport=dict(width=1700,height=1560));g.on('pageerror',lambda e:print('ERR',e,(e.stack or '')[:400]));g.goto('file:///tmp/ext.html');g.wait_for_timeout(700)
  ks=g.evaluate('Object.keys(SP)')
  for o,K in(('/tmp/s1.png',ks[:7]),('/tmp/s2.png',ks[7:])):
    g.evaluate("""K=>{document.querySelector('#hh')?.remove();const c=document.createElement('canvas');c.id='hh';c.width=1700;c.height=1560;c.style='position:fixed;inset:0;z-index:9999;background:#dfe5e8';document.body.append(c);const x=c.getContext('2d');const B=1560/K.length,A=1700/8;K.forEach((k,j)=>VS[k].L.forEach((L,i)=>{const m=new Mascota(),st=i%3===1?'corre':'quieto',p={k,v:i,fur:L[1],acc:['nada','nada','lentes','nada','gorro','bufanda','corona','flor'][i],s:48},th=st==='corre'?.35:1.2;m.t=.3;m.th=m.hy=th;if(st==='corre'){m.vx=300}for(let q=0;q<40;q++){posar(m,st,.55);m.step(.03,p)}m.t=.3;m.x=A*(i+.5);m.y=B*(j+.84);m.draw(x,p,m.x,m.y,B/66)}))}""",K);g.screenshot(path=o)
