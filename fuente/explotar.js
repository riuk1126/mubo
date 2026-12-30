/* ---------- Explotar: una pieza armada se vuelve muchas piezas sueltas, en el mismo sitio y con el mismo aspecto ---------- */
const PARTIBLE=e=>!e.lock&&(e.type==='timeline'||e.type==='palette'||(e.type==='color'&&e.style==='ficha')||(e.type==='note'&&!e.chk)||!!e.g);
function partes(e){const R=[],put=(t,o,cx,cy,w,h,r=0)=>{const q=mk(t,o),[a,b]=rot(cx,cy,e.r);q.x=e.x+a;q.y=e.y+b;q.w=Math.max(2,w);q.h=Math.max(2,h);q.r=((e.r+r+540)%360)-180;q.o=clamp((q.o??1)*e.o,.05,1);q.blend=e.blend;R.push(q);return q},
  caja=(o,x,y,w,h)=>put('shape',{shape:'rect',...o},x+w/2,y+h/2,w,h),raya=(x1,y1,x2,y2,c,sw,o={})=>put('shape',{shape:'line',stroke:c,sw,...o},(x1+x2)/2,(y1+y2)/2,Math.hypot(x2-x1,y2-y1),8,Math.atan2(y2-y1,x2-x1)*180/Math.PI),
  curva=(P,o)=>{const X=P.map(p=>p[0]),Y=P.map(p=>p[1]),a=Math.min(...X),b=Math.min(...Y),w=Math.max(2,Math.max(...X)-a),h=Math.max(2,Math.max(...Y)-b);return put('ink',{...o,pts:P.flatMap(([x,y])=>[Math.round((x-a)/w*1e4),Math.round((y-b)/h*1e4),50])},a+w/2,b+h/2,w,h)},
  txt=(f,o={})=>put('text',{text:f.text,font:f.font,size:f.size,weight:f.weight,lh:f.lh,ls:f.ls||0,align:f.align||'left',color:f.color,...o},f.x+f.w/2,f.y+f.h/2,f.w,f.h);
  if(e.type==='timeline'){const o=tlLayout(e),{F,P,N,s}=o,w=e.w,h=e.h,X=-w/2,Y=-h/2;
    if(e.fondo&&e.fondo!=='none'){const m=s*2;caja({fill:e.fondo,rad:Math.min(100,s*2.4/Math.min(w+2*m,h+2*m)*100),name:'Fondo'},X-m,Y-m,w+2*m,h+2*m)}
    if(o.ver)raya(o.ax,Y,o.ax,-Y,e.ink,s*.16,{o:.35,name:'Línea'});
    else if(e.style!=='bloques'){N.forEach(q=>raya(q.x,q.y,q.x,q.sy,q.c,s*.14,{name:'Guía'}));
      if(o.am&&N.length){const V=[[X,N[0].y]],B=(p,q,r,t)=>{for(let i=1;i<=22;i++){const u=i/22,v=1-u;V.push([0,1].map(k=>v*v*v*p[k]+3*v*v*u*q[k]+3*v*u*u*r[k]+u*u*u*t[k]))}};V.push([N[0].x,N[0].y]);for(let i=1;i<N.length;i++){const a=N[i-1],b=N[i],m=(a.x+b.x)/2;B([a.x,a.y],[m,a.y],[m,b.y],[b.x,b.y])}const l=N.at(-1);B([l.x,l.y],[l.x+w*.05,l.y],[l.x+w*.05,0],[-X-s,0]);
        curva(V,{color:e.ink,sw:s*2.1,o:.9,name:'Camino'});curva(V,{color:lum(e.ink)>.5?'#33414D':'#FFFFFF',sw:s*.14,dash:s*.7,name:'Línea punteada'})}
      else raya(X,0,-X,0,e.ink,s*.18,{shape:'arrow',name:'Línea'})}
    N.forEach((q,i)=>{if(q.chev)caja({shape:i?'etapa':'etapa1',fill:q.c,name:'Etapa '+(i+1)},q.x,q.y,q.w,q.h);else caja({shape:'circle',fill:q.c,name:'Punto '+(i+1),...(o.am?{stroke:'#FFFFFF',sw:s*.2}:{})},q.x-q.r,q.y-q.r,q.r*2,q.r*2)});
    P.forEach(p=>put('image',{asset:e.items[p.i].img},p.x+p.w/2,p.y+p.h/2,p.w,p.h));F.forEach(f=>txt({...f,text:f.text||TLK[f.k]}))}
  else if(e.type==='palette'){const n=e.colors.length||1,H=e.w>=e.h;e.colors.forEach((c,i)=>{const w=H?e.w/n:e.w,h=H?e.h:e.h/n,a=H?-e.w/2+i*w:-e.w/2,b=H?-e.h/2:-e.h/2+i*h;put('color',{color:c,style:'plano',sh:0},a+w/2,b+h/2,w,h);if(e.hex){const s=Math.min(w*.13,h*.24,22);txt({text:c.toUpperCase(),font:'Hanken Grotesk',size:s,weight:500,lh:1.2,color:lum(c)>.58?'#141A1E':'#FFFFFF',x:a+s*.8,y:b+h-s*1.9,w:w-s,h:s*1.2})}})}
  else if(e.type==='color'){const w=e.w,h=e.h,X=-w/2,Y=-h/2,l=Math.min(h*.32,w*.34),f=Math.min(l*.27,w*.098);const b=caja({fill:'#FCFCFB',name:'Ficha'},X,Y,w,h);b.sh=e.sh;put('color',{color:e.color,style:'plano',sh:0},0,Y+(h-l)/2,w,h-l);txt({text:e.label||colorName(e.color),font:'Hanken Grotesk',size:f,weight:600,lh:1.2,color:'#20262B',x:X+w*.075,y:Y+h-l*.82,w:w*.87,h:f*1.2});txt({text:e.color.toUpperCase(),font:'Hanken Grotesk',size:f*.9,weight:400,lh:1.2,color:'#5C666E',x:X+w*.075,y:Y+h-l*.45,w:w*.87,h:f*1.1})}
  else if(e.type==='note'){const p=pad(e),L=lines(e).length*e.size*e.lh;caja({fill:e.fill,name:'Papel'},-e.w/2,-e.h/2,e.w,e.h);txt({...e,x:-e.w/2+p,y:-e.h/2+p,w:e.w-2*p,h:L},{italic:e.italic,caps:e.caps})}
  return R}
function explotar(){endText();const L=selected().filter(PARTIBLE);if(!L.length)return toast('Esta pieza ya está suelta. Puedes cambiarla directamente.');const gr=new Set(L.map(e=>e.g).filter(Boolean)),A2=[];let n=0;
  for(const e of els()){const mio=L.includes(e),P=mio&&(!e.g||L.length===1)&&e.type!=='ink'?partes(e):[];if(P.length){A2.push(...P);n+=P.length}else{if(mio||gr.has(e.g))e.g=null;A2.push(e)}}
  page().els=A2;S.sel.clear();S.crop=null;side=null;petDo('asombro');commit();refreshSel();toast(n?`Listo: ${n} piezas sueltas. Toca una para cambiarla; doble toque en un texto para escribir.`:'Listo: cada pieza quedó suelta.','Deshacer',act.undo)}
act.explotar=explotar;
