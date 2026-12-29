from playwright.sync_api import sync_playwright
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport={'width':1280,'height':800});er=[];g.on('pageerror',lambda e:er.append(str(e)+(e.stack or '')[:500]));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'ERR_' not in m.text else None)
  g.goto('file:///home/claude/muro/MUBO.html');
  for i,t in enumerate([700,900,1300,1400]):g.wait_for_timeout(t);g.screenshot(path=f'/tmp/i{i}.png')
  g.wait_for_timeout(1500);g.screenshot(path='/tmp/i4.png');print(er)
  try:
    g.click('.box button[data-x].w',timeout=4000);g.wait_for_timeout(300);g.screenshot(path='/tmp/i5.png');g.click('[data-hv=aprender]');g.wait_for_timeout(400);g.screenshot(path='/tmp/i6.png');g.click('[data-h=ajustes]');g.click('#apet');g.wait_for_timeout(300);g.click('[data-pk=serpiente]');g.wait_for_timeout(300);g.click('[data-pv="2"]');g.wait_for_timeout(700);g.screenshot(path='/tmp/i7.png')
  except Exception as x:print(str(x)[:500])
  print(er)
