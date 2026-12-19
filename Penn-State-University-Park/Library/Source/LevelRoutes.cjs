// Exercise every new leaf with the live movement code. Test each complete
// stair from the second floor in both directions, with and without sprint.
module.exports=async function(page,dest){
 const report=await page.evaluate(()=>{
  const e=explore,p=e.p,{atan2,abs,min,max,hypot}=Math,failures=[]
  const at=()=>e.omLocal().map(n=>+n.toFixed(3))
  let hz,run,steps=0,doorTrips=0,climbs=0
  const start=(x,z,h)=>{
   ;[p.x,p.z]=e.omWorld(x,z);p.y=e.oldBase+2.424+h;p.vy=0;p.grounded=true
   e.omTick(1)
  }
  function leg(name,x,z,h,gate){
   const [u,v]=e.omWorld(x,z)
   p.t=atan2(v-p.z,u-p.x)
   e.keys.KeyW=true;e.keys.ShiftLeft=run
   let swing=1,clearance=5
   for(let t=hypot(u-p.x,v-p.z)/(run?9.9:5.35);t>1e-6;t-=1/hz){
    const dt=min(t,1/hz)
    e.omTick(dt);e.step(dt);steps++
    const [X,Z,H]=e.omLocal()
    if(gate&&hypot(X-gate.cx,Z-gate.cz)<.16)swing=min(swing,gate.rot)
    clearance=min(clearance,e.omTop(X,Z,H)-H)
   }
   e.keys.KeyW=e.keys.ShiftLeft=false
   if(hypot(p.x-u,p.z-v)>.048||abs(at()[2]-h)>.035||e.omHere()!==1||swing<.9||clearance<1.681){
    failures.push({name,run,hz,x,z,h,at:at(),swing,clearance})
    return false
   }
   return true
  }
  e.omAim('omThree')
  const doors=e.om.sides.filter(d=>d.kind==='study')
  for(hz of [24,60,120])for(run of [false,true]){
   for(const i of [-1,1,0]){
    const a=i?i*23.6:9.56,side=i||1,sgn=i?-1:1
    const b=i?-.5:4.58,turn=b+sgn*3.734,back=i?1.67:1.74
    const X=a+.81*side,U=a-.81*side
    const approach=i?[[X,back,4.32]]:[[6.13,.03,4.32],[6.13,2.72,4.32],[X,2.72,4.32]]
    const path=[...approach,[X,turn,7.032],[U,turn,7.032],[U,back,9.744],[X,back,9.744],[X,turn,11.082],[U,turn,11.082],[U,back,12.42]]
    if(!i)path.push([U,3.755,12.42],[2.05,3.755,14.52])
    start(...path[0])
    const dest=path.slice(1).concat(path.slice(0,-1).reverse())
    if(dest.every((pt,j)=>leg('stair '+i+' leg '+j,...pt)))climbs++
   }
   for(const x of [8.5,9.56,10.37]){
    if(!e.omBlock(x,1.6,4.32))failures.push({name:'201 corridor wall',x})
   }
   for(const z of [2.40,2.72,3.04]){
    if(e.omBlock(7.775,z,4.32))failures.push({name:'201 gallery opening',z})
   }
   // Sheets 9/10. The inner rooms beside 423 open from 401, and 419
   // is reached from the short passage, never directly through 417.
   for(const path of [
    [[-25.15,1.76],[-25.15,6.91],[-29.02,6.91]],
    [[.12,1.77],[.12,6.117],[-5.63,6.117]],
    [[.12,1.77],[.12,4.17],[-5.39,4.17]]
   ]){
    start(...path[0],12.42)
    for(const pt of path.slice(1).concat(path.slice(0,-1).reverse()))if(!leg('floor 4 office',...pt,12.42))break
   }
   for(const [x,z] of [[-29.02,5.57],[-5.77,3.08],[-7.86,5.93]]){
    if(!e.omBlock(x,z,12.42))failures.push({name:'missing wall',x,z})
   }
   if(hz===120||hz===24&&run)continue
   for(const d of doors){
    const {cx:x,cz:z,floor:h}=d
    const u=abs(x-d.x)<.18?.69:0,v=u?0:.69
    const name='door '+[x,z,h]
    start(x-u,z-v,h)
    if(leg(name,x+u,z+v,h,d)&&leg(name,x-u,z-v,h,d))doorTrips++
   }
  }
  e.omAim('foyer');e.omTick(1)
  return {climbs,doorTrips,steps,doors:doors.length,failures}
 })
 if(dest)require('fs').writeFileSync(require('path').join(dest,'LevelRoutes.json'),JSON.stringify(report,null,2))
 console.log('Levels B/3/4',JSON.stringify({...report,failures:report.failures.length}),report.failures.slice(0,3))
 if(report.climbs!==18||report.doorTrips!==report.doors*3||report.failures.length)throw Error('Upper stair or door regression')
 return report
}
