/* ---------- Utilidades de color y azar ---------- */
const clamp=(v,a,b)=>v<a?a:v>b?b:v, lerp=(a,b,t)=>a+(b-a)*t;
function rng(seed){let s=(seed*2654435761)>>>0||1;return()=>{s=(s+0x6D2B79F5)>>>0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296}}
function hex2rgb(h){h=String(h||'').replace('#','');if(h.length===3)h=[...h].map(c=>c+c).join('');const n=parseInt(h,16);return isNaN(n)||h.length!==6?[128,128,128]:[n>>16,(n>>8)&255,n&255]}
const rgb2hex=(r,g,b)=>'#'+[r,g,b].map(v=>clamp(Math.round(v),0,255).toString(16).padStart(2,'0')).join('').toUpperCase();
function rgb2hsl(r,g,b){r/=255;g/=255;b/=255;const M=Math.max(r,g,b),m=Math.min(r,g,b),d=M-m,l=(M+m)/2;let h=0,s=0;if(d){s=l>.5?d/(2-M-m):d/(M+m);h=M===r?(g-b)/d+(g<b?6:0):M===g?(b-r)/d+2:(r-g)/d+4;h*=60}return[h,s,l]}
function hsl2hex(h,s,l){h=((h%360)+360)%360;s=clamp(s,0,1);l=clamp(l,0,1);const k=n=>(n+h/30)%12,a=s*Math.min(l,1-l),f=n=>255*(l-a*Math.max(-1,Math.min(k(n)-3,Math.min(9-k(n),1))));return rgb2hex(f(0),f(8),f(4))}
const lum=h=>{const[r,g,b]=hex2rgb(h);return(.299*r+.587*g+.114*b)/255};
function shade(rgb,a){return a>=0?rgb.map(v=>v+(255-v)*a):rgb.map(v=>v*(1+a))}
const css=(c,a=1)=>`rgba(${c.map(v=>clamp(Math.round(v),0,255)).join(',')},${a})`;
function mkCanvas(w,h){const c=document.createElement('canvas');c.width=Math.max(1,Math.round(w));c.height=Math.max(1,Math.round(h));return c}

/* ---------- Ruido ---------- */
function noiseFn(seed){
  const P=new Float32Array(65536),r=rng(seed);for(let i=0;i<65536;i++)P[i]=r();
  const at=(x,y)=>P[((x&255)<<8)|(y&255)];
  const n=(x,y)=>{const xi=Math.floor(x),yi=Math.floor(y);let u=x-xi,v=y-yi;u=u*u*(3-2*u);v=v*v*(3-2*v);
    const a=at(xi,yi),b=at(xi+1,yi),c=at(xi,yi+1),d=at(xi+1,yi+1);return a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v};
  const f=(x,y,o=4)=>{let s=0,a=.5,t=0;for(let i=0;i<o;i++){s+=a*n(x,y);t+=a;x=x*2.03+17.1;y=y*2.03+9.7;a*=.5}return s/t};
  return{n,f};
}
function pixels(S,fn){const c=mkCanvas(S,S),x=c.getContext('2d'),im=x.createImageData(S,S),d=im.data;let k=0;
  for(let j=0;j<S;j++)for(let i=0;i<S;i++){const p=fn(i/S,j/S);d[k++]=p[0];d[k++]=p[1];d[k++]=p[2];d[k++]=255}x.putImageData(im,0,0);return c}
function grain(c,amt,seed){const S=c.width,x=c.getContext('2d'),im=x.getImageData(0,0,S,c.height),d=im.data,r=rng(seed+99);
  for(let i=0;i<d.length;i+=4){const g=(r()-.5)*amt;d[i]+=g;d[i+1]+=g;d[i+2]+=g}x.putImageData(im,0,0);return c}
const mix3=(a,b,t)=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)];
const smooth=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x)};

