import struct
u16=lambda b,o:struct.unpack_from('<H',b,o)[0];u32=lambda b,o:struct.unpack_from('<I',b,o)[0]
def pool(b,o,f):
  """Reescribe la tabla de textos que empieza en o, aplicando f a cada texto. Devuelve (nueva, tamaño viejo, textos)."""
  assert u16(b,o)==1;hs=u16(b,o+2);sz=u32(b,o+4);n,ns,fl,ss,sts=struct.unpack_from('<5I',b,o+8);utf8=fl&256;T=[]
  for i in range(n):
    p=o+ss+u32(b,o+hs+4*i)
    if utf8:
      def ln(p):
        v=b[p];p+=1
        if v&128:v=(v&127)<<8|b[p];p+=1
        return v,p
      _,p=ln(p);l,p=ln(p);T.append(b[p:p+l].decode('utf8','surrogatepass'))
    else:
      l=u16(b,p);p+=2
      if l&0x8000:l=(l&0x7fff)<<16|u16(b,p);p+=2
      T.append(b[p:p+2*l].decode('utf-16-le','surrogatepass'))
  N=[f(t) for t in T];off=[];d=bytearray()
  for t in N:
    off.append(len(d))
    if utf8:
      e=t.encode('utf8','surrogatepass');ch=len(t.encode('utf-16-le','surrogatepass'))//2;en=lambda v:bytes([v]) if v<128 else bytes([128|v>>8,v&255]);d+=en(ch)+en(len(e))+e+b'\0'
    else:
      e=t.encode('utf-16-le','surrogatepass');v=len(e)//2;d+=(struct.pack('<H',v) if v<0x8000 else struct.pack('<HH',0x8000|v>>16,v&0xffff))+e+b'\0\0'
  while len(d)%4:d+=b'\0'
  st=b[o+hs+4*n:o+hs+4*n+4*ns];sd=b[o+sts:o+sz] if ns else b'';nss=hs+4*n+4*ns;nsz=nss+len(d)+len(sd)
  h=struct.pack('<HHI5I',1,hs,nsz,n,ns,fl&~1,nss,nss+len(d) if ns else 0);return h+struct.pack('<%dI'%n,*off)+bytes(st)+bytes(d)+bytes(sd),sz,T,N
