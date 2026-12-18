// Use the real movement loop. All distances and heights are in Old Main's local metres.
module.exports=page=>page.evaluate(()=>{
 const q=window.explore,p=q.p,errors=[],results={columns:0,landings:0,exits:0,approaches:0,slides:0,errors}
 const pos=()=>q.relative(p.x,p.z,q.oldX,q.oldZ,q.oldA)
 function tick(n,rate){for(let j=0;j<n;j++)q.step(1/rate)}
 function start(a,b,angle){
  q.teleport(...q.toSite(a,b),q.oldA+angle,0)
 }
 for(let j=0;j<8;j++)for(const y of (j===0||j===7?[17.7,21.03]:[21.03])){
  const x=(j-3.5)*2.98
  results.columns++
  for(const rate of [24,60,120])for(let side=0;side<8;side++){
   const angle=side*Math.PI/4,du=Math.cos(angle),dv=Math.sin(angle)
   const check=(ok,why)=>{
    if(!ok)errors.push({why,x,y,rate,side,position:[...pos(),p.y-q.oldBase].map(n=>+n.toFixed(3))})
   }
   const radius=()=>{const [a,b]=pos();return Math.hypot(a-x,b-y)}
   // Jump inwards, releasing the movement key over a face or a corner.
   const frames=Math.max(2,Math.round(.45*rate/5.35))
   const goal=side%2?.75*Math.SQRT2:.842
   const from=goal+frames*5.35/rate
   start(x+du*from,y+dv*from,angle+Math.PI)
   p.vy=7.94;p.grounded=false;q.keys.KeyW=true;tick(frames,rate)
   q.keys.KeyW=false;tick(rate,rate)
   check(p.grounded&&Math.abs(p.y-q.oldBase-2.68)<.003&&Math.abs(radius()-goal)<.01,'land on stone')
   check(!q.collision(p.x,p.z,p.y,.16),'land outside shaft')
   results.landings++
   q.keys.KeyS=true;tick(frames,rate);q.keys.KeyS=false;tick(rate/2,rate)
   check(radius()>goal+.35&&p.grounded&&Math.abs(p.y-q.oldBase-2.4)<.003,'step off')
   results.exits++
   // A straight approach must stop at the round shaft, then allow a retreat.
   start(x+du*1.33,y+dv*1.33,angle+Math.PI)
   q.keys.KeyW=true;tick(rate/2,rate);q.keys.KeyW=false
   check(radius()>=.828&&radius()<.86&&p.grounded&&Math.abs(p.y-q.oldBase-2.68)<.003,'shaft contact')
   q.keys.KeyS=true;tick(frames,rate);q.keys.KeyS=false;tick(rate/2,rate)
   check(radius()>1.18&&p.grounded&&Math.abs(p.y-q.oldBase-2.4)<.003,'reverse from shaft')
   results.approaches++
   // A diagonal push must glide around the shaft, not pin the player.
   start(x+du*.842,y+dv*.842,angle+Math.PI*.75)
   q.keys.KeyW=true;tick(frames,rate);q.keys.KeyW=false
   const [a,b]=pos()
   check((b-y)*du-(a-x)*dv>.25&&radius()>=.828,'slide around shaft')
   results.slides++
  }
 }
 start(0,19,0)
 return results
})
