// White study of the lower southwest passage and its exit, sheets 2 & 4.
// Keep the existing terrace and upper landing walkable above this run.
function beZone(x,z,h){
 return h< -1.16 && h> -4.42 && x>=-36.53 && x<=-28.89 &&
        z>=13.88 && z<=16.46
}
function beFloor(x,z){
 if(z<15.16||x> -31.46)return -3.347
 return -3.347+1.114/11*clamp(ceil((-31.46-x)/.33+1e-7),1,11)
}
function beTop(x,z){
 return z<15.23?-1.23:-.167
}
function beBlock(x,z,h){
 if(z<15.39 && abs(x+30.13)>.284)return true
 if(z<14.15 && abs(x+30.13)>.20)return true
 if(x> -29.112||z>16.21)return true
 if(x< -31.02&&(z<15.54||z>16.08))return true
 return h+1.71>beTop(x,z)+.003||beFloor(x,z)>h+.294
}
function beStep(x,z,h,X,Z){
 if(h< -4.42||h>=-1.16||x> -28.45||x< -36.85||z<13.54||z>16.72)return false
 const here=beZone(x,z,h),u=x+X,v=z+Z,next=beZone(u,v,h)
 // Join the outside paving only at the open west end. The public game
 // switch handles all other motion in the basement, including door 018.
 if(here&&u< -36.53){
  if(abs(v-15.81)<.33){[p.x,p.z]=omWorld(u,v)}
  return true
 }
 if(!here&&next&&x< -36.53){
  if(!beBlock(u,v,h)){[p.x,p.z]=omWorld(u,v)}
  else if(abs(v-15.81)<.57){[p.x,p.z]=omWorld(x,v)}
  return true
 }
 if(here&&(u> -28.89||v>16.46||v<13.88&&abs(x+30.13)>.202))return true
 return false
}
