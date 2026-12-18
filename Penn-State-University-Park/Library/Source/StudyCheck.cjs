const {chromium}=require("playwright"),fs=require("fs"),path=require("path"),{pathToFileURL}=require("url");
(async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.EDGE_PATH,args:['--enable-unsafe-swiftshader','--disable-background-networking','--use-angle=swiftshader']})
 try{
  const args=process.argv.slice(2)
  const out=fs.mkdtempSync(path.join(require('os').tmpdir(),'campus3d-study-'))
  console.log('Output:',out)
  let errs=[]
  const p=await b.newPage({viewport:{width:1032,height:685},offline:true})
  p.on('pageerror',e=>{errs.push(e.message);console.log(String(e).slice(0,400))})
  p.on('console',m=>{if(m.type()==='error'){errs.push(m.text());console.log(m.text().slice(0,920))}})
  await p.goto(pathToFileURL(path.join(__dirname,'..','Walk.html')).href+'#inside-eastDouble',{timeout:95000})
  await p.waitForFunction(()=>window.explore||document.getElementById('error')?.innerText,null,{timeout:95000})
  console.log(await p.evaluate(()=>{
    if(!window.explore)throw Error(document.getElementById('error')?.innerText)
    if(explore.room?.spot!=='eastDouble')throw Error('East Halls bookmark failed')
    explore.stop=true
    return [explore.room.spot,explore.doors.filter(a=>a.view).map(a=>a.name)]
  }))
  const views=await p.evaluate(()=>Object.values(explore.data.rooms).filter(g=>g.study).map(g=>Object.keys(g.labels)).flat())
  if(!views.length)throw Error('No new spaces in this build')
  if(args.includes('audit')){
    let r=await require('./SpacesCheck.cjs')(p)
    console.log('audit',JSON.stringify(r.errors).slice(0,788))
    errs.push(...r.errors)
    fs.writeFileSync(path.join(out,'test.json'),JSON.stringify(r,null,1))
  }
  const snaps=args.includes('all')?views:args.filter(a=>!['audit','live','ui'].includes(a))
  if(args.includes('ui')){await p.evaluate(()=>{explore.publicView('eastDouble');explore.draw(.01)});await p.screenshot({path:path.join(out,'ui.jpg')})}
  for(let key of snaps){
    if(!/^[a-zA-Z][a-zA-Z0-9]*(_[0-5])?$/.test(key))throw Error('Invalid study view: '+key)
    let data=await p.evaluate(key=>{
      let [spot,t]=key.split('_'),e=explore
      if(spot.endsWith('Outside')){
        const d=e.doors.find(r=>r.view===spot.replace('Outside',''))
        e.teleport(d.x+Math.cos(d.t)*3,d.z+Math.sin(d.t)*3,d.t+Math.PI,.048)
      }else e.publicView(spot)
      e.setTime(+t||0)
      document.getElementById('hud').hidden=true
      e.draw(.01)
      return e.renderer.domElement.toDataURL('image/jpeg',.921)
    },key)
    fs.writeFileSync(path.join(out,key+'.jpg'),Buffer.from(data.split(',')[1],'base64'),{flag:'wx'});console.log(key)
  }
  if(errs.length)process.exitCode=1
 }finally{await b.close()}
})().catch(e=>{console.log(String(e.stack||e).slice(0,550));process.exitCode=1})
