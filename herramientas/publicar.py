"""Deja en repo/publicar lo que leen las apps instaladas. Uso: python3 publicar.py "qué cambió" """
import json,os,sys,zipfile,glob,shutil
V=open('version.txt').read().strip();D='repo/publicar/';os.makedirs(D,exist_ok=True)
for f in glob.glob(D+'app-*.zip'):os.remove(f)
b=zipfile.ZipFile('/home/claude/apk/out/MUBO.apk')
with zipfile.ZipFile(D+f'app-{V}.zip','w',zipfile.ZIP_DEFLATED) as z:
  z.write('MUBO.html','index.html')
  for n in('cordova.js','cordova_plugins.js'):z.writestr(n,b.read('assets/public/'+n))
json.dump({'version':V,'base':open('base.txt').read().strip(),'paquete':f'app-{V}.zip','notas':sys.argv[1]},open(D+'version.json','w'),ensure_ascii=False,indent=1)
shutil.copy('MUBO.html',D);shutil.copy('/home/claude/apk/out/MUBO.apk',D);print(V,os.listdir(D))
