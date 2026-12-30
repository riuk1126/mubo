/* ---------- Estado ---------- */
const FORMATS=[['a3h','A3 horizontal',1684,1191,1190.55],['a3v','A3 vertical',1191,1684,841.89],['a4h','A4 horizontal',1403,992,841.89],['a4v','A4 vertical',992,1403,595.28],['hd','Pantalla 16:9',1920,1080,1440],['sq','Cuadrado',1500,1500,1080],['p45','Publicación 4:5',1080,1350,810],['st','Historia 9:16',1080,1920,810]];
const FONTS=[['Hanken Grotesk','Hanken Grotesk'],['Josefin Sans','Josefin Sans'],['Syne','Syne'],['Bebas Neue','Bebas Neue'],['Bodoni Moda','Bodoni Moda'],['Cormorant Garamond','Cormorant Garamond'],['Italiana','Italiana'],['Architects Daughter','Architects Daughter'],['Caveat','Caveat'],['DM Mono','DM Mono']];
let uidN=0;const uid=()=>Date.now().toString(36)+(uidN++).toString(36)+Math.floor(Math.random()*1296).toString(36);
const A={};            // fotos: id -> {src,w,h,name,alpha}
const IMG=new Map();   // id -> HTMLImageElement
const PROC=new Map();  // fotos con ajustes ya calculados
const newPage=(name='Tablero 1',w=1684,h=1191,fmt='a3h',bg='#E4E7E6')=>({id:uid(),name,w,h,fmt,bg,els:[]});
const S={proj:{id:uid(),name:'Mi mood board',pages:[newPage()],lib:[]},p:0,sel:new Set(),v:{x:0,y:0,z:.5},tool:'sel',surround:'#B4BABD',grid:false,snap:true,crop:null,edit:null,guides:[],marquee:null,present:false};
const page=()=>S.proj.pages[S.p];
const els=()=>page().els;
const byId=id=>els().find(e=>e.id===id);
const selected=()=>els().filter(e=>S.sel.has(e.id));

const BASE={r:0,o:1,blend:'source-over',lock:false,hide:false,g:null,sh:0};
const DEF={
  image:{asset:null,cx:.5,cy:.5,cz:1,mask:'rect',rad:0,frame:'none',flipX:false,flt:{},w:360,h:270,sh:0},
  mat:{mat:'roble',tint:'#C6A076',seed:7,cx:.5,cy:.5,cz:1,mask:'rect',rad:0,frame:'none',flipX:false,flt:{},w:260,h:260,sh:.35},
  color:{color:'#1F4034',style:'ficha',label:'',w:170,h:220,sh:.35},
  palette:{colors:[],hex:true,w:620,h:120,sh:0},
  text:{text:'Escribe aquí',font:'Hanken Grotesk',size:44,weight:400,italic:false,align:'left',lh:1.15,ls:0,color:'#20262B',caps:false,w:420,h:60},
  note:{text:'Nota',font:'Architects Daughter',size:26,weight:400,italic:false,align:'left',lh:1.3,ls:0,color:'#2B3034',caps:false,fill:'#F4E7A1',chk:false,w:240,h:200,sh:.5},
  shape:{shape:'rect',fill:'#9CA98A',stroke:'#20262B',sw:0,rad:0,w:260,h:200},
  ink:{pts:[],color:'#20262B',sw:5,marca:false,dash:0,w:100,h:100},
  timeline:{items:[],style:'linea',fondo:'none',font:'Hanken Grotesk',ink:'#20262B',colors:['#2350A6','#D9563A','#CC9A2B','#1E7D5A','#5C2F4C'],w:1500,h:640},
  tape:{kind:'cinta',color:'#E9E2C8',seed:3,w:150,h:42,r:-6}
};
const mk=(type,o={})=>({...BASE,...JSON.parse(JSON.stringify(DEF[type])),...o,type,id:uid()});
const isPic=e=>e.type==='image'||e.type==='mat', isTxt=e=>e.type==='text'||e.type==='note';

/* ---------- Fotos ---------- */
const loadImg=src=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=src});
async function addAsset(blobOrUrl,name='Foto'){
  const own=typeof blobOrUrl!=='string',url=own?URL.createObjectURL(blobOrUrl):blobOrUrl;let im;
  try{im=await loadImg(url)}finally{if(own)setTimeout(()=>URL.revokeObjectURL(url),4000)}
  let w=im.naturalWidth||1000,h=im.naturalHeight||1000;const k=Math.min(1,2200/Math.max(w,h));w=Math.round(w*k);h=Math.round(h*k);
  const c=mkCanvas(w,h),x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(im,0,0,w,h);
  let alpha=false;const t=mkCanvas(64,64),tx=t.getContext('2d');tx.drawImage(c,0,0,64,64);const d=tx.getImageData(0,0,64,64).data;for(let i=3;i<d.length;i+=4)if(d[i]<250){alpha=true;break}
  return putAsset(c,name,alpha);
}
async function putAsset(c,name,alpha){const id=uid();A[id]={src:c.toDataURL(alpha?'image/png':'image/jpeg',.9),w:c.width,h:c.height,name,alpha};IMG.set(id,await loadImg(A[id].src));return id}
async function ensureImages(){await Promise.all(Object.keys(A).filter(i=>!IMG.has(i)).map(async i=>{try{IMG.set(i,await loadImg(A[i].src))}catch{delete A[i]}}))}

/* Quita el fondo liso partiendo de los bordes */
async function removeBg(assetId,tol){const a=A[assetId],im=IMG.get(assetId),w=a.w,h=a.h,c=mkCanvas(w,h),x=c.getContext('2d');x.drawImage(im,0,0);const I=x.getImageData(0,0,w,h),d=I.data;
  let m=[0,0,0],n=0;const add=i=>{m[0]+=d[i*4];m[1]+=d[i*4+1];m[2]+=d[i*4+2];n++};for(let i=0;i<w;i+=3){add(i);add((h-1)*w+i)}for(let j=0;j<h;j+=3){add(j*w);add(j*w+w-1)}m=m.map(v=>v/n);
  const dist=i=>Math.hypot(d[i*4]-m[0],d[i*4+1]-m[1],d[i*4+2]-m[2]),T=tol*1.9+4,seen=new Uint8Array(w*h),st=new Int32Array(w*h);let sp=0;
  const push=i=>{if(!seen[i]&&dist(i)<T){seen[i]=1;st[sp++]=i}};for(let i=0;i<w;i++){push(i);push((h-1)*w+i)}for(let j=0;j<h;j++){push(j*w);push(j*w+w-1)}
  while(sp){const i=st[--sp],X=i%w;if(X>0)push(i-1);if(X<w-1)push(i+1);if(i>=w)push(i-w);if(i<w*(h-1))push(i+w)}
  let cut=0;for(let i=0;i<w*h;i++)if(seen[i]){d[i*4+3]=0;cut++}
  for(let j=1;j<h-1;j++)for(let i=1;i<w-1;i++){const k=j*w+i;if(!seen[k]){const q=seen[k-1]+seen[k+1]+seen[k-w]+seen[k+w];if(q)d[k*4+3]=q>2?60:q>1?120:175}}
  if(cut<w*h*.01||cut>w*h*.995)return null;x.putImageData(I,0,0);return putAsset(c,a.name,true)}

