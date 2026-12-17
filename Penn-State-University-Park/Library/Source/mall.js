// Local building frames share the Old Main elevation datum. Walkable surfaces
// are generated from the actual mesh in each frame instead of a terrain ramp.
const additions=data.additions,bo=additions[0],leafNodes=[],boDoor={open:false,t:0}
for(const b of additions){
 b.bins=new Map();b.light=vec(b.x,10,b.z);b.c=cos(b.a);b.s=sin(b.a)
 b.pt=(x,y)=>[b.x+b.c*x-b.s*y,b.z+b.s*x+b.c*y]
 b.local=(x,z)=>relative(x,z,b.x,b.z,b.a)
}
bo.shots=[
 ['botany','Old Botany',.35,24.8,0,0,4.7,10.49,40],
 ['bosteps','Steps',-3.16,11.54,0,-.33,5,6.74,59],
 ['bolamp','Lantern',1.466,7.01,7.41,-.04,5.128,7.825,60],
 ['boarch','Arch',16.29,2.88,6.86,7.8,0,8.755,62],
 ['borear','Garden',1.3,-14.08,6.63,0,-4.91,9.33,68],
 ['boside','Side door',-16.35,-8.2,6.48,-8,-1.3,7.741,62],
 ['bohall','1952 hall',.91,2.02,0,-3.81,3,6.313,84],
 ['boroof','Dormers',-6.45,12.52,18.58,0,1.4,14.552,47],
 ['boall','The Mall',-55,47,72,0,0,6,58]
]
bo.rails=[-1.01,1.22].map(x=>[x,5.51,5.948,x,6.94,5.308])
bo.solids=[[0,-1.773,16.46,6.664,-15,12.4],[-7.964,3.308,.547,3.56,-15,12.4],
 [4.836,3.308,6.788,3.56,-15,12.4],[-4.439,4.876,7.629,.507,-15,12.4],[4.439,4.876,7.629,.507,-15,12.4],
 [0,0,16,9.68,8.52,12.39],[-6.18,3,2.848,3.27,-10,8.64]]
