// Exercise the exported campus in the real game, including the steps.
module.exports=page=>page.evaluate(()=>{
 const q=explore,p=q.p,err=[],check=(ok,...a)=>{if(!ok)err.push(a)}
 const entries=q.doors.filter(d=>d.view),routes=[]
 check(!Object.hasOwn(q.data.rooms,'hub'),'standalone HUB still included')
 check(!entries.some(d=>['hub','food','gallery'].includes(d.view)),'old HUB entry still active')
 check(entries.length===4+Number(!!q.data.rooms.eastDouble)+Number(!!q.data.rooms.garden),'public doors',entries.length)
 for(const d of entries){
   q.teleport(d.x,d.z,d.t)
   const y=p.y
   check(!q.collision(p.x,p.z,y,.155),'blocked door',d.name)
   q.interact()
   check(q.room?.spot===d.view,'wrong room',d.name,q.room?.name)
   if(q.room)q.interact()
   check(!q.room&&Math.hypot(p.x-d.x,p.z-d.z,p.y-y)<.05,'exit',d.name)
 }
 for(const g of Object.values(q.data.rooms))for(const [key,pos] of Object.entries(g.views)){
   q.publicView(key)
   q.step(1/60)
   check(Math.abs(p.y-pos[4])<.03,'spawn',key,p.y,pos[4])
   const x=p.x,z=p.z
   q.keys.KeyW=true;for(let i=0;i<6;i++)q.step(1/60);q.keys.KeyW=false
   check(Math.hypot(p.x-x,p.z-z)>.29,'blocked start',key,p.x,p.z)
 }
 function route(key,points){
   q.publicView(key)
   const xy=()=>[p.x,p.z,p.y].map(i=>Math.round(i*100)/100)
   for(const [x,z,y] of points){
     p.t=Math.atan2(z-p.z,x-p.x)
     q.keys.KeyW=true
     for(let t=Math.hypot(x-p.x,z-p.z)/3.5;t>1e-7;t-=1/60)q.step(Math.min(t,1/60))
     q.keys.KeyW=false
     for(let i=0;i<14;i++)q.step(1/60)
     const ok=Math.hypot(x-p.x,z-p.z,p.y-y)<.047
     check(ok,key,'missed',[x,z,y],xy())
     if(!ok)return
   }
   routes.push([key,xy()])
 }

 route('lobby',[[-15,-2.60,0],[-8,-2.60,0],[-3,-2.60,0],[0,-2.60,0],[0,1,0],[0,5,0]])
 route('commons',[[-3,-2.6,0],[0,-2.6,0],[0,6.711,0],[5.777,6.711,0],[5.777,3.1,0],[4.78,3.19,0]])
 route('theater',[[5.777,3.1,0],[5.777,6.711,0],[0,6.711,0],[0,-2.6,0],[-3,-2.6,0],[-3,-5.4,0],[10,-5.4,3.74],[10,-2.7,3.74]])
 route('upper',[[10,-5.4,3.74],[-3,-5.4,0],[-3,-2.6,0],[-15,-2.6,0],[-15,-1.4,0]])
 route('entry',[[0,3.93,0],[-2.85,3.93,0],[-2.875,2.728,0]])
 route('main',[[0,6.76,0],[-3.481,6.76,0],[-3.481,7.86,0],[-4.14,7.86,0]])
 route('collab',[[0,6.699,0],[0,-2.6,0]])
 route('reading',[[0,-12.9,0]])
 route('stacks',[[0,-6.25,0]])
 if(!q.data.rooms.paterno.study)route('paterno',[[0,-7,0]])
 for(const g of Object.values(q.data.rooms))if(g.study){
    const key=Object.keys(g.labels)[0]
    route(key,g.testWalk.slice(1))
 }
 if(q.room)q.interact()
 return {entries:entries.map(d=>d.name),routes,errors:err}
})