/* ---------- Materiales (todos se pueden teñir) ---------- */
function wood(S,b,s,o){const{n,f}=noiseFn(s),D=shade(b,-o.d),L=shade(b,o.l),pl=o.planks;
  return pixels(S,(x,y)=>{const p=Math.floor(x*pl),fx=x*pl-p,off=p*13.7;
    const w=f(x*2.2+off,y*.9+off,3)*o.warp;const rings=.5+.5*Math.sin((x*o.freq+w*9+off)*6.283);
    const fine=n(x*230,y*5+off),mid=f(x*42+off,y*2.4,3);
    let t=rings*.42+mid*.42+fine*.24-.04+(n(p*7.3,s)-.5)*.22;let c=mix3(D,L,clamp(t,0,1));
    if(n(x*300,y*14+off)>.86)c=shade(c,-.13);
    const e=Math.min(fx,1-fx)*S/pl;if(pl>1&&e<S/420)c=shade(c,-.5);return c})}
function marble(S,b,s,vein,k){const{f}=noiseFn(s),D=shade(b,-.12),L=shade(b,.12);
  return pixels(S,(x,y)=>{const wx=f(x*2.4,y*2.4)*2.2,wy=f(x*2.4+31,y*2.4+7)*2.2;
    const a=f(x*1.6+wx+y*.8,y*1.6+wy,5),r1=Math.pow(1-Math.abs(a-.5)*2,k),b2=f(x*4.5+wy,y*4.5+wx,4),r2=Math.pow(1-Math.abs(b2-.5)*2,k*2.2);
    const base=mix3(D,L,f(x*2+wx,y*2+wy,4));return mix3(base,vein,clamp(r1*.72*smooth(.3,.62,f(x*2+5,y*2+3,3))+r2*.3,0,1))})}
