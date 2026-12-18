// Check the shared source catalog as well as the instances placed in Walk.html.
// Use "catalog" to run the source checks without Playwright.
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),assert=require('node:assert/strict')
const assets=require('../../SharedOutdoor/assets.json')
const placements=require('./outdoor_placements.json')
assert.equal(Object.keys(assets).length,12,'Check catalog size')
for(const [name,asset] of Object.entries(assets)){
 const n=Object.values(asset.mesh).reduce((total,[points,faces])=>{
   assert(points.every(v=>v.length===3&&v.every(Number.isFinite)),name+' vertices')
   assert(faces.every(f=>f.length===3&&f.every(i=>Number.isInteger(i)&&i>=0&&i<points.length)),name+' indices')
   return total+faces.length
 },0)
 assert.equal(n,asset.triangles,name+' triangles')
}
assert.equal(placements.length,19,'Check placement count')
for(const row of placements)assert(Object.hasOwn(assets,row.model),'Missing asset '+row.model)
console.log('Verified 12 catalog meshes and 19 placement records')
;(async()=>{
 if(process.argv.slice(2).some(a=>a==='catalog'||a==='gallery'))return
 const {chromium}=require('playwright')
 const b=await chromium.launch({headless:true,executablePath:process.env.EDGE_PATH,args:['--enable-unsafe-swiftshader','--disable-background-networking']})
 try{
 const p=await b.newPage({viewport:{width:1140,height:702},offline:true})
 p.setDefaultTimeout(90000)
 p.on('pageerror',e=>{console.log(e.stack.slice(0,700));process.exitCode=1})
 p.on('console',m=>{if(m.type()==='error'){console.log(m.text().slice(0,800));process.exitCode=1}})
 const out=fs.mkdtempSync(path.join(require('os').tmpdir(),'campus3d-outdoor-'))
 console.log('Output:',out)
 await p.goto(pathToFileURL(path.join(__dirname,'..','Walk.html')).href+'#check')
 await p.waitForFunction(()=>window.explore||document.getElementById('error').innerText)
 const result=await p.evaluate(()=>{
 const e=window.explore
 if(!e)throw Error(document.getElementById('error').innerText)
 const list=e.scene.children.filter(o=>o.userData.outdoor)
 if(list.length!==5||list.reduce((s,o)=>s+o.count,0)!==19)throw Error('Check exterior counts')
 for(const o of list){
    const set=e.data.outdoor[o.userData.outdoor]
    if(!o.isInstancedMesh||o.count!==set.placements.length)throw Error(o.name)
    for (const [i,{site,pose:[x,y,z,t]}] of set.placements.entries()){
      const [u,v]=e.additions.find(s=>s.name===site).pt(x,y)
      const m=o.instanceMatrix.array.subarray(i*16)
      if(Math.hypot(m[12]-u,m[13]-z-e.oldBase,m[14]-v)>.001)throw Error(o.name+' position')
    }
 }
 return Object.fromEntries(list.map(o=>[o.userData.outdoor,e.data.outdoor[o.userData.outdoor].placements]))
 })
 const expected={}
 for(const row of placements)(expected[row.model]??=[]).push(row)
 assert.deepEqual(result,expected,'Walk.html placements do not match outdoor_placements.json')
 console.log('Verified exterior instances and positions')
 for(const [tag,shot] of Object.entries({'terrace':[-73.05,24.15,-77.75,25.7,0],'charging':[-80.48,24.24,-80.65,27.04,5],'bin':[-67.87,25.44,-65.68,22.966,0]})){
    const data=await p.evaluate(([x,y,tx,ty,t])=>{
       const e=explore,l=e.additions.find(m=>m.name==='library')
       e.setTime(t);e.teleport(...l.pt(x,y),l.a+Math.atan2(ty-y,tx-x),-.31)
       e.camera.fov=55;e.camera.updateProjectionMatrix();e.draw(.001)
       return e.renderer.domElement.toDataURL('image/jpeg',.94)
    },shot)
    fs.writeFileSync(path.join(out,'outdoor-'+tag+'.jpg'),Buffer.from(data.split(',')[1],'base64'),{flag:'wx'})
 }
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
