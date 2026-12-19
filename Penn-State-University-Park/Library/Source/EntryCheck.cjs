// Old Main doors now connect to the campus directly. Check both directions
// with movement input, including the transition to the exterior and back.
// A successful crossing does not establish that the surrounding walls fit.
module.exports=page=>page.evaluate(()=>{
 const q=explore,p=q.p,errors=[],routes=[],r=n=>Number(n.toFixed(4))
 const {hypot,atan2,cos,sin}=Math
 const loc=()=>[...q.relative(p.x,p.z,q.oldX,q.oldZ,q.oldA),p.y-q.oldBase].map(r)
 let frames=0,checks=0
 function expect(ok,...msg){checks++;if(!ok)errors.push([...msg,loc()])}
 function test(name,x,z,path,base=0){
  q.omAim(base<0?'omCellar':'foyer')
  ;[p.x,p.z]=q.omWorld(x,z)
  p.y=q.oldBase+2.424+base
  p.vy=0;p.grounded=true
  const start=q.omLocal(),trace=[]
  let gap=0,drift=0,prev=q.omHere()
  function walk([u,v]){
   const [X,Z]=q.omWorld(u,v)
   p.t=atan2(Z-p.z,X-p.x)
   for(let t=hypot(X-p.x,Z-p.z)/5.35;t>1e-8;t-=1/60){
    const y=p.y,dt=Math.min(t,1/60)
    q.omTick(dt);q.step(dt);frames++
    gap=Math.max(gap,Math.abs(p.y-y))
    const zone=q.omHere()
    if(zone!==prev){trace.push([prev,zone]);prev=zone}
   }
   drift=Math.max(drift,hypot(p.x-X,p.z-Z))
  }
  expect(prev===1,name,'start inside')
  q.keys.KeyW=true
  try{
   path.forEach(walk)
   expect(!q.room&&q.omHere()===0,name,'outside')
   const outside=q.omLocal()
   path.slice(0,-1).reverse().forEach(walk)
   walk([x,z])
   expect(!q.room&&q.omHere()===1,name,'back inside')
   expect(JSON.stringify(trace)==='[[1,0],[0,1]]',name,'unexpected transitions',trace)
   expect(Math.abs(p.y-q.oldBase-2.424-base)<.04,name,'return height')
   expect(gap<.31&&drift<.058&&p.grounded,name,'max change or miss',r(gap),r(drift))
   routes.push({name,start:start.map(r),outside:outside.map(r),end:q.omLocal().map(r),trace,step:r(gap),drift:r(drift)})
  }finally{q.keys.KeyW=false}
 }
 test('north',0,-22.85,[[0,-28]])
 test('west',-31.86,2.36,[[-36.7,2.36],[-42,2.36]])
 for(const s of [-1,1]){
  test('court '+s,22.9*s,q.wingShift(22.9*s),[[22.9*s,-7.39]])
  test('lower '+s,12.752*s,-2.62,[[12.752*s,-7.34]],-3.347)
  const y=(s>0?7.88:6.15)-4.86
  const path=[[36.7,2.16]]
  for(let j=0;j<=14;j++){
   const t=.164+1.53*j/14
   path.push([39.85-3.13*cos(t),y+s*3.13*sin(t)])
  }
  path.push([41.8,y+s*3.13])
  test('east '+s,31.86,2.16,path)
 }
 test('undercroft',32.31,2.171,[[37.12,2.171]],-3.347)
 test('southwest 018',-30.13,9.53,[[-30.13,15.81],[-34.92,15.81],[-37.58,15.81]],-3.347)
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