const fltOn=f=>f&&(f.b||f.c||f.s||f.t||f.f||f.bw);
function srcOf(e){
  if(e.type==='image'&&(!e.asset||!IMG.has(e.asset)))return null;
  const raw=e.type==='mat'?matCanvas(e.mat,e.tint,e.seed):IMG.get(e.asset);if(!fltOn(e.flt))return raw;
  const key=(e.type==='mat'?e.mat+e.tint+e.seed:e.asset)+JSON.stringify(e.flt);let c=PROC.get(key);if(c)return c;
  c=mkCanvas(raw.naturalWidth||raw.width,raw.naturalHeight||raw.height);const x=c.getContext('2d');x.drawImage(raw,0,0);const I=x.getImageData(0,0,c.width,c.height),d=I.data,F=e.flt;
  const b=(F.b||0)*1.1,k=1+(F.c||0)/100*(F.c>0?1.3:.8),s=F.bw?0:1+(F.s||0)/100,t=(F.t||0)*.45,fd=(F.f||0)/100*.42;
  for(let i=0;i<d.length;i+=4){let r=d[i],g=d[i+1],l=d[i+2];r=(r-128)*k+128+b+t;g=(g-128)*k+128+b+t*.12;l=(l-128)*k+128+b-t;const y=.299*r+.587*g+.114*l;r=y+(r-y)*s;g=y+(g-y)*s;l=y+(l-y)*s;if(fd){r+=(176-r*.6-20)*fd*(1-r/330);g+=(172-g*.6-20)*fd*(1-g/330);l+=(172-l*.6-20)*fd*(1-l/330)}d[i]=r;d[i+1]=g;d[i+2]=l}
  x.putImageData(I,0,0);PROC.set(key,c);if(PROC.size>26)PROC.delete(PROC.keys().next().value);return c}

/* ---------- Texto ---------- */
const MC=mkCanvas(4,4).getContext('2d');
const fontOf=e=>`${e.italic?'italic ':''}${e.weight} ${e.size}px "${e.font}"`;
const pad=e=>e.type==='note'?Math.min(e.w,e.h)*.09:0;
function lines(e){MC.font=fontOf(e);if('letterSpacing'in MC)MC.letterSpacing=(e.ls*e.size/100)+'px';const W=e.w-pad(e)*2+.5,out=[];const T=e.caps?e.text.toUpperCase():e.text;
  for(const para of T.split('\n')){let l='';for(const w of para.split(' ')){const t=l===''?w:l+' '+w;if(MC.measureText(t).width<=W||l===''&&MC.measureText(w).width<=W){l=t;continue}
      if(l!==''){out.push(l);l=''}let q='';for(const ch of w){if(q&&MC.measureText(q+ch).width>W){out.push(q);q=ch}else q+=ch}l=q}out.push(l)}return out}
const rot=(x,y,r)=>{const a=r*Math.PI/180,c=Math.cos(a),s=Math.sin(a);return[x*c-y*s,x*s+y*c]};
function setSizeTL(e,w,h){const[a,b]=rot(-e.w/2,-e.h/2,e.r),X=e.x+a,Y=e.y+b;e.w=w;e.h=h;const[c,d]=rot(-w/2,-h/2,e.r);e.x=X-c;e.y=Y-d}
/* Lista: cada renglón lleva su casilla. Lo hecho empieza con ✓ */
function lista(e){const p=pad(e),s=e.size,g=s*1.5,o=[];let y=-e.h/2+p;for(const q of e.text.split('\n')){const ok=/^✓ ?/.test(q),t=q.replace(/^✓ ?/,''),L=lines({...e,chk:false,text:t,w:e.w-g});o.push({ok,L,y,h:L.length*s*e.lh+s*.35});y+=o.at(-1).h}return{o,g,p,alto:y+e.h/2+p}}
function drawLista(x,e){const{o,g,p}=lista(e),s=e.size,X=-e.w/2+p,c=s*.86;x.font=fontOf(e);if('letterSpacing'in x)x.letterSpacing=(e.ls*s/100)+'px';x.textAlign='left';x.textBaseline='middle';const a0=x.globalAlpha;
  for(const q of o){const cy=q.y+s*e.lh/2;x.globalAlpha=a0;x.strokeStyle=x.fillStyle=e.color;x.lineWidth=s*.075;x.lineCap=x.lineJoin='round';x.beginPath();x.roundRect(X,cy-c/2,c,c,c*.24);if(q.ok){x.fill();x.strokeStyle=e.fill;x.lineWidth=s*.11;x.beginPath();x.moveTo(X+c*.25,cy+c*.02);x.lineTo(X+c*.43,cy+c*.21);x.lineTo(X+c*.76,cy-c*.2);x.stroke();x.globalAlpha=a0*.5}else x.stroke();
    x.fillStyle=e.color;q.L.forEach((l,i)=>{const y=cy+i*s*e.lh;x.fillText(l,X+g,y);if(q.ok&&l){x.fillRect(X+g,y-s*.03,x.measureText(l).width,s*.06)}})}x.globalAlpha=a0;if('letterSpacing'in x)x.letterSpacing='0px'}
const inkPt=e=>{const o=[],P=e.pts;for(let i=0;i<P.length;i+=3)o.push([(P[i]/10000-.5)*e.w,(P[i+1]/10000-.5)*e.h,P[i+2]/100]);return o};
function drawInk(x,e){const P=inkPt(e);if(!P.length)return;x.strokeStyle=e.color;x.lineCap=x.lineJoin='round';const v=P.some(q=>q[2]!==.5);if(!v){x.lineWidth=e.sw;if(e.dash)x.setLineDash([e.dash,e.dash*1.57]);x.beginPath();x.moveTo(P[0][0],P[0][1]);for(let i=1;i<P.length-1;i++)x.quadraticCurveTo(P[i][0],P[i][1],(P[i][0]+P[i+1][0])/2,(P[i][1]+P[i+1][1])/2);x.lineTo(P.at(-1)[0],P.at(-1)[1]);x.stroke();x.setLineDash([]);return}
  let a=P[0],w=P[0][2];for(let i=1;i<P.length;i++){const b=[(P[i-1][0]+P[i][0])/2,(P[i-1][1]+P[i][1])/2];w+=(P[i][2]-w)*.4;x.lineWidth=e.sw*(.35+w*1.3);x.beginPath();x.moveTo(a[0],a[1]);x.quadraticCurveTo(P[i-1][0],P[i-1][1],b[0],b[1]);if(i===P.length-1)x.lineTo(P[i][0],P[i][1]);x.stroke();a=b}}
function inkCerca(e,X,Y,r){const P=inkPt(e);for(let i=1;i<P.length;i++){const a=P[i-1],b=P[i],dx=b[0]-a[0],dy=b[1]-a[1],t=clamp(((X-a[0])*dx+(Y-a[1])*dy)/(dx*dx+dy*dy||1),0,1);if(Math.hypot(X-a[0]-dx*t,Y-a[1]-dy*t)<=r)return true}return false}
function fitText(e){if(e.type==='note'&&e.chk){const a=lista(e).alto;if(a>e.h)setSizeTL(e,e.w,a)}if(e.type==='text')setSizeTL(e,e.w,Math.max(e.size*.6,lines(e).length*e.size*e.lh))}
function drawText(x,e){x.fillStyle=e.color;x.font=fontOf(e);if('letterSpacing'in x)x.letterSpacing=(e.ls*e.size/100)+'px';x.textAlign=e.align;x.textBaseline='alphabetic';
  const m=x.measureText('Hg'),as=m.fontBoundingBoxAscent??e.size*.8,ds=m.fontBoundingBoxDescent??e.size*.2,LH=e.size*e.lh,p=pad(e),X=e.align==='left'?-e.w/2+p:e.align==='right'?e.w/2-p:0;let y=-e.h/2+p+(LH-as-ds)/2+as;
  for(const l of lines(e)){x.fillText(l,X,y);y+=LH}if('letterSpacing'in x)x.letterSpacing='0px'}

/* ---------- Dibujo de cada pieza ---------- */
function maskPath(x,m,X,Y,w,h,rad){x.beginPath();
  if(m==='circle')x.ellipse(X+w/2,Y+h/2,w/2,h/2,0,0,6.2832);
  else if(m==='arch'){const r=Math.min(w/2,h);x.moveTo(X,Y+h);x.lineTo(X,Y+r);x.ellipse(X+w/2,Y+r,w/2,r,0,Math.PI,0);x.lineTo(X+w,Y+h);x.closePath()}
  else if(m==='leaf'){const r=Math.min(w,h)*.48;x.roundRect(X,Y,w,h,[r,0,r,0])}
  else if(rad)x.roundRect(X,Y,w,h,Math.min(w,h)/2*rad/100);else x.rect(X,Y,w,h)}
