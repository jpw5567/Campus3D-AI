function plantTrees(){
 section='Campus trees';frame();lod=2
 const greens=['54773a','469448','628e37','557f38','588845','689138','749b42','729b45','497447','467446','739748']
 for(const [x,z,h,r,conifer]of data.trees){
  if(hypot(x-211,z-199)<5||hypot(x+343,z-131)<4)continue
  let y=terrain(x,z)
  const R=min(r,h*.51),t=pick(greens),j=rand()*6
  // Faceted crowns and branching silhouettes. Distant wooded areas use
  // fewer rings. One batch per material and cell, never per leaf or tree.
  const wood='635344',u=min(.48,.08+h*.014)
  frame(x,y,z,j)
  cyl(0,h*.259-.3,0,u,h*.53+.6,wood,5,u*.63,'wood')
  if(conifer){
   cyl(0,h*.495,0,R,h*.73,'35624b',8,.12,'leaf')
   cyl(0,h*.723,0,R*.73,h*.56,'4a7453',7,.018,'leaf')
  }else{
   const N=7
   let v=[]
   for(let i=0;i<N;i++){
    const a=i*tau/N,r=R*(.81+rand()*.34)
    v.push([[cos(a)*r*.67,h*(.31+rand()*.09),sin(a)*r*.67],[cos(a)*r,h*(.52+rand()*.16),sin(a)*r],[cos(a+.18)*r*.74,h*(.82+rand()*.11),sin(a+.18)*r*.74]])
   }
   for(let i=0;i<N;i++){
    const [a,b,c]=v[i],[d,e,f]=v[(i+1)%N]
    tri(a,d,[0,h*.32,0],'416035','leaf');quad(a,b,e,d,t,'leaf');quad(b,c,f,e,t,'leaf');tri(c,[.04*R,h,.08*R],f,t,'leaf')
   }
   if(abs(x)<710&&abs(z)<880&&R>1.75){
    for(let i of [-1,1])rod([0,h*.26,0],[R*.56*i,h*.54,R*.23],u*.6,wood,4)
    oval(-R*.57,.62*h,R*.4,.6*R,.23*h,.58*R,pick([t,t,'638a38']),6,3,'leaf')
   }
  }
 }
 flush();lod=1;section='Planting beds'
 for(let [x,z,r] of data.shrubs){
  if(r<.6)continue
  frame(x,terrain(x,z),z,rand()*6)
  oval(0,.28,0,r,.42+r*.23,r*.79,pick(['4d7d49','5a8246','688942','86974c']),6,3,'leaf')
  if(rand()<.32)for(let j=0;j<4;j++)oval((rand()-.5)*r,.58+r*.25,(rand()-.5)*r,.23,.16,.197,pick(['edd6bc','f3a57b','cd7293','fbd794']),4,2)
 }
 lod=0;flush();frame()
}
function furniture(){
 section='Street furniture';lod=1
 function lamp(x,z){
  let y=terrain(x,z)+.095;frame(x,y,z)
  cyl(0,2.84,0,.086,5.75,'324752',6,.072)
  cyl(0,.29,0,.2,.74,'354855',6,.13)
  cyl(0,5.96,0,.2,.58,'ffefd0',6,.31,'light')
  cyl(0,6.33,0,.43,.24,'3b5260',6,.08)
  lamps.push([x,y+5.93,z])
 }
 // Test the same OPP and OSM polygons as the rendered surfaces. Cache
 // only for this placement pass, including holes and the route fallback.
 const tiles=new Map(),fixed=[],loop=data.loop.points
 const cell=(x,z)=>floor(x/20)*1000+floor(z/20)
 function insert(o){
  for(let i=floor((o.x-1.1)/20);i<=floor((o.X+1.1)/20);i++)
   for(let j=floor((o.z-1.1)/20);j<=floor((o.Z+1.1)/20);j++){
    const id=i*1000+j
    if(!tiles.has(id))tiles.set(id,[])
    tiles.get(id).push(o)
   }
 }
 for(const k of ['road','osmroad','white','path','brickway','pad','plaza','osmwalk','stoneway','water'])
  for(const r of data.s[k]||[])insert({...bounds(r[0]),r,walk:!['road','osmroad','white','water'].includes(k)})
 for(let i=1;i<loop.length;i++){
  const [x,z]=loop[i-1],[X,Z]=loop[i],dx=X-x,dz=Z-z,L=hypot(dx,dz)
  if(L<.05)continue
  const u=dx/L,v=dz/L,pt=(d,r)=>[x+u*d-v*r,z+v*d+u*r]
  const p=[...pt(-.82,-2.92),...pt(L+.82,-2.92),...pt(L+.82,2.92),...pt(-.82,2.92)]
  insert({...bounds(p),r:[p],walk:false})
 }
 function onSurface(x,z,r,walk=false){
  const list=tiles.get(cell(x,z))
  if(!list)return false
  for(const o of list){
   if(walk!==o.walk||x+r<o.x||x-r>o.X||z+r<o.z||z-r>o.Z)continue
   if(includes(o.r[0],x,z,r)&&!o.r.slice(1).some(h=>includes(h,x,z)))return true
  }
  return false
 }
 function clear(x,z,r){
  return !onSurface(x,z,r)&&!collision(x,z,terrain(x,z)+.14,r)&&!fixed.some(([a,b])=>hypot(x-a,z-b)<r+.48)
 }
 // Match an OSM signal node to its roadway. A node at a junction may
 // belong to several ways, so use the widest through road on a tie.
 function signal(x,z){
  let best=Infinity,road
  for(const [,w,p,k] of data.roads){
   if(k==='service'||k==='track')continue
   for(let j=2;j<p.length;j+=2){
    const a=p[j-2],b=p[j-1],dx=p[j]-a,dz=p[j+1]-b
    if(x<min(a,p[j])-18||x>max(a,p[j])+18||z<min(b,p[j+1])-18||z>max(b,p[j+1])+18)continue
    const L=hypot(dx,dz);if(L<.05)continue
    const u=dx/L,v=dz/L,t=clamp((x-a)*u+(z-b)*v,0,L),X=a+u*t,Z=b+v*t
    const score=hypot(x-X,z-Z)-w*.012
    if(score<best){best=score;road={X,Z,u,v,w}}
   }
  }
  if(!road||best>14)return
  const {X,Z,u,v,w}=road,side=(z-Z)*u-(x-X)*v<0?-1:1
  let choice,score=Infinity
  for(const s of [side,-side])for(const d of [0,3,-3,6,-6,8.5,-8.5,11,-11,14,-14])
   for(let r=max(2.5,w*.5-2);r<=min(16,w*.5+8);r+=.5){
    const a=X+u*d-v*r*s,b=Z+v*d+u*r*s
    const cost=hypot(x-a,z-b)+abs(d)*.14
    if(cost>=score||!clear(a,b,.4))continue
    score=cost;choice=[a,b,s,r]
   }
  if(!choice)return
  const [a,b,s,r]=choice
  fixed.push([a,b])
  // Local +X reaches across the road from the selected curb.
  const reach=clamp(r+min(3,r*.48),4,13)
  frame(a,terrain(a,b),b,atan2(-u*s,v*s))
  cyl(0,3,0,.114,6.02,'465257',7)
  box(reach/2,5.9,0,reach,.108,.107,'3e4646')
  for(const t of (reach>8?[.32,.61,.9]:[.45,.88])){
   box(t*reach,5.48,0,.51,1.25,.36,'293436')
   box(t*reach,5.46,0,.256,.91,.42,'383630')
   box(t*reach,5.12,0,.19,.18,.425,'70cc82','light')
  }
 }
 for(const [k,x,z]of data.points)if(k==='street_lamp'&&!onSurface(x,z,.23)){
  lamp(x,z);fixed.push([x,z])
 }
 for(const [k,x,z]of data.points)if(k==='traffic_signals')signal(x,z)
 const platforms=data.points.filter(q=>q[0]==='bus_stop')
 for(const [n,x,z,j]of data.loop.stops.slice(0,-1)){
  // Platform coordinates are at the curb already. Determine the tangent
  // from route samples on either side, never from platform to next sample.
  const [X,Z]=loop[j],[A,B]=loop[j?j-1:loop.length-2],[D,E]=loop[j+1]
  const t=atan2(E-B,D-A),u=cos(t),v=sin(t)
  let a=x,b=z,near=13
  for(const [,px,pz]of platforms){
   const d=hypot(x-px,z-pz)
   if(d<near&&((pz-Z)*u-(px-X)*v)>0){a=px;b=pz;near=d}
  }
  const side=(b-Z)*u-(a-X)*v>=0?1:-1
  const at=(g,h,d,r)=>[g+d*u-r*side*v,h+d*v+r*side*u]
  let post,score=Infinity
  for(const d of [0,1,-1,2,-2,3,-3,4,-4,6,-6,8,-8])
   for(let r=0;r<=13;r+=.4){
    const [p,q]=at(a,b,d,r),cost=hypot(d,r)+abs(d)*.28
    if(cost>=score||!clear(p,q,.48))continue
    const value=cost+(onSurface(p,q,.15,true)?0:1.15)
    if(value<score){post=[p,q];score=value}
   }
  if(!post)continue
  const [p,q]=post
  fixed.push(post)
  frame(p,terrain(p,q),q,t+pi)
  cyl(0,1.58,0,.064,3.36,'4a5b60',6)
  box(0,2.9,0,1.74,1.22,.12,'13476f')
  for(const angle of [0,pi]){board(0,3.16,.066*cos(angle),1.69,.59,'BLUE LOOP','12579a','ffffff',angle);board(0,2.65,.066*cos(angle),1.69,.41,n.split(' at ')[0],'f2eee4','193254',angle)}
  // Check the entire bench rather than its centre. Skip a bench where
  // the verge is narrow. Use its own terrain height, especially uphill.
  bench:for(const r of [.45,1.1,1.75,2.4])for(const d of [2.81,-2.81,4.2,-4.2]){
   const [g,h]=at(p,q,d,r)
   if(![-2,-1,0,1,2].every(k=>clear(g+u*k*.58,h+v*k*.58,.52)))continue
   frame(g,terrain(g,h),h,t)
   box(0,.56,0,2.82,.155,.65,'965c39','wood')
   for(const s of [-1,1])box(s,.27,0,.13,.65,.64,'394547')
   break bench
  }
 }
 section='Walls';frame()
 for(const ring of data.edges){
  const q=bounds(ring)
  if(hypot(q.mx-196,q.mz-184)<39||hypot(q.mx-278,q.mz-388)<17||hypot(q.mx-340,q.mz)<20)continue
  const y=terrain(q.mx,q.mz)
  if(hypot(q.X-q.x,q.Z-q.z)>25)continue
  for(let i=0,j=ring.length-2;i<ring.length;j=i,i+=2){
   const x=ring[j],z=ring[j+1],u=ring[i],v=ring[i+1],a=terrain(x,z),b=terrain(u,v)
   face([x,a-.2,z],[u,b-.2,v],[u,b+.55,v],[x,a+.55,z],'a89d8c','stone')
  }
  flat([ring],y+.55,'c0b6a4','stone')
 }
 frame();flush();lod=0
}
function furnishRooms(){
 // Interiors are original playable sketches, separate from surveyed exteriors.
 const rooms=['hall','library','commons','cafe','store']
 for(const [j,type]of rooms.entries()){
  const x=-1400+j*65
  section='Interior • '+type;lod=1;frame(x,-1200,0)
  const hall=j<2,h=hall?7.7:4.84,c=hall?'dad0b5':'dbc1a4'
  box(0,-.13,0,24,.26,30,'c9b391',hall?'stone':'wood');box(0,h,0,24,.26,30,'fff5e2')
  for(let q of [-1,1]){
   box(q*12,h*.5,0,.32,h,30,c,'concrete')
   box(0,h*.5,q*15,24,h,.36,c,'concrete')
   box(q*11.77,.56,0,.19,1.12,30,'855b40','wood')
   for(let z=-12;z<13;z+=5){
    box(q*11.8,2.73,z,.25,2.93,3.64,'8cb9cf','glass')
    for(let t of [-1,0,1])box(q*11.62,2.73,z+t*1.75,.13,3.12,.1,'faf0dc')
    box(q*11.66,2.6,z,.13,.1,3.63,'f5e5c9')
    cyl(q*4.64,h-.86,z,.035,1.76,'433d39',5)
    cyl(q*4.64,h-1.8,z,.54,.39,'ffe6a3',9,.23,'light')
   }
  }
  box(0,1.7,14.6,4.1,3.4,.36,'805b39','wood');board(0,3.83,14.39,1.8,.46,'EXIT','116348','ffffff',pi)
  board(0,h-.94,-14.79,10,1.3,['OLD MAIN','PATTEE LIBRARY','HUB • ROBESON','COFFEE & TEA','COLLEGE AVENUE'][j])
  if(j===0){
   for(let i=0;i<14;i++)box(0,.105+i*.186,1-i*.433,7,.21,.49,'c2af98','stone')
   box(0,1.32,-9.85,12,2.68,9.6,'c5b9a0','stone')
   for(let s of [-1,1])for(let z of [-10,-3,4,11]){
    cyl(7.7*s,3.8,z,.54,7.6,'ede0c7',10,.46,'stone')
    cyl(7.7*s,.24,z,.82,.5,'907952',10)
   }
   box(0,4.3,-14.57,11.7,3.05,.11,'889a9c')
   for(let i=0;i<15;i++)box(i*.74-5.22,3.46,-14.44,.79,.85+rand(),.03,pick(['7c644a','cba864','a26747','565f4c']))
  }else{
   const books=j===1||j===4
   for(let s of [-1,1])for(let i=0;i<4;i++){
    let z=-9+i*5.5
    if(books){
     box(8*s,1.31,z,5.3,2.62,.55,'815238','wood')
     for(let m=0;m<5;m++){
      box(8*s,.45+m*.49,z,5.5,.09,1.1,'784933','wood')
      for(let k=-11;k<12;k++)box(8*s+k*.22,.69+m*.49,z,.2,.26+rand()*.16,.95,pick(['426573','934734','d5b461','54403e','faf0df','517b62']))
     }
    }
    const u=(books?3.4:6.35)*s
    box(u,.86,z,2.91,.14,1.33,'b58254','wood')
    for(let t of [-1,1]){
     box(u+t*1.08,.4,z,.12,.8,1.22,'343c45')
     box(u,.52,z+1.22*t,1.32,.14,.69,'355975')
     box(u,.68,z+1.56*t,1.32,1.32,.13,'355975')
    }
   }
  }
 }
 flush();frame();lod=0
}
