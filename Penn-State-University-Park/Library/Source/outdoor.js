// A single indexed shape per design, positioned from the building frame.
function sharedOutside(){
 const bySite=new Map(additions.map(b=>[b.name,b]))
 for(const [key,asset] of Object.entries(data.outdoor)){
  const P=[],C=[],I=[],glow=[]
  for(const [label,[vs,fs]] of Object.entries(asset.mesh)){
   const [code,role]=label.split(' '),tone=rgb(code),start=P.length/3
   for(const [x,y,z] of vs){
    P.push(x,z,y);C.push(tone.r,tone.g,tone.b)
   }
   for(const [a,b,c] of fs)I.push(start+a,start+c,start+b)
   if(role==='Globe')glow.push([start,P.length/3])
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(P,3))
  geo.setAttribute('color',new T.Float32BufferAttribute(C,3))
  geo.setIndex(I);geo.computeVertexNormals()
  const mat=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})
  const inst=new T.InstancedMesh(geo,mat,asset.placements.length)
  inst.name='Exterior / '+key;inst.castShadow=inst.receiveShadow=true
  inst.userData.outdoor=key
  for(const [i,{site,pose:[u,v,h,t]}] of asset.placements.entries()){
   const b=bySite.get(site),[x,z]=b.pt(u,v)
   inst.setMatrixAt(i,new T.Matrix4().makeRotationY(-b.a-t).setPosition(x,oldBase+h,z))
  }
  inst.computeBoundingSphere()
  if(glow.length){
   const attr=geo.attributes.color
   let lit=false
   inst.onBeforeRender=()=>{
    const night=time>=4
    if(night===lit)return
    lit=night
    for(const [a,b] of glow)for(let i=a;i<b;i++){
     if(lit)attr.setXYZ(i,6.3,4.9,3.1)
     else attr.setXYZ(i,C[i*3],C[i*3+1],C[i*3+2])
    }
    attr.needsUpdate=true
   }
  }
  scene.add(inst)
  delete asset.mesh
 }
}