const MATS={
  roble:{n:'Roble',c:'#C6A076',g:(S,b,s)=>wood(S,b,s,{d:.32,l:.26,planks:3,warp:.9,freq:5})},
  nogal:{n:'Nogal',c:'#6F4A33',g:(S,b,s)=>wood(S,b,s,{d:.42,l:.2,planks:2,warp:1.15,freq:3.4})},
  marmol:{n:'Mármol blanco',c:'#F2F2F1',g:(S,b,s)=>marble(S,b,s,shade(b,-.52),13)},
  marmolv:{n:'Mármol oscuro',c:'#24463C',g:(S,b,s)=>marble(S,b,s,shade(b,.72),15)},
  travertino:{n:'Travertino',c:'#D3C5AE',g:(S,b,s)=>{const{n,f}=noiseFn(s),D=shade(b,-.2),L=shade(b,.34);return pixels(S,(x,y)=>{
    const w=f(x*2,y*2,3)*.16,t=f(x*1.6,(y+w)*17,4);let c=mix3(D,L,smooth(.25,.75,t));const p=n(x*34,(y+w)*120)*n(x*9+3,(y+w)*22);if(p>.6)c=shade(c,-.34*smooth(.6,.72,p));return c})}},
  terrazo:{n:'Terrazo',c:'#DCDDD9',g:(S,b,s)=>{const r=rng(s),c=mkCanvas(S,S),x=c.getContext('2d');x.fillStyle=css(b);x.fillRect(0,0,S,S);
    const [h,sa]=rgb2hsl(...b),cols=['#7C8B84','#B98C76','#3F4A4C','#F7F6F2','#C9B28C',hsl2hex(h+20,Math.max(.2,sa),.42)];
    for(let i=0;i<620;i++){const R=S*(.004+Math.pow(r(),3)*.034),cx=r()*S,cy=r()*S,n=5+Math.floor(r()*3),a0=r()*6;x.fillStyle=cols[Math.floor(r()*cols.length)];x.beginPath();
      for(let k=0;k<n;k++){const a=a0+k/n*6.283,q=R*(.6+r()*.6);x.lineTo(cx+Math.cos(a)*q,cy+Math.sin(a)*q)}x.fill()}return grain(c,12,s)}},
  concreto:{n:'Concreto',c:'#A5A8A8',g:(S,b,s)=>{const{n,f}=noiseFn(s),D=shade(b,-.2),L=shade(b,.2);const c=pixels(S,(x,y)=>{
    let k=mix3(D,L,f(x*3,y*3,5)*.72+f(x*18,y*24,3)*.28);if(n(x*70,y*70)>.93)k=shade(k,-.22);return k});
    const x=c.getContext('2d');for(const[a,d]of[[.2,.2],[.8,.2],[.2,.8],[.8,.8]]){const g=x.createRadialGradient(a*S,d*S,0,a*S,d*S,S*.017);g.addColorStop(0,'rgba(20,24,26,.75)');g.addColorStop(.75,'rgba(20,24,26,.5)');g.addColorStop(1,'rgba(20,24,26,0)');x.fillStyle=g;x.fillRect(0,0,S,S)}return grain(c,10,s)}},
  ladrillo:{n:'Ladrillo',c:'#A65E48',g:(S,b,s)=>{const r=rng(s),{f}=noiseFn(s),c=mkCanvas(S,S),x=c.getContext('2d');x.fillStyle='#C2BCB3';x.fillRect(0,0,S,S);
    const H=S/11,W=S/4,g=S*.007;for(let j=0;j<11;j++)for(let i=-1;i<5;i++){x.fillStyle=css(shade(b,(r()-.55)*.42));x.beginPath();x.roundRect((i+(j%2)*.5)*W+g,j*H+g,W-2*g,H-2*g,S*.005);x.fill()}
    const im=x.getImageData(0,0,S,S),d=im.data;for(let j=0,k=0;j<S;j++)for(let i=0;i<S;i++,k+=4){const t=(f(i/S*26,j/S*26,3)-.5)*70;d[k]+=t;d[k+1]+=t;d[k+2]+=t}x.putImageData(im,0,0);return grain(c,16,s)}},
  estuco:{n:'Estuco',c:'#CDA79C',g:(S,b,s)=>{const{f}=noiseFn(s),D=shade(b,-.13),L=shade(b,.2);return grain(pixels(S,(x,y)=>{const w=f(x*3,y*3,3)*1.4;return mix3(D,L,smooth(.2,.8,f(x*4+w,y*7+w,5)))}),7,s)}},
  luz:{n:'Muro con luz',c:'#C9A79B',g:(S,b,s)=>{const{f}=noiseFn(s),D=shade(b,-.44),L=shade(b,.3);
    const m=mkCanvas(S,S),q=m.getContext('2d');q.fillStyle='#000';q.fillRect(0,0,S,S);q.filter='none';q.fillStyle='#fff';
    for(let a=0;a<3;a++)for(let e=0;e<3;e++){const X=S*(.3+a*.17),Y=S*(.16+e*.23+a*.075);q.beginPath();q.moveTo(X,Y);q.lineTo(X+S*.145,Y+S*.064);q.lineTo(X+S*.145,Y+S*.264);q.lineTo(X,Y+S*.2);q.fill()}
    const sm=mkCanvas(S/14,S/14),sq=sm.getContext('2d');sq.imageSmoothingQuality='high';sq.drawImage(m,0,0,sm.width,sm.height);q.imageSmoothingQuality='high';q.drawImage(sm,0,0,S,S);
    const md=q.getImageData(0,0,S,S).data;return grain(pixels(S,(x,y)=>{const i=((Math.min(S-1,y*S|0))*S+Math.min(S-1,x*S|0))*4,l=md[i]/255;
      const leaf=smooth(.52,.62,f(x*6+y*3,y*5-x*2,3))*.75;const t=.3+f(x*4,y*5,4)*.18-x*.12+l*(1-leaf)*.62;return mix3(D,L,clamp(t,0,1))}),8,s)}},
  lino:{n:'Lino',c:'#C4BFB3',g:(S,b,s)=>{const{n}=noiseFn(s),D=shade(b,-.3),L=shade(b,.3),N=105;return pixels(S,(x,y)=>{
    const wx=x*N+n(y*9,x*3)*.7,wy=y*N+n(x*9,y*3+40)*.7,i=Math.floor(wx),j=Math.floor(wy),u=wx-i,v=wy-j,over=(i+j)&1;
    const t=over?Math.sin(u*3.14)*(.62+n(i*1.7,y*11)*.5):Math.sin(v*3.14)*(.52+n(x*11,j*1.7+90)*.5);return mix3(D,L,clamp(t*.85,0,1))})}},
  boucle:{n:'Bouclé',c:'#E4E0D8',g:(S,b,s)=>{const r=rng(s),c=mkCanvas(S,S),x=c.getContext('2d');x.fillStyle=css(shade(b,-.34));x.fillRect(0,0,S,S);x.lineCap='round';
    for(let i=0;i<2600;i++){const X=r()*S,Y=r()*S,R=S*(.012+r()*.016),a=r()*6.28,t=i/2600;x.lineWidth=S*(.009+r()*.006);x.strokeStyle=css(shade(b,lerp(-.17,.5,t*.7+r()*.3)),.92);x.beginPath();x.arc(X,Y,R,a,a+3.2+r()*2);x.stroke()}return c}},
  terciopelo:{n:'Terciopelo',c:'#6B2F42',g:(S,b,s)=>{const{f}=noiseFn(s),D=shade(b,-.6),L=shade(b,.2);return grain(pixels(S,(x,y)=>{const w=f(x*1.6,y*1.1,3)*2.4,t=.5+.5*Math.sin((x*2.1+y*.7+w)*6.283);return mix3(D,L,Math.pow(t,1.8)*.72+f(x*5,y*5,3)*.22)}),13,s)}},
  cuero:{n:'Cuero',c:'#8B5A3A',g:(S,b,s)=>{const r=rng(s),N=46,pt=[];for(let i=0;i<N*N;i++)pt.push(r(),r());const{f}=noiseFn(s),D=shade(b,-.42),L=shade(b,.2);
    return pixels(S,(x,y)=>{const X=x*N,Y=y*N,i=Math.floor(X),j=Math.floor(Y);let a=9,c=9;for(let dj=-1;dj<2;dj++)for(let di=-1;di<2;di++){const I=(i+di+N)%N,J=(j+dj+N)%N,k=(J*N+I)*2,dx=i+di+pt[k]-X,dy=j+dj+pt[k+1]-Y,q=dx*dx+dy*dy;if(q<a){c=a;a=q}else if(q<c)c=q}
      return mix3(D,L,clamp(smooth(0,.34,Math.sqrt(c)-Math.sqrt(a))*.62+f(x*3,y*3,4)*.5-.05,0,1))})}},
  laton:{n:'Latón',c:'#B8965A',g:(S,b,s)=>{const{n,f}=noiseFn(s),D=shade(b,-.36),L=shade(b,.58);return pixels(S,(x,y)=>{const h=Math.exp(-Math.pow((x+y*.35-.55)/.22,2))*.5+Math.exp(-Math.pow((x+y*.35-1.12)/.12,2))*.3;return mix3(D,L,clamp(.2+h+(n(x*3,y*420)-.5)*.26+(f(x*2,y*90,2)-.5)*.2,0,1))})}},
  acero:{n:'Acero',c:'#9DA4A9',g:(S,b,s)=>{const{n}=noiseFn(s),D=shade(b,-.34),L=shade(b,.66);return pixels(S,(x,y)=>{const h=Math.exp(-Math.pow((y-x*.2-.28)/.17,2))*.5+Math.exp(-Math.pow((y-x*.2-.8)/.09,2))*.3;return mix3(D,L,clamp(.24+h+(n(x*420,y*3)-.5)*.24,0,1))})}},
  esterilla:{n:'Esterilla',c:'#CFAE7E',g:(S,b,s)=>{const r=rng(s),c=mkCanvas(S,S),x=c.getContext('2d'),N=13,u=S/N;x.fillStyle=css(shade(b,-.72));x.fillRect(0,0,S,S);
    const ln=(a,d,e,f,w,k)=>{x.lineCap='butt';x.strokeStyle='rgba(20,12,4,.35)';x.lineWidth=w*1.5;x.beginPath();x.moveTo(a,d);x.lineTo(e,f);x.stroke();x.strokeStyle=css(shade(b,k));x.lineWidth=w;x.stroke()};
    for(let i=-N;i<2*N;i++){ln(i*u,0,i*u+S,S,u*.13,-.16+r()*.1);ln(i*u+u*.5,0,i*u+u*.5-S,S,u*.13,-.1+r()*.1)}
    for(let i=0;i<=N;i++)for(const o of[-.13,.13]){ln((i+.25+o)*u,0,(i+.25+o)*u,S,u*.15,r()*.16);ln(0,(i+.25+o)*u,S,(i+.25+o)*u,u*.15,.06+r()*.2)}return grain(c,18,s)}},
  azulejo:{n:'Azulejo artesanal',c:'#3D7280',g:(S,b,s)=>{const r=rng(s),{f}=noiseFn(s),c=mkCanvas(S,S),x=c.getContext('2d'),N=7,u=S/N,g=S*.004;x.fillStyle='#D8D6D0';x.fillRect(0,0,S,S);
    for(let j=0;j<N;j++)for(let i=0;i<N;i++){const k=shade(b,(r()-.5)*.5),a=r()*6.28,X=(i+.5)*u,Y=(j+.5)*u,q=x.createLinearGradient(X+Math.cos(a)*u*.6,Y+Math.sin(a)*u*.6,X-Math.cos(a)*u*.6,Y-Math.sin(a)*u*.6);
      q.addColorStop(0,css(shade(k,.3)));q.addColorStop(.35,css(k));q.addColorStop(1,css(shade(k,-.24)));x.fillStyle=q;x.beginPath();const z=()=>g+r()*g*1.4;x.moveTo(i*u+z(),j*u+z());x.lineTo((i+1)*u-z(),j*u+z());x.lineTo((i+1)*u-z(),(j+1)*u-z());x.lineTo(i*u+z(),(j+1)*u-z());x.fill()}
    const im=x.getImageData(0,0,S,S),d=im.data;for(let j=0,k=0;j<S;j++)for(let i=0;i<S;i++,k+=4){const t=(f(i/S*20,j/S*20,3)-.5)*46;d[k]+=t;d[k+1]+=t;d[k+2]+=t}x.putImageData(im,0,0);return c}},
  vidrio:{n:'Vidrio acanalado',c:'#A9C2C4',g:(S,b,s)=>{const{f}=noiseFn(s),D=shade(b,-.42),L=shade(b,.78),N=20;return pixels(S,(x,y)=>{const u=x*N-Math.floor(x*N),bg=f((Math.floor(x*N)+u*3.4)*.16,y*1.7,3),e=Math.pow(Math.abs(u-.5)*2,5);return mix3(D,L,clamp(smooth(.2,.8,bg)*.72+Math.sin(u*3.14)*.22-e*.3+(u<.1?.35:0),0,1))})}},
  papel:{n:'Papel kraft',c:'#B8926A',g:(S,b,s)=>{const r=rng(s),{f}=noiseFn(s),D=shade(b,-.13),L=shade(b,.14),c=pixels(S,(x,y)=>mix3(D,L,f(x*9,y*30,4))),x=c.getContext('2d');for(let i=0;i<900;i++){const a=r()*6.28,X=r()*S,Y=r()*S,l=S*(.004+r()*.014);x.strokeStyle=css(shade(b,r()>.5?.34:-.34),.3);x.lineWidth=S*.0013;x.beginPath();x.moveTo(X,Y);x.lineTo(X+Math.cos(a)*l,Y+Math.sin(a)*l);x.stroke()}return grain(c,12,s)}},
  corcho:{n:'Corcho',c:'#C0935F',g:(S,b,s)=>{const r=rng(s),c=mkCanvas(S,S),x=c.getContext('2d');x.fillStyle=css(shade(b,-.2));x.fillRect(0,0,S,S);for(let i=0;i<5200;i++){x.fillStyle=css(shade(b,(r()<.1?-.55:(r()-.5)*.55)),.85);x.beginPath();x.ellipse(r()*S,r()*S,S*(.003+r()*.011),S*(.003+r()*.007),r()*3,0,6.3);x.fill()}return grain(c,16,s)}}
};
const matCache=new Map();
function matCanvas(id,tint,seed,S=720){const m=MATS[id]||MATS.concreto,k=id+tint+seed+'@'+S;let c=matCache.get(k);
  if(!c){c=m.g(S,hex2rgb(tint||m.c),seed||7);matCache.set(k,c);if(matCache.size>90)matCache.delete(matCache.keys().next().value)}return c}