for(let i=0;i<6;i++)bo.solids.push([0,0,16-1.76*i,9.66-1.52*i,12.36+i*.78,13.16+i*.78])
function mallInterior(x,z){
 for(const m of additions){
  if(m.n<90||abs(x-m.x)>m.r||abs(z-m.z)>m.r)continue
  const [u,v]=m.local(x,z)
  if(m.solids.some(([a,b,w,d,lo,hi])=>hi-lo>5&&w>2&&d>(m.n>=100?.36:2)&&abs(u-a)<w*.5+.09&&abs(v-b)<d*.5+.09))return true
 }
 return false
}
function newLight(pos){
 if(scActive>=18)return siteAt(scActive).light
 if(room||activeShot)return
 let near,l=55
 for(const e of additions){
   const d=hypot(pos.x-e.x,pos.z-e.z)
   if(d<l&&d<min(hypot(pos.x-schX,pos.z-schZ),hypot(pos.x-caX,pos.z-caZ),hypot(pos.x-oldX,pos.z-oldZ))){l=d;near=e.light}
 }
 return near
}
function siteAt(i){return additions[floor((i-18)/9)]}
function mallRail(b,u,v,r=.144){
 for(const [x,y,h,X,Y,H] of b.rails){
   const dx=X-x,dy=Y-y,L=dx*dx+dy*dy
   if(L<.0005)continue
   const t=clamp(((u-x)*dx+(v-y)*dy)/L,0,1),a=x+dx*t,c=y+dy*t
   if((a-u)**2+(c-v)**2<r*r)return {h:mix(h,H,t),a,b:c,dx,dy,L,name:b.label+' rail'}
 }
}
function mallFloor(x,z,h,feet){
 for(const b of additions){
  if(abs(x-b.x)>b.r+10||abs(z-b.z)>b.r+10)continue
  const [u,v]=b.local(x,z)
  if(b===bo&&u> -7.65&&u<1.42&&v>1.45&&v<5.116&&(v<4.8||abs(u)<.67))return oldBase+5.05
  const f=surfaceTop(b.bins,u,v),rail=mallRail(b,u,v)
  if(Number.isFinite(f))h=max(h,oldBase+f)
  if(rail)h=max(h,oldBase+rail.h)
 }
 return h
}
function mallMove(dx,dz){
 if(room)return false
 let b,dist=1e3
 for(const e of additions){
  const d=hypot(p.x-e.x,p.z-e.z)
  if(d<dist&&d<e.r&&d<min(hypot(p.x-schX,p.z-schZ),hypot(p.x-caX,p.z-caZ),hypot(p.x-oldX,p.z-oldZ))){dist=d;b=e}
 }
 if(!b)return false
 const [u,v]=b.local(p.x,p.z),i=dx*b.c+dz*b.s,j=dz*b.c-dx*b.s
 function go(a,c){
  if(abs(a)+abs(c)<1e-7)return false
  const [x,z]=b.pt(u+a,v+c)
  if(collision(x,z,p.y,mode==='kart'?.8:.14)||groundAt(x,z,p.y)>p.y+(p.grounded?.315:.18))return false
  p.x=x;p.z=z;return true
 }
 const rail=mallRail(b,u,v)
 if(rail&&p.grounded&&abs(p.y-oldBase-rail.h)<.035){
  const {dx,dy,L,a,b:c}=rail,k=(dx*i+dy*j)/L
  if(abs(dx*j-dy*i)<abs(k*L)*.33&&go(a-u+dx*k,c-v+dy*k))return true
 }
 if(!go(i,j)&&!go(0,j))go(i,0)
 return true
}
function mallBlock(x,z,y,r){
 for(const b of additions){
  if(abs(x-b.x)>b.r+10||abs(z-b.z)>b.r+10)continue
  const [u,v]=b.local(x,z)
  if(b===bo&&abs(u)<.65+r&&abs(v-4.84)<.052+r&&boDoor.t<.85)return {name:'Old Botany doors'}
  const bar=mallRail(b,u,v,r>.7?r+.045:.138)
  if(bar&&y+.16<oldBase+bar.h&&y>oldBase+bar.h-1.9)return bar
 }
}
function boNear(){
 const [u,v]=bo.local(p.x,p.z)
 return !room&&mode==='walk'&&abs(u)<1.27&&abs(v-4.84)<2.76&&abs(p.y-oldBase-5.05)<1.1
}
function boToggle(){
 if(!boNear())return false
 const [u,v]=bo.local(p.x,p.z)
 if(boDoor.open&&abs(v-4.84)<.41&&abs(u)<.75)return true
 boDoor.open=!boDoor.open;hud();return true
}
function boTick(dt){
 const to=boDoor.open?1:0
 if(boDoor.t===to)return
 boDoor.t=clamp(boDoor.t+(to?1:-1)*dt*2.5,0,1)
 const a=boDoor.t*boDoor.t*(3-2*boDoor.t)
 for(const [pivot,s] of leafNodes)pivot.rotation.y=-s*a*1.53
}
function mallMaterials(matFor){
 const h=prng(1977)
 const red=fabric(512,(g,n)=>{
   g.fillStyle='#c8a792';g.fillRect(0,0,n,n)
   for(let i=0;i<23;i++)for(let j=-1;j<8;j++){
     const x=(j+i%2*.5)*64,y=i*n/23,c=h()
     g.fillStyle='rgb('+(138+c*48)+','+(55+c*29)+','+(44+c*24)+')'
     g.fillRect(x,y+.71,61.86,n/23-2.13)
     g.fillStyle='#41181055';g.fillRect(x,y+1,61,1.23)
   }
   variation(g,n,h,.095)
   for(let i=0;i<30000;i++){coat(g,h()*210,.19);g.fillRect(h()*n,h()*n,h()*2,h()*2)}
 })
 const stone=fabric(512,(g,n)=>{
   g.fillStyle='#eeeeec';g.fillRect(0,0,n,n);variation(g,n,h,.19)
   for(let i=0;i<14000;i++){
     let x=h()*n,y=h()*n,r=h()**5
     g.fillStyle=h()<.53?'#433b3261':'#ffffffd2'
     g.fillRect(x,y,2+10*r,.75+r*3)
   }
   variation(g,n,h,.091)
 })
 const planks=fabric(512,(g,n)=>{
   g.fillStyle='#ae8762';g.fillRect(0,0,n,n)
   for(let j=0;j<16;j++){
    g.fillStyle='hsl(31,38%,'+(h()*12+69)+'%)';g.fillRect(32*j+1,0,31,n)
    for(let k=0;k<60;k++){g.fillStyle=h()<.5?'#4b2b1810':'#ffeed91a';g.fillRect(32*j+h()*31,h()*n,1,h()*155)}
   }
 })
 matFor('Fieldstone',{map:stone});matFor('HandBrick',{map:stone})
 const limestone=fabric(512,(g,n)=>{
   g.fillStyle='#faf9f7';g.fillRect(0,0,n,n)
   variation(g,n,h,.037)
   for(let i=0;i<4000;i++){
     g.fillStyle=h()<.5?'#65584714':'#c1a67b20';g.fillRect(h()*n,h()*n,1+h()*5,.85)
   }
 })
 matFor('PondStone',{map:limestone})
 matFor('BotBrick',{map:red});matFor('Floor',{map:planks})
 matFor('DoorGlass',{transparent:true,opacity:.36,depthWrite:false})
 matFor('Turf',{map:stone});matFor('Shingle',{map:stone})
}
function mallSign(b,x,y,h,w,d,line,dark=false,angle=0){
 const c=document.createElement('canvas');c.width=1024;c.height=max(64,round(d*1024/w))
 const g=c.getContext('2d'),H=c.height
 g.textAlign='center';g.textBaseline='middle'
 g.font=(d>.1?'bold ':'')+round(H*.85)+'px '+(d>.1?'Georgia':'Arial')
 g.fillStyle=dark?'#e1d4b8':'#201b1e';g.fillText(line,514,H*.565,1010)
 g.fillStyle=dark?'#3f342c':'#fff9e7';g.fillText(line,512,H*.5,1010)
 const tex=new T.CanvasTexture(c);tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
 const m=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshLambertMaterial({map:tex,transparent:true,depthWrite:false}))
 m.position.set(...world(x,h,y));m.rotation.y=-b.a-angle;m.receiveShadow=true;m.name=b.label+' • '+line;scene.add(m)
}
function mallSite(){
 for(const b of additions){
  frame(b.x,oldBase,b.z,b.a)
  for(const [x,y,w,d,lo,hi] of b.solids)localSolid(x,y,w,d,oldBase+lo,oldBase+hi,b.label)
  for(const a of b.texts)mallSign(b,...a.slice(0,6),a[6]??(b.name==='sparks'),a[7]||0)
  if(b.entry?.length){
    const [x,z]=b.pt(...b.entry)
    if(b.name==='library')doors.push({x,z,t:b.a-pi/2,name:'Pattee Library',kind:'library'})
    else doors.push({x,z,t:b.a+pi/2,name:'HUB-Robeson Center',kind:'commons'})
  }
  if(b!==bo){
    // A single warm pool per front door, even when two lanterns flank the entrance.
    const key=b.lamp?.length?b.lamp:{sparks:[0,12.544,12.681],burrowes:[.2,10.47,12.201],mcallister:[0,22.16,4.82]}[b.name]
    if(key){const [a,y,h]=key,o=new T.PointLight(0xffdda9,0,7,1.82)
      o.position.set(...world(a,h,y));scene.add(o);schLights.push([o,9.7])}
    continue
  }
  mallSign(b,0,4.875,8.46,2.55,.229,'OLD BOTANY BUILDING')
  mallSign(b,-2.08,5.237,6.225,.68,.052,'Department of Asian Studies')
  mallSign(b,-2.08,5.237,6.044,.548,.039,'PENNSYLVANIA STATE UNIVERSITY')
  const light=new T.PointLight(0xffdfad,0,6.5,1.56)
  light.position.set(...world(0,7.71,5.71));scene.add(light);schLights.push([light,6.1])
  // The hall is a plan study. Soft indirect light lets it read without an interior light pass.
  const fill=new T.PointLight(0xffe1b3,4.1,7,1.72)
  fill.position.set(...world(-1.3,7.79,3));scene.add(fill);bo.fill=fill
  const [x,z]=bo.pt(-6.92,24.62),height=terrain(x,z)-oldBase
  localSolid(-6.92,24.62,.413,.165,oldBase+height,oldBase+height+2,'History marker')
  const obj=(geo,colour,h,dy=0)=>{
    const o=new T.Mesh(geo,new T.MeshLambertMaterial({color:colour}))
    o.position.set(...world(-6.92,height+h,24.62+dy));o.rotation.y=-b.a;o.castShadow=o.receiveShadow=true;scene.add(o)
  }
  obj(new T.CylinderGeometry(.036,.052,1.61,10),0x263545,.8)
  obj(new T.CylinderGeometry(.067,.142,.33,10),0x263545,.18)
  obj(new T.BoxGeometry(.782,1,.057),0xe7dfc3,1.65)
  obj(new T.BoxGeometry(.745,.967,.065),0x233548,1.65)
  obj(new T.BoxGeometry(.23,.114,.075),0x233548,2.15)
  for(const [i,l] of ['1855','OLD BOTANY','Built in 1887–88 for the','study of plants. A garden','and greenhouse once','stood on these grounds.','PENN STATE'].entries()){
    mallSign(bo,-6.92,24.66,height+[2.15,1.929,1.779,1.698,1.617,1.536,1.296][i],[.184,.665,.632,.644,.575,.631,.421][i],[.05,.088,.052,.052,.052,.052,.049][i],l)
  }
 }
 frame()
}
function mallPlants(){
 const seedling=prng(889),plants=[]
 // Dark hedges along the Pollock entrance, behind the side walk and
 // near the four short-wall windows. Centres constrained by the 2022 photo.
 const ch=additions.find(v=>v.name==='chandlee')
 if(ch)for(const [a,b,r,h] of [[23.2,27.34,1.21,1.79],[24.76,27.42,1.03,1.69],[20.87,27.74,1.03,1.37],[12,27.826,1.01,1.58],[9.6,28.373,1.4,1.45],[26.854,15.485,1.44,1.95],[25.62,8.451,1.33,1.288]]){
  const [x,z]=ch.pt(a,b),base=terrain(x,z)
  for(let i=0;i<180;i++){
    const u=seedling()*tau,t=seedling(),d=r*(.45+seedling()*.65)*sqrt(1-t*t)
    leafSpray(x+d*cos(u),base+.139+h*t,z+d*sin(u),.425+.16*seedling(),.221+seedling(),u+1.57,rgb('497246').clone().multiplyScalar(.394+.568*t+.251*seedling()).getHexString())
  }
 }
 // Small beds either side of the Burrowes steps in the 2025 orthophoto.
 const bu=additions.find(v=>v.name==='burrowes')
 if(bu)for(const s of [-1,1]){
  const [x,z]=bu.pt(.17+s*7.82,20.2)
  for(let j=0;j<780;j++){
    const a=j*2.4,r=sqrt(seedling()),u=x+cos(a)*r*2.48,v=z+sin(a)*r*2.48
    const col=rgb('617c44').clone().multiplyScalar(.49+.63*seedling()).getHexString()
    leafSpray(u,terrain(u,v)+.17+.73*(1-r**3)*seedling(),v,.23+.23*seedling(),seedling()+.5,a,col)
  }
 }
 for(const t of [-1,1]){
  plants.push([t*2.1,6.13,.805,1.12],[t*2.65,5.871,.603,.921],[t*7.54,5.74,.778,1.276])
  for(let j=0;j<7;j++)plants.push([t*(3.41+.529*j),6.14,.373,.36+seedling()*.097])
  for(let j=0;j<4;j++)plants.push([t*8.64,-5.7-j*.598,.785,1.352,t>0])
 }
 for(const [a,b,r,h,flower] of plants){
  const [x,z]=bo.pt(a,b),base=terrain(x,z)+.04
  for(let j=0;j<100;j++){
   const q=seedling()*tau,k=seedling(),d=r*sqrt(1-k*k)*(.64+seedling()*.47)
   const f=rgb(flower&&seedling()<.56?'ebbd36':'688648').clone().multiplyScalar(.32+.5*k+.32*seedling()).getHexString()
   leafSpray(x+d*cos(q),base+h*k,z+d*sin(q),(.16+.317*seedling())*r,.3+seedling(),q+1.57,f)
  }
 }
}
