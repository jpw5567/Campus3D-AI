"""Build the natural daylight preview without changing any Penn State source file."""
from pathlib import Path
from base64 import b64encode
import gzip, hashlib, json

here = Path(__file__).resolve().parent
src = here.parents[1]/'Source'
destination = here.parent if here.name == 'Source' else here
read = lambda p: p.read_text(encoding='utf-8-sig')
asset = lambda f: read(src / f)
local = lambda f: read(here / f)

def change(text, old, new):
    if old not in text:
        raise ValueError('Campus source changed near '+old[:70])
    return text.replace(old, new, 1)

def splice(text, start, end, replacement):
    a = text.index(start)
    return text[:a] + replacement + text[text.index(end, a):]

site=json.loads(asset('campus.json'))
# The detailed Davey model supplies both halves of the high covered link.
# Trim the shared spur out of Osmond's ground-floor collider and outer shell.
import math
for b in site['b']:
    if b[-1]!=1072: continue
    ring=b[2][0]
    c,s=math.cos(-.7745),math.sin(-.7745)
    uv=[((a-181.87576651)*c+(z+22.51671906)*s,(z+22.51671906)*c-(a-181.87576651)*s) for a,z in zip(ring[::2],ring[1::2])]
    keep=[abs(x-27.34)>.14 or not 5.5<y<16.5 for x,y in uv]
    assert keep.count(False)==2, 'Recheck Osmond bridge seam against OPP'
    b[2][0]=[v for j,v in enumerate(ring) if keep[j//2]]
survey=json.dumps(site,ensure_ascii=False,separators=(',',':'))[:-1]
del site
import mall
additions=mall.load()
survey+=',"additions":'+json.dumps(additions,separators=(',',':'))
# A low return in the areaway had been interpolated into the walks above it.
# Put the survey-grade walk back, then cut the lower surfaces explicitly.
survey+=',"upperWalk":'+json.dumps([[171,144,2.12],[162,144,2.18],[171,153,2.12],[180,144,1.89],
   [180,153,2.01],[189,153,1.67],[189,144,1.93],[180,162,2.0],[189,162,1.71],[171,162,2.0],[162,153,2.14]])
for name, file in (('lower',src/'lower.json'),('paint',src/'paint.json'),('court',here/'court.json'),('clay',here/'geometry.json')):
    survey += ',"'+name+'":'+read(file)
lighting=here/'occlusion.json'
mesh=here/'schwab.json'
survey+=',"schwab":'+read(mesh)
cg=here/'carnegie.json'
survey+=',"carnegie":'+read(cg)
if (here/'carnegie-ao.json').exists():
    occ=json.loads(local('carnegie-ao.json'))
    if occ['hash']==hashlib.sha256(cg.read_bytes()).hexdigest():
        survey+=',"caAo":"'+occ['levels']+'"'
survey+=',"schHedges":'+local('hedges.json')
survey+=',"sideRails":'+local('return-rails.json')
if (here/'bench.json').exists():survey+=',"bench":'+local('bench.json')
if (here/'schwab-ao.json').exists():
    occ=json.loads(local('schwab-ao.json'))
    if occ['hash']==hashlib.sha256(mesh.read_bytes()).hexdigest():
        survey+=',"schAo":"'+occ['levels']+'"'
if lighting.exists():
    data=json.loads(read(lighting))
    if data['hash']==hashlib.sha256((here/'geometry.json').read_bytes()).hexdigest():
        survey+=',"visibility":"'+data['levels']+'"'
    else: print('Lighting skipped. Run Blender with bounce.py after editing.')
payload = b64encode(gzip.compress((survey+'}').encode(),compresslevel=5,mtime=0)).decode()
names='engine streets westgate oldmain lion stadium buildings library campus sky motion atlas play'.split()
js = {k:asset(k+'.js') for k in names}
js['engine']=change(js['engine'],'const dem=data.dem,baseY=356','''const dem=data.dem,baseY=356
for(const [x,z,h] of data.upperWalk)dem[(z+2070)/9][(x+2268)/9]=356.3270807222+h-.143''')
js['engine']=change(js['engine'],'antialias:false','antialias:true')
js['engine']=change(js['engine'],'type=T.PCFShadowMap','type=T.PCFSoftShadowMap')
js['engine']=change(js['engine'],'1230/innerWidth,870/innerHeight','1680/innerWidth,1110/innerHeight')
js['engine']=change(js['engine'],'1536,1536','2048,2048')
js['engine']=change(js['engine'],'left:-75,right:75,top:75,bottom:-75,near:2,far:430','left:-46,right:46,top:46,bottom:-46,near:83,far:263')
js['engine']=change(js['engine'],'bias=-.00038;sun.shadow.normalBias=.043','bias=-.00014;sun.shadow.normalBias=.027')
js['engine']=change(js['engine'],'function makeMesh(b){',"""function makeMesh(b){
 if(b.section==='Ground'||b.section==='Pavement')clipCourt(b)
 if(!b.ix.length)return""")
js['motion']=change(js['motion'],'moveAxis(p.x+x*t,p.z);moveAxis(p.x,p.z+z*t)','if(!walkCourt(x*t,z*t)){moveAxis(p.x+x*t,p.z);moveAxis(p.x,p.z+z*t)}')
js['buildings']=change(js['buildings'],'terrain(211.84,199.56)+.104','oldBase-.2195705')
js['motion']=change(js['motion'],'p.y=base;p.vy=0;p.grounded=true','p.y=base;p.vy=0;if(!p.grounded)landOnBar();p.grounded=true')
js['buildings']=change(js['buildings'],'function collision(x,z,y,r=.34,bottom=1.72){',"""function collision(x,z,y,r=.34,bottom=1.72){
 if(abs(x-oldX)<60&&abs(z-oldZ)<60){
  const bar=barAt(...relative(x,z,oldX,oldZ,oldA),r>.7?r+.035:.16)
  if(bar&&y+.15<oldBase+bar.h)return bar
 }""")
js['oldmain']=local('court.js')+'\n'+local('clay.js')+'\nfunction oldMainFlags'+js['oldmain'].split('function oldMainFlags',1)[1]
# The replacement armillary is built in the same frame as the facade.
# The stone drum now has a round collider.
js['oldmain']=splice(js['oldmain'],'function oldMainSphere()', 'function oldMainBell()', '''function oldMainSphere(){
 const ring=[]
 for(let i=0;i<32;i++){
  const [x,,z]=world(.558*cos(i*pi/16),0,.558*sin(i*pi/16))
  ring.push(x,z)
 }
 solid([ring],oy-.35,oy+3.35,'Armillary sphere')
}
''')
js['buildings']=change(js['buildings'],'oldMainSphere()',"""section='Armillary sphere';oldMainSphere();flush();section='Old Main'""")
js['motion']=change(js['motion'],'let d=hypot(a.x-p.x,a.z-p.z)','if(a.level!==undefined&&abs(a.level-p.y)>1.22)continue\n  let d=hypot(a.x-p.x,a.z-p.z)')
js['motion']=change(js['motion'],'roomExit=[p.x,p.z,a.t,0]','roomExit=[p.x,p.z,a.t,0];roomExit.feet=p.y')
js['motion']=change(js['motion'],'teleport(...roomExit);return','teleport(...roomExit);p.y=oldFloor(p.x,p.z,roomExit.feet);return')
js['buildings']=splice(js['buildings'],'  if(b>=15.55','\n }\n if(abs(x-339.5','''  const floorHeight=a>=36&&a<37.42&&abs(b-7.031)<1.035&&feet<oldBase+.5?-.923:courtHeight(a,b)
  if(Number.isFinite(floorHeight))h=oldBase+floorHeight
  const bar=barAt(a,b)
  if(bar)h=max(h,oldBase+bar.h)''')
# Old Main has a single clay material. Reserve the campus lighting presets
# for the surroundings, with a warm key and cool sky as the default.
js['sky']=change(js['sky'],"'Twilight','Night']","'Twilight','Night','Dark']")
js['sky']=change(js['sky'],"-.31,.77,-.5]]","-.31,.77,-.5],['061226','243651','a2c7ff','859fca',.48,.34,-.31,.77,-.5]]")
js['sky']=change(js['sky'],'time===4?.072','time>=4?.072')
js['sky']=change(js['sky'],'emissive.setHex(night?0x282323','emissive.setHex(time===5?0x010307:night?0x282323')
js['sky']=change(js['sky'],'mat.light.emissiveIntensity=night?','mat.light.emissiveIntensity=time===5?1.65:night?')
js['atlas']=change(js['atlas'],'time=time===4?0:4','time=time===4?5:time===5?0:4')
js['sky']=change(js['sky'],"'3e8ccc','d3e7ed','fff4d6','fffefa',1.38,1.94, .52,.89,-.23",
                 "'5a91bb','dce6ed','fffaee','edf5ff',1.15,2.42, .098,1.08,1.104")
js['sky']=change(js['sky'],"if(mesh.name!=='Old Main')continue","if(mesh.name!=='Old Main'||mesh.userData.kind==='clay')continue")
js['sky']=change(js['sky'],'const a=camera.position', '''const pos=camera.position
 const a=(!room&&hypot(pos.x-oldX,pos.z-oldZ)<145)?modelLight:pos''')
js['sky']=change(js['sky'],'sky.position.copy(a)','sky.position.copy(pos)')
js['sky']=change(js['sky'],'particles.position.set(a.x,a.y-6,a.z)','particles.position.set(pos.x,pos.y-6,pos.z)')
js['atlas']=change(js['atlas'],'mini=true','mini=false')
js['atlas']=change(js['atlas'],'else{if(ride)ride.pan=', 'else if(activeShot>=7)orbitDetails(dx,dy);else{if(ride)ride.pan=')
js['atlas']=change(js['atlas'],'else if(!ride)p.zoom=clamp','else if(activeShot>=7)adjustDetail(e.deltaY);else if(!ride)p.zoom=clamp')
js['atlas']=splice(js['atlas'],' const hints=ride?', ' let nearest=', ' updateHints()\n')
js['atlas']=change(js['atlas'],' if(paused)return\n  if(e.code', ''' if(paused)return
  if(!e.repeat&&e.code==='KeyH'){$('hud').hidden=!$('hud').hidden;return}
  if(!e.repeat&&/^Digit[0123456789]$/.test(e.code)){if(e.code==='Digit1')lawnAngle=0;shot(Number(e.code.slice(-1))||10);return}
  if(e.code''')
js['motion']=change(js['motion'],' leaveRide();room=null;',' clearShot();extraEye=0;leaveRide();room=null;')
js['motion']=change(js['motion'],'function transport(next){','function transport(next){\n clearShot()')
js['motion']=change(js['motion'],' const fast=keys.ShiftLeft',' if((u||v||keys.Space||keys.ControlLeft||keys.ControlRight)&&activeShot)clearShot(true)\n const fast=keys.ShiftLeft')
js['motion']=change(js['motion'],' const head=p.y+',''' if(!activeShot){
  extraEye*=Math.exp(-dt*3.1)
  if(abs(camera.fov-67)>.01){camera.fov=mix(camera.fov,67,1-Math.exp(-dt*5));camera.updateProjectionMatrix()}
 }
 const head=p.y+extraEye+''')
js['motion']=change(js['motion'],'m.visible=d<(v+s.radius)**2',"""m.visible=d<(v+s.radius)**2
  if(m.name==='Armillary sphere'&&d>165*165)m.visible=false""")
js['campus']=change(js['campus'],' for(let [x,z,r] of data.shrubs){',""" for(let [x,z,r] of data.shrubs){
  if(mallInterior(x,z))continue\n  const [cu,cv]=relative(x,z,oldX,oldZ,oldA)
  if(abs(cu)<23&&cv>29.8&&cv<49)continue
  const [sa,sb]=inSch(x,z)
  if(abs(sa)<19.5&&abs(sb)<29.2)continue""")
js['campus']=change(js['campus'],'  frame(x,y,z,j)','  frame(x,y,z,j)\n  if(mallInterior(x,z)||(x===1&&z===61.3)||(x===-15.7&&z===46.5)||studyTree(x,z,h,R,t,u,conifer))continue')
js['campus']=change(js['campus']," flush();lod=1;section='Planting beds'"," flush();studyMeadow();lod=1;section='Planting beds'")
js['sky']=change(js['sky']," $('weather').textContent=$('weatherSelect').value=weatherNames[weather]"," $('weather').textContent=$('weatherSelect').value=weatherNames[weather]\n syncLookLighting()")
js['play']=change(js['play'],'textureBank();skyInit();','textureBank();studyMaterials();skyInit();installRenderSky();')
js['play']='\n'.join(local(f+'.js') for f in ['materials','finishes','vegetation','render-sky','render-ui','looks'])+'\n'+local('walk.js')+'\n'+js['play']
js['play']=change(js['play'],'nightInit();climate();initGame()','nightInit();climate();initGame();initShots();initLookUI();syncLookUI()')
js['play']=change(js['play'],'window.explore={capture,','window.explore={barAt,railPaths,courtHeight,walkCourt,relative,applyLook,toggleOcclusion,setVantage,get timeIndex(){return time},get lookIndex(){return lookIndex},get occlusionOn(){return occlusionOn},setTime(t){time=t;climate()},shot,toSite,oldBase,oldA,oldX,oldZ,capture,')
html=asset('play.html').replace('/*theme*/',asset('style.css')+'\n'+local('walk.css')+'\n'+local('render-ui.css'))
html=change(html,'RetroCart • University Park','Old Main · Armillary court | RetroCart')
html=change(html,'<div id="hud">','''<div id="hud">
<div id="comparison"><span class="single">Old Main</span></div>
<div id="shotbar" role="group" aria-label="Old Main viewpoints"></div>''')
html=change(html,'Explore　☰','Campus')
html=change(html,'PENNSYLVANIA　　 /　　 MAP 02','PENN STATE　　 /　　 ARCHITECTURE')
html=change(html,'<h1>University Park</h1><p id="message">','<h1>Old Main</h1><p id="message">')
html=change(html,'href="Notes.md"','href="../Notes.md"')
js['buildings']=change(js['buildings'],'if(id===318||','if([909,1103,1137,825,988,1113,1172,1203,555,186,556,639,1042,456,620].includes(id)||id===984||id===319||id===318||')
js['atlas']=change(js['atlas']," for(let [n,...loc]of locs)if("," if('schwab auditorium'.includes(term))button('places','Schwab Auditorium','Steps ↗',()=>{menu(false);schView(0)})\n for(let [n,...loc]of locs)if(")
js['buildings']=splice(js['buildings']," section='HUB • south patio'",' frame();flush()', '')
js['buildings']=splice(js['buildings'],' if(abs(x-339.5)<19',' return libraryFloor','')
js['library']=''
js['buildings']=change(js['buildings'],' libraryPortico()','')
js['buildings']=change(js['buildings'],'return libraryFloor(x,z,h)','return mallFloor(x,z,caFloor(x,z,schFloor(x,z,h),feet),feet)')
js['buildings']=change(js['buildings'],' const a=walls.get(floor(x/24)',""" if(abs(x-caX)<42&&abs(z-caZ)<42){
   const bar=caBar(...inCa(x,z),r>.7?r+.04:.141)
   if(bar&&y+.15<oldBase+bar.h&&y>oldBase+bar.h-2)return bar
 }
 const a=walls.get(floor(x/24)""")
js['buildings']=change(js['buildings'],' const a=walls.get(floor(x/24)',""" if(abs(x-schX)<35&&abs(z-schZ)<35){
   const bar=onSchRail(...inSch(x,z),r>.7?r+.04:.147)
   if(bar&&y+.15<oldBase+bar.h)return bar
 }
 const a=walls.get(floor(x/24)""")
js['motion']=change(js['motion'],'if(!walkCourt','if(!schMove(x*t,z*t)&&!walkCourt')
js['buildings']=change(js['buildings'],' const a=walls.get(floor(x/24)',' const block=mallBlock(x,z,y,r);if(block)return block\n const a=walls.get(floor(x/24)')
js['oldmain']=local('mall.js')+'\n'+local('carnegie.js')+'\n'+local('returns.js')+'\n'+local('grounds.js')+'\n'+local('schwab.js')+'\n'+js['oldmain']
js['play']=change(js['play'],'studyMaterials();skyInit();','studyMaterials();groundMaterials();skyInit();')
js['play']=change(js['play'],'applyMaterials(bank)','applyMaterials(bank);updatePaving()')
js['motion']=change(js['motion'],'if(!schMove(x*t,z*t)&&!walkCourt','if(!caMove(x*t,z*t)&&!returnMove(x*t,z*t)&&!schMove(x*t,z*t)&&!walkCourt')
js['streets']=change(js['streets'],"brickway:[.106,'c68d76','brick']","brickway:[.106,'ffffff','mallBrick']")
js['streets']=change(js['streets'],"for(const r of data.s[k]||[])pave(r,...style[k])","for(const [i,r] of (data.s[k]||[]).entries())if(k==='brickway'&&[162,164,165].includes(i))pave(r,.106,'ffffff','pollockBrick');else pave(r,...style[k])")
js['streets']=change(js['streets'],'m.uv.push(q.x/scale,-q.y/scale)',"if(k==='pollockBrick'){const [x,z]=bo.local(q.x,q.y);m.uv.push(x/scale,-z/scale)}else m.uv.push(q.x/scale,-q.y/scale)")
js['streets']=change(js['streets'],"bed:[.055,'866a53','grit']","bed:[.055,'ffffff','mulchBed']")
js['streets']=change(js['streets'],"path:[.103,'d8ceba','concrete']","path:[.103,'f7f5f0','mallPaver']")
js['streets']=change(js['streets'],"lot:[.058,'797e81','asphalt']","lot:[.058,'96989c','asphalt']")
js['sky']=change(js['sky'],'?modelLight:pos','?(scActive>=0||!activeShot&&hypot(pos.x-schX,pos.z-schZ)<49?schLight:modelLight):pos')
js['sky']=change(js['sky'],'const a=(!room&&hypot(pos.x-oldX','const a=(!room&&(scActive>=9||hypot(pos.x-caX,pos.z-caZ)<47))?caLamp:(!room&&hypot(pos.x-oldX')
js['atlas']=change(js['atlas']," if('schwab auditorium'.includes(term))"," if('carnegie building'.includes(term))button('places','Carnegie Building','Steps ↗',()=>{menu(false);schView(9)})\n if('schwab auditorium'.includes(term))")
js['sky']=change(js['sky'],'const a=(!room&&(scActive>=9','const mallTarget=newLight(pos);const a=mallTarget?mallTarget:(!room&&(scActive>=9')
js['motion']=change(js['motion'],'if(!caMove','if(!mallMove(x*t,z*t)&&!caMove')
js['motion']=change(js['motion'],'function interact(){','function interact(){\n if(boToggle())return')
js['motion']=change(js['motion'],'function step(dt){','function step(dt){\n boTick(dt)')
js['atlas']=change(js['atlas']," if('schwab auditorium'.includes(term))"," for(const [i,m] of additions.entries())if(m.label.toLowerCase().includes(term))button('places',m.label,'Steps ↗',()=>{menu(false);schView(18+i*9)})\n if('schwab auditorium'.includes(term))")
js['play']=local('tour.js')+'\n'+js['play']
js['play']=change(js['play'],'landmarks();furniture();','landmarks();buildSchwab();furniture();')
js['play']=change(js['play'],'function syncLookLighting(){','function syncLookLighting(){\n schClimate()')
js['play']=change(js['play'],'occlusionOn=!occlusionOn;', 'occlusionOn=!occlusionOn;for(const m of Object.values(schMat))m.applyAO?.();')
js['play']=change(js['play'],'window.explore={','window.explore={additions,boDoor,mallRail,caWorld,inCa,caBar,caFloor,schView,schWorld,inSch,schBins,schRails,schFloor,onSchRail,schPoles,')
html=html.replace('Old Main · Armillary court','University Park · Library Walk').replace('<h1>Old Main</h1>','<h1>University Park</h1>')
html=html.replace('</style>',"""#shotbar button[hidden]{display:none!important}
#shotbar button.swap{color:#fce2a4;background:#51637250;padding-left:12px}
@media(max-width:1100px){#shotbar button{font-size:12px;padding:6px 8px}#shotbar b{display:none}}
@media(max-width:760px){#shotbar{white-space:normal;width:min(96%,490px);justify-content:center;flex-wrap:wrap;border-radius:18px}#shotbar button{padding:5px 7px}}
@media(max-width:964px){#comparison{top:61px}}
</style>""")
code='<script>/*\n'+asset('LICENSE')+'\n*/\n'+asset('three.min.js')+'</script>\n<script>\n(async()=>{\n'
code+='\n'.join('\n// '+name+'\n'+js[name] for name in names)+'\n})().catch(fail)\n</script>'
html=html.replace('University Park · Library Walk | RetroCart','Campus3D-AI · Penn State University Park')
html=html.replace('href="../Notes.md"', 'href="https://github.com/jpw5567/Campus3D-AI/blob/main/Penn-State-University-Park/Notes.md"')
out=destination/'Walk.html' 
out.write_text(html.replace('DATA_HERE',payload).replace('<!--SCRIPTS-->',code),encoding='utf-8')
print(out,round(out.stat().st_size/1048576,2),'MiB')
