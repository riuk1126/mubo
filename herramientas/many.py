from playwright.sync_api import sync_playwright
import glob
with sync_playwright() as p:
  b=p.chromium.launch();g=b.new_page(viewport={'width':1440,'height':860});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('crash',lambda _:print('CRASH'))
  g.goto('file:///home/claude/muro/Muro.html');g.wait_for_timeout(4000)
  g.evaluate("page().els=[];commit()")
  import time;t=time.time();g.set_input_files('#fimg',sorted(glob.glob('/tmp/many/*.jpg')))
  g.wait_for_function("els().length>=100",timeout=280000);print('carga s',round(time.time()-t,1))
  print(g.evaluate("(()=>{S.sel.clear();const t=performance.now();arrange('mosaico');const a=performance.now()-t;const q=[];for(let i=0;i<6;i++){const s=performance.now();for(const e of els())drawEl(cx,e,.5);cx.getImageData(0,0,1,1);q.push(Math.round(performance.now()-s))}return{arr:Math.round(a),cuadro:q,json:Math.round(JSON.stringify(bundle()).length/1e6)}})()"))
  g.wait_for_timeout(5000);g.screenshot(path='/tmp/many.png');g.reload();g.wait_for_timeout(12000);print('tras recargar',g.evaluate("[els().length,Object.keys(A).length]"),er);b.close()
