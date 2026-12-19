// Complete a walk from each side room, up to Floor 1 and back.
module.exports=async function(page,dest){
 const result=await page.evaluate(()=>{
  const e=window.explore,p=e.p,{abs,atan2,hypot,max,min}=Math
  const report={trips:0,failures:[]}
  const at=()=>e.omLocal().map(x=>+x.toFixed(3))
  const H=-3.347,L=H*11/20
  try{
   for(const s of [-1,1])for(const run of [false,true])for(const hz of [24,60,120]){
    e.omAim(s<0?'omBWest':'omBEast')
    ;[p.x,p.z]=e.omWorld(s*26.36,.91)
    p.y=e.oldBase+2.424+H
    p.vy=0;p.grounded=true
    e.keys.KeyW=true;e.keys.ShiftLeft=run
    let peak=0
    const route=[[24.68,.91,H],[24.68,-4.1,L],[23.67,-4.1,L],[23.67,1.12,0]]
    for(const [u,v,h] of [...route,...route.slice(0,-1).reverse(),[26.36,.91,H]]){
     const [X,Z]=e.omWorld(s*u,v)
     p.t=atan2(Z-p.z,X-p.x)
     for(let t=hypot(X-p.x,Z-p.z)/(run?9.9:5.35);t>1e-6;t-=1/hz){
      const dt=min(t,1/hz),y=p.y
      e.omTick(dt);e.step(dt)
      peak=max(peak,abs(p.y-y))
     }
     const err=hypot(X-p.x,Z-p.z,p.y-e.oldBase-2.424-h)
     const maxRise=Math.ceil((run?9.9:5.35)/(hz*(2.8/11)))*(-H/20)+.011
     if(err>.04||peak>maxRise||1!==e.omHere()){
      report.failures.push({s,hz,run,u,v,h,at:at(),err,peak,zone:e.omHere()})
      break
     }
    }
    report.trips++
   }
  }finally{
   e.keys.KeyW=e.keys.ShiftLeft=false;e.omAim('foyer');e.omTick(1)
  }
  return report
 })
 if(dest)require('fs').writeFileSync(require('path').join(dest,'BSTest.json'),JSON.stringify(result,null,2))
 console.log('Basement side stairs',result.trips,'round trips, failures',result.failures.length)
 if(result.failures.length)throw Error(JSON.stringify(result.failures.slice(0,3)))
 return result
}
