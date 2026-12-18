// Audit the final facade material selector on exported triangles, without WebGL.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict')
const read=file=>fs.readFileSync(path.join(__dirname,file),'utf8')
function between(file,a,b){
 const source=read(file),start=source.indexOf(a),end=source.indexOf(b,start)
 assert(start>=0&&end>start,file)
 return source.slice(start,end)
}
const {finishKind,finishFace,nightWindows,staysLit}=Function(
 "const {min,max,abs}=Math;\n"+between('looks.js','function finishKind','function finishFacade')+
 between('finishes.js','const nightWindows','function ashlarTone')+
 "return {finishKind,finishFace,nightWindows,staysLit}")()
const seen=nightWindows.map(()=>[]),other=[]
for(const groups of Object.values(JSON.parse(read('geometry.json')))){
 for(const [label,[vertices,faces]] of Object.entries(groups)){
  const kind=finishKind(label)
  if(kind<20&&kind!==4)continue
  for(const face of faces){
   const vs=face.map(i=>vertices[i])
   if(finishFace(kind,...vs)!==4)continue
   if(!staysLit(...vs)){other.push(face);continue}
   assert(!label.includes('Fanlight'),'Fanlight selected as an occupied office')
   const c=vs[0].map((_,i)=>vs.reduce((h,v)=>h+v[i]/3,0))
   const id=nightWindows.findIndex(w=>w.every((v,i)=>Math.abs(v-c[i])<[.81,.81,1.2][i]))
   assert(id>=0)
   seen[id].push(...vs)
  }
 }
}
assert.equal(seen.length,5)
seen.forEach((pts,i)=>{
 assert(pts.length, 'No pane at '+nightWindows[i])
 const dimensions=pts[0].map((_,axis)=>Math.max(...pts.map(p=>p[axis]))-Math.min(...pts.map(p=>p[axis])))
 console.log('Window',i+1,'size in metres',dimensions.map(v=>+v.toFixed(3)))
 assert(dimensions[2]>1&&dimensions[2]<2.5&&Math.max(...dimensions.slice(0,2))<1.86&&Math.min(...dimensions.slice(0,2))<.08)
})
assert(other.length>seen.flat().length)
console.log('Five separate window openings verified in Dark mode.')
