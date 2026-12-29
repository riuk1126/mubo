from playwright.sync_api import sync_playwright
import base64
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport={'width':1200,'height':760});er=[];g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:500]));g.goto('file:///home/claude/muro/Muro.html');g.wait_for_timeout(2500)
  d=g.evaluate("""(()=>{const ks=Object.keys(SP),C=[['quieto',1.15],['quieto',1.9],['corre',.2],['corre',1.5],['corre',4.5],['vuela',.3],['duerme',1],['zarpa',.9],['mareo',1.5]];const c=mkCanvas(C.length*175,ks.length*165),x=c.getContext('2d');x.fillStyle='#D5DADC';x.fillRect(0,0,c.width,c.height);ks.forEach((k,j)=>C.forEach(([s,th],i)=>{const m=new Mascota(),pp={k,fur:SP[k].c,acc:i===1?ACCS[1+j%4][0]:'nada',s:48};m.th=m.hy=th;if(s==='corre'){m.vx=cs(th)*300;m.vy=sn(th)*200}for(let q=0;q<50;q++){posar(m,s,.22);if(s==='corre'){m.x+=m.vx*.02;m.y+=m.vy*.02}m.step(.02,pp)}m.t=1;m.x=i*175+85;m.y=j*165+135;m.draw(x,pp,m.x,m.y,2.05);efectos(x,m,s,.6,2.05)}));return c.toDataURL().split(',')[1]})()""")
  open('/tmp/sheet.png','wb').write(base64.b64decode(d));print(er)