function setShadow(x,e,k){if(e.sh>0){x.shadowColor=`rgba(18,24,28,${.16+e.sh*.26})`;x.shadowBlur=(4+e.sh*34)*k;x.shadowOffsetX=e.sh*3*k;x.shadowOffsetY=(1.5+e.sh*15)*k}}
const noShadow=x=>{x.shadowColor='transparent';x.shadowBlur=x.shadowOffsetX=x.shadowOffsetY=0};
function picBox(e){const m=Math.min(e.w,e.h);if(e.frame==='polaroid'){const p=m*.055;return[-e.w/2+p,-e.h/2+p,e.w-2*p,e.h-p-m*.19]}if(e.frame==='borde'){const p=m*.045;return[-e.w/2+p,-e.h/2+p,e.w-2*p,e.h-2*p]}return[-e.w/2,-e.h/2,e.w,e.h]}
function cropRect(e,iw,ih,bw,bh){const k=Math.max(bw/iw,bh/ih)*(e.cz||1),vw=bw/k,vh=bh/k;return[(iw-vw)*e.cx,(ih-vh)*e.cy,vw,vh]}
/* Copias livianas para pantalla; al exportar siempre se usa la foto completa */
const LITE=new WeakMap();function lite(s,px){const w=s.naturalWidth||s.width,h=s.naturalHeight||s.height,m=Math.max(w,h);for(const q of[320,800])if(px<=q&&m>q*1.3){let o=LITE.get(s);if(!o)LITE.set(s,o={});if(!o[q]){const c=mkCanvas(w*q/m,h*q/m),x=c.getContext('2d');x.imageSmoothingQuality='high';x.drawImage(s,0,0,c.width,c.height);o[q]=c}return o[q]}return s}
function drawPic(x,e,k,opt){
  const [X,Y,w,h]=picBox(e);let src=srcOf(e);if(src&&(!opt.export||opt.thumb)){const a=(src.naturalWidth||src.width)/(src.naturalHeight||src.height),b=w/h;src=lite(src,Math.max(w,h)*k*(e.cz||1)*Math.max(a/b,b/a,1))}
  if(e.frame!=='none'){setShadow(x,e,k);x.fillStyle='#FBFBF9';x.fillRect(-e.w/2,-e.h/2,e.w,e.h);noShadow(x)}
  if(!src){if(opt.export&&!opt.thumb)return;maskPath(x,e.mask,X,Y,w,h,e.rad);x.fillStyle='rgba(120,132,140,.2)';x.fill();x.setLineDash([7/k*1,5/k]);x.strokeStyle='rgba(60,72,80,.5)';x.lineWidth=1.2/k;x.stroke();x.setLineDash([]);
    if(!opt.thumb){const s=Math.min(w,h)*.14;x.lineWidth=Math.max(1.4/k,s*.07);x.strokeStyle='rgba(50,62,70,.62)';x.lineJoin='round';x.strokeRect(-s,-s*.75+Y+h/2,s*2,s*1.5);x.beginPath();x.moveTo(-s,s*.5+Y+h/2);x.lineTo(-s*.3,-s*.15+Y+h/2);x.lineTo(s*.25,s*.35+Y+h/2);x.lineTo(s*.55,s*.05+Y+h/2);x.lineTo(s,s*.45+Y+h/2);x.stroke()}return}
  const iw=src.naturalWidth||src.width,ih=src.naturalHeight||src.height,al=e.type==='image'&&A[e.asset]&&A[e.asset].alpha,[sx,sy,sw,sh]=cropRect(e,iw,ih,w,h);x.imageSmoothingQuality='high';
  const put=()=>{if(e.flipX){x.save();x.translate(2*X+w,0);x.scale(-1,1);x.drawImage(src,sx,sy,sw,sh,X,Y,w,h);x.restore()}else x.drawImage(src,sx,sy,sw,sh,X,Y,w,h)};
  if(al&&e.mask==='rect'&&!e.rad){if(e.frame==='none')setShadow(x,e,k);put();noShadow(x);return}
  if(e.frame==='none'&&e.sh>0&&!al){setShadow(x,e,k);maskPath(x,e.mask,X,Y,w,h,e.rad);x.fillStyle='#8a9094';x.fill();noShadow(x)}
  x.save();maskPath(x,e.mask,X,Y,w,h,e.rad);x.clip();put();x.restore()}
function drawColor(x,e,k){const w=e.w,h=e.h,X=-w/2,Y=-h/2;
  if(e.style==='circulo'){setShadow(x,e,k);x.fillStyle=e.color;x.beginPath();x.ellipse(0,0,w/2,h/2,0,0,6.2832);x.fill();noShadow(x);return}
  if(e.style==='brocha'){const r=rng(hex2rgb(e.color).reduce((a,b)=>a*31+b,7)),n=26;x.fillStyle=e.color;const a0=x.globalAlpha;for(let i=0;i<n;i++){const y=Y+h*i/n,ed=Math.sin(i/n*3.14),l=(1-ed)*.1+r()*.07,q=(1-ed)*.14+r()*.13;x.globalAlpha=a0*(.8+r()*.2);x.beginPath();x.roundRect(X+w*l,y-h*.012,w*(1-l-q),h/n*1.55,h/n*.7);x.fill()}
    x.globalAlpha=a0*.16;for(let i=0;i<16;i++){x.fillStyle=r()>.5?'#fff':'#000';const y=Y+h*(.08+r()*.84),l=.12+r()*.2;x.fillRect(X+w*l,y,w*(.3+r()*.42),h*.008)}x.globalAlpha=a0;return}
  setShadow(x,e,k);if(e.style==='ficha'){x.fillStyle='#FCFCFB';x.fillRect(X,Y,w,h);noShadow(x);const lh=Math.min(h*.32,w*.34);x.fillStyle=e.color;x.fillRect(X,Y,w,h-lh);const f=Math.min(lh*.27,w*.098),ty=Y+h-lh;x.textAlign='left';x.textBaseline='alphabetic';x.fillStyle='#20262B';x.font=`600 ${f}px "Hanken Grotesk"`;x.fillText(e.label||colorName(e.color),X+w*.075,ty+lh*.44,w*.86);x.font=`400 ${f*.9}px "Hanken Grotesk"`;x.fillStyle='#5C666E';x.fillText(e.color.toUpperCase(),X+w*.075,ty+lh*.78,w*.86)}
  else{x.fillStyle=e.color;x.fillRect(X,Y,w,h);noShadow(x)}}
function drawPalette(x,e,k){const n=e.colors.length||1,H=e.w>=e.h,X=-e.w/2,Y=-e.h/2;if(e.sh>0){setShadow(x,e,k);x.fillStyle='#999';x.fillRect(X,Y,e.w,e.h);noShadow(x)}
  e.colors.forEach((c,i)=>{const w=H?e.w/n:e.w,h=H?e.h:e.h/n,a=H?X+i*w:X,b=H?Y:Y+i*h;x.fillStyle=c;x.fillRect(a-.4/k,b-.4/k,w+.8/k,h+.8/k);if(e.hex){const f=Math.min(w*.13,h*.24,22);x.font=`500 ${f}px "Hanken Grotesk"`;x.textAlign='left';x.textBaseline='alphabetic';x.fillStyle=lum(c)>.58?'rgba(20,26,30,.85)':'rgba(255,255,255,.92)';x.fillText(c.toUpperCase(),a+f*.8,b+h-f*.8)}})}
