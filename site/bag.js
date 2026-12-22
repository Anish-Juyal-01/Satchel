// One sheet of paper that folds into a satchel. Needs THREE. Everything here is plain math on one flat sheet:
// it is split along its creases, and each piece is turned through the hinges it depends on, innermost first.
{
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t,ease=t=>{t=clamp(t);return t*t*(3-2*t)};
const W=.98,D=.44,A=1.2,L=.86,TOP=D+.05,WING=D-.03;           // half width, depth, height, flap, lid depth, side wings
const yB=-A/2,yF=yB-D,yT=A/2,yL=yT+TOP,END=yL+L;              // creases: bottom, front, top, flap; end of the flap
const ROWS={front:[yF-A,yF],bottom:[yF,yB],back:[yB,yT],top:[yT,yL],flap:[yL,END]};
// rows it applies to, point, point on the crease, a point on the side that moves, degrees towards you, turn it folds in
const FOLDS=[
 ['front bottom top flap',[-W,0],[-W,1],[-9,0],180,0],['front bottom top flap',[W,0],[W,1],[9,0],180,0],
 ['flap',[-W,END-.34],[-W+.34,END],[-W,END],180,1],['flap',[W,END-.34],[W-.34,END],[W,END],180,1],
 ['back',[-W,0],[-W,1],[-9,0],88,2],['back',[W,0],[W,1],[9,0],88,2],
 ['front',[0,yF],[1,yF],[0,-9],89,2],['front bottom',[0,yB],[1,yB],[0,-9],90,3],
 ['flap',[0,yL],[1,yL],[0,9],88,3],['top flap',[0,yT],[1,yT],[0,9],90,4]];
const TURNS=5,LID=9,FLAP=8;
const cut=(poly,a,n)=>{const P=[],Q=[],d=poly.map(p=>(p[0]-a[0])*n[0]+(p[1]-a[1])*n[1]);
  poly.forEach((p,i)=>{const j=(i+1)%poly.length,q=poly[j];if(d[i]>=-1e-6)P.push(p);if(d[i]<=1e-6)Q.push(p);if(d[i]*d[j]<-1e-10){const t=d[i]/(d[i]-d[j]),x=p.map((v,k)=>mix(v,q[k],t));P.push(x);Q.push(x)}});
  const ok=P=>P.length>2&&Math.abs(P.reduce((s,p,i)=>{const q=P[(i+1)%P.length];return s+p[0]*q[1]-q[0]*p[1]},0))>1e-4;return[ok(P)?P:null,ok(Q)?Q:null]};
let faces=Object.entries(ROWS).map(([row,[a,b]])=>({row,z:0,on:[],p:[[-W-WING,a],[W+WING,a],[W+WING,b],[-W-WING,b]].map(p=>[...p,...p])})); // each corner: folded place, place on the flat sheet
const HINGE=FOLDS.map(([rows,a,b,s,deg,turn],i)=>{
  const l=Math.hypot(b[0]-a[0],b[1]-a[1]);let n=[-(b[1]-a[1])/l,(b[0]-a[0])/l];if((s[0]-a[0])*n[0]+(s[1]-a[1])*n[1]<0)n=n.map(v=>-v);
  const mv=[],stay=[];for(const f of faces){if(!rows.split(' ').includes(f.row)){stay.push(f);continue}const[P,Q]=cut(f.p,a,n);if(P)mv.push({...f,p:P,on:[...f.on,i]});if(Q)stay.push({...f,p:Q})}
  let h=0;if(deg===180){h=(Math.max(...mv.map(f=>f.z))+Math.max(...stay.map(f=>f.z))+.008)/2; // the hinge sits just above the pile, so layers never share a plane
    for(const f of mv){f.z=2*h-f.z;f.p=f.p.map(p=>{const d=(p[0]-a[0])*n[0]+(p[1]-a[1])*n[1];return[p[0]-2*d*n[0],p[1]-2*d*n[1],p[2],p[3]]})}}
  faces=[...stay,...mv];return{a,n,h,ang:deg*Math.PI/180,turn}});
const turn=(p,on,ang)=>{let[x,y,z]=p;for(const k of on){const h=HINGE[k],s=(x-h.a[0])*h.n[0]+(y-h.a[1])*h.n[1],w=z-h.h,c=Math.cos(ang[k]),q=Math.sin(ang[k]),d=s*c-w*q-s;x+=d*h.n[0];y+=d*h.n[1];z=s*q+w*c+h.h}return[x,y,z]};

window.makeBag=(T,colors)=>{
  const group=new T.Group(),mesh=(n,mats)=>{const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(new Float32Array(n*3),3));
    for(const m of mats){const o=new T.Mesh(g,m);o.castShadow=o.receiveShadow=true;o.frustumCulled=false;group.add(o)}return g};
  const mat=(color,side)=>new T.MeshLambertMaterial({color,side,shadowSide:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:1,polygonOffsetUnits:1});
  const inside=mat(colors.inside,T.FrontSide),outside=mat(colors.outside,T.BackSide);
  const paper=mesh(faces.reduce((n,f)=>n+(f.p.length-2)*3,0),[inside,outside]);
  const lines=new T.BufferGeometry();lines.setAttribute('position',new T.BufferAttribute(new Float32Array(faces.reduce((n,f)=>n+f.p.length*2,0)*3),3));
  const ink=new T.LineSegments(lines,new T.LineBasicMaterial({color:0x2a1020,transparent:true,opacity:.16}));ink.frustumCulled=false;group.add(ink);
  // Straps, buckles and handle are paper strips that grow out once the fold is nearly done.
  const N=18,strap=mesh((2*2+N*2)*3,[mat(colors.strap,T.DoubleSide)]),buckle=mesh(2*4*2*3,[mat(colors.buckle,T.DoubleSide)]);
  const quad=(out,a,b,c,d)=>out.push(a,b,c,a,c,d);
  const fill=(g,pts)=>{const P=g.attributes.position;pts.forEach((p,i)=>P.setXYZ(i,...p));P.needsUpdate=true;g.computeVertexNormals()};
  const extras=group.children.slice(3);
  return{group,lines(o){ink.material.opacity=.16*clamp(o)},outside,inside,height:END-(yF-A),middle:(END+yF-A)/2,mouth:yT,depth:D,
    // fold: 0 flat sheet, 1 satchel. open: 0 closed, 1 lid thrown back. trim: how far the straps have grown.
    set(fold,open,trim){
      const ang=HINGE.map(h=>h.ang*mix(ease(fold*(TURNS*.72+.28)-h.turn*.72),1,Math.max(0,fold-1)));
      if(fold>1)for(const k of[LID,FLAP])ang[k]*=1-(fold-1); // overshoot: the lid lifts a touch, then settles
      ang[LID]=mix(ang[LID],-.5,open);ang[FLAP]=mix(ang[FLAP],.35,open);
      const P=[],E=[];for(const f of faces){const v=f.p.map(p=>turn([p[2],p[3],0],f.on,ang));for(let k=1;k<v.length-1;k++)P.push(v[0],v[k],v[k+1]);v.forEach((a,k)=>E.push(a,v[(k+1)%v.length]))}
      fill(paper,P);E.forEach((p,i)=>lines.attributes.position.setXYZ(i,...p));lines.attributes.position.needsUpdate=true;
      const S=[],B=[],on=[FLAP,LID],g=Math.max(.001,trim);extras.forEach(o=>o.visible=trim>.01);
      for(const x of[-.5,.5]){const w=.085,y0=yL+.02,y1=y0+(L+.13)*g,z=-.014,q=(x,y,z)=>turn([x,y,z],on,ang);quad(S,q(x-w,y0,z),q(x+w,y0,z),q(x+w,y1,z),q(x-w,y1,z));
        const c=y0+(L-.16)*g,o=.15*g,t=.045*g,zz=-.03;for(const[a,b,e,f]of[[-o,-o,o,-o+t],[-o,o-t,o,o],[-o,-o,-o+t,o],[o-t,-o,o,o]])quad(B,q(x+a,c+b,zz),q(x+e,c+b,zz),q(x+e,c+f,zz),q(x+a,c+f,zz))}
      const arc=t=>{const a=Math.PI*t;return[-.36*Math.cos(a),.34*Math.pow(Math.sin(a),.6)*g]};
      for(let i=0;i<N;i++){const a=arc(i/N),b=arc((i+1)/N),y=yT+TOP/2,w=.075,q=(p,s)=>turn([p[0],y+s*w,-p[1]-.004],[LID],ang);quad(S,q(a,-1),q(a,1),q(b,1),q(b,-1))}
      fill(strap,S);fill(buckle,B);
    }};
};
}
