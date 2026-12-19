// Mirror foyer_bstairs.py. At the first floor the descending lane lies
// between the court passage and the existing stair climbing to the gallery.
function bStair(x,z,h){
 const a=abs(x)
 if(a<23.15||a>25.43||z< -4.87||z>.15||h< -3.62||h>1.72)return false
 if(h< -1.31)return z<=-.53
 if(a<23.18)return false
 if(a<24.13&&z<=wingShift(x)-1.636)return true
 if(z>-.53)return false
 return h<bStairTop(x,z)-.42
}
function bStairFloor(x,z){
 const a=abs(x),d=-.69-z
 if(d<0)return a<24.13?0:-3.347
 if(d>=2.8)return -3.347*11/20
 const i=n=>clamp(1+floor(d*n/2.8+.000001),1,n)
 return a<24.13?-3.347*i(11)/20:-3.347+3.347*i(9)/20
}
function bStairTop(x,z){
 if(z>-.69)return abs(x)<24.13?2.46:-.387
 if(z< -3.54)return 1.976
 if(abs(x)<24.13)return 1.974
 // Use the nosing immediately ahead of the head as a conservative cap.
 const i=clamp(floor((wingShift(x)-z-1.925-.18)/.26),0,11)
 return i*.18-.148
}
function bStairBlock(x,z,h){
 const a=abs(x)
 if(h<-1.31&&z>-.69)return a<24.37||a>24.99
 if(a<23.425||a>25.05||z< -4.315)return true
 if(z> -3.726&&a>23.813&&a<24.355)return true
 if(h+1.71>bStairTop(x,z)||bStairFloor(x,z)>h+.294)return true
 return false
}
