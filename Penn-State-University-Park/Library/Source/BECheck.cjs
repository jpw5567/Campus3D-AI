// Exercise both the original room threshold and the outside world transition.
// A return trip that turns around on the top landing is not enough.
module.exports=async function (page,dest){
 const report=await page.evaluate(()=>{
  const e=explore,p=e.p,errors=[],points=[]
  let count=0
  try{
   for(const rate of [24,60,120])for(const run of [false,true])for(const dz of [-.125,0,.125]){
    e.omAim('om018')
    e.keys.ShiftLeft=run;e.keys.KeyW=true
    const z=15.81+dz,x0=-30.13
    for(const [x,v] of [[x0,z],[-34.92,z],[-37.58,z],[-34.91,z],[x0,z],[x0,9.53]]){
     const [X,Z]=e.omWorld(x,v)
     p.t=Math.atan2(Z-p.z,X-p.x)
     let rise=0
     for(let rem=Math.hypot(X-p.x,Z-p.z)/(run?9.9:5.35);rem>1e-6;rem-=1/rate){
      const dt=Math.min(1/rate,rem),h=p.y
      e.omTick(dt); e.step(dt);rise=Math.max(rise,Math.abs(p.y-h))
     }
     const at=e.omLocal().map(t=>+t.toFixed(3)),dist=Math.hypot(X-p.x,Z-p.z),zone=e.omHere()
     if(rate===60&&!run&&dz===0)points.push([x,v,...at,zone])
     if(dist>.04 || rise>.285 || zone!==(x< -36.53?0:1) || x< -36.53&&Math.abs(at[2]+2.21)>.15){
      errors.push({rate,run,dz,x,v,zone,at,rise})
      break
     }
    }
    count++
   }
  }finally{ e.keys.ShiftLeft=e.keys.KeyW=false;e.omAim('foyer');e.omTick(.5) }
  return {count,errors,points}
 })
 if(dest)require('fs').writeFileSync(require('path').join(dest,'BECheck.json'),JSON.stringify(report,null,2))
 console.log("SW exterior stair 018",report.count,"round trips,",report.errors.length,"errors")
 if(report.errors.length)throw Error(JSON.stringify(report.errors.slice(0,3)))
 return report
}
