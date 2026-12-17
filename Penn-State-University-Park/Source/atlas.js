let atlasTile=null,mini=true,view={x:0,z:0,span:1300},drag=null,mapRatio=1
function buildAtlas(){
 const c=atlasTile=document.createElement('canvas'),g=c.getContext('2d')
 c.width=3402;c.height=2849;g.scale(.75,.75);g.translate(2268,2070);g.fillStyle='#c7dab5';g.fillRect(-2268,-2070,4536,3798)
 const path=(r,fill=true)=>{
  g.beginPath()
  for(const p of r){g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);if(fill)g.closePath()}
  if(fill)g.fill('evenodd');else g.stroke()
 }
 for(const [kind,color]of Object.entries({wood:'#87b38b',garden:'#97b280',park:'#c3dbb7',water:'#84bfdf',sportgrass:'#85b887',turf:'#76a78c',track:'#d5987b',lot2:'#b6bbbb',lot:'#b6bbbb',osmroad:'#fffdf5',road:'#fffdf5',gravel:'#f0d9b9',osmwalk:'#edecd9',path:'#fff9e7',brickway:'#f6e7cd',bitumen:'#eeeadd',pad:'#f3eee2'})){
  g.fillStyle=color;for(const r of data.s[kind]||[])path(r)
 }
 for(const [n,h,r,t,id] of data.b){g.fillStyle=id?'#9b7162':'#a6a8a7';path(r)}
 g.fillStyle='#477464';for(const [x,z,h,r]of data.trees){g.beginPath();g.arc(x,z,min(3,r*.58),0,tau);g.fill()}
 g.strokeStyle='#2764b2';g.lineWidth=4;path([data.loop.points.flat()],false)
}
function drawMap(big=false){
 if(!atlasTile)buildAtlas()
 let c=big?$('map'):$('mini'),g=c.getContext('2d')
 if(big){
  c.width=max(16,c.clientWidth*1.6);c.height=max(16,c.clientHeight*1.6)
 }
 let w=c.width,h=c.height,[x,z]=room?[roomExit[0],roomExit[1]]:[p.x,p.z]
 const u=big?view.x:x,v=big?view.z:z,s=w/(big?view.span:ride?440:290)
 if(big)mapRatio=view.span/c.clientWidth
 const X=a=>w/2+(a-u)*s,Z=b=>h/2+(b-v)*s
 g.fillStyle='#e0e7dd';g.fillRect(0,0,w,h)
 g.drawImage(atlasTile,X(-2268),Z(-2070),4536*s,3798*s)
 function dot(a,b,r,fill){g.beginPath();g.arc(a,b,r,0,tau);g.fillStyle=fill;g.fill();g.strokeStyle='#ffffff';g.lineWidth=2.2;g.stroke()}
 for(const [,a,b]of data.loop.stops)dot(X(a),Z(b),big?6:5,'#1f62ad')
 if(big){
  let taken=[]
  const list=locs.filter((_,i)=>i!==6&&i!==11).map(a=>[a[0],a[1],a[2],1]).concat(view.span<1300?addresses.map(a=>[a.name.split(' (')[0],a.x,a.z,0]):[])
  for(const [n,a,b,t]of list){
   const A=X(a),B=Z(b)
   if(A<19||A>w-14||B<20||B>h-14)continue
   g.font=t?'bold 22px Segoe UI':'600 18px Segoe UI'
   let width=g.measureText(n).width+13,L=clamp(A-width/2,0,w-width)
   if(taken.some(([q,r,s])=>abs(B-r)<36&&L<q+s&&L+width>q))continue
   taken.push([L,B,width]);g.textAlign='center';g.lineWidth=6;g.strokeStyle='#fcf9ed';g.strokeText(n,L+width/2,B)
   g.fillStyle=t?'#102c46':'#365675';g.fillText(n,L+width/2,B)
  }
  let metres=[25,50,100,250,500,1000].find(m=>m*s>86)||1000
  g.fillStyle='#173145';g.fillRect(w-24-metres*s,h-30,metres*s,4);g.font='bold 18px Segoe UI';g.textAlign='right';g.fillText(metres+' m',w-23,h-39)
 }
 g.save();g.translate(X(x),Z(z));g.rotate(p.t)
 g.fillStyle='#ee8c33';g.strokeStyle='#14314c';g.lineWidth=3
 g.beginPath();g.moveTo(19,0);g.lineTo(-11,-12);g.lineTo(-6,0);g.lineTo(-11,12);g.closePath();g.fill();g.stroke();g.restore()
}
function menu(v){
 paused=v;$('panel').hidden=!v;keyReset();drag=null
 if(v){if(document.pointerLockElement)document.exitPointerLock();view.x=room?roomExit[0]:p.x;view.z=room?roomExit[1]:p.z;view.span=1750;drawMap(true)}
 else {$('view').focus();hud()}
}
function go(x,z,t=0,pitch=-.84,air=68){teleport(x,z,t,pitch,air);menu(false)}
function button(id,name,end,fn){
 const b=document.createElement('button'),s=document.createElement('span')
 b.append(document.createTextNode(name));s.textContent=end;b.append(s);b.onclick=fn;$(id).appendChild(b)
}
function suggestions(){
 const term=$('find').value.trim().toLowerCase();$('places').replaceChildren()
 for(let [n,...loc]of locs)if(n.toLowerCase().includes(term))button('places',n,'Visit ↗',()=>go(...loc.slice(0,4),loc[4]||0))
 if(!term)return
 const filled=new Set(locs.map(a=>a[0]))
 const add=(n,x,z,k)=>{if(!n||!n.toLowerCase().includes(term)||filled.has(n)||filled.size>=60)return
 filled.add(n);button('places',n,k,()=>go(x,z+36,-pi/2,-.94,k==='Street'?52:76))}
 for(const {name,x,z} of addresses)add(name,x,z,'Fly')
 for(const [n,,a]of data.roads)add(n,a[0],a[1],'Street')
 for(const [,x,z,n]of vendors)add(n,x,z,'Shop')
 if(!$('places').childElementCount)$('places').textContent='No match. Try a shorter name.'
}
function hud(){
 const hints=ride?[['E','Get off'],['Q / D','Look'],['W','Forward'],['R','Speed'],['P','Map']]:room?[['WASD','Move'],['Drag','Look'],['E','Exit']]:mode==='fly'?[['WASD','Fly'],['Shift','Fast'],['Space','Up'],['Ctrl','Down'],['F','Land'],['P','Map']]:[['WASD','Move'],['Shift',mode==='walk'?'Run':'Fast'],['Space',mode==='kart'?'Brake':'Jump ×2'],['B','Bike'],['K','Kart'],['F','Fly'],['P','Map']]
 const tip=hints.map(([k,t])=>'<span><b>'+k+'</b>'+t+'</span>').join('')
 if(tip!==$('keys').innerHTML)$('keys').innerHTML=tip
 let nearest='University Park',best=110
 for(const [n,x,z]of locs){let d=hypot(p.x-x,p.z-z);if(d<best&&n!=='Aerial view'&&n!=='Stadium from above'){best=d;nearest=n}}
 if(best>50)for(const a of addresses){let d=hypot(p.x-a.x,p.z-a.z);if(d<best&&d<a.r+28){best=d;nearest=a.name.split(' (')[0]}}
 const e=nearestDoor()
 let info=ride?(ride.hold>0?'At ':'Next   ·   ')+data.loop.stops[ride.hold>0?ride.i:ride.i+1][0]:room?'Interior sketch　 /　 E to exit':mode==='walk'&&e?'E　 Enter '+e.name:''
 $('guide').hidden=!info;$('guide').textContent=info
 $('area').textContent=room?.name||(ride?'Blue Loop':nearest)
 $('speed').textContent=ride?'BLUE　× '+$('fast').value:mode==='walk'?'':mode.toUpperCase()+'   '+round(abs(p.speed)*3.6)+' km/h'
 $('minibox').hidden=!mini||!!room;if(mini&&!room)drawMap()
}
function initGame(){
 model();initLoop()
 const tab=id=>{for(const b of document.querySelectorAll('#tabs button')){b.classList.toggle('active',b.dataset.tab===id);$(b.dataset.tab).hidden=b.dataset.tab!==id}}
 document.querySelectorAll('#tabs button').forEach(b=>b.onclick=()=>tab(b.dataset.tab));tab('visit')
 suggestions();$('find').oninput=suggestions
 for(let j=0;j<data.loop.stops.length-1;j++)button('busStops',data.loop.stops[j][0],'Board ↗',()=>startRide(j))
 for(const [k,a]of [['timeSelect',times],['weatherSelect',weatherNames]])for(const n of a)$(k).add(new Option(n,n))
 $('timeSelect').onchange=e=>{time=e.target.selectedIndex;climate()}
 $('weatherSelect').onchange=e=>{weather=e.target.selectedIndex;climate()}
 $('quality').onchange=e=>{quality=e.target.selectedIndex;renderScale=[.75,1,1.24][quality];resize();climate()}
 $('season').onchange=e=>{cover=e.target.selectedIndex;climate()}
 $('light').onclick=()=>{time=(time+1)%times.length;climate()}
 $('weather').onclick=()=>{weather=(weather+1)%weatherNames.length;climate()}
 $('mapToggle').onclick=$('minibox').onclick=$('menuBtn').onclick=()=>menu(true);$('close').onclick=()=>menu(false)
 const zoom=d=>{view.span=clamp(view.span*d,90,6000);drawMap(true)}
 $('fit').onclick=()=>{view.x=0;view.z=-172;view.span=round(3840*max(1.19,$('map').clientWidth/$('map').clientHeight));drawMap(true)}
 $('plus').onclick=()=>zoom(.68);$('minus').onclick=()=>zoom(1.48)
 for(let k of ['map','view']){
  const c=$(k)
  c.onpointerdown=e=>{drag={x:e.clientX,y:e.clientY,d:0};c.setPointerCapture(e.pointerId)}
  c.onpointermove=e=>{
   if(!drag)return
   const dx=e.clientX-drag.x,dy=e.clientY-drag.y;drag.d+=abs(dx)+abs(dy);drag.x=e.clientX;drag.y=e.clientY
   if(k==='map'){view.x-=dx*mapRatio;view.z-=dy*mapRatio;drawMap(true)}
   else{if(ride)ride.pan=clamp(ride.pan+dx*.006,-pi,pi);else p.t+=dx*.005;p.pitch=clamp(p.pitch-dy*.0045,-1.55,1.47)}
  }
  c.onpointerup=e=>{
   if(k==='map'&&drag&&drag.d<5){
    const r=c.getBoundingClientRect(),x=view.x+(e.clientX-r.left-r.width/2)*mapRatio,z=view.z+(e.clientY-r.top-r.height/2)*mapRatio
    if(abs(x)<2249&&z> -2053&&z<1713)go(x,z+8,-pi/2,-1.29)
   }
   drag=null
  }
  c.onpointercancel=()=>drag=null
  c.onwheel=e=>{e.preventDefault();if(k==='map')zoom(e.deltaY>0?1.2:.82);else if(!ride)p.zoom=clamp(p.zoom+e.deltaY*.012,0,14)}
 }
 window.onkeydown=e=>{
  if(e.code==='Escape'){menu(!paused);return}
  if(e.target.tagName==='INPUT'||e.target.tagName==='SELECT')return
  if(e.code==='KeyP'){if(!e.repeat)menu(!paused);return}
  if(paused)return
  if(e.code==='Space'||e.code.startsWith('Arrow'))e.preventDefault()
  if(e.repeat)return
  keys[e.code]=true
  if(ride&&['KeyQ','KeyD','KeyW'].includes(e.code))ride.pan=e.code==='KeyQ'?-1.42:e.code==='KeyD'?1.42:0
  if(e.code==='KeyR'&&ride)$('fast').selectedIndex=($('fast').selectedIndex+1)%3
  if(e.code==='KeyE')interact()
  if(e.code==='KeyN'){time=time===4?0:4;climate()}
  if(e.code==='KeyT')$('light').click()
  if(e.code==='KeyM')mini=!mini
  if(e.code==='KeyF')transport('fly')
  if(e.code==='KeyB')transport('bike')
  if(e.code==='KeyK')transport('kart')
  if(e.code==='KeyV'&&!ride)p.zoom=p.zoom?0:4.25
  if(e.code==='Space'&&!ride&&mode!=='fly'&&mode!=='kart'&&p.hop<2){p.vy=p.hop?6.76:7.94;p.grounded=false;p.hop++}
  hud()
 }
 window.onkeyup=e=>keys[e.code]=false;window.onblur=keyReset
 let h=location.hash.slice(1),i=({main:0,lion:1,gates:2,library:3,hub:4,stadium:6,jordan:7,town:9,above:11})[h]||0
 teleport(...locs[i].slice(1))
 if(h==='blue-loop')startRide(4)
 if(h==='night'){time=4;climate()}
 if(h==='map')menu(true)
}

