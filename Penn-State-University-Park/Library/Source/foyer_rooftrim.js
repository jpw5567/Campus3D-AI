// Reuse hidden triangles for the exposed pieces of intersecting roofs.
// The source model is left untouched. Barycentric interpolation preserves
// the painted finish, the normal and the separately sampled ambient light.
function omRoofTrim(g,kind){
 const model=data.foyer, patches=model.hipCuts?.[kind]
 if(!patches?.length)return
 const sources=new Set(patches.map(pair=>pair[0]))
 const count=patches.reduce((n,[face,weights])=>n+weights.length/2,0)
 const masked=new Set(model.remove[kind])
 const ids=Array.from(masked).filter(i=>!sources.has(i))
 const original=g.getAttribute('position').count
 // If a later build hides fewer walls, allocate only the missing slots.
 const extra=Math.max(0,count-ids.length*3)
 const index=g.index.array
 const live=index.filter(i=>!masked.has(Math.floor(i/3)))
 const result=new Uint32Array(live.length+count)
 result.set(live)
 for(let j=0;j<count;j++){
  result[live.length+j]=j<ids.length*3?ids[Math.floor(j/3)]*3+j%3:original+j-ids.length*3
 }
 for(const [name,attr] of Object.entries(g.attributes)){
  const size=attr.itemSize,raw=attr.array
  const a=extra?new raw.constructor(raw.length+extra*size):raw
  if(extra)a.set(raw)
  let next=live.length
  for(const [face,weights] of patches){
   const src=face*3*size
   for(let i=0;i<weights.length;i+=2){
    const u=weights[i],v=weights[i+1],w=1-u-v
    const dst=result[next++]*size
    // In clay.js the original A,B,C vertices are stored in A,C,B order.
    for(let j=0;j<size;j++){
     const at=src+j
     const val=u*raw[at]+v*raw[at+2*size]+w*raw[at+size]
     a[dst+j]=raw instanceof Uint8Array?Math.round(val):val
    }
   }
  }
  if(extra)g.setAttribute(name,new T.BufferAttribute(a,size,attr.normalized))
 }
 g.setIndex(new T.BufferAttribute(result,1))
}
