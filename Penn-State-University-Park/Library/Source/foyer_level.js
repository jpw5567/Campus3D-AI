// Interior walk volumes use the same plan runs as the mesh and map.
function levelTop(A,x,z){
 for(const [a,b,dx,dz] of A.doors){
  if(Math.abs(dx*(x-a)+dz*(z-b))<.30&&Math.abs(dx*(z-b)+dz*(x-a))<.64)return A.floor+2.134
 }
 return A.floor+A.clear
}
function levelBlock(A,x,z,h){
 if(h+1.701>levelTop(A,x,z)+.004)return true
 for(const [u,v,U,V] of A.walls){
  const a=x<Math.min(u,U)?Math.min(u,U)-x:x>Math.max(u,U)?x-Math.max(u,U):0
  if(a>.25)continue
  const b=z<Math.min(v,V)?Math.min(v,V)-z:z>Math.max(v,V)?z-Math.max(v,V):0
  if(a*a+b*b<.0625)return true
 }
 for(const [u,v,w,d] of A.posts)if(abs(x-u)<w*.5+.205&&abs(z-v)<d*.5+.205)return true
 for(const [a,b,dx,dz] of A.doors){
  const t=dx*(x-a)+dz*(z-b),u=dx?z-b:x-a
  if(abs(t)<.25&&abs(u)>.201&&abs(u)<.61)return true
  if(t>-.03&&t<.989&&u<-.2&&u>-.614&&om.sides.some(d=>d.kind==='study'&&d.cx===a&&d.cz===b&&d.floor===A.floor&&d.rot>.12))return true
 }
 return false
}
