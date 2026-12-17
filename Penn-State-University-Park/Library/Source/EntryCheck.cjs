// Approach from campus grade, enter each door, exit, then walk the same route back.
module.exports=page=>page.evaluate(()=>{
 const q=explore,p=q.p,errors=[],routes=[],r=n=>Number(n.toFixed(4))
 const {hypot,atan2,cos,sin}=Math
 const loc=()=>[...q.relative(p.x,p.z,q.oldX,q.oldZ,q.oldA),p.y-q.oldBase].map(r)
 let frames=0,checks=0
 function expect(ok,...msg){checks++;if(!ok)errors.push([...msg,loc()])}
 function test(name,label,h,pts){
  q.teleport(...q.toSite(...pts[0]),0,0)
  let gap=0,drift=0
  function follow([u,v]){
   const [x,z]=q.toSite(u,v),d=hypot(x-p.x,z-p.z)
   p.t=atan2(z-p.z,x-p.x)
   q.keys.KeyW=true
   for(let t=d/5.35;t>1e-8;t-=1/60){
    const y=p.y;q.step(Math.min(t,1/60));frames++
    gap=Math.max(gap,Math.abs(p.y-y))
   }
   q.keys.KeyW=false
   drift=Math.max(drift,hypot(p.x-x,p.z-z))
  }
  const start=loc()
  for(const w of pts.slice(1))follow(w)
  const door=loc()
  expect(Math.abs(door[2]-h)<.035&&p.grounded,name,'threshold',h)
  q.interact()
  expect(q.room?.name.endsWith(label),name,'wrong door',q.room?.name)
  if(q.room)q.interact()
  expect(!q.room&&Math.abs(p.y-q.oldBase-h)<.035,name,'exit height')
  for(const w of pts.slice(0,-1).reverse())follow(w)
  expect(gap<.31&&drift<.025&&p.grounded,name,'max change or miss',r(gap),r(drift))
  routes.push({name,start,door,end:loc(),step:r(gap),drift:r(drift)})
 }
 test('north','North entrance',2.331,[[0,-29],[0,-22.18]])
 test('west','West entrance',2.305,[[-42,7.22],[-36.53,7.22]])
 for(const s of [-1,1]){
  test('court '+s,'North court',2.308,[[23*s,-9],[23*s,-1.81]])
  test('lower '+s,'Lower court',-1.652,[[12.752*s,-11],[12.752*s,-1.92]])
  const y=s>0?7.88:6.15
  const path=[[41.8,y+s*3.13]]
  for(let j=14;j>=0;j--){
   const t=.164+1.53*j/14
   path.push([39.85-3.13*cos(t),y+s*3.13*sin(t)])
  }
  path.push([36.7,7.02])
  test('east '+s,'East entrance',2.305,path)
 }
 test('undercroft','East lower entrance',-.923,[[41.8,7.03],[36.63,7.03]])
 const railJumps=[]
 for(const [idx,line] of q.data.sideRails.entries()){
  const j=Math.floor((line.length-1)/2)
  const [x,z]=line[j].map((v,i)=>(v+line[j+1][i])/2)
  const bar=q.barAt(x,z)
  if(!bar){errors.push(['no pipe',idx]);continue}
  q.teleport(...q.toSite(x,z),0,0)
  const start=q.courtHeight(x,z)
  p.y=Number.isFinite(start)&&Math.abs(bar.h-start)<1.35?start+q.oldBase:p.y-.85
  p.vy=7.94;p.hop=1;p.grounded=false
  for(let i=0;i<70;i++)q.step(1/60)
  const miss=Math.abs(p.y-q.oldBase-bar.h)
  expect(miss<.02&&p.grounded,'jump',idx,r(miss))
  railJumps.push({index:idx,bar:loc(),miss:r(miss)})
 }
 return {routes,frames,checks,railJumps,errors}
})
