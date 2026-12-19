// Basement links are tested from the actual lower landing of 012 and
// back out through three different existing exterior stoops.
module.exports=async function(page,dest){
 const result=await page.evaluate(()=>{
  const e=window.explore,p=e.p,{abs,atan2,hypot,max,min}=Math
  const report={doors:0,trips:0,failures:[],points:[]}
  const at=()=>e.omLocal().map(x=>+x.toFixed(3))
  const cases=[
   ['018 return',[-30.13,9.53],[[-30.13,15.78],[-34.35,15.78],[-30.13,15.78],[-30.13,9.53]]],
   ['012 to 001 to front stairs',[0,-23.23],[[0,-9],[-6.1,-9],[-6.1,.91],[0,.91],[0,8.52],[0,.91],[-6.1,.91],[-6.1,-9],[0,-9],[0,-23.23]]],
   ['018 to west return',[-30.13,10.55],[[-26.15,10.55],[-26.15,4.72],[-23.1,4.72],[-23.1,.91],[-29.15,.91],[-23.1,.91],[-23.1,4.72],[-26.15,4.72],[-26.15,10.55],[-30.13,10.55]]],
   ['East undercroft',[32.31,2.171],[[37.12,2.171],[32.31,2.171]]],
   ['West light well',[-12.752,-2.62],[[-12.752,-7.34],[-12.752,-2.62]]],
   ['East light well',[12.752,-2.62],[[12.752,-7.34],[12.752,-2.62]]]
  ]
  const active=e.om.sides.filter(d=>d.kind==='subexit')
  report.doors=active.length
  if(active.length!==4)report.failures.push({name:'exterior leaves',found:active.length})
  try{
   for(const [name,[x,z],legs] of cases)for(const run of [false,true])for(const hz of [24,60,120]){
    e.omAim('omCellar')
    ;[p.x,p.z]=e.omWorld(x,z)
    p.y=e.oldBase+2.424-3.347
    p.vy=0;p.grounded=true
    e.keys.KeyW=true;e.keys.ShiftLeft=run
    let peak=0,swing=1
    for(const [u,v] of legs){
     const [X,Z]=e.omWorld(u,v)
     p.t=atan2(Z-p.z,X-p.x)
     for(let t=hypot(X-p.x,Z-p.z)/(run?9.9:5.35);t>1e-6;t-=1/hz){
      const dt=min(t,1/hz),y=p.y
      e.omTick(dt);e.step(dt)
      const [a,b]=e.omLocal()
      for(const d of active)if(hypot(a-d.cx,b-d.cz)<.26)swing=min(swing,d.rot)
      peak=max(peak,abs(p.y-y))
     }
     const err=hypot(X-p.x,Z-p.z)
     const goal=u>36.81||abs(u)>11&&v< -7.21?0:1
     // Sprinting at 24 Hz can cross two treads in one rendered frame.
     const [stride,rise]=name==='018 return'?[.33,1.114/11]:[.28,.729/4]
     const maxRise=Math.ceil((run?9.9:5.35)/(hz*stride))*rise+.011
     if(err>.04||peak>maxRise||swing<.88||goal!==e.omHere()){
      report.failures.push({name,hz,run,u,v,at:at(),err,swing,peak,zone:e.omHere()})
      break
     }
    }
    report.trips++
   }
   for(const [x,z] of [[0,0],[13.88,.91],[28.82,3.99],[33.2,-1.7],[28.55,-1.7],[13.84,-3.08],[0,-15.3],[-30.52,-2.47],[-28.73,9.54],[-14.45,5.95]]){
    if(e.omBlock(x,z,-3.347)||abs(e.omFloor(x,z,-3.347)+3.347)>.012)report.failures.push({name:'room label blocked',x,z})
    else report.points.push([x,z])
   }
  }finally{
   e.keys.KeyW=e.keys.ShiftLeft=false;e.omAim('foyer');e.omTick(1)
  }
  return report
 })
 if(dest)require('fs').writeFileSync(require('path').join(dest,'CellarCheck.json'),JSON.stringify(result,null,2))
 console.log('Basement',result.trips,'round trips,',result.points.length,'labels, failures',result.failures.length)
 if(result.failures.length)throw Error(JSON.stringify(result.failures.slice(0,3)))
 return result
}
