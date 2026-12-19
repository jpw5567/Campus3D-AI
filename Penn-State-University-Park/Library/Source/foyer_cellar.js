// Basement plan volumes use local coordinates. The top stair runs overlap
// their own bottom landings. Only the bottom approaches enter this layer.
function cellarZone(x,z,h){
 if(beZone(x,z,h))return true
 if(h< -4.42||h> -1.31)return false
 const a=abs(x)
 if(a<7.63&&z>=-22.58&&z<=7.794)return true
 if(a>6.01&&a<=7.63&&z< -22.58&&z>=-25.26)return true
 if(a<1.86&&z>=-23.64&&z< -22.58)return true
 if(a<=2.60&&z>7.794&&z<8.85)return true
 if(a>=7.63&&a<25.43&&z>=-4.87&&z<=7.794)return true
 if(a>=25.43&&a<=34.94&&z>=-12.18&&z<=(x>0?13.25:13.88))return true
 if(x>34.94&&x<=36.81&&abs(z-2.171)<.75)return true
 return abs(a-12.752)<.781&&z>=-7.21&&z< -4.87
}
function cellarFloor(x,z,h){
 if(beZone(x,z,h))return beFloor(x,z)
 if(abs(abs(x)-12.752)<.781&&z< -3.675){
  return -3.347-(.729/4)*clamp(ceil((-3.675-z)/.28),1,4)
 }
 return -3.347
}
function cellarTop(x,z,h){
 if(beZone(x,z,h))return beTop(x,z)
 if(x>34.68&&abs(z-2.171)<.87)return -1.325
 if(z< -4.63&&abs(abs(x)-12.752)<1.05)return -2.122
 return levelTop(data.foyer.cellar,x,z)
}
function cellarBlock(x,z,h){
 if(beZone(x,z,h))return beBlock(x,z,h)
 const a=abs(x)
 if(h+1.714>cellarTop(x,z,h)||cellarFloor(x,z,h)>h+.294)return true
 if(x>34.64&&abs(z-2.171)<1.15&&abs(z-2.171)>.376)return true
 if(a>11.72&&a<13.75&&z< -3.37){
  const d=abs(a-12.752)
  if(z< -4.62&&d>.217||z< -3.47&&d>.396&&d<1.005)return true
 }
 return levelBlock(data.foyer.cellar,x,z,h)
}
function cellarStep(x,z,h,X,Z){
 if(h>=-1.31||h< -4.42)return false
 const u=x+X,v=z+Z
 const east=x>36.2&&abs(z-2.171)<1.08&&h> -3.65
 const court=z< -6.52&&abs(abs(x)-12.752)<.86&&h< -3.56
 if(!east&&!court)return false
 const here=cellarZone(x,z,h),next=cellarZone(u,v,h)
 if(here&& !next&&(east?u>36.81&&abs(v-2.171)<.38:v< -7.21&&abs(abs(u)-12.752)<.23)||
    !here&&next&&!cellarBlock(u,v,h)){
  ;[p.x,p.z]=omWorld(u,v)
  return true
 }
 return false
}
