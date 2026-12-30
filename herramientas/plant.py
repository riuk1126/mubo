from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  h=open('/home/claude/muro/MUBO.html',encoding='utf8').read().replace('<script>','<script>localStorage["mubo-elegida"]=\'["local"]\';localStorage["mubo-sincuenta"]=1</script><script>',1);open('/tmp/ext.html','w',encoding='utf8').write(h)
  g=p.chromium.launch().new_page(viewport=dict(width=1640,height=1500));g.on('pageerror',lambda e:print('ERR',e,(e.stack or '')[:300]));g.goto('file:///tmp/ext.html');g.wait_for_timeout(1200)
  for f,W,H,c,w in(('h',1684,1191,3,535),('v',1191,1684,6,262),('s',1080,1920,6,262),('q',1200,1200,5,315)):
    g.evaluate("""([W,H,c,w])=>{document.querySelector('#hh')?.remove();const d=document.createElement('div');d.id='hh';d.style='position:fixed;inset:0;z-index:99999;background:#777;display:grid;gap:8px;padding:8px;align-content:start;overflow:auto;grid-template-columns:repeat('+c+','+w+'px)';document.body.append(d);TEMPLATES.slice(15).forEach(t=>{const q=document.createElement('canvas');tplThumb(q,t,W,H,w*1.5/W);q.style.width=w+'px';d.append(q)})}""",[W,H,c,w]);g.screenshot(path=f'/tmp/t_{f}.png')
  print(g.evaluate("TEMPLATES.map(t=>t.g||0+':'+t.n)").__len__())
