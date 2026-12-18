// node HUBCheck.cjs audit travel [hubWide ...]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url')
const args=process.argv.slice(2)
const out=fs.mkdtempSync(path.join(require('os').tmpdir(),'campus3d-hub-'))
console.log('Output:',out)
;(async()=>{
const b=await chromium.launch({headless:true,executablePath:process.env.EDGE_PATH,args:['--enable-unsafe-swiftshader','--disable-background-networking','--use-angle=swiftshader']})
try{
const p=await b.newPage({offline:true,viewport:{width:936,height:614}}),errors=[]
p.on('pageerror',e=>{errors.push(String(e));console.log(e.stack.slice(0,600))})
p.on('console',m=>{if(m.type()==='error'){console.log(m.text().slice(0,650));errors.push(m.text().slice(0,260))}})
await p.goto(pathToFileURL(path.join(__dirname,'..','Walk.html')).href+'#hubShell',{timeout:90000})
await p.waitForFunction(()=>window.explore||document.getElementById('error')?.innerText,null,{timeout:85000})
console.log(await p.evaluate(()=>{
 if(!window.explore)throw Error(document.getElementById('error').innerText)
 const q=explore
 if(q.hc.current!=='hubShell'||q.room)throw Error('HUB bookmark did not open the connected atrium')
 q.stop=true
 return [q.hc.current,q.hcWalking(),q.p.x,q.p.z,q.hcXZ(q.p.x,q.p.z),q.hc.base]
}))
if(args.includes('scan')){
 console.log(await p.evaluate(()=>{
 const q=explore,h=q.hc,b=q.additions.find(b=>b.name==='hub'),r=[]
 q.hcAim('hubOutside')
 for(let j=-44;j<=-22;j++){
   const [X,Z]=q.hcWorld(-22.86,j),c=q.collision(X,Z,h.base+.88,.14)
   r.push([j,...b.local(X,Z).map(n=>n.toFixed(2)),(q.oldFloor(X,Z,h.base+.88)-h.base).toFixed(2),c?.name||c?.label||!!c].join(' '))
 }
 const [x,z]=q.hcWorld(-22.86,-44),a=new THREE.Raycaster(new THREE.Vector3(x,h.base+2.17,z),new THREE.Vector3(-h.s,0,h.c),0,23)
 r.push(a.intersectObjects(q.meshes,false).slice(0,33).map(o=>[o.distance.toFixed(2),o.object.name,o.object.userData.kind]).join(' | '))
 return r.join('\n')
 }))
}
if(args.includes('audit')){
 for(const f of ['SpacesCheck','CeilingCheck']){
   let result=await require('./'+f+'.cjs')(p)
   console.log(f,result.cases?.length||result.routes.length,result.errors.slice(0,4))
   errors.push(...result.errors)
 }
}
if(args.includes('travel')){
 const result=await p.evaluate(()=>{
 const e=explore,o=e.hc,p=e.p,log=[],errors=[]
 const state=()=>[...e.hcXZ(p.x,p.z),p.y-o.base].map(x=>+x.toFixed(3))
 const move=(x,z,h)=>{
   const [a,b]=e.hcWorld(x,z)
   p.t=Math.atan2(b-p.z,a-p.x)
   e.keys.KeyW=true
   for(let t=Math.hypot(a-p.x,b-p.z)/5.35;t>1e-8;t-=1/60)e.step(Math.min(t,1/60))
   e.keys.KeyW=false
   for(let k=0;k<23;k++)e.step(1/60)
   let q=state()
   const ok=Math.hypot(q[0]-x,q[1]-z)<.07&&(h==null||Math.abs(q[2]-h)<.05)&&!e.room
   log.push(q)
   if(!ok)errors.push([[x,z,h],q])
   return ok
 }
 const top=o.g.shell.upper
 const points=[[-22.85,-26.8],[-22.83,-24.6],[-21,-20.5],[-17.1,-15.2],[-13.1,-9.55],[-9.98,-6.13],[-7.09,-1.28],[-6.08,2.11],[-3.86,2.11,0],[-3.86,-8.52,top],[4.3,-8.52,top],[4.3,2.3,0],[2.65,2.42,0]]
 points.unshift([-22.91,-31.46,.797])
 e.hcAim('hubBeyond')
 for(const t of points)if(!move(...t))break
 // Keep walking from the end of the descent. Never use a camera preset on the return.
 move(-.10,3.522,0)
 for(const t of [...points.slice(0,10)].reverse().concat([[-22.96,-37.51]]))if(!move(...t))break
 const runs={}
 const drive=(key,route)=>{
    e.hcAim(key)
    for(let k=0;k<36;k++)e.step(1/60)
    let out=runs[key]=[state()]
    for(const coords of route){
       let ok=move(...coords)
       out.push(state())
       if(!ok){errors.push([key,'failed after',out.length-2]);break}
    }
 }
 const {axis,crossing}=o.g.concourse
 const pt=(u,v)=>{const [a,b,c,s]=o.g.concourse.basis;return [a+c*u-s*v,b+s*u+c*v]}
 const eastway=[[8.1,4.64],[4.47,4.47],[-3.86,2.11,0],...points.slice(0,9).reverse(),[-22.96,-37.51]]
 drive('hubTerrace',axis.slice(1).concat(axis.slice(0,-1).reverse(),crossing.slice(1),eastway))
 drive('hubBeyond',eastway.slice(0,-1).reverse().concat([...crossing].reverse()))
 drive('hubPollock',axis.slice(4,-1).reverse().slice(0,-1).concat([pt(4.67,-22.58),pt(7.76,-22.58),pt(7.76,-7.25)],crossing.slice(9,13),[[14.84,5,top],[13.34,5.9,top]]))
 if(e.data.rooms.hub||e.room)errors.push('old HUB scene')
 const jumps=[]
 o.g.views.hubAwning=[-22.86,-28.55,1.56,.01,.85]
 for(const k of ['hubShade','hubBridge','hubDoor','hubWide','hubShell','hubAwning','hubDining','hubLounge','hubJunction','hubLanding']){
   e.hcAim(k);for(let i=0;i<16;i++)e.step(1/60)
   let base=p.y,head=o.base+e.hcHead(...e.hcXZ(p.x,p.z),p.y-o.base),peak=base
   p.vy=7.94;p.grounded=false;p.hop=1
   for(let i=0;i<146;i++){if(i===19){p.vy=6.75;p.hop=2};e.step(1/60);peak=Math.max(peak,p.y)}
   jumps.push([k,+(peak-base).toFixed(3),+(head-peak-1.868).toFixed(3)])
   if(peak>head-1.867||Math.abs(p.y-base)>.05||peak-base<.1)errors.push([k,peak-base,head-peak-1.868])
 }
 return {log,jumps,errors,runs}
 })
 console.log(JSON.stringify(result));fs.writeFileSync(path.join(out,'route.json'),JSON.stringify(result,null,2),{flag:'wx'});errors.push(...result.errors)
}
for(const k of args.filter(a=>!['travel','audit','live','scan'].includes(a))){
 if(!/^hub[A-Za-z0-9]+$/.test(k))throw Error('Invalid HUB view: '+k)
 let data=await p.evaluate(k=>{let q=explore;q.hcAim(k);document.getElementById('hud').hidden=true;q.draw(.02);return q.renderer.domElement.toDataURL('image/jpeg',.92)},k)
 const f=Buffer.from(data.split(',')[1],'base64')
 fs.writeFileSync(path.join(out,k+'.jpg'),f,{flag:'wx'})
}
if(errors.length)process.exitCode=1
}finally{await b.close()}
})().catch(e=>{console.log(e.stack.slice(0,860));process.exitCode=1})
