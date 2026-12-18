let activeShot=0,extraEye=0,inspectionScale=1,lawnAngle=0
const vantage=['lawn','east','roof','west','court','north','overlook','standing','match','northdoor','westdoor','eastdoor','westentry','eastentry','courtdoor']
function setVantage(i){
 lawnAngle=(i+vantage.length)%vantage.length;shot(1)
}
function frameLawn(){
 const host=$('comparison')
 host.replaceChildren()
 const prev=document.createElement('button'),next=document.createElement('button')
 prev.type=next.type='button';prev.textContent='‹';next.textContent='›'
 prev.title='Previous angle';next.title='Next angle (C)'
 prev.setAttribute('aria-label','Previous angle');next.setAttribute('aria-label','Next angle')
 prev.onclick=()=>setVantage(lawnAngle-1);next.onclick=()=>setVantage(lawnAngle+1)
 const cap=document.createElement('span')
 cap.textContent=['Old Main','East lawn','Rooftops','West lawn','Armillary court','North side','Plaza plan','At eye level','Photo angle','North door','West door','East door','West facade','East facade','North court'][lawnAngle]
 host.append(prev,cap,next)
}
// The detail views pivot around the object. Walking keeps the current
// position and eases back to the player's normal eye level.
function orbitDetails(dx,dy){
 const i=activeShot-7
 if(i<0)return
 const [x,y,h,r]=[[0,15.86,3.565,.686],[-.376,45.969,2.08,4.255],[-.438,46.015,1.303,1.245],[-19.41,15.88,8.94,5.14]][i]
 let yaw=p.t-(oldA-pi/2)+dx*.006
 if(i===3)yaw=clamp(yaw,-.84,.79)
 if(!i)yaw=clamp(yaw,-.691,.691)
 p.t=oldA-pi/2+yaw
 p.pitch=clamp(p.pitch-dy*.0036,[-.48,-.59,-.49,-.44][i],[.42,.395,.44,.44][i])
 const [a,b]=toSite(x-r*sin(yaw),y+r*cos(yaw))
 p.x=a;p.z=b;p.y=oldFloor(a,b)
 extraEye=oldBase+h-r*Math.tan(p.pitch)-p.y-1.71
}
function adjustDetail(delta){
 inspectionScale=clamp(inspectionScale*Math.exp(delta*.00091),.43,1.7)
 lens()
}
const shots=['Lawn','Steps','Portico','Clock','Detail','Doors','Handles','Sphere','Turtle','Window']
function toSite(x,y){
 return [oldX+x*cos(oldA)-y*sin(oldA),oldZ+x*sin(oldA)+y*cos(oldA)]
}
function lens(){
 if(scActive>=0){
   camera.fov=min(99,scViews[scActive][8]*max(1,1.41/camera.aspect))
   camera.updateProjectionMatrix();return
 }
 // Fit the complete building, including both wings and lantern, even
 // when the page is shown in a vertical side pane.
 const close=activeShot===10?max(.56,.59/camera.aspect):activeShot===7?max(.313,.46/camera.aspect):activeShot===8?max(.337,.371/camera.aspect):max(.276,.37/camera.aspect)
 const fov=activeShot===1&&lawnAngle>=9?72:activeShot===1&&lawnAngle===8?2*Math.atan(max(.204,.306/camera.aspect))*180/pi:
    activeShot===1&&lawnAngle===7?2*Math.atan(max(.562,.846/camera.aspect))*180/pi:
    activeShot>=7?2*Math.atan(close*inspectionScale)*180/pi:activeShot===1?2*Math.atan(max(lawnAngle?.482:.437,(lawnAngle?.844:.746)/camera.aspect))*180/pi:
    activeShot===2?72:activeShot===3?76:activeShot===4?59:activeShot===5?2*Math.atan(max(.32,.525/camera.aspect))*180/pi:activeShot===6?2*Math.atan(max(.56,1.04/camera.aspect))*180/pi:67
 if(camera.fov!==fov){camera.fov=fov;camera.updateProjectionMatrix()}
}
function markShot(i){
 activeShot=i;inspectionScale=1;lens()
 const label=['Door pulls','Armillary sphere','Turtle mount','Window reveal'][i-7]
 $('comparison').innerHTML=label?'<span class="single">'+label+'</span>':'<span class="single">Old Main</span>'
 if(i===1)frameLawn()
 const close=i>=7
 const [xx,zz]=i===10?toSite(-19.41,16):i>=8?toSite(0,22):i===7?toSite(0,15.85):toSite(0,6)
 modelLight.set(xx,oldBase+(i===10?9:i>=8?12.4:i===7?3.56:18),zz)
 const r=i===10?9.3:i===7?2.6:i>=8?38:46
 Object.assign(sun.shadow.camera,{left:-r,right:r,top:r,bottom:-r})
 sun.shadow.camera.updateProjectionMatrix()
 sun.shadow.normalBias=close&&i!==8&&i!==9?.0025:.021;sun.shadow.bias=close&&i!==8&&i!==9?-.000014:-.000103
 litX=10000
 Array.from($('shotbar').children).forEach((b,j)=>b.setAttribute('aria-pressed',String(i===j+1)))
}
function clearShot(smooth=false){
 scActive=-1
 if(activeShot){
  const start=camera.fov
  markShot(0)
  if(smooth){camera.fov=start;camera.updateProjectionMatrix()}
  else extraEye=0
 }
}
function shot(n){
 scActive=-1;schPage(false)
 const [x,y,pitch,yaw,eye]=[
   [[0,80,.118,0,0],[35,71,.159,-.535,5.81],[28,60,-.532,-.476,52.33],[-35,71,.159,.535,6.02],[6.91,54.64,.095,-.48,0],[0,-39.7,.12,pi,7.35],[.05,52,-.958,0,20.8],[0,68,.278,0,0],[0,144.8,.146,.003,0],[0,-28,.235,pi,0],[-44.46,7.22,.191,pi/2,0],[45.8,7.02,.234,-pi/2,0],[-56.8,1.63,.092,pi/2+.21,7],[56.81,14.11,.08,-pi/2+.36,7.67],[-20.88,-12.16,.206,pi+.157,0]][lawnAngle],
   [0,39.6,.273,0,0],
   [-8.63,18.72,.218,1.592,0],
   [0,35.5,.061,0,32.3],
   [0,29.32,.145,0,12.99],
   [0,20.48,.065,0,0],
   [.359,16.407,-.1,-.583,0],
   [1.16,49.94,-.019,-.369,0],
   [.223,47.07,-.193,-.56,0],
   [-18.1,20.85,.005,-.258,8.914]
 ][n-1]
 const [a,b]=toSite(x,y)
 teleport(a,b,oldA-pi/2+yaw,pitch,eye?oldBase+eye-1.71-oldFloor(a,b):0)
 extraEye=n>=7?oldBase+[3.63,2.16,1.546,8.914][n-7]-p.y-1.71:n===1&&!lawnAngle?oldBase+7.45-p.y-1.71:0
 if(n===1&&lawnAngle===8)extraEye=oldBase-.72-p.y-1.71
 markShot(n);hud()
}
function initShots(){
 shots.forEach((label,i)=>{
  const b=document.createElement('button')
  b.innerHTML='<b>'+((i+1)%10)+'</b>'+label
  b.title=["Front lawn","Climb the steps","Along the portico","Fly up to the clock","Study the column capitals","Study the three entrances","Bowed door pulls","Seven rings on the terrace","Turtle and shell","Window and stonework"][i]
  b.onclick=()=>{if(i===0)lawnAngle=0;shot(i+1);$('view').focus()}
  b.setAttribute('aria-keyshortcuts',String((i+1)%10))
  $('shotbar').appendChild(b)
 })
 window.addEventListener('resize',lens)
 window.addEventListener('keydown',e=>{
  if(!$('panel').hidden||e.repeat||e.ctrlKey||e.altKey||e.metaKey)return
  if(e.code==='KeyJ'){if(schMode){lawnAngle=0;shot(1)}else schView(0);return}
  if(schMode&&/^Digit[1-9]$/.test(e.code)){e.stopImmediatePropagation();schView(scOffset+Number(e.code.slice(-1))-1);return}
  if(e.code==='KeyC'){if(schMode)schView(scActive+1);else setVantage(lawnAngle+1)}
 },true)
 if(installSch())return
 const inside=location.hash.slice(1)
 if(inside.startsWith('inside-')&&Object.hasOwn(publicNames,inside.slice(7))){
  const spot=inside.slice(7)
  scActive=['hub','food','gallery'].includes(spot)?63:90
  schPage(true);publicView(spot);return
 }
 if(location.hash==='#columns'){
  teleport(...toSite(-.13,22.44),oldA-2.335,-.52)
  hud();return
 }
 if(location.hash==='#rail'){
  teleport(...toSite(1.32,28.64),oldA-pi/2,-.44)
  hud();return
 }
 const angle=vantage.indexOf(location.hash.slice(1))
 if(angle>0){setVantage(angle);return}
 const idx=shots.findIndex(n=>location.hash==='#'+n.toLowerCase())
 if(idx>=0||!location.hash||['#check','#main','#blender'].includes(location.hash))shot(idx+1||1)
}
function updateHints(){
 setPublicBar()
 const common=[['Drag',activeShot>=7?'Orbit':'Look'],['H','Hide']]
 const set=ride?[['E','Get off'],['R','Speed'],['P','Map']]:
   room?[['WASD','Walk'],['E','Exit']]:
   mode==='fly'?[['WASD','Fly'],['Space','Rise'],['Ctrl','Descend'],['F','Land']]:
   mode!=='walk'?[['WASD','Steer'],['Shift','Fast'],[mode==='bike'?'B':'K','Dismount']]:
   [['WASD','Walk'],['Shift','Run'],['Space','Jump'],['F','Fly']]
 set.splice(1,0,common[0]);if(activeShot===1)set.splice(2,0,["C","Angle"]);set.push(common[1]);if(activeShot>=7)set.splice(2,3,['Wheel','Zoom'])
 if(room?.space)set.splice(2,0,['Space','Jump'])
 if(boNear())set.splice(1,0,['E',boDoor.open?'Close doors':'Open doors'])
 const [bu,bv]=bo.local(p.x,p.z)
 if(bu<1.43&&bu> -7.5&&bv>1.51&&bv<4.73&&p.y<oldBase+8.5)set.unshift(['1952','Hall study'])
 const html=set.map(([k,t])=>'<span><b>'+k+'</b>'+t+'</span>').join('')
 if($('keys').innerHTML!==html)$('keys').innerHTML=html
 const [x,y]=relative(p.x,p.z,oldX,oldZ,oldA)
 $('comparison').hidden=activeShot!==1&&activeShot<7&&(ride||room||y<16||abs(x)>42||y>168||cos(p.t-(oldA-pi/2))<.55)
}
