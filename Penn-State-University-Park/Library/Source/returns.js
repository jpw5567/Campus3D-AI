// Walkable Old Main thresholds. Geometry and collision share original local metres.
function registerReturns(){
 const prev=section
 section='Old Main approaches'
 const box=(x,z,w,d,a,b,label)=>localSolid(x,z,w,d,oldBase+a,oldBase+b,label)
 function route(x,z,theta,name,level=2.31){
  const [X,Z]=toSite(x,z)
  doors.push({x:X,z:Z,t:oldA+theta,name:'Old Main · '+name,kind:'hall',level:level+oldBase})
 }
 route(0,-22.54,-pi/2,'North entrance')
 route(-36.79,7.22,pi,'West entrance')
 route(36.69,7.02,0,'East entrance')
 // East landing spans the undercroft. Its lower door is below the arch.
 route(36.69,7.02,0,'East lower entrance',-.923)
 box(36.68,7.031,1.34,2,1.378,2.308,'East landing')
 for(let s of [-1,1]){
  route(s*22.901,-2.18,-pi/2,'North court')
  route(s*12.752,-2.089,-pi/2,'Lower court',-1.652)
  box(s*11.606,-11.35,.364,20.512,-3,3.185,'Light well')
  box(s*10.08,-21.445,3.168,.315,-3,3.185,'Return wall')
  box(s*17.725,-8.228,8.097,.34,-3,3.185,'Return wall')
  box(s*21.731,-4.753,.33,7.233,-3,3.185,'Return wall')
 }
 // Lower areaways on the survey profiles. The east trench continues along
 // the north projection. Preserve the walk on the opposite side.
 function groundBox(x,z,w,d,top,low,col,kind){
  const a=world(x-w/2,top,z-d/2),b=world(x-w/2,top,z+d/2),c=world(x+w/2,top,z+d/2),e=world(x+w/2,top,z-d/2)
  face(a,b,c,e,col,kind)
  for(const [r,t] of [[a,b],[b,c],[c,e],[e,a]])face(r,[r[0],oldBase+low,r[2]],[t[0],oldBase+low,t[2]],t,col,kind)
  addFloor([[x-w/2,z-d/2,top],[x-w/2,z+d/2,top],[x+w/2,z+d/2,top],[x+w/2,z-d/2,top]],[[0,1,2],[0,2,3]])
 }
 groundBox(10.07,-11.306,3.061,20.588,-1.699,-2.64,'dfd7ca','mallPaver')
 for(const s of [-1,1]){
  const edge=s>0?18.69:18.45
  groundBox(s*(edge+13.71)/2,-4.617,edge-13.71+.17,7.179,-1.652,-2.64,'ece2cf','mallPaver')
  groundBox(s*13.995,-7.86,.57,.942,2.016,-2.62,'bdb39e','siteGrit')
  for(const h of [2.999,3.182]){
   const cap=h>3
   groundBox(s*edge,-4.62,cap?.341:.261,7.162,h,cap?2.998:-2.78,cap?'d7cfc5':'a79d90',cap?'siteGrit':'stone')
  }
  box(s*edge,-4.62,.296,7.162,-3,3.182,'Areaway wall')
 }
 // Keep the north stoop low. A graded transition accommodates the coarser campus DEM.
 function strip(x1,x2,z1,z2,h1,h2,material,div=2){
  const H=(x,z,h)=>h===null?terrain(...toSite(x,z))+.108-oldBase:h
  for(let j=0;j<div;j++){
   const x=mix(x1,x2,j/div),u=mix(x1,x2,(j+1)/div)
   const vs=[[x,z1,H(x,z1,h1)],[x,z2,H(x,z2,h2)],[u,z2,H(u,z2,h2)],[u,z1,H(u,z1,h1)]]
   addFloor(vs,[[0,1,2],[0,2,3]])
   const points=vs.map(([x,z,h])=>world(x,h,z))
   const sc=repeats[material]
   face(...points,'ffffff',material,[z1/sc,x/sc,z2/sc,u/sc])
  }
 }
 strip(-8.71,8.71,-25.039,-21.38,2.223,2.223,'mallBrick',8)
 strip(-8.71,8.71,-28.64,-25.039,null,2.223,'mallBrick',8)
 for(const s of [-1,1]){
  for(const [v,w,a,b]of [[-28.64,-25.039,null,2.223],[-25.039,-21.38,2.223,2.223]]){
   const x=s*8.71
   face(world(x,a??terrain(...toSite(x,v))+.108-oldBase,v),world(x,b,w),world(x,.95,w),world(x,.95,v),'91735e','siteGrit')
  }
  const a=s*12.752
  strip(a-1.053,a+1.053,-10.235,-9.014,null,2.024,'mallPaver')
  strip(a-1.052,a+1.052,-9.014,-8.027,2.024,2.024,'mallPaver')
  const b=s*23.012
  strip(b-1.229,b+1.229,-7.914,-4.495,null,2.308-(s>0?.174:.087)*5,'mallPaver')
 }
 flush();section=prev
}
function returnMove(dx,dz){
 if(room||abs(p.x-oldX)>55||abs(p.z-oldZ)>55)return false
 const [x,y]=relative(p.x,p.z,oldX,oldZ,oldA)
 if(!(y< -1&&y>=-29&&abs(x)<32||abs(x)>34&&abs(x)<43&&y>0&&y<14))return false
 const bar=barAt(x,y)
 if(bar&&mode==='walk'&&p.grounded&&abs(p.y-oldBase-bar.h)<.04){
  const tx=bar.du*cos(oldA)-bar.dv*sin(oldA),tz=bar.du*sin(oldA)+bar.dv*cos(oldA)
  const d=dx*tx+dz*tz
  if(abs(dx*tz-dz*tx)<.35*abs(d)){
   const point=toSite(bar.a,bar.b)
   dx=point[0]-p.x+d*tx;dz=point[1]-p.z+d*tz
  }
 }
 function attempt(u,v){
  if(abs(u)+abs(v)<.000001)return false
  let X=p.x+u,Z=p.z+v
  if(collision(X,Z,p.y,mode==='kart'?.74:.149)||groundAt(X,Z,p.y)>p.y+(p.grounded?.318:.17))return false
  p.x=X;p.z=Z;return true
 }
 if(attempt(dx,dz))return true
 let c=cos(oldA),s=sin(oldA),a=c*dx+s*dz,b=-s*dx+c*dz
 if(!attempt(a*c,a*s))attempt(-b*s,b*c)
 return true
}