function drawShape(x,e){const w=e.w,h=e.h;if(e.shape==='line'||e.shape==='arrow'){x.strokeStyle=e.stroke;x.lineWidth=Math.max(1,e.sw||3);x.lineCap='round';x.lineJoin='round';x.beginPath();x.moveTo(-w/2,0);x.lineTo(w/2,0);if(e.shape==='arrow'){const a=Math.max(14,(e.sw||3)*4.5);x.moveTo(w/2-a,-a*.62);x.lineTo(w/2,0);x.lineTo(w/2-a,a*.62)}x.stroke();return}
  if(e.shape==='etapa'||e.shape==='etapa1'){const t=Math.min(h*.2826,w/2);x.beginPath();x.moveTo(-w/2,-h/2);x.lineTo(w/2-t,-h/2);x.lineTo(w/2,0);x.lineTo(w/2-t,h/2);x.lineTo(-w/2,h/2);if(e.shape==='etapa')x.lineTo(-w/2+t,0);x.closePath()}else if(e.shape==='tri'){x.beginPath();x.moveTo(0,-h/2);x.lineTo(w/2,h/2);x.lineTo(-w/2,h/2);x.closePath()}else maskPath(x,e.shape,-w/2,-h/2,w,h,e.rad);
  if(e.fill!=='none'){x.fillStyle=e.fill;x.fill()}if(e.sw){x.strokeStyle=e.stroke;x.lineWidth=e.sw;x.lineJoin='miter';x.stroke()}}
function drawTape(x,e,k){const w=e.w,h=e.h;
  if(e.kind==='chinche'){const R=Math.min(w,h)/2,c=hex2rgb(e.color);x.shadowColor='rgba(15,20,24,.5)';x.shadowBlur=R*.5*k;x.shadowOffsetX=R*.35*k;x.shadowOffsetY=R*.6*k;x.fillStyle=css(shade(c,-.3));x.beginPath();x.arc(0,0,R*.86,0,6.3);x.fill();noShadow(x);const g=x.createRadialGradient(-R*.25,-R*.35,R*.05,0,-R*.08,R*.78);g.addColorStop(0,css(shade(c,.75)));g.addColorStop(.3,css(shade(c,.12)));g.addColorStop(1,css(shade(c,-.18)));x.fillStyle=g;x.beginPath();x.arc(-R*.04,-R*.08,R*.72,0,6.3);x.fill();return}
  if(e.kind==='clip'){const c=hex2rgb(e.color);x.shadowColor='rgba(15,20,24,.4)';x.shadowBlur=5*k;x.shadowOffsetY=3*k;x.strokeStyle='#8D969B';x.lineWidth=w*.06;x.beginPath();x.moveTo(-w*.24,-h*.02);x.lineTo(-w*.17,-h*.42);x.arc(0,-h*.4,w*.17,Math.PI,0);x.lineTo(w*.24,-h*.02);x.stroke();x.fillStyle=css(c);x.beginPath();x.moveTo(-w*.36,-h*.08);x.lineTo(w*.36,-h*.08);x.lineTo(w*.5,h*.46);x.lineTo(-w*.5,h*.46);x.closePath();x.fill();noShadow(x);x.fillStyle=css(shade(c,.25),.8);x.fillRect(-w*.35,-h*.08,w*.7,h*.05);x.fillStyle=css(shade(c,-.4),.8);x.fillRect(-w*.5,h*.4,w,h*.06);return}
  const r=rng(e.seed||3),c=hex2rgb(e.color),n=9,a0=x.globalAlpha;x.beginPath();for(let i=0;i<=n;i++)x.lineTo(-w/2+(i%2?h*.07:0)+r()*h*.03,-h/2+h*i/n);for(let i=n;i>=0;i--)x.lineTo(w/2-(i%2?h*.07:0)-r()*h*.03,-h/2+h*i/n);x.closePath();
  x.shadowColor='rgba(15,20,24,.22)';x.shadowBlur=5*k;x.shadowOffsetY=2*k;x.globalAlpha=a0*.86;x.fillStyle=css(c);x.fill();noShadow(x);x.save();x.clip();for(let i=0;i<7;i++){x.fillStyle=r()>.5?'rgba(255,255,255,.16)':'rgba(0,0,0,.035)';x.fillRect(-w/2+r()*w,-h/2,w*(.02+r()*.1),h)}x.restore();x.globalAlpha=a0}
function drawEl(x,e,k,opt={}){if(e.hide)return;x.save();x.translate(e.x,e.y);if(e.r)x.rotate(e.r*Math.PI/180);x.globalAlpha=e.o;if(e.blend!=='source-over')x.globalCompositeOperation=e.blend;
  if(isPic(e))drawPic(x,e,k,opt);else if(e.type==='color')drawColor(x,e,k);else if(e.type==='palette')drawPalette(x,e,k);else if(e.type==='shape')drawShape(x,e);else if(e.type==='tape')drawTape(x,e,k);else if(e.type==='ink')drawInk(x,e);else if(e.type==='timeline')drawTimeline(x,e,k,opt);
  else{if(e.type==='note'){setShadow(x,e,k);x.fillStyle=e.fill;x.fillRect(-e.w/2,-e.h/2,e.w,e.h);noShadow(x)}if(S.edit!==e.id||opt.export)e.chk?drawLista(x,e):drawText(x,e)}x.restore()}
/* Tablero completo a cualquier escala: pantalla, miniatura y exportación usan lo mismo */
const cuadro=p=>{if(p.fmt!=='inf')return{x:0,y:0,w:p.w,h:p.h};const b=bounds(p.els.filter(e=>!e.hide).map(e=>e.type==='timeline'&&e.fondo!=='none'?{...e,w:e.w+e.h*.2,h:e.h*1.2}:e));if(!b)return{x:0,y:0,w:p.w,h:p.h};const m=Math.max(40,Math.min(b.w,b.h)*.06);return{x:b.x-m,y:b.y-m,w:b.w+2*m,h:b.h+2*m}};
/* El navegador no puede con imágenes gigantes: se baja la escala lo justo */
const kMax=(p,k)=>{const b=cuadro(p);return Math.min(k,14000/Math.max(b.w,b.h),Math.sqrt(1.1e8/(b.w*b.h)))};
function trama(x,p,X,Y,w,h,k){if(!p.pat||p.pat==='liso')return;let s=40;while(s*k<9)s*=2;const o=lum(p.bg)<.4;x.fillStyle=x.strokeStyle=o?'rgba(255,255,255,.2)':'rgba(11,20,28,.17)';const x0=Math.floor(X/s)*s,y0=Math.floor(Y/s)*s,r=s*.045;x.lineWidth=s*.02;x.beginPath();
  if(p.pat==='puntos'){for(let i=x0;i<=X+w;i+=s)for(let j=y0;j<=Y+h;j+=s){x.moveTo(i+r,j);x.arc(i,j,r,0,6.3)}x.fill()}else{for(let j=y0;j<=Y+h;j+=s){x.moveTo(X,j);x.lineTo(X+w,j)}if(p.pat==='cuad')for(let i=x0;i<=X+w;i+=s){x.moveTo(i,Y);x.lineTo(i,Y+h)}x.stroke()}}
function pageCanvas(p,k,opt={}){k=kMax(p,k);const b=cuadro(p),c=mkCanvas(b.w*k,b.h*k),x=c.getContext('2d');x.scale(k,k);x.translate(-b.x,-b.y);if(!opt.clear){x.fillStyle=p.bg;x.fillRect(b.x,b.y,b.w,b.h);trama(x,p,b.x,b.y,b.w,b.h,k)}for(const e of p.els)drawEl(x,e,k,{export:true,...opt});return c}

