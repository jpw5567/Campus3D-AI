// Same registration and height functions as foyer_exits.py and foyer_wings.py.
// Each side has a shallow change of bearing from the arch to the vestibule.
function wingShift(x){return (x>0?2.16:2.36)*clamp((abs(x)-7.78)/24.08,0,1)}
function wingZone(x,z,h){
 if(wingCourt(x,z,h))return true
 const a=abs(x)
 if(a<7.70||h<-.31||h>7.71)return false
 z-=wingShift(x)
 if(a>=35.2)return a<=36.41&&abs(z)<.93&&h<2.56
 return (abs(z)<=1.405&&a<=(h>3.94?25.68:35.2))||
        (abs(a-23.60)<=1.67&&z< -1.40&&z>=-6.257)
}
function wingFloor(x,z,h){
 if(wingCourt(x,z,h))return wingCourtFloor(x,z)
 const a=abs(x),d=wingShift(x)-z,u=a-23.60
 if(a>=32.12)return a>=36.256?-.119:-.1015*clamp((a-32.12)/2.77,0,1)
 if(d>=1.925&&abs(u)<=1.67){
  if(d>=5.045)return 2.16
  const i=clamp(floor((d-1.925+1e-7)/.26),0,11)
  return .18*(u>0?1+i:23-i)
 }
 return h>3.94?4.32:0
}
function wingTop(x,z,h){
 if(wingCourt(x,z,h))return wingCourtCeiling(x,z)
 z-=wingShift(x)
 const a=abs(x),b=abs(z)
 if(z<=-1.925)return 7.68
 const upper=h>3.94, base=upper?4.32:0
 if(a<8.02)return base+(upper?2.67:2.31)
 if(abs(z+1.485)<.25&&abs(a-23.60)<1.4)return base+2.46
 if(upper)return 7.68
 if(z< -1.4)return 3.36
 if(a>34.96)return 2.40
 if(abs(a-31.916)<.32)return 2.125
 const dx=a>31.91?33.644-a:10.35+4.30*clamp(Math.round((a-10.35)/4.30),0,4)-a
 if(dx*dx+b*b<.155)return 2.59
 return 2.54+Math.sqrt(max(0,1.96-b*b))-.035
}
function wingBlock(x,z,h){
 if(wingCourt(x,z,h))return wingCourtBlock(x,z,h)
 if(!wingZone(x,z,h))return true
 const a=abs(x),r=z-wingShift(x),b=abs(r),d=-r,u=a-23.60
 if(h>3.94&&a>25.38)return true
 if(a>=34.77&&b>(x>0?.372:.603))return true
 if(abs(a-32.325)<.626&&b>.64)return true
 if(a<=8.94&&b>1.00)return true
 if(r>1.115)return true
 if(h<3.94&&b>.98&&abs(a-(x>0?(r<0?27.54:27.09):(r<0?28.86:29.58)))<1.055)return true
 if(d>1.115){
  if(abs(u)>(d<1.724?.95:1.35)||d>5.987)return true
  if(d>1.692&&d<5.315){
   if(u>-.432&&u<.74)return true
   if((u>0&&h>3.11&&d<2.405)||(u<0&&h<3.57&&d<2.405))return true
  }
 }
 if(h+1.69>wingTop(x,z,h)+.005)return true
 return wingFloor(x,z,h)>h+.294
}