/* ---------- Nombres de color ---------- */
const CN=`Blanco FFFFFF|Marfil F3EFE2|Hueso E5DFD0|Lino D9D0BF|Arena D2BE9C|Trigo DDC08A|Mantequilla F3DF9B|Limón F1DC3F|Mostaza CC9A2B|Ocre B97F2C|Miel D8932F|Caramelo B8753A|Terracota B85C3E|Teja A2492F|Óxido 8A3F22|Canela 9A6240|Cobre B5713F|Tabaco 7D5B3A|Chocolate 4F3324|Café 6B4A35|Espresso 33231C|Coral EE7B62|Salmón F0A58F|Durazno F4C3A0|Naranja E8792B|Rojo C62F2F|Carmín 9E1F34|Granate 6A1A2A|Vino 57202F|Frambuesa B8305E|Fucsia D63B8F|Rosa palo DDB5AE|Rosa E8A3B4|Rosa viejo B9857F|Malva A0798F|Ciruela 5C2F4C|Berenjena 3B2338|Lavanda B6A7D1|Lila CDB7DC|Violeta 6D4AA3|Índigo 37327B|Azul noche 1B2440|Azul marino 1F3558|Azul cobalto 2350A6|Azul rey 2C67C9|Azul acero 5E81A0|Celeste 9CC6E3|Azul humo 8A9BA8|Azul petróleo 1E4D5C|Turquesa 2FA7A5|Aguamarina 9AD3C7|Menta BFE0CB|Verde agua A9C9BE|Salvia 9CA98A|Oliva 77753B|Musgo 56612F|Verde hoja 4C8B43|Lima B4CC45|Esmeralda 1E7D5A|Verde botella 1F4034|Verde pino 2F5243|Verde gris 7C8C82|Topo 8B7D70|Piedra B3AC9F|Gris claro CFD2D3|Gris 9A9EA1|Gris cálido A39C94|Gris plomo 6A7075|Grafito 41464B|Carbón 2A2D30|Negro 121314`.split('|').map(s=>{const i=s.lastIndexOf(' ');return[s.slice(0,i),hex2rgb(s.slice(i+1))]});
function colorName(h){const[r,g,b]=hex2rgb(h);let best='',m=1e9;for(const[n,c]of CN){const R=(r+c[0])/2,dr=r-c[0],dg=g-c[1],db=b-c[2],d=(2+R/256)*dr*dr+4*dg*dg+(2+(255-R)/256)*db*db;if(d<m){m=d;best=n}}return best}

