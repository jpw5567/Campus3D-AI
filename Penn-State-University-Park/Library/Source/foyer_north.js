// Ground floor. The two side routes stay below the returning grand stair.
function northZone(x,z,h){
 if(h>2.26||abs(x)>=7.70)return false
 if(h<-.31)return h>=-3.65&&z>=-25.26&&z< -22.58&&abs(x)<5.94
 return (z< -4.93&&abs(x)>4.87&&z>=-7.74)||(z< -7.74&&z>=-25.26)
}
// Paired north stairs return under the first-floor landing, behind 111.
// Match foyer_north._stairs. A landing separates two ten-riser flights.
function northFloor(x,z,h){
 const a=abs(x),rise=3.347/20
 if(z>=-22.58||a>=5.94)return 0
 if(a<=1.86)return h<-.31?-3.347:0
 if(a>=4.68)return -10*rise
 const dist=z< -23.92?a-1.86:4.68-a
 return -rise*((z< -23.92?0:10)+clamp(ceil(dist*9/2.82-1e-6),1,9))
}
function northTop(x,z,h){
 if(z> -7.30)return hypot(abs(x)-6.08,z+6.115)<.304?2.61:3.90
 if(z> -8.15)return 2.19
 if(z< -24.93&&abs(x)<1.19)return 2.59
 if(h<-.31&&abs(x)<2.08&&z< -22.58&&z> -23.92)return -.15
 for(const [cx,cz,dx,dz] of data.foyer.northDoors){
  if(abs(dx*(x-cx)+dz*(z-cz))<.31&&abs(dz*(x-cx)+dx*(z-cz))<.62)return 2.14
 }
 return 3.36
}
function northBlock(x,z,h){
 if(!northZone(x,z,h)||h+1.72>northTop(x,z,h)+.002)return true
 const a=abs(x)
 if(z> -7.30)return a<5.16||a>7.27
 if(z> -8.17)return abs(a-6.26)>.406
 if(z> -8.88&&a>5.10&&abs(a-6.26)>.433)return true
 if(a>7.36||z< -24.99&&a>.70)return true
 if(z< -22.58&&a<5.94){
  if(a>5.63||northFloor(x,z,h)>h+.294)return true
  // The basement return ends beneath the upper landing. Do not let a
  // jump from either flight change levels through the central slab.
  if(z> -23.92){
   if(h>=-.31&&a>1.60&&a<4.93)return true
   if(h<-.31&&(z> -22.88||a<4.93&&z< -23.64))return true
  }else if(a<4.93&&a>1.60&&z> -24.20)return true
  if(a<1.87&&z<=-23.92&&h<-.31)return true
 }
 for(const [axis,c,l,r] of data.foyer.northWalls){
  const perp=(axis?z:x)-c,t=axis?x:z
  if(abs(perp)<.286&&t>l-.241&&t<r+.241)return true
 }
 for(const [cx,cz,dx,dz] of data.foyer.northDoors){
  const u=x-cx,v=z-cz,d=dx*u+dz*v,t=abs(dz)*u+abs(dx)*v
  if(d>-.20&&d<1.04&&abs(t)<.65){
   const gate=om.sides.find(o=>o.kind==='partition'&&o.floor===0&&o.cx===cx&&o.cz===cz)
   if(gate&&gate.rot>.15&&abs(dx?z-gate.z:x-gate.x)<.222)return true
  }
 }
 return false
}
