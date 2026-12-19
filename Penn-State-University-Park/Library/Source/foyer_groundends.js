// b[8] contains the signed room walls and b[9] the opening normals.
// Keep the main corridor and vestibule motion in the wing controller.
function groundEndHeader(b,x,z){
 if(x<0&&x> -25.71&&abs(z-5.78)<.75)return true
 for(const [cx,cz,dx,dz] of b[9]){
  if(abs((x-cx)*dx+(z-cz)*dz)<.3&&abs((z-cz)*dx-(x-cx)*dz)<.46)return true
 }
 return false
}
function groundEndBlock(b,x,z){
 for(const [l,r,a,c] of b[8]){
  if(x>l-.263&&x<r+.263&&z>a-.263&&z<c+.263)return true
 }
 for(const [cx,cz,dx,dz] of b[9]){
  const length=(x-cx)*dx+(z-cz)*dz
  if(length<-.18||length>1.026||abs((z-cz)*dx-(x-cx)*dz)>.65)continue
  const gate=om.sides.find(d=>d.kind==='partition'&&d.cx===cx&&d.cz===cz&&d.floor===0)
  if(gate&&gate.rot>.15&&abs(dx?z-gate.z:x-gate.x)<.225)return true
 }
 return false
}
