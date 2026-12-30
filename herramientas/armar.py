import re,os,shutil,subprocess,glob
os.chdir('/home/claude/apk');M='/home/claude/muro/';VER=open(M+'version.txt').read().strip();COD=str(sum(int(x)*y for x,y in zip(VER.split('.'),(10000,100,1))))
shutil.rmtree('mubo',ignore_errors=True);shutil.copytree('raw','mubo')
def ed(p,f):s=open(p,encoding='utf8').read();n=f(s);assert n!=s,p;open(p,'w',encoding='utf8').write(n)
# ventana de Pinterest (nativo/MuboPin.java, compilada en GitHub Actions)
for q in glob.glob('pin/*'):shutil.copy(q,'mubo/smali/com/arquizo/protop/')
ed('mubo/smali/com/arquizo/protop/ProtopNative.smali',lambda s:s.replace('"Descargas/Protop"','"Descargas/MUBO"').replace('"/Protop"','"/MUBO"').replace('const-string v5, "Protop"','const-string v5, "MUBO"').replace('"Protop.apk"','"MUBO.apk"').replace('https://github.com/riuk1126/protop/releases/latest/download/Protop.apk',''))
ed('mubo/assets/capacitor.config.json',lambda s:s.replace('com.arquizo.protop','com.arquizo.mubo').replace('"Protop"','"MUBO"').replace('#161616','#B9F429'))
import struct,hashlib
from parche import *
f='mubo/AndroidManifest.xml';m=open(f,'rb').read()
def cam(t):
  if t=='4.2.0':return VER
  return t if t=='com.arquizo.protop.MainActivity' else t.replace('com.arquizo.protop','com.arquizo.mubo')
n,sz,T,N=pool(m,8,cam);m2=bytearray(m[:8]+n+m[8+sz:]);struct.pack_into('<I',m2,4,len(m2))
a=struct.pack('<HBBI',8,0,0x10,40200);assert m2.count(a)==1;m2=m2.replace(a,struct.pack('<HBBI',8,0,0x10,int(COD)));open(f,'wb').write(m2);print('manifiesto',[(x,y) for x,y in zip(T,N) if x!=y])
f='mubo/resources.arsc';r=open(f,'rb').read();n,sz,T,N=pool(r,12,lambda t:{'Protop':'MUBO','com.arquizo.protop':'com.arquizo.mubo'}.get(t,t));r2=bytearray(r[:12]+n+r[12+sz:]);struct.pack_into('<I',r2,4,len(r2))
cv=int(re.search(r'name="ic_launcher_background">#([0-9a-fA-F]{8})',open('src/res/values/colors.xml').read())[1],16);hits=[q for q in range(0,len(r2)-8) if struct.unpack_from('<HB',r2,q)==(8,0) and r2[q+3] in(0x1c,0x1d) and u32(r2,q+4)==cv];print('color',hex(cv),'coincidencias',len(hits))
names=re.findall(r'name="([^"]+)">#%08x'%cv,open('src/res/values/colors.xml').read());print('colores con ese valor',names);assert len(hits)==1
r2[hits[0]+3]=0x1c;struct.pack_into('<I',r2,hits[0]+4,0xffb9f429)
# el nombre del paquete dentro de la tabla (128 letras fijas)
pk='com.arquizo.protop'.encode('utf-16-le');k=r2.count(pk);assert k==1;r2=r2.replace(pk,'com.arquizo.mubo'.encode('utf-16-le')+b'\0'*4);open(f,'wb').write(r2)
hh=lambda p:hashlib.sha1(open(p,'rb').read()).hexdigest()
RAW={}
for p in glob.glob('raw/res/*.png'):RAW.setdefault(hh(p),[]).append(p.replace('raw/','mubo/'))
def destinos(g):
  o=[]
  for p in glob.glob(g):
    q=RAW.get(hh(p));assert q,p;o.append((p,q))
  return o
W='mubo/assets/public/'
for x in os.listdir(W):
  if x not in('cordova.js','cordova_plugins.js'):(shutil.rmtree if os.path.isdir(W+x) else os.remove)(W+x)
shutil.copy(M+'MUBO.html',W+'index.html')
# imágenes con el logo
from playwright.sync_api import sync_playwright
from PIL import Image
sim=open(M+'src/logo_simbolo.txt').read();fon=open(M+'src/logo_fondo.txt').read()
def svg(b):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5721.41 5721.41" width="1024" height="1024">'+(f'<path fill="#B9F429" d="{fon}"/>' if b else '')+f'<path fill="#000" fill-rule="evenodd" d="{sim}"/></svg>'
with sync_playwright() as p:
  g=p.chromium.launch().new_page(viewport={'width':1024,'height':1024})
  for n,b in(('ico',1),('sim',0)):g.set_content('<style>*{margin:0}svg{display:block}</style>'+svg(b));g.screenshot(path=n+'.png',omit_background=True)
I=Image.open('ico.png').convert('RGBA');Y=Image.open('sim.png').convert('RGBA');L=(185,244,41,255)
for f,dst in destinos('src/res/mipmap-*/*.png'):
  w=Image.open(f).size[0];n=os.path.basename(f)
  if 'foreground' in n:c=Image.new('RGBA',(w,w),(0,0,0,0));k=int(w*.74);t=Y.resize((k,k),Image.LANCZOS);c.paste(t,((w-k)//2,(w-k)//2),t)
  elif 'round' in n:
    from PIL import ImageDraw
    c=Image.new('RGBA',(w*4,w*4),(0,0,0,0));ImageDraw.Draw(c).ellipse([0,0,w*4-1,w*4-1],fill=L);t=Y.resize((int(w*3.5),)*2,Image.LANCZOS);c.paste(t,(int(w*.25),)*2,t);c=c.resize((w,w),Image.LANCZOS)
  else:c=I.resize((w,w),Image.LANCZOS)
  [c.save(d) for d in dst]
for f,dst in destinos('src/res/drawable*/splash.png'):
  w,h=Image.open(f).size;c=Image.new('RGBA',(w,h),L);k=int(min(w,h)*.5);t=Y.resize((k,k),Image.LANCZOS);c.paste(t,((w-k)//2,(h-k)//2),t);[c.convert('RGB').save(d) for d in dst]
os.makedirs('out',exist_ok=True)
r=subprocess.run('java -jar apktool.jar b mubo -o out/mubo-sin.apk',shell=True,capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-1200:] if r.returncode else '')
