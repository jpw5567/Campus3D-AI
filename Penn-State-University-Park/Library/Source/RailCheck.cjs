// Verify all 8 handrails against the playable physics. No rendered changes.
module.exports=page=>page.evaluate(()=>{
 const q=window.explore,checks=[],errors=[]
 const local=()=>q.relative(q.p.x,q.p.z,q.oldX,q.oldZ,q.oldA)
 const step=n=>{for(let j=0;j<n;j++)q.step(1/60)}
 function approach(x,y,theta){
  q.teleport(...q.toSite(x,y),q.oldA+theta,0)
 }
 function jump(){q.p.vy=7.94;q.p.hop=1;q.p.grounded=false}
 const check=(ok,info)=>{checks.push(info);if(!ok)errors.push([info,...local(),q.p.y-q.oldBase])}
 for(const [x,y,du,dv,len,name]of q.railPaths){
  const a=Math.atan2(dv,du),u=x+du*len/2,v=y+dv*len/2,id=name+' '+x.toFixed(2)
  let missing=0,gap=0,last=null
  for(let j=0;j<=100;j++){
   const c=x+du*len*j/100,d=y+dv*len*j/100,bar=q.barAt(c,d)
   if(!bar){missing++;continue}
   if(last!==null)gap=Math.max(gap,Math.abs(last-bar.h))
   last=bar.h
  }
  check(missing===0&&gap<.09,id+' continuous profile')
  approach(u,v,a)
  const h=q.p.y
  jump();step(75)
  check(q.p.grounded&&Math.abs(q.p.y-h)<.003&&Math.abs(h-q.oldBase-(q.barAt(u,v)?.h??-999))<.003,id+' vertical landing')
  const at=(s)=>[x+s*du,y+s*dv]
  const dist=Math.floor((len-.24)*60/5.35),delta=dist*5.35/60
  approach(...at(.12),a+.075)
  q.keys.KeyW=true;step(dist);q.keys.KeyW=false
  const match=(s)=>{
   const [aa,bb]=at(s),[cc,dd]=local()
   return q.p.grounded&&Math.hypot(aa-cc,bb-dd)<.005&&Math.abs(q.p.y-q.oldBase-(q.barAt(aa,bb)?.h??-999))<.01
  }
  check(match(.12+delta*Math.cos(.075)),id+' balance downhill')
  q.keys.KeyS=true;step(dist);q.keys.KeyS=false
  check(match(.12),id+' balance uphill')
  approach(u,v,a)
  q.keys.KeyA=true;step(7);q.keys.KeyA=false;step(60)
  check(q.p.grounded&&!q.barAt(...local())&&q.p.y<h-.12,id+' walk off')
  if(name==='Plaza rail'){
   // Approach from the tread side rather than from the adjacent wall.
   const side=Math.sign(x)*(Math.abs(x)>16?-1:1)
   const s=side*5.35*11/60
   approach(u+dv*s,v-du*s,a+side*Math.PI/2)
   jump();q.keys.KeyW=true;step(11);q.keys.KeyW=false;step(55)
   check(match(len/2),id+' side jump from lower flight')
  }
  if(name==='Stair rail'){
   const dir=Math.sign(x)
   approach(u-dir*1.07,v,dir>0?0:Math.PI)
   jump();q.keys.KeyW=true;step(12);q.keys.KeyW=false;step(54)
   check(match(len/2),id+' side jump from tread')
   q.keys.KeyS=true;step(10);q.keys.KeyS=false;step(55)
   check(q.p.y<h-.65&&!q.barAt(...local()),id+' release onto stairs')
   approach(u-dir*.56,v,dir>0?0:Math.PI)
   q.keys.KeyW=true;step(15);q.keys.KeyW=false
   check((u-local()[0])*dir>.15&&q.p.y<h-.60,id+' prevent walk through')
  }
 }
 return {rails:q.railPaths.length,checks:checks.length,errors}
})
