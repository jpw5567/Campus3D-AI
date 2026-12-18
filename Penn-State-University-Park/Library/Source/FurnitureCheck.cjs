// Run from Library/Source or pass the folder containing three.min.js as argument.
const fs=require('fs'),path=require('path'),assert=require('node:assert/strict')
const T=require(path.resolve(process.argv[2]||path.join(__dirname,'../../Source'),'three.min.js'))
const source=fs.readFileSync(path.join(__dirname,'desk.js'),'utf8')
const parts=Function('return '+source.slice(source.indexOf('function readingFurniture')))()(T,(c)=>new T.MeshBasicMaterial({color:'#'+c}))
const dims={},boxes=object=>object.children.map(x=>new T.Box3().setFromObject(x)),test=boxes(parts.table)
for(let [key,item] of Object.entries(parts)){
  item.updateMatrixWorld(true)
  const b=new T.Box3().setFromObject(item,true)
  assert(Math.abs(b.min.y)<0.0001,[key,b.min.y].join(' '))
  const count=item.children.reduce((s,c)=>s+(c.geometry.index||c.geometry.attributes.position).count/3,0)
  dims[key]={size_mm:b.getSize(new T.Vector3()).toArray().map(t=>Math.round(t*1000)),triangles:Math.round(count)}
}
const gaps=(a,b)=>Math.hypot(...['x','y','z'].map(x=>Math.max(0,b.min[x]-a.max[x],a.min[x]-b.max[x])))
let min=Infinity
for(const x of [-1.2,-.4,.4,1.2])for(const z of [-.84,.84]){
  const c=parts.chair
  c.rotation.y=z<0?Math.PI:0;c.position.set(x,0,z);c.updateMatrixWorld(true)
  for(const a of boxes(c)) for(const b of test)min=Math.min(min,gaps(a,b))
}
assert(min>0,'chair/table overlap')
assert(Math.abs(dims.table.size_mm[1]-760)<=1,'lamp mount level')
console.log(JSON.stringify({dims,minChairToDesk_mm:Math.round(min*1000)},null,2))
