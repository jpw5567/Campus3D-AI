// Exercise each distinct pair/single in both directions with the real
// keyboard stepper. Include re-entry after the door closes on the far side.
module.exports=async function (page,dest){
 const fs=require('fs'),path=require('path')
 const r=await page.evaluate(()=>{
  const e=explore,p=e.p,{atan2,abs,hypot,sign,min}=Math,bad=[],ok=[],thresholds=[]
  const here=()=>e.omLocal().map(q=>Number(q.toFixed(4)))
  const gates=new Map()
  for(const d of e.om.sides){
   if(d.cx===undefined||['court','study','subexit'].includes(d.kind))continue
   const id=[d.kind,d.cx,d.cz,d.floor].join('/')
   if(!gates.has(id))gates.set(id,[])
   gates.get(id).push(d)
  }
  const start=(x,z,h)=>{
   e.omAim(h?'omOffices':'omStudy')
   ;[p.x,p.z]=e.omWorld(x,z);p.y=e.oldBase+2.424+h
   p.vy=0;p.grounded=true
   e.omTick(1)
  }
  function travel(x,z,h,rate,run,gates,id){
   const dest=e.omWorld(x,z)
   const dx=dest[0]-p.x,dz=dest[1]-p.z
   p.t=atan2(dz,dx)
   e.keys.KeyW=true;e.keys.ShiftLeft=run
   let lo=1
   for(let t=hypot(dx,dz)/(run?9.9:5.35);t>1e-6;t-=1/rate){
    const dt=min(1/rate,t)
    e.omTick(dt);e.step(dt)
    const [i,j,y]=e.omLocal()
    for(const d of gates)if(hypot(d.cx-i,d.cz-j)<.225)lo=min(lo,d.rot)
    if(abs(y-h)>(id.startsWith('garden/')?.105:.034)||e.omHere()!==1){bad.push(['escaped',id,rate,run,here()]);break}
   }
   e.keys.KeyW=false;e.keys.ShiftLeft=false
   const err=hypot(p.x-dest[0],p.z-dest[1])
   if(err>.03||lo<.9)bad.push(['blocked or late',id,rate,run,here(),x,z,err,lo])
   return [err,lo]
  }
  for(const [id,group] of gates){
   const {cx:x,cz:z,kind,floor:h}=group[0]
   const pocket=kind==='partition'?e.data.foyer.partitions.find(q=>q[0]===x&&q[1]===z):null
   const u=pocket?pocket[2]:(kind==='suite'||kind==='cross')?sign(x):0
   const v=pocket?pocket[3]:kind==='office'?sign(z-e.wingShift(x)):kind==='rear'||kind==='north'||kind==='garden'?-1:0
   const shallow=kind==='office'&&v<0&&(h>4?[20.80,-16.91,-18.70]:[-14.04,-18.64,21.18,16.24]).some(t=>abs(t-x)<.01)
   // Stay inside the shallow 203 recess on approach.
   const span=pocket?(abs(x-26.78)<.01&&abs(z-12.28)<.01?.62:abs(x-27.15)<.01&&abs(z-4.58)<.01?.77:abs(x)>25?.93:abs(x)>7.8?.80:.84):0
   const a=kind==='garden'?1.32:pocket?span:kind==='office'?1.40:2.36,b=kind==='garden'?.461:pocket?span:shallow?1.04:kind==='north'?1.78:kind==='rear'?2.18:2.62
   for(const rate of [24,60,120])for(const run of [false,true]){
    start(x-u*a,z-v*a,h)
    const out=travel(x+u*b,z+v*b,h,rate,run,group,id+'>')
    e.omTick(1)
    if(b>2.12&&group.some(d=>d.rot>.01))bad.push(['stays open',id,here()])
    const back=travel(x-u*a,z-v*a,h,rate,run,group,id+'<')
    ok.push([id,rate,run,...out,...back])
   }
   start(x,z,h)
   if(group.some(d=>d.rot<.99)||e.omBlock(x,z,h))bad.push(['threshold',id])
   window.dispatchEvent(new KeyboardEvent('keydown',{code:'Space'}))
   window.dispatchEvent(new KeyboardEvent('keyup',{code:'Space'}))
   let top=-100
   for(let j=0;j<90;j++){e.omTick(1/60);e.step(1/60);top=Math.max(top,e.omLocal()[2])}
   const lintel=e.omTop(x,z,h)
   if(top+1.72>lintel+.004||abs(here()[2]-h)>(kind==='garden'?.105:.03))bad.push(['lintel',id,top,lintel,here()])
   thresholds.push([id,top,lintel])
  }
  start(6.369,-6,4.32)
  for(const [x,z] of [[6.369,-9.61],[3.13,-9.61],[3.13,-17],[0,-17],[3.13,-17],[3.13,-9.61],[6.369,-9.61],[6.369,-6]])travel(x,z,4.32,60,false,[],'205')
  start(-6.26,-4,0)
  for(const [x,z] of [[-6.26,-9.53],[0,-9.53],[0,-23],[0,-9.53],[6.26,-9.53],[6.26,-4]])travel(x,z,0,60,false,[],'111')
  // Neither a midpoint jump nor one crossing checks that the adjacent
  // doors connect. Walk entire traversals between the two gallery pairs.
  const loop=[[-6.369,-6],[-6.369,-9.40],[-3.12,-9.40],[-3.12,-11.61],
    [-5.72,-11.61],[-3.12,-11.61],[-3.12,-11.52],[0,-11.52],[0,-11.62],
    [3.13,-11.62],[3.13,-9.61],[6.369,-9.61],[6.369,-6]]
  const long=[...loop.slice(0,4),[-3.12,-22.05],[0,-22.05],[0,-21.47],[3.13,-21.47],[3.13,-17.56],
    [-3.12,-17.56],[-3.12,-16.29],[3.13,-16.29],...loop.slice(-3)]
  for(const points of [loop,long])for(const route of [points,[...points].reverse()]){
   for(const rate of [24,60,120])for(const run of [false,true]){
    start(...route[0],4.32)
    for(const [x,z] of route.slice(1))travel(x,z,4.32,rate,run,[],'West/East '+points.length)
   }
  }
  for(const fps of [24,60,120])for(const run of [false,true]){
   // Approach from just inside the glass doors, turn at the near
   // corner of the frame, then cross the threshold on the new heading.
   start(-5.97,-9.17,4.32)
   travel(-3.12,-10.42,4.32,fps,run,[],'diagonal west')
   travel(-3.12,-10.81,4.32,fps,run,[],'west threshold')
   travel(-3.12,-12.02,4.32,fps,run,[],'into west')
  }
  // Also walk into the frame obliquely at the angle of the West room
  // preset. A round player can slide along the jamb. Check the actual
  // threshold crossing after turning north from that point.
  for(const fps of [24,60,120])for(const run of [false,true]){
   start(-5.97,-9.17,4.32)
   p.t=e.oldA-Math.PI/2+1.04
   e.keys.KeyW=true;e.keys.ShiftLeft=run
   for(let t=3.26/(run?9.9:5.35);t>1e-6;t-=1/fps){
    const dt=min(1/fps,t);e.omTick(dt);e.step(dt)
   }
   e.keys.KeyW=false;e.keys.ShiftLeft=false
   const [x,z]=e.omLocal()
   if(abs(x+3.12)>.15||z> -10.52)bad.push(['west approach',fps,run,here()])
   travel(x,-12.02,4.32,fps,run,[],'west from preset')
  }
  if(gates.size!==122)bad.push(['gate count',gates.size])
  return {bad,ok,thresholds}
 })
 if(dest)fs.writeFileSync(path.join(dest,'Rooms.json'),JSON.stringify(r,null,1))
 console.log('Room roundtrips',r.ok.length,'jump tests',r.thresholds.length,'errors',r.bad.length,JSON.stringify(r.bad.slice(0,9)))
 if(r.bad.length)throw Error('Rooms regression')
 return r
}
