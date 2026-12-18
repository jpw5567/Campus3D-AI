// Independent walkable studies. Keep short-range interior geometry out of
// the campus render pass, and build just the selected room on first entry.
const publicCache=new Map()
const hubBookmarks=Object.freeze({hub:'hubShell',food:'hubLounge',gallery:'hubPollock'})
const publicNames={lobby:'West entrance',commons:'Atrium',upper:'Landing',study:'W003 doors',entry:'Entrance',main:'Immersive Lab',research:'Research',theater:'Theater',collab:'Collaboration',work:'Workspace',reading:'Reading room',lamps:'Green lamps',rrChair:'Windsor chair',rrWest:'West window',rrEast:'East hall',rrLounge:'Lounge',rrDoor:'Entrance',rrShelf:'Bookshelves',mallHall:'Pattee entrance',rrStairs:'Stairs',rrLanding:'Landing',rrStacks:'Upper stacks',ground:'Ground',lowerStairs:'Lower stairs',groundEast:'East wing',stacks:'Stacks',paterno:'Paterno café'}
function publicDoor(b,point,name,view,yaw){
 const [x,z]=b.pt(...point)
 doors.push({x,z,name,t:b.a+yaw,view,kind:'library'})
}
function publicEntries(b){
 if(b.name==='library'){
  publicDoor(b,b.entry,'Pattee Library','mallHall',-pi/2)
  publicDoor(b,b.west,'West Pattee','lobby',b.west[2])
  for(const [title,path] of b.routes)if(title==='Library East'||title==='Paterno stairs'){
   const [a,c]=path.slice(-2)
   publicDoor(b,c,title==='Library East'?'Library East':'Paterno Library','paterno',atan2(c[1]-a[1],c[0]-a[0]))
  }
 }
}
for(const g of Object.values(data.rooms))if(g.study)Object.assign(publicNames,g.labels)
function addRoomSigns(g,env){
 for(const [x,z,y,w,h,s,fg,bg,angle] of g.signs){
  const cn=document.createElement('canvas'),k=cn.getContext('2d')
  cn.width=s==='~waves~'?1536:w<.45?192:w<.9?384:768;cn.height=clamp(Math.round(cn.width*h/w),96,1024)
  k.fillStyle='#'+bg.replace(/[!#]/g,'');k.fillRect(0,0,cn.width,cn.height)
  if(s==='~waves~'){
   // Original abstract sea panel in the long recess opposite the coffee bar.
   k.fillStyle='#dfc680';k.fillRect(0,0,cn.width,cn.height)
   k.fillStyle='#a84121';k.beginPath();k.arc(440,62,40,0,tau);k.fill()
   for(let i=0;i<37;i++){
    k.strokeStyle=['#264d50','#896936','#5f7964','#ebcd83','#387172'][floor(i/5)%5];k.lineWidth=3.6
    k.beginPath()
    for(let a=0;a<=cn.width;a+=3)k.lineTo(a,66+i*4.45+26*sin(.015*a+.098*i)+11*cos(.037*a-.11*i)+19*sin(.008*a))
    k.stroke()
   }
  }else{
   k.fillStyle='#'+fg.replace(/[!#]/g,'');k.textAlign='center';k.textBaseline='middle'
   k.font='600 '+cn.height*.675+'px Segoe UI, sans-serif';k.fillText(s,cn.width*.5,cn.height*.472,cn.width*.93)
  }
  const tex=new T.CanvasTexture(cn);tex.colorSpace=T.SRGBColorSpace
  const ob=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tex,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2}))
  ob.position.set(x,y,z);ob.rotation.y=angle;env.add(ob)
 }
}
function indoorScene(g){if(g.study)return buildStudy(T,g); if(g.pattee)return buildReadingRoom(T,g); if(g.lab)return buildW003(T,g,westField)
 const env=new T.Scene(),positions=[],colors=[],normals=[],glows=[],indices=[]
 const cube=new T.BoxGeometry(1,1,1),pipes={},M=new T.Matrix4(),V=new T.Vector3(),N=new T.Vector3(),Y=new T.Vector3(0,1,0),rot=new T.Quaternion()
 const palette=new Map()
 function push(shape,c){
  if(!palette.has(c))palette.set(c,new T.Color('#'+c.replace(/^!/,'').replace(/^#/,'')))
  const tone=palette.get(c),light=c[0]==='!'?(tone.b>tone.r?2:1):0
  const offset=positions.length/3,attrs=shape.attributes
  for(let i=0;i<attrs.position.count;i++){
   V.fromBufferAttribute(attrs.position,i).applyMatrix4(M)
   N.fromBufferAttribute(attrs.normal,i).transformDirection(M)
   positions.push(V.x,V.y,V.z);normals.push(N.x,N.y,N.z)
   colors.push(tone.r,tone.g,tone.b);glows.push(light)
  }
  for(const j of shape.index.array)indices.push(j+offset)
 }
 for(const [x,z,y,w,d,h,c] of g.boxes){M.makeScale(w,h,d);M.setPosition(x,y,z);push(cube,c)}
 for(const [x,z,y,X,Z,H,r,c,n] of g.rods){
  const v=new T.Vector3(X-x,H-y,Z-z),l=v.length()
  if(!l)continue
  rot.setFromUnitVectors(Y,v.normalize())
  M.makeRotationFromQuaternion(rot).scale(V.set(r,l,r)).setPosition((x+X)*.5,(y+H)*.5,(z+Z)*.5)
  push(pipes[n]??=new T.CylinderGeometry(1,1,1,n),c)
 }
 const geom=new T.BufferGeometry()
 for(const [name,arr,stride] of [['position',positions,3],['normal',normals,3],['tint',colors,3],['lamp',glows,1]])
   geom.setAttribute(name,new T.Float32BufferAttribute(arr,stride))
 geom.setIndex(indices)
 // Local contact shadows under casework, desks, columns and benches.
 const canvas=document.createElement('canvas');canvas.width=canvas.height=768
 const ctx=canvas.getContext('2d');ctx.fillStyle='#fff';ctx.fillRect(0,0,768,768)
 ctx.scale(12,12);ctx.translate(32,32)
 for(const [a,b,c,d,lo,hi] of g.walls){
  if(lo>.49||hi<.12||b-a>12||d-c>12)continue
  for(const f of [.62,.46,.35,.22,.14,.08,.04,0]){ctx.fillStyle='rgba(0,0,0,.094)';ctx.fillRect(a-f,c-f,b-a+2*f,d-c+2*f)}
 }
 const shadow=new T.CanvasTexture(canvas);shadow.flipY=false
 const shader=new T.ShaderMaterial({uniforms:{dark:{value:0},contacts:{value:shadow},ao:{value:1}},vertexShader:`
  attribute vec3 tint;attribute float lamp;varying vec3 p,n,col;varying float l;
  void main(){p=position;n=normal;col=tint;l=lamp;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}
 `,fragmentShader:`
  varying vec3 p,n,col;varying float l;uniform float dark,ao;uniform sampler2D contacts;
  void main(){
    vec3 nn=normalize(n);
    vec3 light=vec3(1.03,.971,.865)*(.72+.235*nn.y+.165*nn.z-.08*nn.x);
    light+=vec3(.21,.218,.227)*(.44+.2*nn.x+.35*nn.y);
    float fall=1.-.34*exp(-max(0.,p.y)*2.5)*(1.-abs(nn.y));
    float shade=texture2D(contacts,.5+p.xz/64.).r;
    float grain=fract(sin(dot(floor(p*61.),vec3(12.9898,78.233,34.55)))*43758.54);
    float floorLight=.91+.10*cos(p.x*.66+p.z*.3)+.047*sin(p.z*1.01);
    float wood=1.+.016*sin(94.*p.y+8.*sin((p.x+p.z)*1.97))*(1.-smoothstep(.005,.035,fwidth(p.y)))+(grain-.5)*.047;
    vec3 c=col*light*wood*floorLight*mix(1.,fall*(p.y<.1?shade:1.),ao);
    if(nn.y>.96&&p.y<.06){
      float band=smoothstep(.51,.91,cos(p.z*1.57+.33*p.x));
      c+=vec3(.094,.093,.083)*band*shade*(.4+.6*cos(.22*p.x))*(1.-dark);
    }
    c*=mix(vec3(1.),vec3(.62,.535,.47),dark);
    if(l>.5)c=col*(l<1.5?1.15:1.);
    if(l>1.5)c=mix(col*mix(vec3(1.31,1.22,1.02),vec3(.65,.861,1.),smoothstep(.5,6.,p.y)),vec3(.037,.066,.117),dark);
    gl_FragColor=vec4(c,1.);
    #include <colorspace_fragment>
  }`})
 env.add(new T.Mesh(geom,shader));env.background=new T.Color(0xb1ced9)
 for(const [x,z,y,w,h,s,fg,bg,angle] of g.signs){
  const cn=document.createElement('canvas'),k=cn.getContext('2d')
  cn.width=s==='~waves~'?1536:w<.45?192:w<.9?384:768;cn.height=clamp(Math.round(cn.width*h/w),96,1024)
  k.fillStyle='#'+bg.replace(/[!#]/g,'');k.fillRect(0,0,cn.width,cn.height)
  if(s==='~waves~'){
   // Original abstract sea panel in the long recess opposite the coffee bar.
   k.fillStyle='#dfc680';k.fillRect(0,0,cn.width,cn.height)
   k.fillStyle='#a84121';k.beginPath();k.arc(440,62,40,0,tau);k.fill()
   for(let i=0;i<37;i++){
    k.strokeStyle=['#264d50','#896936','#5f7964','#ebcd83','#387172'][floor(i/5)%5];k.lineWidth=3.6
    k.beginPath()
    for(let a=0;a<=cn.width;a+=3)k.lineTo(a,66+i*4.45+26*sin(.015*a+.098*i)+11*cos(.037*a-.11*i)+19*sin(.008*a))
    k.stroke()
   }
  }else{
   k.fillStyle='#'+fg.replace(/[!#]/g,'');k.textAlign='center';k.textBaseline='middle'
   k.font='600 '+cn.height*.675+'px Segoe UI, sans-serif';k.fillText(s,cn.width*.5,cn.height*.472,cn.width*.93)
  }
  const tex=new T.CanvasTexture(cn);tex.colorSpace=T.SRGBColorSpace
  const ob=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tex,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-2}))
  ob.position.set(x,y,z);ob.rotation.y=angle;env.add(ob)
 }
 return {env,shader}
}

// The hat reaches 1.8625 m. Protect it even in first person, and include
// the near plane when looking up from standing height. Values in metres.
const indoorBodyHeight=1.868
function publicCeiling(g,x,z,y){
 const caps=g.ceilings
 if(!caps)return Infinity
 let bottom=Infinity
 const r=g.study?.145:.157
 for(const a of caps){
   // A tread or deck that is already within the normal step-up distance
   // is a walking surface. Its underside cannot be another roof here.
   if(a[4]>=bottom||y+.316>=(a[5]??a[4]))continue
   if(x>=a[0]-r&&x<=a[1]+r&&z>=a[2]-r&&z<=a[3]+r)bottom=a[4]
 }
 return bottom
}
function indoorEye(g,eye){
 return Math.min(eye,publicCeiling(g,p.x,p.z,p.y)-.145)
}
function publicSupport(g,x,z,y){
 let top=g.pattee?-8.42:0
 for(const [a,b,c,d,H] of g.support)if(x>=a-.005&&x<=b+.005&&z>=c-.005&&z<=d+.005&&H<=y+.319&&H>top)top=H
 return top
}
// West Pattee and the campus use separate coordinate systems. Resolve the
// library transform at runtime. The map and room can be edited independently.
function westLanding(){
 return additions.find(b=>b.name==='library')
}
function westTerrace(offset=0,angle=0,pitch=0){
 const lib=westLanding()
 const [x,z]=lib.pt(lib.west[0]+clamp(offset,-.62,.62),lib.west[1])
 scActive=90;schPage(true)
 teleport(x,z,lib.a+pi/2+angle,pitch)
 camera.fov=67;camera.updateProjectionMatrix()
 hud()
}
function westCrossing(dx,dz){
 if(mode!=='walk'||!p.grounded||ride||(!dx&&!dz))return false
 if(room){
   if(room.key!=='west')return false
   const g=room.space.terrace
   const offset=p.x+dx-g.x
   if(p.z>g.z||p.z+dz<=g.z||p.y>.26||abs(offset)>=g.halfWidth)return false
   const held={...keys}
   westTerrace(offset,p.t-pi/2,p.pitch)
   Object.assign(keys,held)
   return true
 }
 const lib=westLanding()
 if(!lib||abs(p.x-lib.x)>lib.r||abs(p.z-lib.z)>lib.r)return false
 const [u,v]=lib.local(p.x,p.z)
 const [x,z]=lib.local(p.x+dx,p.z+dz)
 const threshold=lib.west[1]-.235
 if(v<threshold||z>=threshold||abs(p.y-oldBase-9.49)>.37)return false
 const g=data.rooms.west.terrace,offset=x-lib.west[0]
 if(abs(offset)>=g.halfWidth)return false
 const aim=p.t-lib.a,tilt=p.pitch,held={...keys}
 publicView('lobby')
 p.x=g.x+offset;p.z=-.93;p.t=aim;p.pitch=tilt
 Object.assign(keys,held)
 hud()
 return true
}

function publicStep(x,z){
 if(room.key==='west'&&x< -8.1&&z>room.space.terrace.z)return
 const g=room.space,[a,b,c,d]=g.bounds,r=g.study?.145:.157; if(g.lab&&publicCache.get(room.key)?.panels?.blocks(x,z))return
 if(x<a||x>b||z<c||z>d)return
 // Reject a sideways jump into a soffit or a step onto an object below it.
 const up=publicCeiling(g,x,z,p.y)-indoorBodyHeight
 if(p.y>up+.00001||(p.y+.319>up&&publicSupport(g,x,z,p.y)>up+.00001))return
 for(const [l,h,u,v,lo,hi] of g.walls){
  if(p.y+.316>=hi||p.y+1.56<lo||x<l-r||x>h+r||z<u-r||z>v+r)continue
  return
 }
 p.x=x;p.z=z
}
function publicView(spot,door){
 if(Object.hasOwn(hubBookmarks,spot)){hcAim(hubBookmarks[spot]);return}
 const [key,g]=Object.entries(data.rooms).find(([k,a])=>a.views[spot])
 if(!room?.space||room.key!==key){
  const a=door||doors.find(d=>d.view===spot)||doors.find(d=>d.view===key)||doors.find(d=>d.view===(key==='west'?'lobby':key==='paterno'?'paterno':'mallHall'))
  roomExit=door?[p.x,p.z,a.t+pi,0]:[a.x,a.z,a.t+pi,0]
  roomExit.feet=door?p.y:oldFloor(a.x,a.z)
 }
 const [x,z,t,pitch,y]=g.views[spot]
 clearShot();leaveRide();keyReset();extraEye=0;mode='walk'
 if(!publicCache.has(key))publicCache.set(key,indoorScene(g))
 room={idx:1,x:0,name:g.name,space:g,key,spot}
 Object.assign(p,{x,z,t,pitch,y,grounded:true,vy:0,hop:0,zoom:0})
 camera.fov=g.study?(g.lenses?.[spot]||({eastDouble:72,eastBed:70,eastDesk:69,eastDoor:70,garden:69,paterno:65}[spot]||68)):g.pattee?({reading:51,lamps:55,rrEast:51,rrLounge:62,rrWest:62,rrDoor:63,rrShelf:58}[spot]||60):68;camera.updateProjectionMatrix()
 hud()
}
function drawPublic(){
 const {env,shader,panels}=publicCache.get(room.key);installPatteeLinks(T,room.key,env);env.userData.checkLevel?.(p.y,p.x,p.z);if(panels){const now=performance.now();panels.tick(Math.min(.08,(now-(panels.then||now))/1000));panels.then=now}
 shader.uniforms.dark.value=[0,.04,.13,.42,.81,1][time];shader.uniforms.ao.value=occlusionOn?1:0
 renderer.render(env,camera)
}
function setPublicBar(){
 if(ccNav()||hcNav())return
 const el=$('roomViews'),inside=!!room?.space,door=inside?null:nearestDoor()
 $('hud').classList.toggle('insideRoom',inside)
 const val=inside?room.spot:door?.view&&mode==='walk'?'enter':(!room&&[63,90].includes(scOffset)&&schMode?'site'+scOffset:'')
 if(el.dataset.shown===val)return
 el.dataset.shown=val;el.hidden=!val;el.replaceChildren()
 if(!val)return
 const add=(text,fn,selected=false)=>{
  const b=document.createElement('button');b.textContent=text;b.classList.toggle('here',selected)
  b.onclick=()=>{fn();$('view').focus()};el.append(b)
 }
 if(inside){
  const views=room.space.study?Object.keys(room.space.labels):room.key==='reading'?['ground','lowerStairs','mallHall','rrStairs','reading','lamps','rrChair','rrWest','rrEast','rrLounge','rrDoor','rrStacks','main','paterno']:room.key==='west'?['lobby','commons','upper','study','main','research','theater','collab','work','reading']:['commons','main','reading','lamps','stacks','paterno']
  for(const k of views)add(publicNames[k],()=>publicView(k),room.spot===k)
  if(room.space.study||room.key==='reading'){
    for(const [k,title] of [['eastDouble','East Halls'],['garden','Nittany'],['paterno','Café'],['reading','Reading room']]){
      if(data.rooms[k]&&!views.includes(k))add(title+' ↗',()=>publicView(k))
    }
  }
  if(room.space.lab){
    add('Face exit',()=>{publicView('lobby');p.x=-15;p.z=-3.32;p.t=pi/2;p.pitch=-.045;hud()})
    add('Glass doors · G',toggleLab)
  }
  add(room.key==='west'?'Outside  ·  E':'Exit  ·  E',interact)
 }else if(val==='enter')add(door.view==='lobby'?'Enter West Pattee  ·  E':'Enter  ·  E',interact)
 else if(scOffset===63)add('HUB atrium ↗',()=>hcAim('hubShell'))
 else add('Inside the libraries ↗',()=>publicView('commons'))
}

function toggleLab(){const a=publicCache.get(room?.key)?.panels;if(a)a.set(!a.closed,p.x,p.z)}
window.labGlassClosed=()=>!!publicCache.get(room?.key)?.panels?.closed
window.addEventListener('keydown',e=>{if(!e.repeat&&!e.ctrlKey&&!e.altKey&&!e.metaKey&&e.code==='KeyG'&&room?.space?.lab)toggleLab()})

// Crossing these labeled lines swaps the earlier standalone studies at approximate seams.
// Both sets of stairs and the long reading hall use continuous coordinates and real walking.
function readingTransition(dx,dz){
 if(!room?.space||!p.grounded)return false
 const near=(axis,val,w)=>Math.abs(axis-val)<w
 const link=(spot,x,z,t,y)=>{
   const hold={...keys},pitch=p.pitch,exit=roomExit
   publicView(spot);Object.assign(p,{x,z,t,pitch,y,grounded:true});roomExit=exit;Object.assign(keys,hold);return true
 }
 const T=Math.PI
 if(room.key==='reading'){
   if(near(p.y,-4.68,.25)&&p.x> -5.22&&p.x+dx<=-5.22&&Math.abs(p.z)<.94){interact();return true}
   if(near(p.y,-8.42,.25)&&near(p.x,1.4,.86)&&p.z> -31.80&&p.z+dz<=-31.80)return link('commons',2.54,-2.65,p.t+T/2,0)
   if(near(p.y,-4.68,.25)&&Math.abs(p.x)<.85){
      if(p.z> -31.8&&p.z+dz<=-31.8)return link('upper',10.14,-2.66,p.t,3.74)
      if(p.z<31.8&&p.z+dz>=31.8)return link('paterno',0,7.96,p.t+T,0)
   }
 }else if(room.key==='west'){
   if(near(p.y,0,.2)&&near(p.z,-2.65,.68)&&p.x>=2.16&&p.x+dx<2.16)return link('ground',1.4,-31.15,p.t-T/2,-8.42)
   if(near(p.y,3.74,.2)&&near(p.x,10.15,.8)&&p.z<=-2.28&&p.z+dz> -2.28)return link('mallHall',0,-31.14,p.t,-4.68)
 }else if(room.key==='paterno'&&near(p.x,0,.96)&&p.z<=8.57&&p.z+dz>8.57)return link('mallHall',0,31.13,p.t-T,-4.68)
 return false
}
function installPatteeLinks(T,key,env){
 if(env.userData.marked)return
 env.userData.marked=true
 function mark(x,y,z,angle,title,w){
  const cn=document.createElement('canvas');cn.width=640;cn.height=96
  const k=cn.getContext('2d');k.fillStyle='#15364d';k.fillRect(0,0,640,96);k.fillStyle='#dfba72';k.fillRect(0,90,640,6)
  k.fillStyle='#ffffff';k.textAlign='center';k.font='bold 48px Segoe UI';k.fillText(title,320,62,592)
  const tex=new T.CanvasTexture(cn);tex.colorSpace=T.SRGBColorSpace
  const o=new T.Mesh(new T.PlaneGeometry(w,w*.15),new T.MeshBasicMaterial({map:tex}));o.position.set(x,y,z);o.rotation.y=angle;env.add(o)
  for(const t of [-1,1]){
    const b=new T.Mesh(new T.BoxGeometry(.013,.81,.013),new T.MeshBasicMaterial({color:0x343839}))
    b.position.set(x+t*.345*w*Math.cos(angle),y+.55,z-t*.345*w*Math.sin(angle));env.add(b)
  }
 }
 if(key==='west'){
   mark(2.16,2.57,-2.65,Math.PI/2,'Pattee  ·  Ground   ↑',1.58)
   mark(10.15,6.31,-2.28,Math.PI,'Pattee  ·  First   ↑',1.94)
 }
 if(key==='paterno')mark(0,2.62,8.57,Math.PI,'Central Pattee   ↑',2.38)
}