/* ---------- Línea de tiempo: una sola pieza que se reacomoda al agregar hitos ---------- */
const TLK={d:'Fecha',t:'Hito',x:'Qué pasó'};
function tlLayout(e){const L=e.items,n=Math.max(1,L.length),w=e.w,h=e.h,X=-w/2,Y=-h/2,F=[],P=[],N=[],ver=h>w;
  const field=(i,k,x,y,W,size,weight,lh,color,align='left')=>{const f={i,k,w:W,size,weight,lh,color,align,font:e.font,type:'text',text:L[i][k]||'',italic:false,ls:k==='d'?-1:0,caps:false,h:0,x,y};f.h=Math.max(1,lines({...f,text:f.text||TLK[k]}).length)*size*lh;return f};
  const col=i=>e.colors[i%e.colors.length];
  if(ver){const rh=h/n,s=Math.min(rh*.115,w*.036),ax=X+w*.27;L.forEach((it,i)=>{const y=Y+rh*i+s*.4,pic=it.img?Math.min(rh*.82,w*.26):0,tw=w*.68-(pic?pic+s:0);const d=field(i,'d',X,y,w*.23,s*1.7,700,1.1,col(i),'right'),t=field(i,'t',ax+w*.05,y,tw,s*1.35,600,1.2,e.ink),x=field(i,'x',ax+w*.05,y+t.h+s*.3,tw,s,400,1.4,e.ink);F.push(d,t,x);N.push({x:ax,y:y+s*.95,c:col(i),r:s*.62});if(pic)P.push({i,x:w/2-pic,y,w:pic,h:pic})});return{F,P,N,ver,s,ax}}
  if(e.style==='bloques'){const g=w*.006,cw=w/n,s=Math.min(cw*.085,h*.05),ch=s*4.6;L.forEach((it,i)=>{const x=X+cw*i+(i?s*1.1:s*.4),W=cw-s*2.2,d=field(i,'d',x+s*.9,0,W-s*.6,s*1.7,700,1.1,lum(col(i))>.58?'#20262B':'#FFFFFF');d.y=Y+(ch-d.h)/2;const t=field(i,'t',x,Y+ch+s*1.5,W,s*1.3,600,1.2,e.ink),q=field(i,'x',x,t.y+t.h+s*.4,W,s,400,1.4,e.ink);F.push(d,t,q);const y=q.y+q.h+s;if(it.img&&h/2-y>s*3)P.push({i,x,y,w:W,h:Math.min(h/2-y,W*1.1)});N.push({x:X+cw*i,y:Y,w:cw-g,h:ch,c:col(i),chev:true,tip:s*1.3})});return{F,P,N,s}}
  const st=w/(n+1),s=Math.min(st*.13,h*.046),bw=st*2-s*2,am=e.style==='camino'?h*.085:0,pd=s*(am?2.4:1.7);
  L.forEach((it,i)=>{const up=i%2===0,x=X+i*st+s,ny=am?(up?am:-am):0,lim=up?-am-pd:am+pd;const d=field(i,'d',x+s*.9,0,bw-s*.9,s*2,700,1.1,col(i)),t=field(i,'t',x+s*.9,0,bw-s*.9,s*1.3,600,1.2,e.ink),q=field(i,'x',x+s*.9,0,bw-s*.9,s,400,1.4,e.ink),H=d.h+t.h+q.h+s*.5;let y=up?lim-H:lim;d.y=y;t.y=y+d.h+s*.1;q.y=t.y+t.h+s*.3;F.push(d,t,q);
    const room=up?(y-s*.8)-Y:h/2-(y+H+s*.8);if(it.img&&room>s*3){const ph=Math.min(room,bw*.75);P.push({i,x:x+s*.9,y:up?y-s*.8-ph:y+H+s*.8,w:Math.min(bw-s*.9,ph*1.35),h:ph})}
    const pc=it.img&&room>s*3?P[P.length-1]:null;N.push({x,y:ny,c:col(i),r:s*.62,sy:up?(pc?pc.y:y):(pc?pc.y+pc.h:y+H)})});return{F,P,N,s,am}}
function drawTimeline(x,e,k,opt){const o=tlLayout(e),{F,P,N,s}=o,w=e.w,h=e.h;x.lineCap='round';x.lineJoin='round';if(e.fondo&&e.fondo!=='none'){const m=s*2;x.fillStyle=e.fondo;x.beginPath();x.roundRect(-w/2-m,-h/2-m,w+2*m,h+2*m,s*1.2);x.fill()}
  if(o.ver){x.strokeStyle=e.ink;x.globalAlpha=e.o*.35;x.lineWidth=s*.16;x.beginPath();x.moveTo(o.ax,-h/2);x.lineTo(o.ax,h/2);x.stroke();x.globalAlpha=e.o}
  else if(e.style!=='bloques'){for(const q of N){x.strokeStyle=q.c;x.lineWidth=s*.14;x.beginPath();x.moveTo(q.x,q.y);x.lineTo(q.x,q.sy);x.stroke()}
    x.beginPath();if(o.am&&N.length){x.moveTo(-w/2,N[0].y);x.lineTo(N[0].x,N[0].y);for(let i=1;i<N.length;i++){const a=N[i-1],b=N[i],m=(a.x+b.x)/2;x.bezierCurveTo(m,a.y,m,b.y,b.x,b.y)}const l=N[N.length-1];x.bezierCurveTo(l.x+w*.05,l.y,l.x+w*.05,0,w/2-s,0);x.strokeStyle=e.ink;x.lineWidth=s*2.1;x.globalAlpha=e.o*.9;x.stroke();x.globalAlpha=e.o;x.setLineDash([s*.7,s*1.1]);x.lineWidth=s*.14;x.strokeStyle=lum(e.ink)>.5?'#33414D':'#FFFFFF';x.stroke();x.setLineDash([])}
    else{x.moveTo(-w/2,0);x.lineTo(w/2,0);x.moveTo(w/2-s,-s*.7);x.lineTo(w/2,0);x.lineTo(w/2-s,s*.7);x.strokeStyle=e.ink;x.lineWidth=s*.18;x.stroke()}}
  N.forEach((q,i)=>{x.fillStyle=q.c;x.beginPath();if(q.chev){const t=q.tip;x.moveTo(q.x,q.y);x.lineTo(q.x+q.w-t,q.y);x.lineTo(q.x+q.w,q.y+q.h/2);x.lineTo(q.x+q.w-t,q.y+q.h);x.lineTo(q.x,q.y+q.h);if(i)x.lineTo(q.x+t,q.y+q.h/2);x.closePath();x.fill()}else{x.arc(q.x,q.y,q.r,0,6.3);x.fill();if(o.am){x.strokeStyle='#fff';x.lineWidth=s*.2;x.stroke()}}});
  for(const p of P){const im=IMG.get(e.items[p.i].img);if(!im)continue;const c=cropRect({cx:.5,cy:.5,cz:1},im.naturalWidth,im.naturalHeight,p.w,p.h),z=!opt.export||opt.thumb?lite(im,Math.max(p.w,p.h)*k*1.4):im,m=(z.naturalWidth||z.width)/im.naturalWidth;x.drawImage(z,c[0]*m,c[1]*m,c[2]*m,c[3]*m,p.x,p.y,p.w,p.h)}
  for(const f of F){if(S.edit===e.id&&S.editF&&S.editF.i===f.i&&S.editF.k===f.k&&!opt.export)continue;if(!f.text&&opt.export)continue;x.save();x.translate(f.x+f.w/2,f.y+f.h/2);if(!f.text)x.globalAlpha=e.o*.35;drawText(x,{...f,text:f.text||TLK[f.k]});x.restore()}}

