import base64,os
os.chdir(os.path.dirname(os.path.abspath(__file__)));R='node_modules/@fontsource/'
F=[('hanken-grotesk','Hanken Grotesk',['400-normal','500-normal','600-normal','400-italic']),('josefin-sans','Josefin Sans',['400-normal','600-normal','700-normal','400-italic']),('syne','Syne',['400-normal','700-normal']),('bebas-neue','Bebas Neue',['400-normal']),('bodoni-moda','Bodoni Moda',['400-normal','600-normal','400-italic']),('cormorant-garamond','Cormorant Garamond',['400-normal','600-normal','400-italic']),('italiana','Italiana',['400-normal']),('architects-daughter','Architects Daughter',['400-normal']),('caveat','Caveat',['400-normal','700-normal']),('dm-mono','DM Mono',['400-normal','400-italic'])]
c=''
for d,n,V in F:
  for v in V:
    w,s=v.split('-');b=base64.b64encode(open(f'{R}{d}/files/{d}-latin-{v}.woff2','rb').read()).decode()
    c+=f'@font-face{{font-family:"{n}";font-weight:{w};font-style:{s};src:url(data:font/woff2;base64,{b}) format("woff2")}}\n'
r=lambda f:open('src/'+f,encoding='utf8').read()
V=open('version.txt').read().strip()
sim=r('logo_simbolo.txt').strip();fon=r('logo_fondo.txt').strip()
svgs='<svg viewBox="860 1060 4000 3620" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="%s"/></svg>'%sim
svgl='<svg viewBox="0 0 5721.41 5721.41" aria-hidden="true"><path fill="#B9F429" d="%s"/><path fill="#000" fill-rule="evenodd" d="%s"/></svg>'%(fon,sim)
app=r('app.js').replace('/*PET*/',r('pet.js')).replace('/*SYNC*/',r('sync.js')).replace('/*HOME*/',r('home.js')).replace('/*UPD*/',r('update.js'))
js="'use strict';\nconst VERSION='%s',LOGOP='%s',LOGO='%s';\n"%(V,sim,svgl)+r('materials.js')+r('engine.js')+app
h=r('index.html').replace('<!--LOGO-->',svgs).replace('/*FONTS*/',c).replace('/*CSS*/',r('style.css')).replace('<script>/*JS*/</script>','<script>'+r('vendor-sb.js')+'</script>\n<script>'+js+'</script>')
open('MUBO.html','w',encoding='utf8').write(h);print(len(h)//1024,'KB')
