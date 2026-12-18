const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url')
const args=process.argv.slice(2)
const lib=path.join(__dirname,'..')
;(async()=>{
const b=await chromium.launch({headless:true,executablePath:process.env.EDGE_PATH,args:['--enable-unsafe-swiftshader','--disable-background-networking','--use-angle=swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:1300,height:839}}),errors=[]
p.on('pageerror',e=>{errors.push(String(e));console.log(e.stack.slice(0,600))})
p.on('console',m=>{if(m.type()==='error'){console.log(m.text().slice(0,650));errors.push(m.text().slice(0,260))}})
p.setDefaultTimeout(161000)
await p.goto(pathToFileURL(path.join(lib,'Walk.html')).href+'?visit=brewer#creamBrewers')
await p.waitForFunction(()=>window.explore||document.getElementById('error')?.innerText,null,{timeout:167000})
console.log(await p.evaluate(()=>{if(!window.explore)throw Error(document.getElementById('error').innerText);const q=explore;q.stop=true;return [q.cc.current,q.ccXZ(q.p.x,q.p.z),q.cc.base]}))

await p.waitForFunction(()=>explore.cc.sealReady)
const report=await p.evaluate(()=>{
 let e=explore,o=e.cc,pl=e.p
 const errors=[],log=[],jumps=[]
 const state=()=>[...e.ccXZ(pl.x,pl.z),pl.y-o.base].map(x=>+x.toFixed(3))
 const move=(x,z)=>{
   const [a,b]=e.ccWorld(x,z)
   pl.t=Math.atan2(b-pl.z,a-pl.x)
   e.keys.KeyW=true
   for(let t=Math.hypot(a-pl.x,b-pl.z)/5.35;t>1e-8;t-=1/60)e.step(Math.min(t,1/60))
   e.keys.KeyW=false
   for(let k=0;k<23;k++)e.step(1/60)
   let q=state()
   const ok=Math.hypot(q[0]-x,q[1]-z)<.07&&!e.room&&Math.abs(q[2])<.48
   log.push(q)
   if(!ok)errors.push([[x,z],q])
   return ok
 }
 e.ccAim('creamOutside')
 let points=[[-.92,-4.75],[-.92,-.55],...o.g.testWalk]
 for(const q of points.concat(points.slice(0,-1).reverse(),[[-.92,-9.67]]))if(!move(...q))break
 const terrace=[[.92,-6.21],[.92,-5.22],[.92,-4.16],[.92,-1.77],[5.8,-1.77],[24.34,-1.77],[29.145,-1.77],[29.145,8.984],[29.145,10.412],[27.768,10.412]]
 o.g.views.rightLane=[.92,-8.32,Math.PI/2,0,0]
 e.ccAim('rightLane')
 for(const q of terrace.concat(terrace.slice(0,-1).reverse(),[[.92,-8.32]]))if(!move(...q))break
 e.ccAim('creamWalk')
 for(const q of [[1,-1.71],[1,3.23],[1,-2.87],[1,-3.52],[-2.05,-3.52],[-2.05,-1.61],[-8.698,-1.61],[-8.698,1.389],[-11.07,1.389],[-12.43,1.389],[-14.84,1.389],[-19.84,1.389],[-11.16,1.389],[-8.698,1.389],[-8.698,-1.61],[-2.05,-1.61]])if(!move(...q))break
 e.ccAim('creamCafe')
 for(const q of [[9.32,6.585],[23.53,6.585],[9.32,6.585],[5.05,6.585],[5.05,8.526]])if(!move(...q))break
 // Check a walking approach to the patio through the gap beside each bed.
 e.ccAim('creamCorner')
 for(const q of [[29.012,-2.182],[29.012,6.89],[30.127,6.89],[33.7,6.89],[38.279,6.89],[38.279,22.706],[38.279,6.89],[33.7,6.89],[29.012,6.89]])if(!move(...q))break
 e.ccAim('creamAisle')
 for(const q of [[5.34,3.449],[9.914,3.449],[9.914,6.273],[5.18,6.273],[9.914,6.273]])if(!move(...q))break
 const passage=[]
 for(const v of [9.74,9.83,9.9]){
   o.g.views.testWest=[21.97,v,0,0,0];e.ccAim('testWest')
   for(const x of [23.23,24.465,25.28,25.36,26.12,27.9,29.26,27.9,26.12,25.36,25.28,24.465,22.05]){
     if(!move(x,v))break
     passage.push(state())
   }
 }
 if(passage.length!==39)errors.push(['door travel',passage.length])
 e.ccAim('creamBackDoor')
 for(const pt of [[25.75,9.79],[29.12,9.79],[29.12,6.899],[32.1,6.899],[38.22,6.899],[29.12,6.899],[29.12,9.79],[25.73,9.79],[22.029,9.79]])if(!move(...pt))break
 for(const z of [3.21,6.90,8.25,8.477,10.399]){
   if(e.ccWalkable(25.29,z,0))errors.push(['solid glazing',z])
 }
 for(const z of [8.93,9.43,9.88])if(!e.ccWalkable(25.29,z,0))errors.push(['threshold',z])
 o.g.views.header=[25.292,9.819,0,0,0]
 o.g.views.underCurve=[11.14,6.067,0,0,0]
 o.g.views.atTallEnd=[12.69,6.56,0,0,0]
 for (const z of [2.75,3.7,4.8,5.97,6.39,7.8,9.0,10.1]){
   const x=9.8+1.77*(1-((z-6.39)/4.11)**2)
   if(e.ccCeil(x-.06,z)>3.313||e.ccCeil(x+.06,z)<6.1)errors.push(['curve section',x,z])
 }
 const spawns=Object.keys(o.g.labels).filter(k=>{e.ccAim(k);const [x,z,y]=state();return e.ccHere(pl.x,pl.z,pl.y)&&!e.ccWalkable(x,z,y)})
 if(spawns.length)errors.push(['blocked camera',spawns])
 o.g.views.umb=[37.548,1.51,Math.PI/2,0,0]
 o.g.views.returnCanopy=[28.64,4.781,0,0,0]
 for(const k of ['header','underCurve','atTallEnd','umb','returnCanopy','creamRoute44','creamPickup','creamInside','creamDoor','creamCases','creamCounter','creamCafe','creamQueue','awning','vestibule']){
  if(k==='awning'||k==='vestibule')o.g.views[k]=[-.92,k==='awning'?-1.03:1.09,Math.PI/2,0,0]
  e.ccAim(k);for(let i=0;i<16;i++)e.step(1/60)
  const initial=pl.y,cap=e.ccCeil(...e.ccXZ(pl.x,pl.z))+o.base
  let high=pl.y
  pl.vy=7.94;pl.hop=1;pl.grounded=false
  for(let j=0;j<146;j++){if(j===19){pl.vy=6.75;pl.hop=2}e.step(1/60);high=Math.max(pl.y,high)}
  jumps.push([k,+(high-initial).toFixed(3),+(cap-high-1.868).toFixed(3)])
  if(high>cap-1.867||Math.abs(pl.y-initial)>.06||high-initial<.08)errors.push(jumps.at(-1))
 }

 const walkGround={}
 for(const [k,[x,z]] of Object.entries(o.g.views))if(x< -58){e.ccAim(k);walkGround[k]=state()[2]}
 const traces=[]
 e.ccAim('creamRoute0')
 for(const [name,x,z] of o.g.routeStops.slice(1)){
    let [a,b]=e.ccWorld(x,z)
    pl.t=Math.atan2(b-pl.z,a-pl.x);e.keys.KeyW=true
    for(let t=Math.hypot(a-pl.x,b-pl.z)/5.35;t>1e-8;t-=1/50)e.step(Math.min(t,.02))
    e.keys.KeyW=false
    let [u,v,h]=state()
    traces.push([name,u,v,h])
    if(Math.hypot(u-x,v-z)>.15||!Number.isFinite(h)||e.room){errors.push(['route',name,[u,v,h],[x,z]]);e.ccAim('creamRoute'+traces.length)}
 }
 o.g.views.stairTest=[-46.9,-8.26,Math.PI/2,0,0]
 e.ccAim('stairTest')
 let stairs=[]
 for(const [u,v] of [[-46.9,-6.76],[-46.9,-5.83],[-46.9,-4.81],[-46.9,-4.11],[-46.9,-6.84],[-46.9,-8.25]]){
    let [a,b]=e.ccWorld(u,v)
    pl.t=Math.atan2(b-pl.z,a-pl.x);e.keys.KeyW=true
    for(let t=Math.hypot(a-pl.x,b-pl.z)/5.35;t>1e-8;t-=1/60)e.step(Math.min(t,1/60))
    e.keys.KeyW=false
    for(let j=0;j<36;j++)e.step(1/60)
    const q=state();stairs.push(q)
    if(Math.hypot(q[0]-u,q[1]-v)>.1)errors.push(['stair',q,[u,v]])
 }
 if(Math.abs(stairs[3][2]-.03)>.08)errors.push(['landing',stairs[3]])
 const reverse=[]
 e.ccAim('creamRoute44')
 for(const [name,x,z] of o.g.routeStops.slice(0,44).reverse()){
    let [a,b]=e.ccWorld(x,z);pl.t=Math.atan2(b-pl.z,a-pl.x);e.keys.KeyW=true
    for(let t=Math.hypot(a-pl.x,b-pl.z)/5.35;t>1e-8;t-=1/60)e.step(Math.min(t,1/60))
    e.keys.KeyW=false
    for(let j=0;j<38;j++)e.step(1/60)
    const [u,v,h]=state()
    reverse.push([name,u,v,h])
    if(Math.hypot(u-x,v-z)>.15||!Number.isFinite(h)||e.room)errors.push(['return',name,[u,v,h],[x,z]])
 }
 return {errors,jumps,log,spawns,traces,reverse,stairs,walkGround,passage}
})
console.log(JSON.stringify([report.errors, report.log.length, report.jumps.length,report.traces.length,report.stairs]));fs.writeFileSync(path.join(process.cwd(),'Creamery.json'),JSON.stringify(report,null,2));errors.push(...report.errors)
console.log("graphics",await p.evaluate(()=>[explore.cc.sealReady,explore.cc.g.brewSeals.length,explore.cc.g.brewPrint.length]))
let sn=args.filter(a=>!['travel','audit','live','scan','all'].includes(a))
if(args.includes('all'))sn=await p.evaluate(()=>Object.keys(explore.cc.g.labels))
for(const k of sn){
 let data=await p.evaluate(k=>{let q=explore;if(k.endsWith('Night')){q.setTime(5);q.ccAim(k.slice(0,-5))}else{q.setTime(0);q.ccAim(k)}document.getElementById('hud').hidden=true;q.draw(.02);return q.renderer.domElement.toDataURL('image/jpeg',.92)},k)
 if(['creamBackDoor','creamBackOpen','creamEntryWest','creamUpper'].includes(k)){
 const state=await p.evaluate(()=>[explore.cc.openness,...explore.cc.hinges.map(o=>o.rotation.y)])
 console.log(k,state);if(k==='creamBackOpen'&&state.some((v,i)=>Math.abs(v-(i?0:1))>.001))errors.push(state)
 if(k==='creamBackDoor'&&state[0]!==0)errors.push(state)
}
 const f=Buffer.from(data.split(',')[1],'base64')
 fs.writeFileSync(path.join(process.cwd(),k+'.jpg'),f)
}
if(errors.length)process.exitCode=1
}finally{await b.close()}
})().catch(e=>{console.log(e.stack.slice(0,860));process.exitCode=1})
