// Measured plan in the same local axes as the campus blockout. Geometry
// triples store [east across facade, distance towards lawn, height].
let modelLight
function oldMain(){
 modelLight=vec(...world(0,18,6))
 const shades=data.visibility?atob(data.visibility):null
 let nextShade=0
 const clay=new T.MeshLambertMaterial({color:0xe0dfdc,side:T.DoubleSide,shadowSide:T.BackSide,flatShading:false,vertexColors:!!shades})
 mat.clay=clay;finishFacade(clay)
 for(const [kind,groups] of Object.entries(data.clay)){
  let count=0
  for(const [,faces] of Object.values(groups))count+=faces.length
  const pos=new Float32Array(count*9)
  const soft=[],turned=[]
  const surface=new Uint8Array(count*3),stoneSeed=new Uint8Array(count*3)
  let i=0
  for(const [label,[vertices,faces]] of Object.entries(groups)){
   const points=vertices.map(([x,y,z])=>world(x,z,y))
   if(label.includes('smooth')){
    const tmp=new T.BufferGeometry()
    tmp.setAttribute('position',new T.Float32BufferAttribute(points.flat(),3))
    tmp.setIndex(faces.flatMap(([a,b,c])=>[a,c,b]))
    tmp.computeVertexNormals()
    soft.push([i,tmp.toNonIndexed().getAttribute('normal').array])
   }
   if(label.endsWith('Handrails'))addFloor(vertices,faces,railBins)
   if(label==='Access • Treads')addFloor(vertices,faces)
   if(/Treads and nosings|Limestone stringers|Terrace • Landing|Parapets and coping/.test(label))addFloor(vertices,faces)
   const baseKind=finishKind(label)
   for(const [a,b,c]of faces){
    // Smooth only the long turned shafts and the dome. Keep the
    // intersections with the bases, capitals and stone rings crisp.
    if(label.endsWith('Columns')||label.endsWith('dome')){
     const va=vertices[a],vb=vertices[b],vc=vertices[c]
     const zmin=min(va[2],vb[2],vc[2]),zmax=max(va[2],vb[2],vc[2])
     const shaft=zmin>=3.185&&zmax<=12.88&&zmax-zmin>.22
     const dome=zmin>=37.49&&zmax-zmin>.085
     if(shaft||dome){
      for(const [k,j]of [a,c,b].entries()){
       let [x,y,z]=vertices[j]
       if(shaft){
        x-=(round(x/2.98-.5)+.5)*2.98;y-=y>19?21.03:17.7;z=.008
       }else{
        y-=7.46;z=(z-37.516)*(.752*.752)
       }
       const L=hypot(x,y,z)||1
       turned.push([i+k*3,(x*cos(oldA)-y*sin(oldA))/L,z/L,(x*sin(oldA)+y*cos(oldA))/L])
      }
     }
    }
    const category=finishFace(baseKind,vertices[a],vertices[b],vertices[c]);surface.fill(category===4&&staysLit(vertices[a],vertices[b],vertices[c])?36:category,i/3,i/3+3)
    stoneSeed.fill(label.includes('Fanlight glass')?172:ashlarTone(category,vertices[a],vertices[b],vertices[c]),i/3,i/3+3)
    for(const idx of [a,c,b]){
     const v=points[idx]
     pos[i++]=v[0];pos[i++]=v[1];pos[i++]=v[2]
    }
   }
  }
  const g=new T.BufferGeometry()
  g.setAttribute('stoneSeed',new T.BufferAttribute(stoneSeed,1,true))
  g.setAttribute('surfaceKey',new T.BufferAttribute(surface,1))
  g.setAttribute('position',new T.BufferAttribute(pos,3))
  g.setIndex(new T.BufferAttribute(Uint32Array.from({length:count*3},(_,k)=>k),1))
  if(shades){
   const ao=new Uint8Array(count*9)
   // Hits at the corners of wide roof/wall triangles should not darken
   // entire roof planes. Reduce the contact term on broad surfaces.
   let amount=1
   for(let j=0;j<ao.length;j+=3){
    if(j%9===0){
     const dx=pos[j+3]-pos[j],dy=pos[j+4]-pos[j+1],dz=pos[j+5]-pos[j+2]
     const ex=pos[j+6]-pos[j],ey=pos[j+7]-pos[j+1],ez=pos[j+8]-pos[j+2]
     const area2=Math.hypot(dy*ez-dz*ey,dz*ex-dx*ez,dx*ey-dy*ex)
     amount=.89/(1+area2*.22)
    }
    const value=255-Math.round((255-shades.charCodeAt(nextShade++))*amount)
    ao[j]=ao[j+1]=ao[j+2]=value
   }
   g.setAttribute('color',new T.BufferAttribute(ao,3,true))
  }
  g.computeVertexNormals();g.computeBoundingSphere()
  for(const [at,values]of soft)g.attributes.normal.array.set(values,at)
  for(const [j,nx,ny,nz] of turned)g.attributes.normal.array.set([nx,ny,nz],j)
  const m=new T.Mesh(g,clay)
  m.name=kind==='D'?'Armillary sphere':kind==='C'?'Entrance details':'Old Main';m.userData={kind:'clay',level:0}
  m.castShadow=m.receiveShadow=true;m.matrixAutoUpdate=false
  scene.add(m);meshes.push(m)
 }
 buildCourt()
 registerReturns()
 delete data.clay;delete data.visibility
 // The handrail surfaces also serve as side colliders in court.js.
 const block=(x,y,w,d,lo,hi,label)=>localSolid(x,y,w,d,oy+lo,oy+hi,label)
 for(let i=0;i<8;i++){
  const x=(i-3.5)*2.98
  for(const y of (i===0||i===7?[17.7,21.03]:[21.03])){
   const foot=1.66,r=.67
   block(x,y,foot,foot,2.4,2.72,'Column plinth')
   const ring=[]
   for(let j=0;j<16;j++){
    const [u,,v]=world(x+r*cos(j*pi/8),0,y+r*sin(j*pi/8))
    ring.push(u,v)
   }
   solid([ring],oy+2.409,oy+14.3,'Column')
  }
 }
}