/* ---------- Geometría ---------- */
function bbox(e){const a=e.r*Math.PI/180,c=Math.abs(Math.cos(a)),s=Math.abs(Math.sin(a)),w=e.w*c+e.h*s,h=e.w*s+e.h*c;return{x:e.x-w/2,y:e.y-h/2,w,h}}
function bounds(L){if(!L.length)return null;let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const e of L){const q=bbox(e);a=Math.min(a,q.x);b=Math.min(b,q.y);c=Math.max(c,q.x+q.w);d=Math.max(d,q.y+q.h)}return{x:a,y:b,w:c-a,h:d-b}}
const toLocal=(e,X,Y)=>rot(X-e.x,Y-e.y,-e.r);
function hit(X,Y){const L=els();for(let i=L.length-1;i>=0;i--){const e=L[i];if(e.lock||e.hide)continue;const[a,b]=toLocal(e,X,Y),t=e.type==='shape'&&(e.shape==='line'||e.shape==='arrow')?10/S.v.z:0;if(Math.abs(a)<=e.w/2&&Math.abs(b)<=Math.max(e.h/2,t)&&e.type!=='ink')return e;if(e.type==='ink'&&Math.abs(a)<=e.w/2+20&&Math.abs(b)<=e.h/2+20&&(S.sel.has(e.id)&&Math.abs(a)<=e.w/2&&Math.abs(b)<=e.h/2||inkCerca(e,a,b,e.sw/2+9/S.v.z)))return e}return null}
function scaleEl(e,k){e.w*=k;e.h*=k;if(e.dash)e.dash*=k;if(e.size)e.size*=k;if(e.sw)e.sw*=k}
/* Coloca una pieza en una celda (x,y,w,h desde la esquina) */
function place(e,x,y,w,h,r=0){e.x=x+w/2;e.y=y+h/2;e.w=w;e.h=h;e.r=r}

/* ---------- Composición automática ---------- */
function autoArrange(mode,{gap=18,margin=40,seed=1,only=null}={}){
  const p=page(),r=rng(seed*977+13),pool=(only&&only.length>1?only:p.els).filter(e=>!e.lock&&!e.hide);
  const vis=pool.filter(e=>isPic(e)||['color','note','palette','timeline'].includes(e.type)),txt=pool.filter(e=>e.type==='text').sort((a,b)=>a.y-b.y);if(!vis.length)return false;
  const area=only&&only.length>1?bounds(pool):p.fmt==='inf'?(b=>{const a=pool.reduce((s,e)=>s+e.w*e.h,0)*1.25,w=Math.sqrt(a*1.5);return{x:b.x+b.w/2-w/2,y:b.y+b.h/2-w/3,w,h:w/1.5}})(bounds(pool)):{x:margin,y:margin,w:p.w-2*margin,h:p.h-2*margin};
  const asp=e=>{if(e.type==='image'&&e.asset&&A[e.asset])return clamp(A[e.asset].w/A[e.asset].h,.55,2);if(e.type==='color')return e.style==='ficha'?.8:1;if(e.type==='timeline')return clamp(e.w/e.h,.6,3.2);return clamp(e.w/e.h,.6,1.9)};
  const wt=e=>e.type==='timeline'?4.5:e.type==='image'?1.9:e.type==='mat'?1:e.type==='palette'?.6:.42;
  let it=vis.map(e=>({e,a:asp(e),q:wt(e)*(.7+r()*.6)}));
  let strip=null;if(txt.length){let y=0,W=0;const st=txt.map(t=>{t.r=0;MC.font=fontOf(t);const o={t,y};y+=t.h+t.size*.25;W=Math.max(W,t.w);return o});const T={txt:st,w:W,h:y,a:clamp(W/y,.6,2.4),q:1};if(mode==='collage'||mode==='editorial'){const H=Math.min(area.h*.2,area.w*y/W);strip=[T,area.x-area.w*.0,area.y+area.h-H,area.w,H];area.h-=H+gap}else it.push(T)}
  for(let i=it.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[it[i],it[j]]=[it[j],it[i]]}
  const put=(o,x,y,w,h,ang=0)=>{if(o.txt){const k=Math.min(w*.92/o.w,h*.92/o.h),ox=x+w*.04,oy=y+(h-o.h*k)/2;for(const{t,y:ty}of o.txt){scaleEl(t,k);t.x=ox+t.w/2;t.y=oy+ty*k+t.h/2;fitText(t)}return}
    const e=o.e;if(e.type==='note')e.size*=clamp(Math.sqrt(w*h/(e.w*e.h)),.4,3);if(e.type==='color'&&e.style==='circulo'||e.mask==='circle'){const d=Math.min(w,h);x+=(w-d)/2;y+=(h-d)/2;w=h=d}place(e,x,y,w,h,ang)};
  if(mode==='mosaico'){ // filas justificadas que llenan el alto exacto
    let best=null;for(let n=1;n<=Math.min(it.length,8);n++){const tot=it.reduce((s,o)=>s+o.a,0),rows=[];let row=[],acc=0,left=n;for(const[i,o]of it.entries()){row.push(o);acc+=o.a;if(left>1&&acc>=tot/n-o.a*.4&&it.length-i-1>=left-1){rows.push(row);row=[];acc=0;left--}}if(row.length)rows.push(row);
      const H=rows.map(R=>(area.w-gap*(R.length-1))/R.reduce((s,o)=>s+o.a,0)),sum=H.reduce((a,b)=>a+b,0)+gap*(rows.length-1),err=Math.abs(Math.log(sum/area.h));if(!best||err<best.err)best={rows,H,err}}
    const f=(area.h-gap*(best.rows.length-1))/best.H.reduce((a,b)=>a+b,0);let y=area.y;best.rows.forEach((R,i)=>{const h=best.H[i]*f,s=R.reduce((q,o)=>q+o.a,0),W=area.w-gap*(R.length-1);let x=area.x;for(const o of R){const w=W*o.a/s;put(o,x,y,w,h);x+=w+gap}y+=h+gap})}
  else if(mode==='columnas'){const n=clamp(Math.round(Math.sqrt(it.length*area.w/area.h)),1,Math.min(7,it.length)),cw=(area.w-gap*(n-1))/n,C=Array.from({length:n},()=>({h:0,l:[]}));
    for(const o of it.slice().sort((a,b)=>a.a-b.a)){const c=C.reduce((m,q)=>q.h<m.h?q:m);c.l.push(o);c.h+=cw/o.a+gap}
    C.forEach((c,i)=>{const s=c.l.reduce((q,o)=>q+cw/o.a,0),f=(area.h-gap*(c.l.length-1))/s;let y=area.y;for(let j=c.l.length-1;j>0;j--){const k=Math.floor(r()*(j+1));[c.l[j],c.l[k]]=[c.l[k],c.l[j]]}for(const o of c.l){const h=cw/o.a*f;put(o,area.x+i*(cw+gap),y,cw,h);y+=h+gap}})}
  else if(mode==='editorial'){ // cortes sucesivos por peso: una pieza protagonista y el resto alrededor
    it.sort((a,b)=>b.q-a.q);it[0].q*=1.9;const cut=(L,x,y,w,h,d)=>{if(L.length===1)return put(L[0],x,y,w,h);const T=L.reduce((s,o)=>s+o.q,0);let bi=1,bd=1e9,s=0;for(let i=0;i<L.length-1;i++){s+=L[i].q;const q=Math.abs(s/T-(d?.5:.42));if(q<bd){bd=q;bi=i+1}}
      let P=L.slice(0,bi),Q=L.slice(bi),f=clamp(P.reduce((s,o)=>s+o.q,0)/T,.2,.8);if(r()>.5){[P,Q]=[Q,P];f=1-f}if(w>h*1.08){const a=(w-gap)*f;cut(P,x,y,a,h,d+1);cut(Q,x+a+gap,y,w-gap-a,h,d+1)}else{const a=(h-gap)*f;cut(P,x,y,w,a,d+1);cut(Q,x,y+a+gap,w,h-gap-a,d+1)}};cut(it,area.x,area.y,area.w,area.h,0)}
  else{const n=it.length,cols=Math.max(1,Math.round(Math.sqrt(n*area.w/area.h))),rows=Math.ceil(n/cols),cw=area.w/cols,ch=area.h/rows;
    it.forEach((o,i)=>{const inRow=Math.floor(i/cols)===rows-1?n-cols*(rows-1):cols,c=i%cols,ro=Math.floor(i/cols),W=area.w/inRow,k=Math.sqrt(cw*ch)*(o.txt?1.05:.82+Math.min(1,o.q*.32)),w=k*Math.sqrt(o.a),h=k/Math.sqrt(o.a);
      const X=clamp(area.x+(c+.5)*W+(r()-.5)*W*.28,area.x+w/2,area.x+area.w-w/2),Y=clamp(area.y+(ro+.5)*ch+(r()-.5)*ch*.28,area.y+h/2,area.y+area.h-h/2);put(o,X-w/2,Y-h/2,w,h,(r()-.5)*11);if(o.e&&!o.e.sh)o.e.sh=.45});
    const small=vis.slice().sort((a,b)=>b.w*b.h-a.w*a.h),ids=new Set(vis.map(e=>e.id));let q=0;const srt=[...small];p.els=p.els.map(e=>ids.has(e.id)?srt[q++]:e)}
  if(strip){const[o,x,y,w,h]=strip,k=Math.min(w/o.w,h/o.h);for(const{t,y:ty}of o.txt){scaleEl(t,k);t.x=x+t.w/2;t.y=y+ty*k+t.h/2;fitText(t)}}
  if(!(only&&only.length>1)){const big=vis.filter(isPic).sort((a,b)=>b.w*b.h-a.w*a.h),tp=pool.filter(e=>e.type==='tape');tp.forEach((t,i)=>{const e=big[i%big.length];if(!e)return;const[a,b]=rot(0,-e.h/2+(t.kind==='cinta'?0:t.h*.35),e.r);t.x=e.x+a;t.y=e.y+b;t.r=e.r+(t.kind==='cinta'?-4:0)});if(tp.length){const s=new Set(tp.map(e=>e.id));p.els=[...p.els.filter(e=>!s.has(e.id)),...tp]}}
  if(txt.length&&!(only&&only.length>1)){const t=new Set(txt.map(e=>e.id));p.els=[...p.els.filter(e=>!t.has(e.id)),...txt]}
  return true}

