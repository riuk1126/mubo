import zipfile,struct,subprocess,os,secrets,base64,glob,shutil
os.chdir('/home/claude/apk')
src=zipfile.ZipFile('out/mubo-sin.apk');o=open('out/alineado.apk','wb')
with zipfile.ZipFile(o,'w') as z:
  for i in src.infolist():
    if i.filename.startswith('META-INF/') and i.filename.rsplit('.',1)[-1] in('RSA','SF','MF'):continue
    d=src.read(i);st=i.compress_type==0 or i.filename=='resources.arsc';n=zipfile.ZipInfo(i.filename,(2026,1,1,0,0,0));n.compress_type=0 if st else 8;n.external_attr=0
    if st:
      p=o.tell()+30+len(n.filename.encode());f=-p%4
      if f:n.extra=struct.pack('<HH',0xd935,f)+b'\0'*f if f>=4 else struct.pack('<HH',0xd935,f)+b'\0'*f
      p=o.tell()+30+len(n.filename.encode())+len(n.extra);assert p%4==0,(p%4)
    z.writestr(n,d)
o.close()
if not os.path.exists('mubo.jks'):
  k=secrets.token_hex(16);open('clave.txt','w').write(k);os.chmod('clave.txt',0o600)
  subprocess.run(['keytool','-genkeypair','-keystore','mubo.jks','-storetype','JKS','-alias','mubo','-keyalg','RSA','-keysize','2048','-validity','20000','-storepass',k,'-keypass',k,'-dname','CN=Mayckol Mori, O=RAIKI, C=PE'],check=True,capture_output=True)
k=open('clave.txt').read()
for f in glob.glob('out/*Signed*'):os.remove(f)
r=subprocess.run(['java','-jar','signer.jar','-a','out/alineado.apk','--ks','mubo.jks','--ksAlias','mubo','--ksPass',k,'--ksKeyPass',k,'--skipZipAlign','--overwrite'],capture_output=True,text=True);print(r.stdout[-900:].replace(k,'***'),r.returncode)
shutil.copy('out/alineado.apk','out/MUBO.apk')
