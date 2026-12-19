// The walking floor and the collision test share these support surfaces.
// Heights are in local metres, relative to the foyer. Outside the footprint a
// player can walk past, inside it feet can land on top instead of dropping
// into a collider. Keep the profiles aligned with foyer_stair and foyer_seating.
const omCouches=[]
for(const s of [-1,1]){
 const add=(x,z,angle,width)=>omCouches.push([x,z,cos(angle),sin(angle),width])
 add(s<0?1.36:2.41,7.36,s*pi/2,1.03)
 for(const k of [-1,1])add(s<0?-.59:4.52,7.36+.86*k,-s*(pi/2+.308*k),.395)
}
function omSeatTop(x,z){
 let hi=-Infinity
 for(const [tx,tz,c,s,w] of omCouches){
  const dx=x-tx,dz=z-tz,u=abs(c*dx-s*dz),v=s*dx+c*dz
  if(u>w+.143||v<-.606||v>.521)continue
  // The seat cushion is lower than the tapered arms and raked back.
  const back=v<-.184,arm=u>w-.109
  const armY=.615+.161*clamp((.118-v)/.435,0,1)-(w>1?.018:0)
  hi=max(hi,4.32+(back?.97:arm?armY:.452))
 }
 // Southwest wing chair, walnut table and lamp. Facing into the hall.
 const v=x+6.945,u=abs(z-6.39)
 if(v>-.57&&v<.52&&u<.52){
  const back=v<-.21,wing=u>.273&&v<-.03
  hi=max(hi,4.34+(back?1.16:wing?1.11:u>.275?.67:.458))
 }
 if(abs(x+6.995)<.394&&abs(z-7.485)<.485)
  hi=max(hi,4.34+(hypot(x+6.995,z-7.485)<.28?1.389:.645))
 if(abs(z-7.36)<.342&&(abs(x+.69)<.467||abs(x-4.62)<.467))hi=max(hi,4.877)
 if(hypot(x-1.885,abs(z-7.36)-1.28)<.327)hi=max(hi,4.626)
 if(hypot(x-6.97,z-9.4)<.336)hi=max(hi,4.635)
 return hi
}
function omSupport(x,z,h){
 const a=abs(x)
 if(a>7.4||h>10)return -Infinity
 if(h>3.94){
  // The side and south gallery rails only apply to the upper level.
  if((abs(a-4.48)<.19&&abs(z)<4.634)||(abs(z-4.53)<.19&&a<4.58))return 5.353
  if(z>5.5)return omSeatTop(x,z)
 }
 if(z>=-1.11||z< -5.34||a>4.94)return -Infinity
 if(abs(a-2.87)<.493&&abs(z+3.75)<.493){
  const core=abs(a-2.87)<.242&&abs(z+3.75)<.197
  return core?(x<0?1.997:1.962):1.432
 }
 if(hypot(a-1.433,z+1.48)<.298)return 2.602
 // Wood top is 25 mm above its swept centre. Rise per metre is .18/.30.
 if(z< -1.444&&z>=-4.625&&abs(a-1.297)<.207)return 1.307+.6*max(0,-1.625-z)
 // Nearest point on the swept grip. The old rectangular band also
 // supported feet over empty space in front of the return stair.
 if(z< -4.625&&z>=-5.315&&a>1.09&&a<5.076){
  if(a<1.625){
   const t=clamp(Math.atan2((-z-4.625)/.484,(1.625-a)/.328)*2/pi,0,1)
   const angle=t*pi/2
   if(hypot(a-1.625+.328*cos(angle),z+4.625+.484*sin(angle))<.187)
    return 3.107+.27*(t+.095*sin(2*pi*t))
  }else if(a<=4.775){
   if(abs(z+5.109)<.187)return 3.377+.6*(a-1.625)
  }else{
   const t=clamp(Math.atan2((a-4.775)/.101,(-z-4.915)/.194),0,pi/2)
   if(hypot(a-4.775-.101*sin(t),z+4.915+.194*cos(t))<.187)return 5.267
  }
 }
 return -Infinity
}
