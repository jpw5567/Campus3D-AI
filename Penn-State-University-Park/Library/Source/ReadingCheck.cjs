// node ReadingCheck.cjs [lab | audit] [mesh] [reading ...]
// mesh exports the loaded geometry to a new reading-mesh.json in the current directory.
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{pathToFileURL}=require('url')
;(async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.EDGE_PATH,args:['--enable-unsafe-swiftshader','--disable-background-networking','--use-angle=swiftshader']})
 try{
 const p=await b.newPage({viewport:{width:1056,height:707},offline:true})
 const args=process.argv.slice(2),errs=[],lab=args.includes('lab')
 for (let event of ['pageerror','crash'])p.on(event,e=>{console.log(String(e).slice(0,520));errs.push(event)})
 p.on('console',m=>{if(m.type()==='error'){console.log(m.text().slice(0,770));errs.push(m.text())}})
 const spot=lab?'main':'reading'
 await p.goto(pathToFileURL(path.join(__dirname,'..','Walk.html')).href+'#inside-'+spot,{timeout:90000})
 await p.waitForFunction(()=>window.explore||document.getElementById('error')?.innerText,null,{timeout:85000})
 console.log(await p.evaluate(()=>window.explore?['ready',explore.room?.spot]:document.getElementById('error')?.innerText))
 if(!await p.evaluate(()=>!!window.explore))throw Error('no scene')
 if((await p.evaluate(()=>explore.room?.spot))!==spot)throw Error('Unexpected starting location for '+spot)
 if(lab){if(errs.length)process.exitCode=1;return}
 const out=fs.mkdtempSync(path.join(require('os').tmpdir(),'campus3d-reading-'))
 console.log('Output:',out)
 await p.evaluate(()=>{explore.stop=true;explore.publicView('reading')})
 if(args.includes('audit')){
   const report=await require('./SpacesCheck.cjs')(p)
   console.log('regressions',JSON.stringify(report.errors).slice(0,500));errs.push(...report.errors)
   const q=await p.evaluate(()=>{
    const q=explore,r=q.data.rooms.reading,t=q.p,results=[]
    function route(key,steps){
      q.publicView(key)
      const start=steps[0],fail=[]
      Object.assign(t,{x:start[0],z:start[1],y:start[2],grounded:true,vy:0})
      for(const [x,z,y] of steps.slice(1)){
        t.t=Math.atan2(z-t.z,x-t.x);q.keys.KeyW=true
        for(let sec=Math.hypot(x-t.x,z-t.z)/3.5;sec>.00001;sec-=1/60)q.step(Math.min(sec,1/60))
        q.keys.KeyW=false;for(let j=0;j<15;j++)q.step(1/60)
        if(Math.hypot(x-t.x,z-t.z,y-t.y)>.05){fail.push([[x,z,y],[t.x,t.z,t.y]]);break}
      }
      results.push({key,count:steps.length,error:fail})
    }
    let full=[...r.groundTest,...r.middleTest.slice(1),[9.975,0,-4.68],...r.stairsTest.slice(2),[0,0,0],[0,-32.87,0],[0,32.87,0],[0,0,0],[25,0,0]]
    route('ground',full);route('rrStacks',[...full].reverse());route('groundEast',r.groundEastTest)
    const go=(key,x,z,y,targ,yaw)=>{
      q.publicView(key);Object.assign(t,{x,z,y,t:yaw,vy:0,grounded:true});q.keys.KeyW=true
      for(let i=0;i<10;i++)q.step(1/60)
      q.keys.KeyW=false;results.push({key,targ,here:q.room?.key,error:q.room?.key!==targ?[t.x,t.z,t.y]:[]})
    }
    go('ground',1.4,-31.58,-8.42,'west',-Math.PI/2)
    go('commons',2.46,-2.65,0,'reading',Math.PI)
    go('mallHall',0,-31.58,-4.68,'west',-Math.PI/2)
    go('upper',10.14,-2.5,3.74,'reading',Math.PI/2)
    go('mallHall',0,31.58,-4.68,'paterno',Math.PI/2)
    go('paterno',0,8.41,0,'reading',Math.PI/2)
    return {results,counts:Object.fromEntries(Object.entries(r.layout).map(([k,v])=>[k,v.length])),stairs:r.stairsTest,lower:r.groundTest}
   });const bad=q.results.filter(a=>a.error.length);errs.push(...bad);console.log('routes',JSON.stringify(q.results.slice(0,3)),JSON.stringify(bad).slice(0,450))
   fs.writeFileSync(path.join(out,'route-checks.json'),JSON.stringify({q,report},null,2),{flag:'wx'})
 }
 if(args.includes('mesh')){
    const size=await p.evaluate(()=>{window.jsout=JSON.stringify(readingExport());return jsout.length})
    const file=path.resolve('reading-mesh.json')
    const fd=fs.openSync(file,'wx')
    try{
      for(let start=0;start<size;start+=3000000)fs.writeFileSync(fd,await p.evaluate(i=>jsout.slice(i,i+3000000),start))
    }finally{fs.closeSync(fd)}
    console.log('mesh',size,file)
 }
 for(let arg of args){
   if(arg==='ui'){await p.evaluate(()=>{explore.publicView('reading');document.getElementById('hud').hidden=false;explore.draw(.001)});await p.screenshot({path:path.join(out,'interface.jpg'),quality:90});continue}
   if(['live','mesh','audit'].includes(arg))continue
   if(!/^[a-zA-Z][a-zA-Z0-9]*(_[0-5])?$/.test(arg))throw Error('Invalid reading view: '+arg)
   const q=await p.evaluate(s=>{
     const [name,t]=s.split('_'),e=explore
     e.publicView(name==='angle'?'reading':name);e.setTime(+t||0)
     if(name==='angle'){Object.assign(e.p,{x:-.7374,z:2.7614,t:-Math.PI/2+.10994,pitch:.04633,y:-.268});e.camera.fov=50.38;e.camera.updateProjectionMatrix()}
     document.getElementById('hud').hidden=true
     e.draw(.001)
     return {shot:e.renderer.domElement.toDataURL('image/jpeg',.925),tri:e.renderer.info.render.triangles,draws:e.renderer.info.render.calls}
   },arg)
   fs.writeFileSync(path.join(out,arg+'.jpg'),Buffer.from(q.shot.split(',')[1],'base64'),{flag:'wx'})
   console.log(arg,q.tri,q.draws)
 }
 if(errs.length)process.exitCode=1
 }finally{await b.close()}
})().catch(e=>{console.log(String(e.stack||e).slice(0,670));process.exitCode=1})
