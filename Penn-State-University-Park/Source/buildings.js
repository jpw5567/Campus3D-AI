// Building exteriors follow OPP or surrounding OSM polygons. Detail heights
// and surface styles are estimates wherever the original record omits them.
const walls=new Map(),addresses=[],doors=[],lamps=[],signPages=[]
let oldBase,oldA=-.7745,oldX=179.96,oldZ=166.44
const cacheSign=new Map()
function board(x,y,z,w,h,text,bg='193f60',fg='fff7de',angle=0){
 if(!text)return
 const key=[text,bg,fg].join('/')
 let entry=cacheSign.get(key)
 if(!entry){
  let index=cacheSign.size,slot=index%128,page=floor(index/128),sx=(slot%4)*256,sy=floor(slot/4)*64
  if(!slot)paint('text'+page,1,1024,(g,n,canvas)=>{canvas.height=2048;signPages.push(g)})
  let g=signPages[page]
  g.fillStyle='#'+bg;g.fillRect(sx,sy,256,64);g.fillStyle='#'+fg;g.font='bold 32px Georgia';g.textAlign='center';g.textBaseline='middle'
  g.fillText(text,sx+128,sy+33,235)
  entry=['text'+page,[(sx+2)/1024,1-(sy+62)/2048,(sx+254)/1024,1-(sy+2)/2048]];cacheSign.set(key,entry)
 }
 const a=cos(angle)*w/2,b=sin(angle)*w/2
 const pos=(u,t)=>world(x+u*a,y+t*h*.5,z+u*b)
 face(pos(-1,-1),pos(1,-1),pos(1,1),pos(-1,1),'ffffff',...entry)
}
function bounds(r){
 let x=Infinity,z=Infinity,X=-Infinity,Z=-Infinity
 for(let j=0;j<r.length;j+=2){x=min(x,r[j]);z=min(z,r[j+1]);X=max(X,r[j]);Z=max(Z,r[j+1])}
 return {x,z,X,Z,mx:(x+X)/2,mz:(z+Z)/2}
}
function solid(r,a,b,name){
 const q={...bounds(r[0]),r,a,b,name}
 for(let i=floor((q.x-2)/24);i<=floor((q.X+2)/24);i++)for(let j=floor((q.z-2)/24);j<=floor((q.Z+2)/24);j++){
  const id=i*1000+j;if(!walls.has(id))walls.set(id,[])
  walls.get(id).push(q)
 }
}
function rect(x,z,a,w,d,lo,hi,name){
 const c=cos(a),s=sin(a),pt=(i,j)=>[x+i*w*c/2-j*d*s/2,z+i*w*s/2+j*d*c/2]
 solid([[...pt(-1,-1),...pt(1,-1),...pt(1,1),...pt(-1,1)]],lo,hi,name)
}
function includes(p,x,z,r=0){
 let inside=false
 for(let i=0,j=p.length-2;i<p.length;j=i,i+=2){
  let a=p[i],b=p[i+1],u=p[j]-a,v=p[j+1]-b
  if(r){
   let t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v||1),0,1)
   if((x-a-u*t)**2+(z-b-v*t)**2<r*r)return true
  }
  if((b>z)!=(p[j+1]>z)&&x<a+u*(z-b)/v)inside=!inside
 }
 return inside
}
function collision(x,z,y,r=.34,bottom=1.72){
 const a=walls.get(floor(x/24)*1000+floor(z/24))
 if(!a)return
 for(const v of a)if(x+r>v.x&&x-r<v.X&&z+r>v.z&&z-r<v.Z&&y+.12<v.b&&y+bottom>v.a&&includes(v.r[0],x,z,r)&&!v.r.slice(1).some(h=>includes(h,x,z)))return v
}
function localSolid(x,z,w,d,lo,hi,name){const [a,,b]=world(x,0,z);rect(a,b,atan2(S,C),w,d,lo,hi,name)}
function entrance(x,z,t,name,kind='cafe'){
 const dx=-sin(t),dz=cos(t)
 doors.push({x:x+dx*.9,z:z+dz*.9,t:t+pi/2,name,kind})
}
const heights={319:14.6,556:20.4,639:20.8,653:17.2,909:9.8,1113:16.6,984:12.4,464:22.7,404:17.9,929:10.4,448:13.5}
const red=['red','labs','red','buff','red','modern'],buildTints=['ffffff','ede5d4','f5ecda','fffaf4','e5dddd']
const vendors=data.points.filter(q=>/^(shop|restaurant|pub|cafe|bar|fast_food|ice_cream|pharmacy|bank|bookshop)$/.test(q[0])&&q[3])
const shops=new Map(),frontLots=new Map()
function clearFront(x,z,t,w){
 const outward=(d,left)=>[x-sin(t)*d+cos(t)*left,z+cos(t)*d+sin(t)*left]
 for(const [d,l]of [[1.15,0],[2.73,0],[1.54,w*.46],[1.54,-w*.46]]){
  const [a,b]=outward(d,l)
  for(const r of frontLots.get(floor(a/30)*1000+floor(b/30))||[])if(includes(r,a,b,.53))return false
 }
 return doors.every(q=>hypot(x-q.x,z-q.z)>3.05)
}
function prepFronts(){
 for(const [,h,[r]]of data.b){
  const {x,z,X,Z}=bounds(r)
  for(let i=floor((x-1)/30);i<=floor((X+1)/30);i++)for(let j=floor((z-1)/30);j<=floor((Z+1)/30);j++){
   const key=i*1000+j
   if(!frontLots.has(key))frontLots.set(key,[])
   frontLots.get(key).push(r)
  }
 }
 const m=data.b.map((b,i)=>({...bounds(b[2][0]),i,b})).filter(r=>!r.b[4])
 for(let [k,x,z,n]of vendors){
  if(n==='Berkey Creamery')continue
  let best=13,c
  for(let q of m){
   if(x<q.x-12||x>q.X+12||z<q.z-12||z>q.Z+12)continue
   const d=includes(q.b[2][0],x,z)?0:hypot(x-clamp(x,q.x,q.X),z-clamp(z,q.z,q.Z))
   if(d<best){best=d;c=q;if(!d)break}
  }
  if(c){
   if(!shops.has(c.i))shops.set(c.i,[])
   shops.get(c.i).push({k,x,z,n})
  }
 }
}
function makeBlock([name,height,rings,type,id],index){
 const outline=rings[0],{x,z,X,Z,mx,mz}=bounds(outline),area=(X-x)*(Z-z)
 if(name&&area>90&&!/shelter|station [0-9]|Kiosk|Shed/.test(name))addresses.push({name,x:mx,z:mz,r:Math.min(100,sqrt(area)*.8),id})
 if(id===318||id===1012||id===283)return
 if(id&&/Bus Shelter|Bike Shelter|Canopy|Pavilion \(|Gazebo/.test(name)){
  let a=0,b=0,t=0,w=0
  segments(outline,(x,z,u,v)=>{let d=hypot(u-x,v-z);if(d>w){t=atan2(v-z,u-x);w=d;a=(u+x)/2;b=(v+z)/2}})
  w=clamp(w,2.8,18);let y=terrain(mx,mz)
  frame(mx,y,mz,t);box(0,2.72,0,w,.2,2.32,'3b5361','roof')
  for(let i of [-1,1])box(i*(w/2-.12),1.3,0,.11,2.8,.11,'405362')
  box(0,.5,0,w*.76,.18,.5,'80563b','wood');frame();return
 }
 const small=area<80||/garage$|shed|carport|greenhouse|barn|hut/i.test(type)
 const dwelling=!id&&(/house|detached|residential|bungalow/.test(type)||area<280)&&!shops.has(index)
 const garage=/Parking Deck|parking|Car Park/i.test(name+type)
 const h=clamp(heights[id]||height||(small?3.6:dwelling?pick([5.9,6.5,7.1]):id?(area<590?10.5:area>4400?18.3:14.4):area<580?8.7:13.5),2.8,75)
 const style=small?'brick':garage?'stack':id===556||id===639||id===319||id===984?'buff':id===464||id===653||id===1113?'blueglass':id===909?'red':id===404?'modern':id?pick(red):dwelling?'town':h>20?'modern':pick(['red','buff','modern'])
 const tint=small?pick(['ac8a6c','a6907d','967968']):pick(buildTints)
 let hi=-Infinity,lo=Infinity
 for(let j=0;j<outline.length;j+=2){let y=terrain(outline[j],outline[j+1]);hi=max(y,hi);lo=min(y,lo)}
 let ground=(hi+lo)*.5,top=ground+h,fronts=[],base=lo-1
 if(data.lower[index]){base=hi+(id===436?4.32:3.21);top=max(top,base+1.2)}
 if(id===653)base=13.7 // elevated Westgate link over Atherton
 if(id===985)base=hi+3.2
 if(id===464)base=hi+3.6
 const wallsN=max(1,round(h/3.75))
 section=id&&name?(location.hash==='#blender'?name:'University halls'):'State College'
 if(data.lower[index])blockBase(id,base,index,name)
 for(const ring of rings){
  let A=0
  for(let i=0,j=ring.length-2;i<ring.length;j=i,i+=2)A+=ring[j]*ring[i+1]-ring[i]*ring[j+1]
  for(let i=0,j=ring.length-2;i<ring.length;j=i,i+=2){
   const a=ring[j],b=ring[j+1],c=ring[i],d=ring[i+1],w=hypot(a-c,b-d)
   if(w<.011)continue
   const pt=(x,z,y)=>[x,y,z],blocks=max(1,round(w/(dwelling?3.3:3.74)))
   face(pt(a,b,base),pt(c,d,base),pt(c,d,top),pt(a,b,top),tint,style,[0,(base-ground)/7.5,blocks*.5,(base-ground)/7.5+(top-base)/(h/wallsN*2)])
   if(id&&!small||!id&&!dwelling&&w>6){
    face(pt(a,b,top),pt(c,d,top),pt(c,d,top+.33),pt(a,b,top+.33),garage?'796c66':'c6bda9','concrete')
    if(base<ground&&w>2){
     const dx=(b-d)/w*.055*(A>0?-1:1),dz=(c-a)/w*.055*(A>0?-1:1)
     face(pt(a+dx,b+dz,base),pt(c+dx,d+dz,base),pt(c+dx,d+dz,ground+.52),pt(a+dx,b+dz,ground+.52),'958b7b','stone')
    }
   }
   if(ring===outline&&w>3.2)fronts.push({x:(a+c)*.5,z:(b+d)*.5,t:atan2(d-b,c-a)+(A>0?pi:0),w})
  }
 }
 const roof=pick(['797770','616972','838079','69666b','8b8173'])
 if((dwelling||id===909)&&outline.length===8){
  let u=outline.slice()
  if(hypot(u[0]-u[2],u[1]-u[3])>hypot(u[2]-u[4],u[3]-u[5]))u=u.slice(2).concat(u.slice(0,2))
  let [a,b,c,d]=[0,2,4,6].map(i=>[u[i],top,u[i+1]])
  let ridge=(a,b)=>[mix(a[0],b[0],.5),top+min(4,hypot(a[0]-b[0],a[2]-b[2])*.27),mix(a[2],b[2],.5)]
  let e=ridge(a,b),f=ridge(c,d)
  face(a,b,e,null,'b8997d','brick');face(c,d,f,null,'b8997d','brick');face(d,a,e,f,roof,'roof');face(b,c,f,e,roof,'roof')
 }else flat(rings,top+(id&&!small?.33:0),id&&area>600?'aca79b':roof,'roof')
 if(base>ground)flat(rings,base,'8c8e8f','concrete')
 solid(rings,base,top,name)
 if(!fronts.length||small)return
 fronts.sort((a,b)=>b.w-a.w)
 let first=fronts[0]
 if(id&&area>460&&!data.lower[index]&&![556,653,464,1113,985,819].includes(id)){
  const {x,z,w,t}=first,y=terrain(x,z)
  frame(x,y,z,t)
  if(w>6){
   box(0,1.51,.17,3,3.14,.38,'41596a','glass')
   for(const i of [-1,0,1])box(i*1.45,1.51,.38,.095,3.18,.08,'d8d5c6')
   box(0,3.24,.61,4.5,.25,1.87,'c6bca5','stone')
   if(name&&w>9)board(0,3.88,.25,5.92,.72,name.split(' (')[0])
  }
  if(area>1100&&includes(outline,mx,mz))box(0,top-y+1.26,0,6,1.75,4,'93938b')
  frame()
 }
 if(shops.has(index)){
  const used=new Set()
  const visible=fronts.flatMap(f=>{
    const count=clamp(floor(f.w/7),1,5),w=f.w/count
    return Array.from({length:count},(_,i)=>{
     let d=(i-(count-1)/2)*w
     return {...f,x:f.x+cos(f.t)*d,z:f.z+sin(f.t)*d,w}
    })
  })
  for(const v of shops.get(index)){
   const f=visible.filter(f=>!used.has(f)&&f.w>4.3&&clearFront(f.x,f.z,f.t,min(11.7,f.w*.86))).sort((a,b)=>hypot(a.x-v.x,a.z-v.z)-hypot(b.x-v.x,b.z-v.z))[0]
   if(!f)continue
   used.add(f);const {x,z,t}=f,w=min(11.7,f.w*.86),y=terrain(x,z),c=pick(['254b42','963a26','4d3451','2a465d','82332c'])
   frame(x,y,z,t);box(0,1.7,.18,w,3.43,.37,c)
   for(let j=-1;j<2;j++)box(j*w*.317,1.56,.47,w*.287,2.63,.11,'4b646c','glass')
   box(0,3.4,.76,w+.33,.24,1.66,c)
   board(0,3.24,1.609,w,.9,v.n,c);frame()
   entrance(x,z,t,v.n,/cafe|pub|food|restaurant|bar|ice_cream/.test(v.k)?'cafe':'store')
  }
 }
}

// Models drawn in local survey axes, including steps and street entrances.
function landmarks(){
 frame();section='Old Main'
 oldBase=terrain(oldX-30*sin(oldA),oldZ+30*cos(oldA))+.157
 frame(oldX,oldBase,oldZ,oldA)
 oldMain()
 localSolid(0,7.42,48.8,17.2,-30,oldBase+16,'Old Main')
 localSolid(0,-10,17.4,23,-30,oldBase+16,'Old Main')
 for(const i of [-1,1])localSolid(i*30.1,5.75,11.7,28.6,-30,oldBase+16,'Old Main')
 const [a,,b]=world(0,0,16.2);entrance(a,b,oldA,'Old Main','hall')
 frame(211.84,terrain(211.84,199.56)+.104,199.56,oldA);oldMainSphere()
 frame(153.73,terrain(153.73,231.73)+.116,231.73,oldA);oldMainBell()
 for(const [x,z,f]of [[233.36,243.64,-1],[255.46,221.97,1]]){
  frame(x,terrain(x,z)+.106,z,oldA);oldMainFlags(f)
 }
 frame();flush()
 section='Nittany Lion Shrine';frame(-342.975,terrain(-342.975,130.518)+.13,130.518,-.764)
 nittanyLion();localSolid(0,0,3,1.14,oy,oy+1.66,section)
 addresses.push({name:section,x:-342.975,z:130.518,r:30})
 frame();flush()
 section='Beaver Stadium'
 frame(sx,sy,sz,angleStad);stadium()
 for(const f of [-1,1]){
  localSolid(f*65,0,61,133,sy-2,sy+32,section)
  for(const q of [-1,1])localSolid(f*42,q*92,69,57,sy-3,sy+33,section)
 }
 frame();flush();section='Bryce Jordan Center'
 frame(800.05,terrain(800.05,-1175.8),-1175.8,.62955);jordanCenter()
 localSolid(-13,0,105,104,oy-5,oy+27,section)
 localSolid(-15,0,61,155.5,oy-5,oy+15,section)
 localSolid(-71,0,15,50,oy-5,oy+14,section)
 localSolid(56,0,39,78,oy-10,oy+14,section)
 frame();flush()
 libraryPortico()
 section='Berkey Creamery'
 frame(227.49,terrain(227.49,-627.8)+.106,-627.8,-.953)
 box(0,2.44,.28,20,5.43,.68,'deccaa','stone')
 for(let i=-3;i<=3;i++){
  box(i*2.78,1.95,.76,2.48,3.99,.19,'5c808c','glass')
  box(i*2.78,2,.94,.085,3.8,.12,'d2e2de')
  box(i*2.78,3,.94,2.58,.09,.11,'d2e2de')
 }
 for(let f of [-1,1])box(9.62*f,2.19,1.3,.43,4.85,2.43,'b68c70','brick')
 box(0,4.17,1.64,20.7,.28,3.93,'173651','roof')
 board(0,4.64,3.67,12.68,1.22,'BERKEY CREAMERY','193654')
 entrance(228.53,-627.02,-.953,'Berkey Creamery','cafe');frame()
 section='Allen Street • Memorial Gateway'
 for(let i of [-1,1])for(const [d,r,h]of [[5.25,1.41,3.18],[10.7,1.17,2.14]]){
  const x=278.7+i*d*cos(-.775),z=388.33+i*d*sin(-.775)
  frame(x,terrain(x,z)+.07,z,-.775);box(0,h*.5,0,r,h,r,'a89e88','stone')
  box(0,h+.1,0,r+.35,.26,r+.35,'d1c5aa','stone');box(0,h+.31,0,r+.13,.21,r+.13,'cfc2a9')
  if(d===5.25){board(0,1.85,r*.5+.04,1.24,.6,i===1?'STATE':'PENN','394333','d1bd8c');cyl(0,h+.68,0,.2,.52,'273f44',6);oval(0,h+1.02,0,.25,.33,.25,'fff4cd',7,4,'light')
   box(i*2.68,.38,0,4.38,.93,.63,'ab9b80','stone')
   for(let j=1;j<16;j++)box(i*(.6+j*.286),1.35,0,.037,1.18,.037,'303b40')
   for(let l of [1,1.77])box(i*2.68,l,0,4.31,.067,.055,'364547')
  }
 }
 frame();addresses.push({name:'Allen Street Gates',x:278.7,z:388.33,r:27})
 section='HUB • south patio'
 frame(335.54,terrain(335.54,-1.11)+.07,-1.11,-.85)
 for(let i=-3;i<5;i++){
  box(3.56*i,4.26,.25,3.46,8.95,.62,'426373','glass')
  box(3.56*i,4.26,.66,.142,8.95,.21,'d0cfbf')
 }
 for(let i=0;i<=3;i++)box(1.7,i*2.76,.65,28.57,.18,.27,'b9beb9')
 for(let f of [-1,1])box(2*f,2.07,.89,3.72,4.26,.11,'2c485a','glass')
 box(0,4.5,1.58,15.8,.28,3.57,'657373')
 board(0,5.08,3.37,9.74,1.37,'HUB-ROBESON CENTER')
 frame(339.5,terrain(339.5,2.33)+.09,2.33,-.85)
 for(let i=0;i<7;i++)box(0,.064+i*.164,-i*.73,25-i*.52,.16,.85,'b2977f','concrete')
 for(let i of [-1,1]){
  box(i*13,1.35,-6,.19,3.9,.19,'484c4d')
  board(i*13,2.5,-5.8,3.9,.95,'HUB • ROBESON')
 }
 entrance(336.99,.23,-.85,'HUB-Robeson Center','commons')
 frame();flush()
}
function oldFloor(x,z,feet){
 let h=deckHeight(x,z,feet)
 if(abs(x-oldX)<60&&abs(z-oldZ)<60){
  const [a,b]=relative(x,z,oldX,oldZ,oldA)
  if(b>=15.55&&((abs(a)<14.47&&b<=25.0)||(abs(a)<36&&b<=21.7)))h=max(h,oldBase+2.43)
  if(a>-4.4&&a<3.8&&b>=25&&b<30.25)h=max(h,oldBase+2.43*clamp((30-b)/5,0,1))
 }
 if(abs(x-339.5)<19&&abs(z-2.33)<19){
  let [a,b]=relative(x,z,339.5,2.33,-.85)
  if(abs(a)<11.75&&b> -4.94&&b<.4)h=max(h,terrain(339.5,2.33)+.22+clamp(-b/4.4,0,1)*1.02)
 }
 return libraryFloor(x,z,h)
}

