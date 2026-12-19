// Upper north row. Geometry, breaks and partition normals share one table.
function arcadeZone(x,z,h){
 const a=abs(x)
 return h>3.94&&h<7.73&&a>=8.02&&a<=21.78&&z>=-4.87&&wingShift(x)-z>1.11
}
function arcadeTop(x,z,h){
 const A=data.foyer.arcade
 for(const [cx,cz,dx,dz] of A.doors){
  if(abs(dx*(x-cx)+dz*(z-cz))<.28&&abs(dx*(z-cz)-dz*(x-cx))<.60)return 6.451
 }
 const d=wingShift(x)-z
 if(d<1.976&&A.passages.some(([l,r])=>x>l&&x<r))return 7.017
 if(d<1.833&&A.entries.some(e=>abs(e-x)<.60))return 6.451
 return 7.68
}
function arcadeBlock(x,z,h){
 const A=data.foyer.arcade,d=wingShift(x)-z
 if(h<4.026||h+1.708>arcadeTop(x,z,h)||z< -4.61)return true
 if(abs(x)<8.255||abs(x)>21.54)return true
 if(x< -19.48&&z> -2.29)return true
 for(const [x1,z1,x2,z2] of A.walls){
  if(x>min(x1,x2)-.25&&x<max(x1,x2)+.25&&z>min(z1,z2)-.25&&z<max(z1,z2)+.25)return true
 }
 // One shallow wider opening between the piers, unlike the office doors.
 if(d<1.82&&!A.entries.some(c=>abs(x-c)<.203)&&
    !A.passages.some(([l,r])=>x>l+.214&&x<r-.214))return true
 if(d<1.994&&x>0){
  for(let i=1;i<A.passages.length;i++)
   if(x>A.passages[i-1][1]-.22&&x<A.passages[i][0]+.22)return true
 }
 for(const c of A.entries){
  if(d<2.57&&c-x>.161&&c-x<.604&&baySwing(c,wingShift(c)-1.4,4.32))return true
 }
 for(const [cx,cz,dx,dz] of A.doors){
  const v=dx*(x-cx)+dz*(z-cz),u=dx*(z-cz)-dz*(x-cx)
  if(abs(v)<.281&&abs(u)<.618&&abs(u)>.19)return true
  if(v>0&&v<1.041&&u<-.171&&u>-.613&&
     om.sides.some(e=>e.kind==='partition'&&e.cx===cx&&e.cz===cz&&e.rot>.12))return true
 }
 return false
}
