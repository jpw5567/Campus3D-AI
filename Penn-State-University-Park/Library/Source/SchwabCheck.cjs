// Run inside Walk.html#check through review.cjs. Use the live movement loop
// and registered triangles, with no second copy of the collision algorithm.
module.exports=page=>page.evaluate(()=>{
 const q=window.explore,{p}=q,errors=[],routes=[]
 const {abs,hypot,cos,sin,atan2,PI}=Math
 const speed=5.35,fps=60,step=speed/fps
 const fromSch=()=>q.inSch(p.x,p.z)
 const fromOld=()=>q.relative(p.x,p.z,q.oldX,q.oldZ,q.oldA)
 const height=()=>p.y-q.oldBase
 const fixed=x=>Number.isFinite(x)?+x.toFixed(4):String(x)
 const origin=q.schWorld(0,0),axis=q.schWorld(1,0)
 const angle=atan2(axis[1]-origin[1],axis[0]-origin[0])
 let checks=0,samples=0,holes=0
 function assert(ok,what,...details){
  checks++
  if(!ok)errors.push([what,...details,{sch:fromSch().map(fixed),old:fromOld().map(fixed),
    h:fixed(height()),grounded:p.grounded,mode:q.mode}])
 }
 const place=(u,v,a=-PI/2)=>q.teleport(...q.schWorld(u,v),angle+a,0)
 const stepN=n=>{for(let i=0;i<n;i++)q.step(1/fps)}
 const jump=()=>{p.vy=7.94;p.hop=1;p.grounded=false}
 function hold(key,n){
  q.keys[key]=true
  try{stepN(n)}finally{q.keys[key]=false}
 }
 // Travel in one uninterrupted segment, including a fractional final frame.
 // This lets the next segment start where walking actually finished.
 function walk(name,[x,z],rate=fps,back=false){
  const dx=x-p.x,dz=z-p.z,d=hypot(dx,dz),duration=d/speed
  const key=back?'KeyS':'KeyW'
  p.t=atan2(dz,dx)+(back?PI:0)
  let rise=0,drop=0,air=0
  const start=height()
  q.keys[key]=true
  try{
   for(let k=0;k<Math.ceil(duration*rate);k++){
    const dt=Math.min(1/rate,duration-k/rate)
    if(dt<=1e-9)break
    const y=p.y
    q.step(dt)
    rise=Math.max(rise,p.y-y);drop=Math.max(drop,y-p.y)
    if(!p.grounded)air++
   }
  }finally{q.keys[key]=false}
  const drift=hypot(p.x-x,p.z-z)
  const result={name,metres:fixed(d),start:fixed(start),end:fixed(height()),
    maxUp:fixed(rise),maxDown:fixed(drop),miss:fixed(drift),air}
  routes.push(result)
  assert(drift<.025&&rise<.31&&drop<.31&&p.grounded&&q.mode==='walk',name,result)
  return drift<.025
 }
 const pressed=()=>document.querySelector('#shotbar button[aria-pressed="true"]:not([hidden])')
 const swap=()=>document.querySelector('#shotbar button.swap:not([hidden])')
 // Click the actual navigation controls so a stale page or wrong bookmark fails.
 q.schView(0)
 assert(q.mode==='walk'&&pressed()?.dataset.shot==='schwab','Schwab start view')
 const start=[p.x,p.z]
 swap()?.click()
 const [oa,ob]=fromOld()
 assert(q.mode==='walk'&&hypot(oa,ob-80)<.02&&
   document.getElementById('comparison').textContent.includes('Old Main'),'switch to Old Main lawn')
 swap()?.click()
 assert(hypot(p.x-start[0],p.z-start[1])<.02&&pressed()?.dataset.shot==='schwab','return to Schwab')
 q.schView(1)
 assert(pressed()?.dataset.shot==='entrance'&&q.mode==='walk','entrance bookmark')
 const [ax,az]=fromSch()
 hold('KeyW',8)
 assert(hypot(fromSch()[0]-ax,fromSch()[1]-az)>.67&&p.grounded,'leave entrance bookmark on foot')

 // The lower stair is split by a central handrail. The upper stair has two
 // handrails and three distinct aisles. Use a real approach for every aisle.
 for(const x of [-4.81,0,4.81]){
  const name='upper '+x
  place(x,26.5)
  walk(name+' climb',q.schWorld(x,21.36))
  assert(abs(height()-4.05)<.025,name+' vestibule grade')
  walk(name+' descend',q.schWorld(x,26.5),30,true)
  assert(abs(height()-2.65)<.04,name+' middle landing grade')
 }
 for(const x of [-4.81,-1.17,1.17,4.81]){
  const name='approach '+x
  place(x,31.42)
  walk(name+' lower flight',q.schWorld(x,26.6),30)
  assert(abs(height()-2.65)<.04,name+' lower flight grade')
  walk(name+' through to entry',q.schWorld(x,21.44))
  assert(abs(height()-4.05)<.025,name+' top grade')
  walk(name+' both flights down',q.schWorld(x,31.42),fps,true)
 }
 // Reject discontinuities even if a longer walking stride would skip them.
 // Negative infinity removes the campus terrain fallback for this check.
 let largestJump=0
 for(const x of [-6.9,-4.81,-1.17,1.17,4.81,6.9]){
  let last=null
  for(let i=0;i<=870;i++){
   const h=q.schFloor(...q.schWorld(x,21.36+i*.01),-Infinity)-q.oldBase
   samples++
   if(!Number.isFinite(h)){holes++;last=null;continue}
   if(last!==null)largestJump=Math.max(largestJump,abs(last-h))
   last=h
  }
 }
 assert(!holes&&largestJump<.22,'continuous approach triangles',holes,fixed(largestJump))
 assert(q.schPoles.length===3,'two upper rails and one lower rail',q.schPoles.length)
 for(const [x,a,b] of q.schPoles){
  const id='rail '+x,mid=(a+b)/2,dir=x<0?-1:1
  let last=null,missing=0,gap=0
  for(let i=0;i<=100;i++){
   const v=i===100?b:a+(b-a)*i/100
   const bar=q.onSchRail(x,v)
   if(!bar||!Number.isFinite(bar.h)){missing++;continue}
   if(last!==null)gap=Math.max(gap,abs(last-bar.h))
   last=bar.h
  }
  assert(!missing&&gap<.09,id+' continuous pipe',missing,fixed(gap))
  const onTop=v=>{
   const [u,w]=fromSch(),bar=q.onSchRail(x,v)
   return !!bar&&p.grounded&&hypot(u-x,w-v)<.008&&abs(height()-bar.h)<.01
  }
  place(x,mid,PI/2)
  const h=height()
  jump();stepN(72)
  assert(onTop(mid),id+' vertical landing')
  const first=a+.13,offset=.075,n=Math.floor((b-a-.26)/step)
  place(x,first,PI/2+offset)
  hold('KeyW',n)
  assert(onTop(first+n*step*cos(offset)),id+' balance downhill')
  hold('KeyS',n)
  assert(onTop(first),id+' balance uphill')
  // Jump from the adjacent stair through a 1.07 metre lateral arc.
  place(x-dir*12*step,mid,dir===1?0:PI)
  jump();hold('KeyW',12);stepN(55)
  assert(onTop(mid),id+' jump from tread')
  hold('KeyS',10);stepN(55)
  assert(p.grounded&&!q.onSchRail(...fromSch())&&height()<h-.45,id+' step off to tread')
  place(x-dir*.56,mid,dir===1?0:PI)
  hold('KeyW',15)
  assert((x-fromSch()[0])*dir>.14&&height()<h-.45,id+' block walking through')
 }
 // No teleport between halls. Stay outside the chain posts and follow the
 // west edge of Old Main to the open strip across the armillary terrace.
 place(4.81,21.44,PI/2)
 const link=[
  ['down to Mall',q.schWorld(4.81,31.45)],
  ['past the auditorium',q.schWorld(20.84,31.45)],
  ['toward Old Main',q.toSite(-43,32.5)],
  ['cross the terrace',q.toSite(-2.44,32.5)],
  ['climb Old Main',q.toSite(-2.44,23.5)]
 ]
 let joined=true
 for(const [name,to] of link)if(!walk(name,to)){joined=false;break}
 if(joined)assert(abs(height()-2.4)<.08,'arrive at Old Main portico')
 q.schView(0)
 return {rails:q.schPoles.length,checks,samples,holes,largestJump:fixed(largestJump),joined,routes,errors}
})
