// A game jump, launched only on the two tower viewpoints.
// The roof index uses the original exterior faces in local coordinates.
const omRoofs=new Map()
function omJump(){
 if(om.air)return true
 const k=omHere()
 if(k<2||!p.grounded)return false
 const [x,z,h]=omLocal(),u=z-2.60,upper=k===3
 const step=upper?pi/2:pi/4
 const a=Math.round((upper?p.t-oldA:Math.atan2(u,x))/step)*step
 const nx=cos(a),nz=sin(a)
 // First line the visitor up with one of the four openings. The balcony
 // jump instead follows the outward normal of its nearest octagonal face.
 const X=upper?nx*1.28:x,Z=upper?2.6+nz*1.28:z
 const setup=upper?max(.12,hypot(x-X,z-Z)/5.6):0
 const v=upper?8.78:11.54,release=upper?.153:.155,G=19.7
 let speed=upper?12.4:13.6,last=0
 // Leave space for the landing feet on the body of the roof, parapets,
 // dormers, rear brick arch, flues, gutters and south portico cornice.
 for(let d=.1;d<=45;d+=.12){
  let top=-Infinity
  for(const s of [-.28,0,.28])top=max(top,surfaceTop(omRoofs,X+d*nx-s*nz,Z+4.86+d*nz+s*nx))
  if(!Number.isFinite(top))continue
  last=d
  const h0=top+.48-2.424-h
  const limit=(v+Math.sqrt(max(.01,v*v-2*G*h0)))/G
  speed=max(speed,(d+.47)/max(.24,limit-release-.044))
 }
 // Brake well outside the eaves so even the long east and west wings
 // don't carry a jump into a neighbouring building.
 const yaw=oldA+a-p.t
 om.air={x,z,X,Z,h,nx,nz,setup,v,G,release,speed,last,t:0,dx:0,dz:0,
  turn:Math.atan2(sin(yaw),cos(yaw)),pitch:-.70-p.pitch}
 om.shot='';om.lift=0;om.inspect=false;om.again=k
 p.hop=2;p.grounded=false;p.vy=0;p.speed=0;p.zoom=0;hud()
 return true
}
function omLeapTick(dt){
 const q=om.air,{X,Z,h,nx,nz,setup,v,G,release,speed,last}=q
 const ease=t=>{const u=clamp(t/(setup+.51),0,1);return u*u*(3-2*u)}
 const change=ease(q.t+dt)-ease(q.t)
 p.t+=change*q.turn;p.pitch=clamp(p.pitch+change*q.pitch,-1.47,1.47)
 q.t+=dt
 const t=max(0,q.t-setup),f=setup?min(1,q.t/setup):1
 const cruise=max(0,t-release)*speed,brake=max(cruise-last-2.2,0)
 const d=cruise-brake+speed*.34*(1-Math.exp(-brake/(speed*.34)))
 let a=mix(q.x,X,f)+nx*d,b=mix(q.z,Z,f)+nz*d
 if(d>last+2.05){
  const steer=dt*5*((keys.KeyD||keys.ArrowRight?1:0)-(keys.KeyA||keys.ArrowLeft?1:0))
  q.dx-=nz*steer;q.dz+=nx*steer
 }
 a+=q.dx;b+=q.dz
 ;[p.x,p.z]=omWorld(a,b)
 p.vy=v-G*t;p.y=oldBase+2.424+h+v*t-G*t*t*.5
 const surface=q.roof?omSkin(a,b):-Infinity
 if(q.roof&&p.vy<0&&isFinite(surface)&&p.y<=oldBase+2.424+surface){
  p.y=oldBase+2.424+surface;p.vy=0;p.hop=0;p.grounded=true
  om.air=null;om.roof=true;om.returnHere=null;hud();return
 }
 const ground=oldFloor(p.x,p.z,p.y)
 if(p.vy<0&&p.y<=ground){
  p.y=ground;p.vy=0;p.hop=0;p.grounded=true;om.air=null;landOnBar()
  om.returnHere=[p.x,p.z]
  hud()
 }
}
function omJumpMenu(){
 const air=om.air,again=om.returnHere
 if(!air&&(!again||room||mode!=='walk'||hypot(p.x-again[0],p.z-again[1])>3.75))return false
 const el=$('roomViews'),val=air?'omJump':'omAgain'
 $('hud').classList.add('insideRoom')
 if(el.dataset.shown===val)return true
 el.dataset.shown=val;el.replaceChildren();el.hidden=!!air
 if(!air){
  const b=document.createElement('button');b.textContent='Back to tower'
  b.onclick=()=>{omAim(om.again===3?'omBelfry':'omDeck');$('view').focus()};el.append(b)
 }
 return true
}
