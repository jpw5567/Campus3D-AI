// World frame in metres, right-handed. Heading 0 = east, pi/2 = south.
const data=await survey()
const T=THREE,$=s=>document.getElementById(s),{PI:pi,sin,cos,abs,sqrt,floor,ceil,round,min,max,hypot,atan2}=Math,tau=2*pi
const mix=(a,b,t)=>a+(b-a)*t, clamp=(v,a,b)=>max(a,min(b,v)),vec=(...args)=>new T.Vector3(...args)
let seed=1982
const rand=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296),pick=a=>a[floor(rand()*a.length)]
const scene=new T.Scene(),camera=new T.PerspectiveCamera(67,1,.09,2450),renderer=new T.WebGLRenderer({canvas:$('view'),antialias:false,powerPreference:'default'})
renderer.outputColorSpace=T.SRGBColorSpace
renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap;renderer.shadowMap.autoUpdate=false
let renderScale=1
function resize(){
 const scale=Math.min(window.devicePixelRatio||1,1230/innerWidth,870/innerHeight)*renderScale
 renderer.setSize(round(innerWidth*scale),round(innerHeight*scale),false);camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix()
}
window.addEventListener('resize',resize);resize()
const hem=new T.HemisphereLight(0xfffaf3,0xcebca1,1.16),sun=new T.DirectionalLight(0xffedd2,1.69)
sun.castShadow=true;sun.shadow.mapSize.set(1536,1536)
Object.assign(sun.shadow.camera,{left:-75,right:75,top:75,bottom:-75,near:2,far:430})
sun.shadow.bias=-.00038;sun.shadow.normalBias=.043;sun.shadow.camera.updateProjectionMatrix()
scene.add(hem,sun,sun.target)
const pigment={},rgb=c=>pigment[c]||(pigment[c]=new T.Color('#'+c))
const dem=data.dem,baseY=356
// The same triangle diagonal is shared by the DEM, collision and pavement.
function terrain(x,z){
 let a=clamp((x+2268)/9,0,503.99999),b=clamp((z+2070)/9,0,421.99999)
 const i=floor(a),j=floor(b);a-=i;b-=j
 return (1-max(a,b))*dem[j][i]+min(a,b)*dem[j+1][i+1]+(a>b?(a-b)*dem[j][i+1]:(b-a)*dem[j+1][i])-baseY
}
const mat={},repeats={},meshes=[],batches=new Map()
function material(id,tex=null,scale=1,opts={}){
 if(tex){tex.wrapS=tex.wrapT=T.RepeatWrapping;tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=2}
 repeats[id]=scale
 mat[id]=new T.MeshLambertMaterial({side:T.DoubleSide,vertexColors:true,map:tex,...opts})
}
function paint(id,metres,size,make,opts){
 const c=document.createElement('canvas');c.width=c.height=size;make(c.getContext('2d'),size,c)
 material(id,new T.CanvasTexture(c),metres,opts)
}
function textureBank(){
 material('plain');material('glass',null,1,{emissive:0x192d39});material('light',null,1,{emissive:0xffcd72})
 const lines=(g,n,w,h,c,offset=0)=>{
  g.fillStyle=c
  for(let y=0;y<n;y+=h){g.fillRect(0,y,n,1);for(let x=(y/h%2)*offset;x<n;x+=w)g.fillRect(x,y,1,h)}
 }
 function specks(g,n,count,a=4,opacity=.085){
  for(let i=0;i<count;i++){g.globalAlpha=rand()*opacity;g.fillStyle=rand()<.55?'#554533':'#fff';g.fillRect(rand()*n,rand()*n,rand()*a+.6,rand()*a+.6)}
  g.globalAlpha=1
 }
 for(const [id,scale] of Object.entries({grass:8,asphalt:6,concrete:3.8,stone:3.2,brick:2.8,wood:3,roof:4,leaf:4,grit:5})){
  paint(id,scale,256,(g,n)=>{
   g.fillStyle='#f5f3ee';g.fillRect(0,0,n,n)
   specks(g,n,520,24,id==='grass'?.11:.05);specks(g,n,26000,1.9,id==='grass'?.26:.13)
   if(id==='grass'){
    for(let j=0;j<3900;j++){let x=rand()*256,y=rand()*256;g.fillStyle=pick(['#80845457','#ffffef90','#55522238']);g.fillRect(x,y,1,1+rand()*4)}
   }
   if(id==='stone')lines(g,n,64,32,'#a5a291',32)
   if(id==='brick')lines(g,n,32,16,'#b4ac9d',16)
   if(id==='roof')lines(g,n,32,64,'#a4a1a4')
   if(id==='wood')lines(g,n,16,256,'#a4988a')
   if(id==='concrete')lines(g,n,128,128,'#aba697')
   if(id==='leaf')specks(g,n,2000,10,.23)
  })
 }
 for(const [id,base,frame,type]of [['red','#ac614d','#f2dec2',0],['buff','#dcc4a0','#ede6d8',1],['modern','#c3c3b7','#344553',2],['town','#a6755d','#fff0d2',3],['labs','#a25944','#f1e6d8',4],['stack','#b4aca1','#7c7e77',5],['blueglass','#abb3b9','#6d7b83',2]]){
  paint(id,3.85,512,(g,n)=>{
   g.fillStyle=base;g.fillRect(0,0,n,n)
   if(type===0||type===3||type===4)lines(g,n,16,8,'#efd6c344',8)
   if(type===1)lines(g,n,64,32,'#87766070',32)
   for(let i=0;i<2;i++)for(let j=0;j<2;j++){
    const w=[104,123,244,91,184,242][type],h=[150,162,147,145,139,109][type],x=256*i+(256-w)/2,y=256*j+(256-h)*.48
    g.fillStyle='#291d2140';g.fillRect(x-5,y-6,w+16,h+25)
    g.fillStyle=frame;g.fillRect(x-6,y-5,w+12,h+13)
    const gl=g.createLinearGradient(x,y,x,y+h)
    gl.addColorStop(0,'#213041');gl.addColorStop(.2,pick(['#78939d','#5c707d','#58727e']));gl.addColorStop(.7,'#344859');gl.addColorStop(1,'#263443')
    g.fillStyle=type===5?'#3d4343':gl;g.fillRect(x,y,w,h)
    if((i+j)%3===0&&type!==5){g.fillStyle='#cebda378';g.fillRect(x,y,w,h*.38)}
    g.fillStyle=frame;g.fillRect(x-10,y+h+5,w+20,8)
    if(type!==5){for(let s=1;s<(w>151?4:2);s++)g.fillRect(x+w*s/(w>151?4:2),y,4,h);g.fillRect(x,y+h*.51,w,5)}
    g.fillStyle='#271d163d';g.fillRect(0,j*256,256,5)
   }
   specks(g,n,3700,3,.08)
  })
 }
}
let ox=0,oy=0,oz=0,C=1,S=0,section='Central campus',lod=0
function frame(x=0,y=0,z=0,a=0){ox=x;oy=y;oz=z;C=cos(a);S=sin(a)}
function world(x,y,z){return [ox+x*C-z*S,oy+y,oz+x*S+z*C]}
function bucket(k,x,z){
 const cell=lod===1?81:lod===2?144:216
 const id=k+'|'+floor(x/cell)+'|'+floor(z/cell)+'|'+lod+'|'+section
 let b=batches.get(id)
 if(!b){b={p:[],c:[],uv:[],ix:[],k,section,lod};batches.set(id,b)}
 if(b.p.length>152000){makeMesh(b);batches.delete(id);return bucket(k,x,z)}
 return b
}
function makeMesh(b){
 if(!b.p.length)return
 const g=new T.BufferGeometry()
 g.setAttribute('position',new T.Float32BufferAttribute(b.p,3));g.setAttribute('color',new T.Float32BufferAttribute(b.c,3));g.setAttribute('uv',new T.Float32BufferAttribute(b.uv,2))
 g.setIndex(b.ix);g.computeVertexNormals();g.computeBoundingSphere()
 const m=new T.Mesh(g,mat[b.k]||mat.plain)
 m.name=b.section;m.userData={kind:b.k,level:b.lod};m.castShadow=b.section!=='Ground'&&b.section!=='Pavement'&&b.k!=='shadow';m.receiveShadow=true;m.matrixAutoUpdate=false
 meshes.push(m);scene.add(m)
}
function flush(){for(let b of batches.values())makeMesh(b);batches.clear()}
function vert(b,p,v,u,t){
 b.p.push(p[0],p[1],p[2]);b.uv.push(u,t);b.c.push(v.r,v.g,v.b)
}
function face(a,b,c,d,col,k='plain',uv){
 const q=bucket(k,a[0],a[2]),i=q.p.length/3,v=rgb(col)
 const sc=repeats[k]||1,e=d||c
 const [s,t,u,w]=uv||[0,0,mat[k]?.map?hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])/sc:1,mat[k]?.map?hypot(a[0]-e[0],a[1]-e[1],a[2]-e[2])/sc:1]
 vert(q,a,v,s,t);vert(q,b,v,u,t);vert(q,c,v,u,w);q.ix.push(i,i+1,i+2)
 if(d){vert(q,d,v,s,w);q.ix.push(i,i+2,i+3)}
}
function tri(a,b,c,col,k){face(world(...a),world(...b),world(...c),null,col,k)}
function quad(a,b,c,d,col,k){face(world(...a),world(...b),world(...c),world(...d),col,k)}
function box(x,y,z,w,h,d,col,k='plain',angle=0){
 const ax=cos(angle)*w/2,az=sin(angle)*w/2,bx=-sin(angle)*d/2,bz=cos(angle)*d/2
 const ring=dy=>[world(x-ax-bx,y+dy,z-az-bz),world(x+ax-bx,y+dy,z+az-bz),world(x+ax+bx,y+dy,z+az+bz),world(x-ax+bx,y+dy,z-az+bz)]
 const a=ring(-h/2),b=ring(h/2)
 for(let i=0;i<4;i++){const j=(i+1)%4;face(a[j],a[i],b[i],b[j],col,k)}
 face(...a,col,k);face(b[3],b[2],b[1],b[0],col,k)
}
function cyl(x,y,z,r,h,col,n=12,top=r,k='plain'){
 const mid=world(x,y+h/2,z),low=world(x,y-h/2,z)
 let last=world(x+r,y-h/2,z),high=world(x+top,y+h/2,z)
 for(let j=1;j<=n;j++){
  let a=j*tau/n,b=world(x+cos(a)*r,y-h/2,z+sin(a)*r),t=world(x+cos(a)*top,y+h/2,z+sin(a)*top)
  face(b,last,high,t,col,k);face(t,high,mid,null,col,k);if(r>.28)face(last,b,low,null,col,k)
  last=b;high=t
 }
}
function rod(a,b,r,col,n=7){
 let A=vec(...a),B=vec(...b),v=B.clone().sub(A).normalize(),u=vec(0,1,0)
 if(abs(v.y)>.98)u.set(1,0,0)
 u.cross(v).normalize();const w=v.clone().cross(u)
 const point=(p,t)=>p.clone().addScaledVector(u,r*cos(t)).addScaledVector(w,r*sin(t)).toArray()
 for(let j=0;j<n;j++){let f=tau*j/n,g=tau*(j+1)/n;quad(point(A,f),point(A,g),point(B,g),point(B,f),col)}
}
function oval(x,y,z,a,h,b,c,segments=7,rings=4,k='plain'){
 const pt=(i,j)=>{const f=pi*(i/rings-.5),t=tau*j/segments
 return [x+cos(f)*cos(t)*a,y+sin(f)*h,z+cos(f)*sin(t)*b]}
 for(let i=0;i<rings;i++)for(let j=0;j<segments;j++)quad(pt(i,j+1),pt(i,j),pt(i+1,j),pt(i+1,j+1),c,k)
}
function tessellate(r){
 const loops=r.map(loop=>{const a=[];for(let i=0;i<loop.length;i+=2)a.push(new T.Vector2(loop[i],loop[i+1]));return a})
 const tri=T.ShapeUtils.triangulateShape(loops[0],loops.slice(1));return [loops.flat(),tri]
}
function flat(r,y,c,k='roof'){
 const [points,index]=tessellate(r);if(!index.length)return
 const p=points[0],b=bucket(k,p.x,p.y),i=b.p.length/3,v=rgb(c)
 for(const p of points)vert(b,[p.x,y,p.y],v,p.x/4,-p.y/4)
 for(const [a,u,t]of index)b.ix.push(a+i,t+i,u+i)
}
