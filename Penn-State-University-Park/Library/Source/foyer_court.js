// Inner stair run and landing are above the ground-floor escape route.
// Local feet distinguish these overlapping levels. The original stoop
// starts at -5.9505, with its first downward tread at -7.6595.
function wingCourt(x,z,h){
 const a=abs(x)
 return h>=-.31&&h<1.8&&a>=21.93&&a<=23.175&&
        wingShift(x)-z>=1.69&&z>=-6.88&&(z> -5.58||abs(a-22.90)<=.472)
}
function wingCourtFloor(x,z){
 if(z<=-6.2255)return -.116
 return -.002-.0995*clamp((wingShift(x)-z-1.925)/3.12,0,1)
}
function wingCourtCeiling(x,z){
 const d=wingShift(x)-z
 if(z< -5.63)return 2.493
 if(d<=1.925)return 2.46
 // Leave a head radius before the face of the next lower riser.
 return min(3.36,3.845-.18*clamp(floor((d-1.925+.21)/.26),0,10))
}
function wingCourtBlock(x,z,h){
 const a=abs(x),d=wingShift(x)-z
 if(a<(d<1.724?22.65:22.212)||a>22.962)return true
 if(z< -4.57&&abs(a-22.9)>.472)return true
 return h+1.705>wingCourtCeiling(x,z)
}
