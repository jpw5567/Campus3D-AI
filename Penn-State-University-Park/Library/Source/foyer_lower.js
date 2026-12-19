// Old Main south stairs. Keep the split landing and the 8+14 risers in
// sync with foyer_lower.py. Coordinates are local to the first-floor foyer.
function lowerZone(x,z,h){
  const a=Math.abs(x)
  return h>=-3.65 && h<3.92 && z>=7.35 && z<=10.48 &&
         a<=7.78 && (a>=2.125 || h<-.25)
}
function lowerFloor(x,z,h){
  const a=Math.abs(x),rise=3.347/22
  // The first-floor landing sits directly above the inner half of the return.
  if(a<=4.38 && h>=-.25)return 0
  if(a<=2.60)return -3.347
  if(a>=6.40)return -8*rise
  if(z>=9.09){
    if(a<=4.38)return 0
    return -rise*Math.min(7,Math.ceil((a-4.38)*7/(6.40-4.38)))
  }
  return -rise*(8+Math.min(13,Math.ceil((6.40-a)*13/(6.40-2.60))))
}
function lowerTop(x,z,h){
  const a=Math.abs(x)
  if(a<=4.38 && h<-.25)return -.174
  if(z<8.20 && a<4.38)return 2.572
  if(Math.hypot(a-3.19,z-9.30)<.285)return 2.98
  return 3.904
}
function lowerBlock(x,z,h){
  const a=Math.abs(x)
  if(a>7.38 || z>10.12)return true
  // Leave the two door thresholds clear. A wall stands on either side.
  const under=h<-.25 && a<=4.38
  if(z<8.14 && (under || a<2.52 || a>3.64))return true
  if(!under && a<2.365)return true
  if(under && a>2.37 && z>=8.86)return true
  // Guard against stepping off the top landing onto the return underneath.
  if(!under && z<9.328 && a>4.15 && a<4.64 && h>-.25)return true
  // A continuous balustrade separates the two runs until the outer landing.
  if(a>4.15 && a<6.695 && Math.abs(z-9.09)<.239)return true
  if(h+1.72>lowerTop(x,z,h)+.002 || lowerFloor(x,z,h)>h+.294)return true
  return false
}
