// Draw and collide against the same list of wall segments and openings.
function suiteTop(b,x,z){
 if(abs(x)<26.098)return b[1]+2.136
 for(const [cx,cz,dx,dz] of b[9]){
  const u=x-cx,v=z-cz
  if(abs(u*dx+v*dz)<.30&&abs(v*dx-u*dz)<.46)return b[1]+2.136
 }
 return b[1]+3.36
}
function suiteBlock(b,x,z,h){
 if(z<b[7]+.26||z>b[5]-.26||h+1.7>suiteTop(b,x,z))return true
 const a=abs(x),d=abs(z-wingShift(x))
 if(a<26.125&&d>.446)return true
 if(a<26.79&&d>.446&&d<1.33)return true
 for(const [l,r,a,c] of b[8]){
  if(x>l-.263&&x<r+.263&&z>a-.263&&z<c+.263)return true
 }
 // Match the open hinge, not an entire swing quadrant. Otherwise a player
 // could not turn into the short passage on the south side of 208.
 for(const [cx,cz,dx,dz] of b[9]){
  const length=(x-cx)*dx+(z-cz)*dz
  if(length<-.18||length>1.026)continue
  if(abs((z-cz)*dx-(x-cx)*dz)>.65)continue
  const gate=om.sides.find(d=>d.kind==='partition'&&d.cx===cx&&d.cz===cz)
  if(gate&&gate.rot>.15&&abs(dx?z-gate.z:x-gate.x)<.225)return true
 }
 return false
}
