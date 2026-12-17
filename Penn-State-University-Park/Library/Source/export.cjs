// Export the static campus with its procedural textures and vertex colours.
// Node 18+, Playwright and Edge/Chromium. Run after python game.py.
// node export.cjs NEW_FOLDER [path/to/Edge]
const {chromium}=require('playwright')
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),{gunzipSync}=require('zlib')

async function exportCampus(){
 const dest=path.resolve(process.argv[2]||'PennState-export')
 const source=path.resolve(__dirname,'../Walk.html')
 if(!fs.statSync(source).isFile())throw Error('Run python game.py first')
 fs.mkdirSync(dest,{recursive:true})
 if(fs.readdirSync(dest).length)throw Error('Please supply a new or empty export folder')
 const browser=await chromium.launch({headless:true,executablePath:process.argv[3]||process.env.EDGE_PATH||undefined,args:['--enable-unsafe-swiftshader','--disable-background-networking']})
 try{
  const page=await browser.newPage({viewport:{width:900,height:540}})
  page.on('pageerror',e=>console.error(e.stack?.slice(0,600)))
  await page.goto(pathToFileURL(source).href+'#blender')
  await page.waitForFunction(()=>window.explore?.meshes?.length>0,null,{timeout:150000})
  const manifest=await page.evaluate(()=>{
   const q=window.explore;q.stop=true
   const objects=[],groups=new Map(),kinds=new Set()
   let sourceVertices=0,sourceTriangles=0
   for(let i=0;i<q.meshes.length;i++){
    const mesh=q.meshes[i],geo=mesh.geometry,kind=mesh.userData.kind||'plain',label=mesh.name||'University Park'
    if(label==='Armillary court'||label==='Schwab Auditorium'||kind==='clay'||['shadow','shade','ao'].includes(kind))continue
    const {position,color,uv}=geo.attributes
    if(!(position?.count>0&&geo.index?.count>0))continue
    if(position.count!==color?.count||position.count!==uv?.count||position.itemSize!==3||color.itemSize!==3||uv.itemSize!==2||geo.index.count%3!==0)throw Error('Bad attributes in '+label)
    const id=JSON.stringify([label,kind])
    if(!groups.has(id))groups.set(id,[])
    groups.get(id).push(i);kinds.add(kind)
    sourceVertices+=position.count;sourceTriangles+=geo.index.count/3
   }
   // Multiple game tiles in a building may belong to one editable object.
   // Keep large terrain meshes divided so individual tiles remain practical.
   const jobs=[]
   for(let [id,list] of groups){
    const [label,kind]=JSON.parse(id)
    let sources=[],vertices=0,indices=0
    const flush=()=>{
     if(!sources.length)return
     objects.push({label,kind,vertices,indices})
     jobs.push(sources);sources=[];vertices=indices=0
    }
    for(const i of list){
     const g=q.meshes[i].geometry
     if(vertices+g.attributes.position.count>30000)flush()
     sources.push(i);vertices+=g.attributes.position.count;indices+=g.index.count
    }
    flush()
   }
   const chunks=[]
   let bytes=0,start=0
   for(let i=0;i<objects.length;i++){
    const obj=objects[i];bytes+=32*obj.vertices+4*obj.indices
    if(bytes>5*1024*1024||i===objects.length-1){chunks.push([start,i+1,bytes]);start=i+1;bytes=0}
   }
   window.campusPackets={jobs,objects}
   const materials=[...kinds].map(kind=>{
    const m=q.mat[kind]||q.mat.plain
    return {kind,emission:m.emissive?.toArray()||[0,0,0],strength:m.emissiveIntensity??1,cutoff:m.alphaTest||0,opacity:m.opacity??1,texture:!!m.map}
   })
   const views=[]
   function view(name,x,z,up,yaw,pitch,fov=56,level){
    const c=Math.cos(pitch)
    views.push({name,position:[x,(level??q.terrain(x,z))+up,z],direction:[c*Math.cos(yaw),Math.sin(pitch),c*Math.sin(yaw)],fov})
   }
   view('Old Main • portico',226,212,2.1,-2.35,.243,59)
   view('Old Main • lawn',271,265,16,-2.34,.047,48)
   view('Pattee Library',-35.5,70.3,2.4,-2.35,.17)
   view('Nittany Lion Shrine',-342.8,136.8,1.6,-1.62,-.082,44)
   view('Allen Street • gateway',293.1,403,2,-2.34,.026)
   view('HUB • south patio',355.2,16.4,2,-2.416,.152)
   // The stadium local +Z axis points southeast, heading PI/2 - 0.784899405.
   const az=Math.PI/2-.784899405
   view('Beaver Stadium • field',716.4,-1611.22,1.94,az,.077,65)
   view('Beaver Stadium • southeast view',541.7,-1785.77,194,az,-.506,53)
   view('Bryce Jordan Center',717.5,-1082.5,24,-.937,-.056,49)
   view('University Park • looking north',129,858,559,-1.61,-.57,55)
   view('State College • campus edge',504,654,138,-2.32,-.59,52)
   for(const [j,name]of ['Old Main','Pattee','HUB','Coffee shop','College Avenue'].entries()){
    if(objects.some(o=>o.label.startsWith('Interior')))view('Interior • '+name,-1400+65*j,10.7,1.7,-Math.PI/2,0,61,-1200)
   }
   if(!views.every(v=>v.position.concat(v.direction).every(Number.isFinite)))throw Error('Non-finite camera')
   return {format:1,objects,materials,views,chunks,sourceVertices,sourceTriangles}
  })
  if(!manifest.objects.length)throw Error('No static geometry was found')
  console.log('Campus',manifest.sourceVertices,'vertices,',manifest.sourceTriangles,'triangles,',manifest.objects.length,'meshes')
  for(let [i,m]of manifest.materials.entries()){
   if(!m.texture)continue
   const base64=await page.evaluate(kind=>{
    const img=window.explore.mat[kind].map.image
    if(img.toDataURL)return img.toDataURL('image/png').split(',')[1]
    const c=document.createElement('canvas');c.width=img.width;c.height=img.height;c.getContext('2d').drawImage(img,0,0)
    return c.toDataURL('image/png').split(',')[1]
   },m.kind)
   m.file='texture-'+String(i).padStart(3,'0')+'.png'
   fs.writeFileSync(path.join(dest,m.file),Buffer.from(base64,'base64'),{flag:'wx'})
  }
  // One little-endian stream, object order as in the manifest. Each object
  // stores float32 XYZ, RGB and UV, followed by uint32 triangle indices.
  const file=path.join(dest,'geometry.bin')
  fs.writeFileSync(file,'',{flag:'wx'})
  for(let [index,range]of manifest.chunks.entries()){
   const base64=await page.evaluate(async ([start,end,size])=>{
    const {objects,jobs}=window.campusPackets
    const bytes=new ArrayBuffer(size)
    let offset=0
    for(let i=start;i<end;i++){
     const obj=objects[i],v=obj.vertices
     const positions=new Float32Array(bytes,offset,3*v);offset+=12*v
     const colors=new Float32Array(bytes,offset,3*v);offset+=12*v
     const uv=new Float32Array(bytes,offset,2*v);offset+=8*v
     const indices=new Uint32Array(bytes,offset,obj.indices);offset+=4*obj.indices
     let p=0,j=0
     for(let k of jobs[i]){
      const g=window.explore.meshes[k].geometry,a=g.attributes
      positions.set(a.position.array,3*p)
      colors.set(a.color.array,3*p)
      uv.set(a.uv.array,2*p)
      for(let n of g.index.array)indices[j++]=n+p
      p+=a.position.count
     }
     if(p!==v||j!==obj.indices)throw Error('Geometry changed during export')
    }
    const blob=new Blob([bytes]).stream().pipeThrough(new CompressionStream('gzip'))
    const out=new Uint8Array(await new Response(blob).arrayBuffer())
    let binary=''
    for(let i=0;i<out.length;i+=16384)binary+=String.fromCharCode(...out.subarray(i,i+16384))
    return btoa(binary)
   },range)
   const binary=gunzipSync(Buffer.from(base64,'base64'))
   if(binary.length!==range[2])throw Error('Geometry transfer length mismatch')
   fs.appendFileSync(file,binary)
   if(index%20===19)console.log('Completed',index+1,'of',manifest.chunks.length,'chunks')
  }
  fs.writeFileSync(path.join(dest,'scene.json'),JSON.stringify(manifest,null,2),{flag:'wx'})
  console.log('Saved',fs.statSync(file).size,'geometry bytes,',manifest.views.length,'views,',manifest.materials.filter(m=>m.file).length,'textures')
 }finally{await browser.close()}
}
exportCampus().catch(e=>{console.error(e);process.exitCode=1})

