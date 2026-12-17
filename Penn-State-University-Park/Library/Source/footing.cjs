// Run against the same game API, mesh and physics used by Walk.html.
module.exports=page=>page.evaluate(()=>{
 const q=window.explore,errors=[],cases=[]
 const pos=()=>q.relative(q.p.x,q.p.z,q.oldX,q.oldZ,q.oldA)
 function check(ok,...args){if(!ok)errors.push(args)}
 function start(u,v,yaw=0){
  if(q.mode!=='walk')q.transport(q.mode)
  q.teleport(...q.toSite(u,v),q.oldA-Math.PI/2+yaw,0)
 }
 function walk(name,dist,back=false,rate=60){
  const [u,v]=pos(),p=q.p,theta=p.t-q.oldA
  const n=Math.round(rate*dist/5.35),key=back?'KeyS':'KeyW'
  q.keys[key]=true
  let last=p.y,up=0,down=0
  for(let i=0;i<n;i++){
   q.step(1/rate);up=Math.max(up,p.y-last);down=Math.max(down,last-p.y);last=p.y
  }
  q.keys[key]=false
  const [x,z]=pos(),d=(back?-1:1)*5.35*n/rate
  const err=Math.hypot(u+d*Math.cos(theta)-x,v+d*Math.sin(theta)-z)
  cases.push([name,x,z,p.y-q.oldBase,up,down,err].map(t=>typeof t==='number'?+t.toFixed(3):t))
  check(err<.023&&up<.31&&down<.31&&p.grounded,name,cases.at(-1))
 }
 for(const u of [-4.17,-2.4,0,2.4,4.17]){
  start(u,30.62);walk('up '+u,5.19);walk('down '+u,5.19,true)
 }
 for(const u of [-2.46,0,2.46]){
  start(u,35);walk('to portico '+u,11.5,false,30);walk('back to apron '+u,11.5,true,30)
 }
 for(const a of [-.665,.084,.67]){
  start(28.75*Math.sin(a),21+28.75*Math.cos(a),-a)
  walk('sweep in '+a,2.64);walk('sweep out '+a,2.64,true)
 }
 for(const u of [-4.17,4.17]){
  start(u,27.6,Math.sign(u)*Math.PI/2)
  q.p.vy=7.94;q.p.grounded=false;q.keys.KeyW=true
  for(let k=0;k<80;k++)q.step(1/60)
  q.keys.KeyW=false
  check(q.p.grounded&&Math.abs(pos()[0])>9,'lateral jump',u,pos(),q.p.y)
 }
 for(const side of [-1,1]){
  // Jump from the lane, over the outer rail and onto the narrow stringer.
  start(2.48*side,27.4,side*Math.PI/2)
  q.p.vy=7.94;q.p.grounded=false;q.keys.KeyW=true
  for(let i=0;i<65;i++){if(i===19)q.keys.KeyW=false;q.step(1/60)}
  check(q.p.grounded&&Math.abs(pos()[0]-4.17*side)<.04&&Math.abs(q.p.y-q.oldBase-1.525)<.035,'jump onto edge',side,pos(),q.p.y-q.oldBase)
 }
 let holes=0
 for(let j=0;j<232;j++)for(let i=0;i<480;i++){
  const x=(i+.5)/10-24,z=29.8+(j+.5)/10
  if(!Number.isFinite(q.courtHeight(x,z)))holes++
 }
 check(holes===0,'missing floor samples',holes)
 start(0,38)
 return {columns:['route','endX','endY','endHeight','maxUp','maxDown','horizontalError'],cases,errors,holes,surfaceSamples:232*480,sideJumps:4}
})