/* ---------- Plantillas (medidas en fracción del tablero) ---------- */
const TX=(text,x,y,w,size,o={})=>({t:'text',text,x,y,w,size,...o}),F=(x,y,w,h,o={})=>({t:'image',x,y,w,h,...o}),M=(mat,x,y,w,h,o={})=>({t:'mat',mat,x,y,w,h,...o}),K=(color,x,y,w,h,o={})=>({t:'color',color,x,y,w,h,...o}),E=(t,x,y,w,h,o={})=>({t,x,y,w,h,...o});
const TEMPLATES=[
 {n:'Interiores',bg:'#E6E8E7',els:[F(.03,.04,.4,.56),F(.445,.04,.24,.34),F(.7,.04,.27,.46),F(.445,.4,.24,.2),M('roble',.03,.63,.13,.2),M('lino',.17,.63,.13,.2),M('marmol',.31,.63,.12,.2),K('#7C8C82',.445,.63,.075,.17),K('#CDA79C',.528,.63,.075,.17),K('#41464B',.61,.63,.075,.17),F(.7,.52,.27,.28),TX('Nombre del proyecto',.03,.87,.6,.058,{font:'Josefin Sans',weight:600}),TX('Ambiente, estilo y sensación que buscas',.7,.875,.27,.02)]},
 {n:'Muestrario de materiales',bg:'#D9DCDC',els:[M('nogal',.05,.08,.3,.5),M('marmolv',.27,.16,.24,.42,{r:-2}),M('laton',.47,.1,.12,.3,{r:3}),M('boucle',.55,.2,.2,.32),M('travertino',.72,.08,.23,.44,{r:2}),M('terciopelo',.1,.5,.18,.3,{r:-3}),M('esterilla',.33,.53,.2,.32),M('azulejo',.56,.48,.17,.28,{r:-2}),M('lino',.7,.5,.2,.34,{r:1}),TX('Materiales',.05,.86,.4,.07,{font:'Josefin Sans',weight:600})]},
 {n:'Identidad de marca',bg:'#F1F2F3',els:[K('#2350A6',0,0,.34,1,{style:'plano',sh:0}),TX('Marca',.04,.07,.28,.11,{font:'Syne',weight:700,color:'#FFFFFF'}),TX('Tres palabras que la definan',.04,.86,.26,.026,{color:'#FFFFFF'}),F(.36,.03,.3,.46),F(.675,.03,.3,.28),F(.675,.335,.3,.38),F(.36,.515,.3,.2),K('#1B2440',.36,.745,.11,.22),K('#9CC6E3',.48,.745,.11,.22),K('#EE7B62',.6,.745,.11,.22),TX('Aa',.735,.72,.2,.17,{font:'Bodoni Moda',weight:400})]},
 {n:'Moda y editorial',bg:'#FFFFFF',els:[F(0,0,.42,1),F(.46,.08,.22,.44),F(.7,.08,.26,.6),F(.46,.56,.22,.36),TX('Temporada',.7,.71,.28,.085,{font:'Italiana'}),TX('Siluetas, telas y actitud. Describe aquí la historia de la colección.',.7,.83,.24,.022)]},
 {n:'Personaje e ilustración',bg:'#DDE6EC',els:[F(.36,.06,.28,.78,{mask:'arch'}),F(.04,.06,.14,.24,{mask:'circle'}),F(.2,.06,.14,.24,{mask:'circle'}),F(.04,.34,.3,.3),F(.04,.67,.3,.27),F(.66,.06,.3,.36),F(.66,.45,.145,.24),F(.815,.45,.145,.24),K('#2C67C9',.66,.73,.07,.12,{style:'circulo',sh:0}),K('#9CC6E3',.735,.73,.07,.12,{style:'circulo',sh:0}),K('#F4C3A0',.81,.73,.07,.12,{style:'circulo',sh:0}),K('#1B2440',.885,.73,.07,.12,{style:'circulo',sh:0}),TX('Nombre del personaje',.36,.875,.6,.06,{font:'Caveat',weight:700})]},
 {n:'Corcho con fotos',bg:'#B9905E',els:[M('corcho',0,0,1,1,{sh:0,lock:true}),F(.06,.08,.22,.4,{r:-4,frame:'polaroid',sh:.6}),F(.31,.06,.3,.4,{r:2,frame:'borde',sh:.6}),F(.65,.09,.21,.38,{r:5,frame:'polaroid',sh:.6}),F(.1,.54,.29,.37,{r:3,frame:'borde',sh:.6}),F(.43,.5,.22,.4,{r:-3,frame:'polaroid',sh:.6}),E('note',.7,.55,.17,.24,{text:'Ideas sueltas aquí',r:-3,size:.034}),E('tape',.155,.06,.024,.034,{kind:'chinche',color:'#C62F2F',r:0}),E('tape',.45,.04,.024,.034,{kind:'chinche',color:'#2350A6',r:0}),E('tape',.745,.075,.024,.034,{kind:'chinche',color:'#C62F2F',r:0}),E('tape',.235,.525,.024,.034,{kind:'chinche',color:'#CC9A2B',r:0}),E('tape',.53,.485,.024,.034,{kind:'chinche',color:'#2350A6',r:0}),E('tape',.775,.54,.024,.034,{kind:'chinche',color:'#C62F2F',r:0})]},
 {n:'Rejilla de nueve',bg:'#FFFFFF',els:[...Array(9)].map((_,i)=>F(.02+(i%3)*.325,.03+Math.floor(i/3)*.32,.31,.3))},
 {n:'Color protagonista',bg:'#1E4D5C',els:[F(.08,.1,.36,.8,{mask:'arch'}),F(.5,.1,.42,.36),K('#9AD3C7',.5,.5,.13,.24,{style:'plano',sh:0}),K('#F4C3A0',.645,.5,.13,.24,{style:'plano',sh:0}),K('#E8792B',.79,.5,.13,.24,{style:'plano',sh:0}),TX('Una sola idea de color',.5,.79,.44,.06,{font:'Josefin Sans',weight:400,color:'#FFFFFF'})]}
];
const TL=(style,rows,x,y,w,h,o={})=>({t:'timeline',style,items:rows.map(([d,t,q])=>({d,t,x:q,img:null})),x,y,w,h,...o});
const NEG=[['Mes 0','La idea','Qué problema viste y para quién lo resuelves'],['Mes 1','Primera prueba','Lo que ofreciste y a quién se lo mostraste'],['Mes 3','Primer cliente','Cómo llegó y qué te pidió'],['Mes 6','Marca y precios','Nombre, logo y tarifas definidas'],['Año 1','El equipo crece','A quién sumaste y para qué'],['Año 2','La meta','Dónde quieres que esté el negocio']];
TEMPLATES.push(
 {g:1,n:'Historia de un negocio',bg:'#F1F3F4',els:[TX('Historia del negocio',.04,.06,.7,.075,{font:'Syne',weight:700}),TX('De la primera idea a la meta de dos años',.04,.155,.6,.026),TL('linea',NEG,.04,.24,.92,.7)]},
 {g:1,n:'Camino con metas',bg:'#17324D',els:[TX('El camino',.04,.06,.6,.09,{font:'Josefin Sans',weight:600,color:'#FFFFFF'}),TL('camino',NEG,.04,.2,.92,.75,{ink:'#EAF1F5',colors:['#F2B84B','#F08A6B','#8FD0C4','#A9C8F0','#F4D9A8']})]},
 {g:1,n:'Etapas de un proyecto',bg:'#E3E8E6',els:[TX('Etapas del proyecto',.04,.07,.8,.075,{font:'Josefin Sans',weight:600}),TL('bloques',[['Semana 1','Visita y medidas','Levantamiento, fotos y lo que necesita el cliente'],['Semana 2','Anteproyecto','Distribución, mood board y primer presupuesto'],['Semana 4','Planos','Detalles, materiales y acabados definidos'],['Semana 6','Obra','Compras, ejecución y supervisión'],['Semana 12','Entrega','Revisión final, fotos y garantía']],.04,.22,.92,.7,{colors:['#24463C','#3F6B5C','#7C8C82','#B8965A','#6F4A33']})]},
 {g:1,n:'Línea vertical con foto',bg:'#FFFFFF',els:[F(0,0,.4,1),TX('Cómo empezó todo',.45,.06,.5,.06,{font:'Bodoni Moda',weight:600}),TL('linea',NEG.slice(0,5),.44,.19,.5,.76,{h:.76})]},
 {g:1,n:'Plan del año',bg:'#F4E9D0',els:[TX('Plan del año',.03,.05,.6,.07,{font:'Syne',weight:700}),...'Enero Febrero Marzo Abril Mayo Junio Julio Agosto Septiembre Octubre Noviembre Diciembre'.split(' ').flatMap((m,i)=>{const x=.03+(i%4)*.2375,y=.18+Math.floor(i/4)*.265,c=['#2350A6','#1E7D5A','#D9563A'][Math.floor(i/4)];return[E('shape',x,y,.2275,.25,{shape:'rect',fill:'#FFFFFF'}),E('shape',x,y,.2275,.012,{shape:'rect',fill:c}),TX(m,x+.012,y+.03,.2,.027,{weight:600,color:c}),TX('Meta del mes',x+.012,y+.08,.2,.019)]})]},
 {g:1,n:'Antes y después',bg:'#20262B',els:[F(.03,.05,.462,.76),F(.508,.05,.462,.76),TX('Antes',.03,.85,.44,.06,{font:'Josefin Sans',weight:600,color:'#FFFFFF'}),TX('Después',.508,.85,.44,.06,{font:'Josefin Sans',weight:600,color:'#FFFFFF'})]},
 {g:1,n:'Lluvia de ideas',bg:'#D5E4EA',els:[...[[.21,.24],[.5,.16],[.79,.24],[.21,.76],[.5,.84],[.79,.76]].map(([a,b])=>({t:'shape',line:[.5,.5,a,b],shape:'line',stroke:'#5E81A0',sw:4})),E('shape',.38,.36,.24,.28,{shape:'circle',fill:'#17324D'}),TX('Tema central',.4,.465,.2,.042,{align:'center',weight:600,color:'#FFFFFF'}),...[[.21,.24,'#F4E7A1','Idea'],[.5,.16,'#F6C9B8','Referencia'],[.79,.24,'#C9E3D3','Pregunta'],[.21,.76,'#CFDDF5','Recurso'],[.5,.84,'#F4E7A1','Riesgo'],[.79,.76,'#F6C9B8','Siguiente paso']].map(([a,b,c,t],i)=>E('note',a-.085,b-.11,.17,.22,{text:t,fill:c,size:.032,r:[-2,1,2,2,-1,-2][i]}))]}
);
/*TPL*/
function buildTemplate(t,W,H){return(typeof t.els==='function'?t.els(W,H):t.els).flat(9).filter(Boolean).map((d,i)=>{const{t:ty,x,y,w,h,size,line,...o}=d,p={...o};if(line){const[a,b,c,q]=line,dx=(c-a)*W,dy=(q-b)*H,e=mk('shape',p);place(e,0,0,Math.hypot(dx,dy),8,Math.atan2(dy,dx)*180/Math.PI);e.x=(a+c)/2*W;e.y=(b+q)/2*H;return e}if(size)p.size=size*Math.min(H,W*1.05);if(ty==='mat'){p.tint=o.tint||MATS[o.mat].c;p.seed=11+i*7}const e=mk(ty,p);place(e,x*W,y*H,w*W,(h||.1)*H,o.r||0);if(e.type==='text'){MC.font=fontOf(e);const m=Math.max(...e.text.split(/\s/).map(q=>MC.measureText(q).width));if(m>e.w*.98)e.size*=e.w*.96/m}if((e.type==='color'&&e.style==='circulo')||e.type==='tape'||(e.mask==='circle')){const d=Math.min(e.w,e.h);if(e.kind!=='cinta'){e.w=e.h=d}}fitText(e);return e})}

