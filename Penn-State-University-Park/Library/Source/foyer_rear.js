// The same wall runs feed the mesh and the walk. White rooms use a single
// continuous finish. A closed leaf starts opening as the player approaches.
const rearFloor=4.32
function rearZone(x,z,h){
 const a=abs(x)
 return h>=4.0&&h<9.61&&a<7.70&&z>=-25.26&&(z< -7.74||z< -7.10&&a>5.17)
}
function rearTop(x,z,h){
 if(z> -7.28)return 9.36
 if(z> -8.15)return 6.935
 for(const [cx,cz,dx,dz] of data.foyer.rearDoors){
  if(abs(dx*(x-cx)+dz*(z-cz))<.31&&abs(dz*(x-cx)+dx*(z-cz))<.62)return 6.46
 }
 return 7.68
}
function rearBlock(x,z,h){
 if(!rearZone(x,z,h)||h+1.72>rearTop(x,z,h)+.002||rearFloor>h+.294)return true
 const a=abs(x),u=abs(a-6.369)
 if(z> -7.32)return a>7.36
 if(z> -8.16)return u>.596
 if(z> -8.92&&a>5.10&&u>.518)return true
 if(a>7.36||z< -25.0)return true
 for(const [axis,c,l,r] of data.foyer.rearWalls){
  const perp=(axis?z:x)-c,t=axis?x:z
  if(abs(perp)<.286&&t>l-.241&&t<r+.241)return true
 }
 for(const [cx,cz,dx,dz] of data.foyer.rearDoors){
  const u=x-cx,v=z-cz
  const d=dx*u+dz*v,t=abs(dz)*u+abs(dx)*v
  if(d>-.20&&d<1.04&&abs(t)<.65){
   const gate=om.sides.find(o=>o.kind==='partition'&&o.cx===cx&&o.cz===cz)
   if(gate&&gate.rot>.15&&abs(dx?z-gate.z:x-gate.x)<.222)return true
  }
 }
 return false
}
