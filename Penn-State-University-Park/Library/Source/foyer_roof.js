// Roof support follows the rendered upper envelope of the original
// triangulated pitches, dormers and portico. A walk below stays indoors.
function omSkin(x,z){
 const y=surfaceTop(omRoofs,x,z+4.86)-2.424
 return y>11.84?y:-Infinity
}
function onOmRoof(){
 return om.roof&&!room&&!om.air&&mode==='walk'&&abs(p.x-oldX)<54&&abs(p.z-oldZ)<54
}
function roofFromFlight(){
 const [x,z,h]=omLocal(),y=omSkin(x,z)
 if(!isFinite(y)||h<y-.24||omRad(x,z)<5.2)return false
 om.roof=true;om.shot='';p.vy=0;p.grounded=false
 p.y=oldBase+2.424+max(h,y)
 return true
}
function roofFly(oldX0,oldZ0,oldY){
 if(abs(p.x-oldX)>55||abs(p.z-oldZ)>55)return
 const [x,z,h]=omLocal(),[u,v,b]=omLocal(oldX0,oldZ0,oldY)
 const y=omSkin(x,z)
 if(!isFinite(y))return
 const before=omSkin(u,v)
 if(b>=before-.1||!isFinite(before)){
  if(h<y-.42&&b<y-.37){p.x=oldX0;p.z=oldZ0;p.y=max(oldY,p.y);return}
  p.y=max(p.y,oldBase+2.424+y+.015)
 }
}
function roofMove(x,z,h,X,Z){
 if(h<11.70){om.roof=false;return false}
 // Prevent re-entry through a vertical wall after stepping off a hip.
 function clear(a,b){
  if(omRad(a,b)<5.14)return false
  const y=omSkin(a,b)
  return !isFinite(y)||y<h+.255
 }
 if(clear(x+X,z))x+=X
 if(clear(x,z+Z))z+=Z
 ;[p.x,p.z]=omWorld(x,z)
 return true
}
function roofMenu(){
 if(!onOmRoof())return false
 const el=$('roomViews')
 if(el.dataset.shown==='roof')return true
 $('hud').classList.add('insideRoom')
 el.hidden=false;el.dataset.shown='roof';el.replaceChildren()
 for(const key of ['omDeck','omFour','foyer','omPorch']){
  const b=document.createElement('button')
  b.textContent=omViews[key][0];b.onclick=()=>{omAim(key);$('view').focus()};el.append(b)
 }
 return true
}
// Short game jump. Space on the deck still launches the long jump.
function roofHop(){
 if(omHere()!==2||om.air)return
 const [x,z,h]=omLocal(),r=hypot(x,z-2.6)
 // At the initial balcony viewpoint a radial jump lands on the tall
 // stone tablet. Clear the southeast chamfer at the top of the arc
 // and turn towards the length of the main wing. Else jump outward.
 const start=hypot(x-1.39,z-6.47)<.09
 const nx=start?1:x/r,nz=start?0:(z-2.6)/r
 const yaw=oldA+(start?-.155:Math.atan2(nz,nx))-p.t
 om.air={x,z,X:x,Z:z,h,nx,nz,setup:0,v:7.55,G:19.7,release:.16,
  speed:6.2,last:10,t:0,dx:0,dz:0,turn:Math.atan2(sin(yaw),cos(yaw)),pitch:-.317-p.pitch,roof:true}
 om.lift=0;om.inspect=false;om.shot='';p.grounded=false;p.vy=0;p.speed=0;hud()
}