/* Tablero de ejemplo */
function demoPage(){const p=newPage('Dormitorio verde');const a=(t,x,y,w,h,o={})=>{const e=mk(t,o);place(e,x,y,w,h,o.r||0);fitText(e);p.els.push(e);return e};
  a('mat',70,70,560,770,{mat:'luz',tint:'#C7A89C',seed:4,sh:0,name:'Muro con luz'});
  a('mat',560,150,390,470,{mat:'marmolv',tint:'#24463C',seed:12,sh:.6});
  a('mat',900,70,330,330,{mat:'lino',tint:'#C9C6BC',seed:5,sh:.4});
  a('mat',1180,250,300,430,{mat:'nogal',tint:'#6F4A33',seed:21,sh:.55});
  a('mat',820,470,300,300,{mat:'esterilla',tint:'#CFAE7E',seed:9,sh:.5,mask:'circle'});
  a('mat',1040,610,230,230,{mat:'boucle',tint:'#E4E0D8',seed:3,sh:.55,r:-4});
  a('mat',1395,120,72,300,{mat:'laton',tint:'#B8965A',seed:6,sh:.5,r:7});
  a('mat',1330,600,220,260,{mat:'terciopelo',tint:'#8A3F4B',seed:15,sh:.5,r:3});
  a('color',300,640,150,196,{color:'#24463C',label:'Verde mármol',r:-5});a('color',430,668,150,196,{color:'#CDA79C',label:'Rosa estuco',r:2});a('color',560,646,150,196,{color:'#6F4A33',label:'Nogal',r:6});
  a('tape',885,130,130,38,{color:'#E7DFC4',r:-32});a('tape',1110,598,112,34,{color:'#B9CBC2',r:-6,seed:8});
  a('text',70,905,900,130,{text:'Dormitorio verde',font:'Josefin Sans',weight:600,size:112,lh:1,ls:-2,color:'#1C332C'});
  a('text',74,1040,760,60,{text:'Calma, piedra y madera oscura con luz de tarde. El verde manda, el latón acompaña.',size:25,lh:1.4,color:'#46544F'});
  a('palette',1000,960,614,120,{colors:['#1C332C','#24463C','#6F4A33','#B8965A','#CDA79C','#E4E0D8']});
  a('note',1440,865,1,1,{});p.els.pop();return p}
