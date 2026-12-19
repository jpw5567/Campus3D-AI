const omViews={
 'foyer':['Foyer',0,5.67,0,0,.273,62],
 'omEntrance':['Entrance',0,-.91,0,pi,-.004,62],
 'omScroll':['Ironwork',3.14,-1.864,0,-1.235,-.196,45],
 'omCorbel':['Brackets',2.18,-3.4,0,.25,.733,32],
 'omCrown':['Capitals',-3.08,5.94,4.32,.754,.907,36],
 'omFrieze':['Frieze',3.79,5.43,4.32,-.343,.307,13.8],
 'omSalon':['Seating',-6.0,8.21,4.32,1.433,-.094,61],
 'omHorses':['West mural',4.20,5.78,4.32,-1.237,.048,48],
 'omWingback':['Wingback',-3.63,7.68,4.32,-1.34,-.17,50],
 'omWestRoom':['West room',-5.97,-9.17,4.32,1.04,-.16,71],
 'omWestHall':['West passage',-3.12,-9.05,4.32,0,-.06,71],
 'omGap':['Room by 205',-4.72,-19.98,4.32,1.519,-.253,73],
 'omRear':['Gallery doors',6.265,-4.14,4.32,.025,.008,57],
 'omWindows':['Windows',-3.27,8.31,4.32,pi-.08,-.138,67],
 'omOffices':['Upper hall',-14.06,wingShift(-14.06)-.45,4.32,-1.396,-.087,66],
 'omFan':['Glass arch',3.12,-.185,0,pi/2+.068,.088,52],
 'om111':['Room 111',0,-10.34,0,0,-.077,69],
 'omGarden':['North exit',0,-22.85,0,0,-.01,69],
 'om101':['101',9.15,4.38,0,2.54,-.14,75],
 'om105':['105',30.67,-1.38,0,-.16,-.11,72],
 'om116':['116',-30.45,-1.5,0,.28,-.11,75],
 'om117':['117',-27.22,5.78,0,1.57,-.08,72],
 'omNorth':['North hall',-6.27,-4.25,0,0,.038,66],
 'omLanterns':['Rear lanterns',5.973,-2.995,0,.028,.37,62],
 'omLanding':['Landing',0,-5.82,2.35,pi,-.043],
 'omPugh':['Pugh',-3.74,-3.22,0,1.01,-.104,38,.19],
 'omAtherton':['Atherton',3.529,-2.987,0,-.684,-.103,37,.17],
 'omLamp':['Chandelier',.54,5.34,4.32,-.104,.315,38],
 'omBalcony':['Gallery',-5.36,1.04,4.32,.92,-.21],
 'omStudy':['East hall',3.74,0,0,pi/2+.062,-.012,59],
 'omGate':['Side hall',29.63,wingShift(29.63),0,pi/2+.067,.025,77],
 'omEast':['East door',33.53,2.16,-.04,pi/2,.109,84],
 'omWest':['West door',-33.53,2.36,-.04,-pi/2,.109,84],
 'omCellar':['Basement',0,4.22,-3.347,0,-.06,73],
 'omBExit':['East threshold',34.62,2.171,-3.347,pi/2,-.29,77],
 'om017':['017',-29.45,1.53,-3.347,-1.99,-.04,82],
 'omBWest':['West stair',-24.68,1.53,-3.347,0,.08,71],
 'omBEast':['East stair',24.68,1.53,-3.347,0,.08,71],
 'om018':['018',-30.13,11.61,-3.347,pi,-.04,69],
 'om012':['012',0,-10.52,-3.347,0,-.13,73],
 'omOfficeStair':['201 stair',8.64,2.67,4.32,2.60,.17,82],
 'omThree':['Floor 3',9.49,1.65,9.744,-pi/2,-.043,72],
 'om308':['308',.05,-7.33,9.744,0,-.08,72],
 'omFour':['Floor 4',9.49,1.65,12.42,-pi/2,-.06,72],
 'omHalf':['201 landing',10.22,7.96,7.032,0,-.35,68],
 'om419':['419',-28.94,6.35,12.42,-2.298,.025,80],
 'om401':['401',-1.01,5.85,12.42,-1.53,-.06,72],
 'omUp':['UP by 401',9.1,3.77,12.42,-pi/2,.14,71],
 'omLower':['Lower stairs',3.12,9.67,0,pi/2,-.61,66],
 'omWing':['Side stairs',24.21,wingShift(24.21)+.68,0,0,-.152,65],
 'omDeck':['Tower deck',1.39,6.47,19.316,-2.32,-.31],
 'omBelfry':['Belfry study',.042,3.809,26.63,pi,-.202],
 'omPorch':['Outside',0,15.79,-.024,0,.015]
}
// Inspection links stay out of the in-game view list.
for (const [key,view] of Object.entries({"turn":["018 return",-29.52,9.17,-3.347,-0.01,-0.098,74],
"recess":["017 windows",-29.82,1.01,-3.347,-1.5708,-0.1,71],
"bay105":["105 partition",31.75,-6.67,0,0,-0.12,77],
"bay111":["111 returns",-3.29,-15.32,0,0,-0.11,77],
"bay120":["120 label",-9.64,4.64,0,3.14159,-0.065,75],
"hall201":["201 entrance",6.06,2.76,4.32,1.57,-0.125,77],
"rear205":["205 windows",-4.36,-22.96,4.32,0,-0.012,76],
"bay203":["203 recess",29.5,12.1,4.32,-1.56,-0.12,78],
"bay313":["313 door",-23.35,7.22,9.744,-1.571,-0.11,78],
"wall313":["312 partition",-26.62,1.55,9.744,3.14159,-0.08,79],
"bay304":["304 passage",31.86,2.05,9.744,0,-0.07,75],
"bay404":["404 hall",20.94,0.89,12.42,3.14159,-0.14,78],
"bay416":["416 bay",-16.22,2.14,12.42,0,-0.12,79],
"front315":["315 bay",0,6.72,9.744,3.14159,-0.1,77],
"front401":["401 bay",0,6.75,12.42,3.14159,-0.08,77],
"bay205":["205 return",3.04,-21.04,4.32,1.57,-0.12,81],
"door203":["203 return",27.81,5.87,4.32,-0.58,-0.12,81]})) {
 Object.defineProperty(omViews,'inspect-'+key,{value:view})
}
function omLocal(x=p.x,z=p.z,y=p.y){
 const a=relative(x,z,oldX,oldZ,oldA)
 return [a[0],a[1]-4.86,y-oldBase-2.424]
}
function omWorld(x,z){return toSite(x,z+4.86)}
function omRad(x,z){const a=abs(x),b=abs(z-2.60);return max(a,b,(a+b)*.707106781)}
function gardenThroat(x,z,h){
 return z< -25.26&&z>=-26.88&&abs(x)<1.008&&h>=-.32&&h<2.46
}
function omZone(x,z,h){
 if(bStair(x,z,h))return 1
 if(onOmRoof())return 0
 if(cellarZone(x,z,h))return 1
 const upper=upperAt(x,z,h);if(upper)return 1
 if(h>=18.98&&h<25.6&&omRad(x,z)<4.75)return 2
 if(h>=26.33&&h<34.52&&omRad(x,z)<2.17)return 3
 if(gardenThroat(x,z,h)||groundwingZone(x,z,h)||crossRoom(x,z,h)||northZone(x,z,h)||rearZone(x,z,h)||arcadeZone(x,z,h)||lowerZone(x,z,h)||wingZone(x,z,h)||bayAt(x,z,h))return 1
 if(h<-.31||h>9.61)return 0
 if(abs(x)<7.786&&z>=-7.74&&z<=10.56||abs(x)<1.1&&z>=10.48&&z<=11.24)return 1
 return 0
}
function omHere(){
 if(room||om.air||mode!=='walk'||abs(p.x-oldX)>41||abs(p.z-oldZ)>41)return 0
 return omZone(...omLocal())
}
function omStair(x,z){
 let a=abs(x)
 if(z<=-5)return a<=1.55?2.34:2.34+.18*clamp(ceil((a-1.55001)/.3),1,11)
 if(z<=-1.1&&a<1.44)return .18*clamp(ceil((-z-1.09999)/.30),1,13)
 return 0
}
function omFloor(x,z,h){
 if(bStair(x,z,h))return bStairFloor(x,z)
 if(cellarZone(x,z,h))return cellarFloor(x,z,h)
 const upper=upperAt(x,z,h);if(upper)return upper[0]
 if(crossRoom(x,z,h))return 0
 let k=omZone(x,z,h)
 if(k===3)return 26.63
 if(k===2)return 19.316
 if(gardenThroat(x,z,h))return -.084*clamp((-25.26-z)/.934,0,1)
 if(groundwingZone(x,z,h))return 0
 if(northZone(x,z,h))return northFloor(x,z,h)
 if(rearZone(x,z,h))return rearFloor
 if(arcadeZone(x,z,h))return 4.32
 const bay=bayAt(x,z,h);if(bay)return bay[1]
 if(lowerZone(x,z,h))return lowerFloor(x,z,h)
 if(abs(x)>=7.70)return wingFloor(x,z,h)
 const cap=omSupport(x,z,h);if(h>=cap-.294&&Number.isFinite(cap))return cap
 if(z<=-5.001)return omStair(x,z)
 if(h>3.944&&(abs(x)>=4.4||z>=4.411))return 4.32
 return omStair(x,z)
}
function omTop(x,z,h){
 if(bStair(x,z,h))return bStairTop(x,z)
 if(cellarZone(x,z,h))return cellarTop(x,z,h)
 const upper=upperAt(x,z,h);if(upper)return upper[1]
 if(crossRoom(x,z,h))return 2.136
 let k=omZone(x,z,h)
 if(k===3)return 32.22
 if(k===2)return 25.586
 if(k!==1)return Infinity
 if(gardenThroat(x,z,h))return 2.55
 if(groundwingZone(x,z,h))return groundwingTop(x,z,h)
 if(northZone(x,z,h))return northTop(x,z,h)
 if(rearZone(x,z,h))return rearTop(x,z,h)
 if(arcadeZone(x,z,h))return arcadeTop(x,z,h)
 const bay=bayAt(x,z,h);if(bay)return bayTop(bay,x,z)
 if(lowerZone(x,z,h))return lowerTop(x,z,h)
 if(abs(x)>=7.70)return wingTop(x,z,h)
 if(abs(x)>7.30&&abs(z)<1.54)return h>=4.0?7.00:2.31
 if(hypot(abs(x)-6.17,z+.042)<.29)return h<3.94?2.78:7.70
 if(h<3.94&&hypot(x,z-6.154)<.29)return 2.69
 if(h<3.94&&hypot(x,z-9.30)<.29)return 2.98
 if(hypot(abs(x)-6.08,z+6.115)<.34)return h<3.94?2.61:6.915
 if(h>3.94&&(hypot(abs(x)-6.025,z-4.38)<.32||hypot(abs(x),z-7.495)<.3||hypot(abs(x)-4.48,z-7.495)<.3))return 8.06
 if(h>3.94&&abs(x)>4.6&&abs(x)<5.8&&z< -7.13)return 8.0
 if(z>10.135||abs(z-7.797)<.4&&h<3.9)return 2.594
 if(h<3.94&&z>-4.985&&(abs(x)>4.255||z>4.286))return 3.904
 if(h>4.0&&hypot(x,z)<.968)return 6.651
 return 9.36
}
function omBlock(x,z,h){
 if(bStair(x,z,h))return bStairBlock(x,z,h)
 if(cellarZone(x,z,h))return cellarBlock(x,z,h)
 const upper=upperAt(x,z,h);if(upper)return upperBlocked(upper,h)
 if(crossRoom(x,z,h))return h+1.705>2.136
 const a=abs(x),b=abs(z),k=omZone(x,z,h)
 if(k===3)return omRad(x,z)>1.437
 if(k===2){const r=omRad(x,z);return r>4.283||r<3.776}
 if(gardenThroat(x,z,h))return abs(x)>.586||h+1.72>2.552
 if(groundwingZone(x,z,h))return groundwingBlock(x,z,h)
 if(northZone(x,z,h))return northBlock(x,z,h)
 if(rearZone(x,z,h))return rearBlock(x,z,h)
 if(arcadeZone(x,z,h))return arcadeBlock(x,z,h)
 const bay=bayAt(x,z,h);if(bay)return bayBlock(bay,x,z,h)
 if(lowerZone(x,z,h))return lowerBlock(x,z,h)
 if(a>=7.70)return wingBlock(x,z,h)
 if(h>3.94&&z>9.78)return true
 if(z>11.15)return a>.72
 if(z< -7.386||a>=7.36&&b>1.115)return true
 if(h>3.94&&z>10.058)return true
 if(h<3.94&&z>7.382&&a>.704)return true
 if(z>=10.137&&(a>.706||om.angle<.74&&z>=10.445&&z<=11.16))return true
 if(h<3.94&&abs(z-7.84)<.35&&a>.69)return true
 if(abs(a-4.48)<.585&&abs(b-4.52)<.585)return true
 if(hypot(a-1.735,b-4.52)<.56||hypot(a-4.48,b-1.735)<.56)return true
 if((abs(a-1.735)<.54&&abs(b-4.52)<.54)||(abs(a-4.48)<.54&&abs(b-1.735)<.54))return true
 const f=omFloor(x,z,h)
 if(h+1.69>omTop(x,z,h)+.005||f>h+.294)return true
 if(omSupport(x,z,h)>h+.294)return true
 return false
}
function omStep(dx,dz){
 if(mode!=='walk'||abs(p.x-oldX)>41||abs(p.z-oldZ)>41)return false
 const [x,z,h]=omLocal()
 const X=dx*cos(oldA)+dz*sin(oldA),Z=dz*cos(oldA)-dx*sin(oldA)
 if(onOmRoof())return roofMove(x,z,h,X,Z)
 if(beStep(x,z,h,X,Z))return true
 if(cellarStep(x,z,h,X,Z))return true
 // Court landings use the original north stairs once outside the leaves.
 if(z< -5.98&&abs(abs(x)-22.90)<1.38&&h>=-.31&&h<1.8){
  if(z< -6.88&&z+Z< -6.88)return false
  if(z>=-6.88&&z+Z< -6.88&&wingCourt(x,z,h)){
   ;[p.x,p.z]=omWorld(x+X,z+Z);return true
  }
  if(z< -6.88&&z+Z>=-6.88&&wingCourt(x+X,z+Z,h)&&!wingCourtBlock(x+X,z+Z,h)){
   ;[p.x,p.z]=omWorld(x+X,z+Z);return true
  }
 }
 // Let a player turn on the outside landing, then take over as soon as
 // a step would meet the legacy exterior collision wall. Feet below the
 // east landing remain on the separate lower approach.
 // Pass back to the original exterior landing as the far edge clears
 // the wall. Only engage the threshold on the central axis.
 if(z< -26.34&&h>=-.31&&h<2.46&&abs(x)<1.01){
  if(z< -26.88&&z+Z< -26.88)return false
  if(z>=-26.88&&z+Z< -26.88){[p.x,p.z]=omWorld(x+X,z+Z);return true}
  if(z< -26.88&&abs(x+X)>.58)return false
 }
 const a0=abs(x),a1=abs(x+X)
 if(a0>=35.70&&h>=-.31&&h<2.55){
  if(a0>36.41&&a1>36.41)return false
  if(a0>36.41&&abs(z-wingShift(x))>.93)return false
  if(a0<=36.41&&a1>36.41){
   ;[p.x,p.z]=omWorld(x+X,z+Z);return true
  }
  if(a0>36.41&&a1<=36.41){
   if(!wingBlock(x+X,z+Z,h)){[p.x,p.z]=omWorld(x+X,z+Z)}
   else if(abs(z+Z-wingShift(x))<1.045){[p.x,p.z]=omWorld(x,z+Z)}
   return true
  }
 }
 // Take over before the outside collision radius reaches the original facade.
 // This is wider than a single time step at either walking or running speed.
 if(!omZone(x,z,h)&&!gardenThroat(x+X,z+Z,h)&&!(z>10.58&&z<11.92&&abs(x)<.72&&h>=-.19&&h<2.6))return false
 if(z>11.48&&z+Z>11.48&&h>=-.31&&h<3.90&&abs(x)<7.8)return false
 let a=x,b=z
 if(!omBlock(a+X,b,h))a+=X
 if(!omBlock(a,b+Z,h))b+=Z
 ;[p.x,p.z]=omWorld(a,b)
 return true
}
function omInteract(){
 if(room||mode!=='walk')return false
 const [x,z,h]=omLocal()
 if(towerApproach(x,z,h)&&x<3.20){omAim('omDeck');return true}
 const near=om.sides.filter(d=>d.cx!==undefined&&roomDoorNear(d,x,z,h,true))
 if(near.length){
  for(const d of near)d.hold=performance.now()+3400
  clearShot();return true
 }
 if(abs(x)>29&&abs(x)<37.8&&abs(z-wingShift(x))<1.64&&h>-.31&&h<2.25){
  om.manualSide=Math.sign(x);om.manualUntil=performance.now()+4800;clearShot();return true
 }
 if(h>-.13&&h<2.6&&abs(x)<2.0&&abs(z-10.96)<4.5){om.until=performance.now()+4800;clearShot();return true}
 return Boolean(omHere())
}
function omAim(code){
 om.roof=false
 const [name,x,z,h,yaw,tilt,fov=67,lift=0]=omViews[code]
 schPage(false);clearShot();scActive=-1;hc.hold=false;extraEye=0
 teleport(...omWorld(x,z),oldA-pi/2+yaw,tilt);p.y=oldBase+2.424+h;om.shot=code;om.angle=0;om.doorAngle=0;om.until=0;om.manualUntil=0;for(const d of om.sides){d.rot=0;d.hold=0}
 om.lift=lift;om.inspect=fov!==67
 camera.fov=fov;camera.updateProjectionMatrix();litX=1e4;hud()
}
function omLevelCode(base){
 return base< -1.35?'B':base>11.75?'4':base>=8.92?'3':base>=3.85?'2':'1'
}
// Read the tread underfoot so jumping in the corridor never triggers a landing hint.
function omUpperStairs(x,z,h){
 if(bStair(x,z,h)&&bStairFloor(x,z)<-.02)return {level:'B',span:'B–1',landing:abs(bStairFloor(x,z)+1.84085)<.02}
 if(h<4.01||h>14.37)return null
 const flight=upperFlight(x,z,h)
 if(!flight||flight[0]<=4.32||flight[0]>=12.42)return null
 const low=flight[0]<9.744
 return {level:low?'2':'3',span:low?'2–3':'3–4',landing:abs(flight[0]-(low?7.032:11.082))<.01}
}
function omShortcuts(el,level){
 const select=document.createElement('select')
 select.id='omAllViews';select.setAttribute('aria-label','All views')
 const first=new Option('All views','',true,true)
 first.disabled=true;select.append(first)
 const groups=new Map()
 for(const label of ['Basement','Floor 1','Floor 2','Floor 3','Floor 4','Tower','Outside']){
  const group=document.createElement('optgroup')
  group.label=label;groups.set(label,group)
 }
 for(const [key,[name,,,h]] of Object.entries(omViews)){
  const floor=omLevelCode(h)
  const label=key==='omPorch'?'Outside':h>=18.98?'Tower':floor==='B'?'Basement':'Floor '+floor
  groups.get(label).append(new Option(name,key))
 }
 for(const group of groups.values())if(group.childElementCount)select.append(group)
 function visit(key){omAim(key);$('view').focus()}
 select.onchange=()=>{const key=select.value;select.selectedIndex=0;if(key)visit(key)}
 select.onkeydown=e=>e.stopPropagation()
 el.append(select)
 for(const [text,key] of [['B','omCellar'],['1','foyer'],['2','omBalcony'],['3','omThree'],['4','omFour'],['Tower deck','omDeck']]){
  const b=document.createElement('button')
  b.type='button';b.textContent=text
  b.title=text==='B'?'Basement':text.length===1?'Floor '+text:'Tower deck'
  b.setAttribute('aria-label',b.title)
  if(text===level){b.className='here';b.setAttribute('aria-current','location')}
  b.onclick=()=>visit(key);el.append(b)
 }
}
function omNav(){
 if(roofMenu()||omJumpMenu())return true
 const which=omHere(),[x,z,h]=omLocal()
 const side=mode==='walk'&&!room&&abs(x)>36.27&&abs(x)<38.25&&abs(z-wingShift(x))<1.64&&abs(h)<.89
 if(!which&&!side&&(room||mode!=='walk'||abs(x)>3.4||z<10||z>15.88||abs(h)>1.71||activeShot>=7))return false
 const level=which===1?omUpperStairs(x,z,h)?.level||omLevelCode(omFloor(x,z,h)):''
 const el=$('roomViews'),val='om'+which+(level||om.shot)+(side?'side':'')
 $('hud').classList.toggle('insideRoom',!!which)
 if(el.dataset.shown===val)return true
 el.hidden=false;el.dataset.shown=val;el.replaceChildren()
 if(which===1){omShortcuts(el,level);return true}
 if(which===2){
  const r=document.createElement('button');r.textContent='Jump to roof';r.onclick=()=>{roofHop();$('view').focus()};el.append(r)
 }
 if(which>1){
  const b=document.createElement('button');b.className='leap';b.textContent='Jump down'
  b.onclick=()=>{omJump();$('view').focus()};el.append(b)
 }
 for(let [key,[text]] of Object.entries(omViews)){
  if(which===0&&!(side?['foyer','omStudy','omWest','omEast']:['foyer','omEntrance','omDeck','omPorch']).includes(key))continue
  if(which>1&&!['foyer','omUp','omDeck','omBelfry','omPorch'].includes(key))continue
  const b=document.createElement('button');b.classList.toggle('here',om.shot===key);b.textContent=text
  b.title=key==='omDeck'?'Visit the lower balcony below the clock':key==='omBelfry'?'Upper architectural viewpoint':text
  b.onclick=()=>{omAim(key);$('view').focus()};el.append(b)
 }
 return true
}
function omHint(){
 const k=omHere()
 $('hud').classList.toggle('inFoyer',!!k)
 $('hud').classList.toggle('omInterior',k===1)
 if(!k)return
 const [x,z,h]=omLocal()
 const stairs=omUpperStairs(x,z,h)
 const label=k>1?'Space   ·   Jump down':rearZone(x,z,h)||northZone(x,z,h)&&z< -7.8||bayAt(x,z,h)?'Room layout  ·  Estimated from floor plans':abs(x)>30&&h<2.4?'Side doors open as you approach':lowerZone(x,z,h)?'Lower stairs   ·   Plan study':abs(x)>7.51&&h>0.2?'Upper corridor  ·  Approach a door to open it':z>7.36&&h<2.1?'Front doors open as you approach':''
 const tip=stairs?'Floors '+stairs.span+' · '+(stairs.landing?'Landing · Turn back on the other flight':'Stairs · Switch sides at the landing'):
 towerApproach(x,z,h)?(x<3.2?'E   Tower deck   ·   Shortcut beyond the documented stair':'Stair marked UP   ·   Estimated rise'):
 h>=9.38?'Upper floors  ·  White study from plan drawings':h< -2.90?'Basement  ·  White study from plan drawings':wingCourt(x,z,h)?'North court  ·  Passage under the stairs estimated from floor plans':label
 $('guide').hidden=!tip;$('guide').textContent=tip
}
