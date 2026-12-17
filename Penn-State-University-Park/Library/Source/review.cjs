const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url')
;(async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.EDGE_PATH,args:['--enable-unsafe-swiftshader','--disable-background-networking']})
 try{
 const p=await b.newPage({viewport:{width:1216,height:758}})
 let problems=[]
 p.on('pageerror',e=>{console.log(e.stack.slice(0,700));problems.push(e.message)})
 p.on('console',m=>{if(m.type()==='error'){console.log(m.text().slice(0,800));problems.push(m.text())}})
 const root=path.join(__dirname,'..')
 fs.mkdirSync(path.join(root,'images'),{recursive:true})
 await p.goto(pathToFileURL(path.join(root,'Walk.html')).href+'#check')
 await p.waitForFunction(()=>window.explore||document.getElementById('error').innerText,null,{timeout:90000})
 console.log('load',await p.evaluate(()=>window.explore?'OK':document.getElementById('error').innerText))
 if(!await p.evaluate(()=>!!window.explore))throw Error('Startup failed')
 for(const code of process.argv.slice(2)){
   if(code==='test'){
    for(const f of ['RailCheck','footing','SchwabCheck','EntryCheck','CarnegieCheck','MallCheck']){
      const report=await require('./'+f+'.cjs')(p)
      fs.writeFileSync(path.join(root,f+'.json'),JSON.stringify(report,null,1))
      console.log(f,JSON.stringify(report.errors).slice(0,900));if(report.errors.length)process.exitCode=1
    }
    continue
   }
   if(code.startsWith('angle:')){
     const [x,y,h,tx,ty,th,fov]=code.split(':').slice(2).map(Number)
     await p.evaluate(shot=>{explore.additions.find(b=>b.name==='pond').shots[0].splice(2,7,...shot)},[x,y,h,tx,ty,th,fov])
   }
   const s=await p.evaluate(code=>{
    const [i,t=0,ui=0]=code.split('_').map(Number)
    const e=explore;e.setTime(t);if(i>=30)e.schView(i-Math.floor(i/10)-9);else if(i>=20)e.schView(i-11);else if(i===9)e.setVantage(0);else if(i>=10)e.setVantage(i===16?5:i-1);else e.schView(i)
    document.getElementById('hud').hidden=!ui
    e.draw(.001)
    return {img:e.renderer.domElement.toDataURL('image/jpeg',.915),x:e.p.x,z:e.p.z,h:e.p.y-e.oldBase,tri:e.renderer.info.render.triangles}
   },code.startsWith('angle:')?'140':code)
   const file=path.join(root,'images','view'+(code.startsWith('angle:')?code.split(':')[1]:code)+'.jpg')
   if(code.endsWith('_1')){await p.evaluate(()=>explore.draw(.001));await p.screenshot({path:file,quality:89})}
   else fs.writeFileSync(file,Buffer.from(s.img.split(',')[1],'base64'))
   console.log(code,s.x,s.z,s.h,s.tri)
 }
 if(problems.length)process.exitCode=1
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
