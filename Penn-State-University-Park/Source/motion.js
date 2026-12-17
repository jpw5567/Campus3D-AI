const p={x:0,y:0,z:0,t:0,pitch:0,speed:0,vy:0,grounded:true,hop:0,zoom:0}
let mode='walk',room=null,ride=null,paused=false,keys={},targetDoor,roomExit,hero,bike,car,body,legs,walking=0
function model(){
 hero=new T.Group();scene.add(hero)
 let parent
 function part(x,y,z,w,h,d,c){
  const q=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshLambertMaterial({color:c}))
  q.position.set(x,y,z);q.castShadow=true;parent.add(q);return q
 }
 function wheel(x,z,r,w){
  const o=new T.Mesh(new T.CylinderGeometry(r,r,w,14),new T.MeshLambertMaterial({color:0x202936}))
  o.rotation.z=pi/2;o.position.set(x,r,z);parent.add(o)
  const a=new T.Mesh(new T.CylinderGeometry(r*.64,r*.64,w+.013,12),new T.MeshLambertMaterial({color:0xc9d5d2}))
  a.rotation.z=pi/2;a.position.copy(o.position);parent.add(a)
 }
 parent=body=new T.Group();hero.add(body)
 part(0,1,0,.47,.69,.32,0x264c81);part(0,1.56,0,.37,.41,.365,0xdeab7e);part(0,1.74,-.015,.42,.16,.49,0xf3e7cc);part(0,1.81,.053,.41,.105,.31,0x283d5a)
 part(0,1.03,.203,.365,.5,.19,0x9f5530);part(0,1.02,.305,.273,.069,.015,0xf1c677)
 legs=[]
 for(const s of [-1,1]){
  let l=new T.Group();l.position.set(.125*s,.74,0);body.add(l);legs.push(l);parent=l
  part(0,-.327,0,.215,.654,.225,0x2b3543);part(0,-.655,-.036,.219,.141,.354,0xf6f2e3)
  parent=body;part(s*.29,1,-.07,.14,.52,.2,0x264c81);part(s*.29,.78,-.126,.142,.22,.19,0xe9b987)
 }
 parent=bike=new T.Group();hero.add(bike)
 wheel(0,-.78,.36,.088);wheel(0,.72,.36,.088)
 part(0,.57,0,.078,.12,1.34,0xf0a437);part(0,.77,.24,.075,.43,.07,0xce4529);part(0,.94,.24,.29,.09,.41,0x29343d)
 part(0,.76,-.64,.071,.86,.082,0xd6dadb);part(0,1.184,-.64,.81,.074,.076,0x262d38)
 parent=car=new T.Group();hero.add(car)
 part(0,.4,.02,1.51,.46,2.38,0x183e68);part(0,.56,-.79,1.41,.34,.84,0xf3bb47);part(0,.6,.889,1.47,.24,.67,0x2e5a8a)
 for(const s of [-1,1]){
  for(const z of [-.78,.78])wheel(s*.756,z,.326,.275)
  part(.543*s,.468,1.23,.245,.145,.12,0xff4420);part(.543*s,.56,-1.21,.286,.155,.046,0xffedaf)
 }
 part(0,.79,.978,1.74,.066,.34,0xf7e4ab)
}
function keyReset(){keys=Object.create(null);if(window.explore)explore.keys=keys}
function leaveRide(){ride=null;mode='walk';p.speed=0;p.zoom=0;p.pitch=0}
function teleport(x,z,t=0,pitch=0,flight=0){
 leaveRide();room=null;keyReset();p.x=x;p.z=z;p.t=t;p.pitch=pitch;p.y=oldFloor(x,z)+flight;p.vy=0;p.grounded=true;p.hop=0
 if(flight)mode='fly'
 if(paused)menu(false)
}
const locs=[
 ['Old Main',225.7,213.36,-2.349,.187],
 ['Nittany Lion Shrine',-341.34,135.29,-1.903,-.085],
 ['Allen Street Gates',286.92,396.76,-2.353,.008],
 ['Pattee Library',-34,72.8,-2.346,.105],
 ['HUB-Robeson Center',383.38,38.31,-2.454,.024],
 ['Beaver Stadium',873.43,-1453.05,-2.365,.069],
 ['Stadium from above',915,-1398,-2.344,-.574,162],
 ['Bryce Jordan Center',880.33,-1269.64,2.644,.066],
 ['Berkey Creamery',244.82,-616.64,-2.528,.04],
 ['College Avenue',289.89,383.12,2.077,.02],
 ['Westgate Building',-257,513,-2.188,.012],
 ['Aerial view',463,449,-2.351,-.568,232],['Westgate cycleway',-362.72,541.9,-.784,-.052],['Inside Beaver Stadium',748.1,-1579.5,.783,.06],['Hammond passage',159.53,453.3,.792,-.07]
]
const loop=dataLane()
function dataLane(){return {d:[],dwell:1.8}}
function initLoop(){
 loop.d=[0]
 const A=data.loop.points
 for(let i=1;i<A.length;i++)loop.d.push(loop.d.at(-1)+hypot(A[i][0]-A[i-1][0],A[i][1]-A[i-1][1]))
 loop.total=loop.d.at(-1)
}
function sample(s){
 const pts=data.loop.points
 s=(s+loop.total)%loop.total
 let lo=0,hi=pts.length-1
 while(hi-lo>1){let m=(lo+hi)>>1;if(loop.d[m]<=s)lo=m;else hi=m}
 const u=(s-loop.d[lo])/max(.0001,loop.d[hi]-loop.d[lo])
 return [mix(pts[lo][0],pts[hi][0],u),mix(pts[lo][1],pts[hi][1],u)]
}
function startRide(i=4){
 teleport(0,0);mode='bus'
 ride={s:loop.d[data.loop.stops[i][3]],i,hold:loop.dwell,v:0,pan:0};rideTick(0)
}
function rideTick(dt){
 const r=ride,st=data.loop.stops
 const next=(r.i+1)%st.length,limit=loop.d[st[next][3]]
 dt*=+$('fast').value
 if(r.hold>0){r.hold-=dt;r.v=0}
 else {
  const delta=limit-r.s
  r.v=min(11.8,Math.sqrt(max(.01,5.4*delta)),r.v+dt*3.8)
  r.s+=dt*r.v
  if(r.s>=limit-.065){
   r.hold=2.1;r.i=next;r.s=limit
   if(next===st.length-1){r.i=0;r.s=0}
  }
 }
 const [x,z]=sample(r.s),[X,Z]=sample(r.s+4),[a,b]=sample(r.s-3)
 p.t=atan2(Z-b,X-a)+r.pan;p.x=x;p.z=z;p.speed=r.v;p.y=oldFloor(x,z,terrain(x,z)+.14)
}
// Land beside buildings when the chosen map point is over a roof.
function landClear(radius){
 const start=oldFloor(p.x,p.z)
 if(!collision(p.x,p.z,start,radius))return
 for(let r=1;r<=190;r+=1.25)for(let j=0;j<40;j++){
  const a=p.t+pi+j*pi/20,x=p.x+cos(a)*r,z=p.z+sin(a)*r
  if(abs(x)>2248||z< -2050||z>1708)continue
  const y=oldFloor(x,z)
  if(collision(x,z,y,radius))continue
  p.x=x;p.z=z;p.t=a-pi;p.y=y;p.hop=0;return
 }
}
function transport(next){
 if(room)return
 if(ride)leaveRide()
 let before=mode;mode=mode===next?'walk':next
 p.speed=0;p.zoom=mode==='bike'?4:mode==='kart'?5.35:0;p.pitch=mode==='walk'?-.017:-.14
 if(mode==='fly')p.y+=1.53
 if(before==='fly')landClear(mode==='kart'?1:.46)
 if(before==='fly'||mode==='fly'){p.vy=0;p.grounded=false}
}
function nearestDoor(){
 let best=5,h=null
 for(let a of doors){
  let d=hypot(a.x-p.x,a.z-p.z)
  if(d<best&&abs(p.y-terrain(p.x,p.z))<4){best=d;h=a}
 }
 return h
}
function interact(){
 if(ride){leaveRide();return}
 if(room){teleport(...roomExit);return}
 const a=nearestDoor();if(!a||mode!=='walk')return
 const idx=['hall','library','commons','cafe','store'].indexOf(a.kind)
 roomExit=[p.x,p.z,a.t,0];teleport(-1400+65*idx,11,-pi/2,.023)
 room={name:a.name,x:p.x,idx};p.y=-1200;litX=1e4
}
function groundAt(x,z,y){
 if(room){
  const u=abs(x-room.x)
  return -1200+(room.idx===0&&u<3.54&&z<1.2?clamp((1.3-z)*.47,0,2.69):0)
 }
 return oldFloor(x,z,y)
}
function moveAxis(x,z){
 if(room){
  if(abs(x-room.x)>11.14||abs(z)>13.91)return
  if(room.idx!==0){
   let dx=abs(x-room.x),books=room.idx===1||room.idx===4
   for(let j=0;j<4;j++)if(abs(z+9-j*5.5)<1.64&&(abs(dx-(books?3.4:6.35))<1.61||books&&abs(dx-8)<2.95))return
  }
 }else{
  if(abs(x)>2249||z< -2053||z>1713)return
  if(collision(x,z,p.y,mode==='kart'?.86:.31))return
 }
 p.x=x;p.z=z
}
function step(dt){
 if(ride){rideTick(dt);return}
 const u=(keys.KeyW||keys.ArrowUp?1:0)-(keys.KeyS||keys.ArrowDown?1:0),v=(keys.KeyD||keys.ArrowRight?1:0)-(keys.KeyA||keys.ArrowLeft?1:0)
 const fast=keys.ShiftLeft||keys.ShiftRight
 const drive=mode==='kart'||mode==='bike'
 let x=0,z=0
 if(drive){
  const cap=mode==='kart'?fast?36:24:fast?16:9.4
  p.speed=mix(p.speed,u>0?cap:u<0?-cap*.31:0,min(1,dt*(keys.Space?6:u<0?3.7:1.55)))
  p.t+=v*dt*(mode==='kart'?1.56:1.98)*clamp(p.speed/3,-1,1)
  x=cos(p.t)*p.speed;z=sin(p.t)*p.speed
 }else{
  const fly=mode==='fly',speed=(fly?fast?72:21:fast?9.9:room?3.5:5.35)/max(1,hypot(u,v))
  x=(u*cos(p.t)-v*sin(p.t))*speed;z=(u*sin(p.t)+v*cos(p.t))*speed
  p.speed=hypot(x,z)
  if(fly){
   p.x=clamp(p.x+x*dt,-2248,2248);p.z=clamp(p.z+z*dt,-2050,1708)
   p.y=clamp(p.y+dt*speed*((keys.Space?1:0)-(keys.ControlLeft||keys.ControlRight?1:0)+u*sin(p.pitch)*.69),terrain(p.x,p.z)+.64,880)
   return
  }
 }
 const n=ceil(dt*max(1,abs(p.speed))/.28),t=dt/n
 for(let i=0;i<n;i++){
  moveAxis(p.x+x*t,p.z);moveAxis(p.x,p.z+z*t)
  const base=groundAt(p.x,p.z,p.y)
  p.vy-=t*19.7;p.y+=p.vy*t
  if(p.y<=base+(p.grounded?.25:0)&&p.vy<=0){p.y=base;p.vy=0;p.grounded=true;p.hop=0}else p.grounded=false
 }
 walking+=dt*p.speed*1.65
}
function draw(dt=.01){
 const zoom=room?min(p.zoom,2):p.zoom
 const head=p.y+(ride?2.16:mode==='kart'?1.16:1.71)
 camera.position.set(p.x-zoom*cos(p.t)*cos(p.pitch),head+zoom*(.23-sin(p.pitch)),p.z-zoom*sin(p.t)*cos(p.pitch))
 camera.lookAt(p.x+cos(p.t)*cos(p.pitch),head+sin(p.pitch),p.z+sin(p.t)*cos(p.pitch))
 if(!zoom)camera.lookAt(p.x+cos(p.t)*cos(p.pitch),head+sin(p.pitch),p.z+sin(p.t)*cos(p.pitch))
 hero.visible=!!zoom&&mode!=='fly'&&!ride
 hero.position.set(p.x,p.y,p.z);hero.rotation.y=-p.t-pi/2
 bike.visible=mode==='bike';car.visible=mode==='kart'
 body.position.y=bike.visible?.27:car.visible?-.25:0
 for(let j=0;j<2;j++)legs[j].rotation.x=car.visible?1.28:sin(walking+pi*j)*.49+(bike.visible?.51:0)
 weatherTick(dt)
 const range=scene.fog.far
 for(const m of meshes){
  const s=m.geometry.boundingSphere,d=camera.position.distanceToSquared(s.center)
  let v=m.userData.level===1?min(range,quality===0?135:312):m.userData.level===2?min(range,quality===0?254:quality===2?876:513):range
  m.visible=d<(v+s.radius)**2
 }
 renderer.render(scene,camera)
}
