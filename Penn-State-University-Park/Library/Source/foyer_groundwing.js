// First-floor offices. The measured walls keep their bearings, even
// where the corridor turns slightly relative to the exterior masonry.
function groundwingZone(x,z,h){
 const a=abs(x),r=z-wingShift(x)
 return h>=-.23&&h<3.92&&a>=8.02&&(
    (r< -1.11&&a<=21.78&&z>=-4.87)||(r>1.11&&a<=25.43&&z<=10.03))
}
function groundwingTop(x,z,h){
 const A=data.foyer.groundwing
 if(abs(x)<8.37||abs(z-wingShift(x))<1.83)return 2.136
 if(x< -25.14&&z>5.04&&z<6.51)return 2.31
 for(const [cx,cz,dx,dz] of A.doors)
  if(abs(dx*(x-cx)+dz*(z-cz))<.28&&abs(dx*(z-cz)-dz*(x-cx))<.61)return 2.136
 return 3.36
}
function groundwingBlock(x,z,h){
 const A=data.foyer.groundwing,r=z-wingShift(x),s=r<0?-1:1,d=abs(r)
 if(h+1.71>groundwingTop(x,z,h)||z< -4.61||z>9.77)return true
 if(abs(x)<8.247)return true
 if((x< -19.55&&s<0&&z> -2.04)||(x>24.74&&z>8.11))return true
 if(d<1.82&&!A.entries.some(([c,k])=>k===s&&abs(c-x)<.206))return true
 for(const [x1,z1,x2,z2] of A.walls){
  if(x<min(x1,x2)-.26||x>max(x1,x2)+.26||z<min(z1,z2)-.26||z>max(z1,z2)+.26)continue
  const u=x2-x1,v=z2-z1,t=clamp(((x-x1)*u+(z-z1)*v)/(u*u+v*v),0,1)
  if(hypot(x-x1-u*t,z-z1-v*t)<.252)return true
 }
 if(d<2.62)for(const [c,k] of A.entries){
  const u=(x-c)*k
  if(s===k&&u>.163&&u<.614&&baySwing(c,wingShift(c)+k*1.4,0))return true
 }
 for(const [cx,cz,dx,dz] of A.doors){
  const v=dx*(x-cx)+dz*(z-cz),u=abs(dx)*(z-cz)+abs(dz)*(x-cx)
  if(abs(v)<.28&&abs(u)<.607&&abs(u)>.195)return true
  if(v>0&&v<1.065&&u<-.177&&u>-.633&&
     om.sides.some(e=>e.kind==='partition'&&e.cx===cx&&e.cz===cz&&e.floor===0&&e.rot>.12))return true
 }
 return false
}
