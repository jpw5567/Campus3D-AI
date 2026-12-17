const stage=async(t,k)=>{$('message').textContent=t;$('progress').style.width=k+'%';await new Promise(r=>setTimeout(r,19))}
await stage('Reading the University Park survey…',6)

await stage('Mixing materials…',12)
textureBank();skyInit();resize();land()
await stage('Joining roads, sidewalks and crossings…',22)
for(const k of Object.keys(style))groundLayer(k)
paintRoads();overpasses()
await stage('Building University Park and downtown State College…',50)
prepFronts();data.b.forEach(makeBlock);frame();flush()
await stage('Raising the Old Main tower…',66)
landmarks();furniture();furnishRooms()
await stage('Planting trees along the Mall…',79)
plantTrees()
await stage('Preparing the Blue Loop…',92)
nightInit();climate();initGame()
$('load').hidden=true
function capture(j){
 time=j===12?4:0;weather=j===13?3:j===14?5:0;climate()
 teleport(...locs[j<12?j:0].slice(1))
 if(j===15)startRide(4)
 if(j===16){let a=doors.find(v=>v.kind==='hall');teleport(a.x,a.z);interact()}
 hud()
}
window.explore={capture,westWalk,locs,bridges,doors,groundAt,rideTick,interact,transport,leaveRide,menu,data,meshes,mat,p,camera,scene,sun,terrain,doors,collision,deckHeight,oldFloor,renderer,addresses,climate,draw,teleport,step,startRide,get ride(){return ride},get mode(){return mode},get room(){return room},keys,stop:/^#(check|blender)$/.test(location.hash)}
let last=performance.now(),stats=0
function tick(now){
 const dt=clamp((now-last)/1000,.001,.075);last=now
 if(!explore.stop&&!paused){
  step(dt);draw(dt)
  if((stats+=dt)>.153){hud();stats=0}
 }
 requestAnimationFrame(tick)
}
if(!explore.stop){hud();draw(.01);requestAnimationFrame(tick)}
