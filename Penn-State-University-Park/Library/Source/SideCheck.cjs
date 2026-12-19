// Full public threshold and stair routes. Run from OldMainSelfTest.cjs.
module.exports=async function sideCheck(page,dest){
 const fs=require('fs'),path=require('path')
 const results=await page.evaluate(()=>{
 const e=explore,p=e.p,{sin,cos,hypot,atan2,abs}=Math
 const result=[],faults=[],trace=[],seen=new Set()
 const at=()=>e.omLocal().map(a=>Number(a.toFixed(4)))
 for(const dt of [1/24,1/60,1/120])for(const run of [false,true])for(const k of [-1,1]){
  const east=k>0?7.88:6.15
  const approach=[[41.8,east+k*3.13-4.86]]
  for(let j=14;j>=0;j--){
   const t=.164+1.53*j/14
   approach.push([39.85-3.13*cos(t),east+k*3.13*sin(t)-4.86])
  }
  const course=[[-42,2.36],[-36.7,2.36],[-31.86,2.36],[-7.78,0],[0,0],[7.78,0],[31.86,2.16],[36.7,2.16],...approach.reverse()]
  e.omAim('omWest')
  e.teleport(...e.omWorld(...course[0]))
  e.keys.KeyW=true;e.keys.ShiftLeft=run
  let peak=0,gap=0,minOpen=1,direction=1
  function walk([i,j]){
   const [x,z]=e.omWorld(i,j),d=hypot(x-p.x,z-p.z)
   p.t=atan2(z-p.z,x-p.x)
   for(let t=d/(run?9.9:5.35);t>1e-6;t-=dt){
    const q=Math.min(t,dt),old=p.y
    e.omTick(q);e.step(q)
    const [u,v,h]=e.omLocal()
    if(Math.abs(u)<36.3&&Math.abs(u)>31.1&&h>-.18){
     for(const door of e.om.sides){
      if(['outer','vestibule'].includes(door.kind)&&abs(u-door.x)<.24){minOpen=Math.min(minOpen,door.rot);seen.add(door.x)}
     }
    }
    // At 9.9 m/s a 24 Hz frame may traverse two 31 cm treads.
    // The landing and the whole interior still have the one-step limit.
    const maxChange=run&&q>.031&&((u< -37.42)||(u>36.46&&abs(v-2.16)>1.07))?.327:.19
    if(e.room||abs(p.y-old)>maxChange)faults.push(['jump',dt,k,run,direction,i,j,at(),p.y-old])
    peak=Math.max(peak,abs(p.y-old))
   }
   gap=Math.max(gap,hypot(x-p.x,z-p.z))
   if(gap>.058){
    faults.push(['stalled',dt,k,run,direction,i,j,at()])
    return false
   }
   if(dt===1/60&&!run&&k<0)trace.push(at())
   return true
  }
  const out=course.slice(1).every(walk)
  if(out){direction=-1;course.reverse().slice(1).every(walk)}
  e.keys.KeyW=e.keys.ShiftLeft=false
  if(minOpen<.93)faults.push(['door swing',dt,k,run,minOpen])
  result.push({hz:Math.round(1/dt),run,k,peak,gap,minOpen})
 }
 return {result,faults,trace,seen:[...seen]}
 })
 if(dest)fs.writeFileSync(path.join(dest,'SidePaths.json'),JSON.stringify(results,null,2))
 console.log('Roundtrips',results.result.length,'door sets',results.seen,'failures',results.faults.length,results.faults.slice(0,4))
 if(results.faults.length||results.seen.length<4)throw Error('check routes')
 return results
}