/* ---------- Extraer paleta: k-means con semillas separadas ---------- */
function extractPalette(sources,n){const pts=[];for(const s of sources){const c=mkCanvas(48,48),x=c.getContext('2d',{willReadFrequently:true});x.drawImage(s,0,0,48,48);const d=x.getImageData(0,0,48,48).data;for(let i=0;i<d.length;i+=4)if(d[i+3]>200)pts.push([d[i],d[i+1],d[i+2]])}
  if(!pts.length)return[];const step=Math.max(1,Math.floor(pts.length/9000)),P=pts.filter((_,i)=>i%step===0);
  const D=(a,b)=>(a[0]-b[0])**2*.9+(a[1]-b[1])**2*1.2+(a[2]-b[2])**2*.8;const avg=P.reduce((a,p)=>[a[0]+p[0],a[1]+p[1],a[2]+p[2]],[0,0,0]).map(v=>v/P.length);
  let C=[P.reduce((m,p)=>D(p,avg)<D(m,avg)?p:m,P[0])];const sat=p=>1+rgb2hsl(...p)[1]*.7;
  while(C.length<n){let bp=P[0],bd=-1;for(let i=0;i<P.length;i+=3){const p=P[i],d=Math.min(...C.map(c=>D(c,p)))*sat(p);if(d>bd){bd=d;bp=p}}C.push(bp)}
  for(let it=0;it<9;it++){const A=C.map(()=>[0,0,0,0]);for(const p of P){let b=0,m=1e9;for(let i=0;i<C.length;i++){const d=D(C[i],p);if(d<m){m=d;b=i}}const a=A[b];a[0]+=p[0];a[1]+=p[1];a[2]+=p[2];a[3]++}C=C.map((c,i)=>A[i][3]?A[i].slice(0,3).map(v=>v/A[i][3]):c)}
  return C.map(c=>rgb2hex(...c)).sort((a,b)=>lum(a)-lum(b))}
