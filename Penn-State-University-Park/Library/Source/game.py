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
# These saved grid edits only affect 9 m nodes crossed by new walks.
for j,i,h in json.loads(local('grades.json')):site['dem'][j][i]=h
# Suppress only old duplicates after matching their outlines to the detailed paving.
site['s']['path']=[r for i,r in enumerate(site['s']['path']) if i not in (673,674,1251,1252,1253,1254,1516,1637)]
del site['edges'][877]
del site['s']['pad'][375]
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
# The generic map includes a raised outline and shrub across West Pattee.
# The detailed replacement contains its own paving, planter and low walls.
site['edges']=[r for r in site['edges'] if r[:4]!=[-108.73,51.82,-103.03,57.66]]
site['shrubs']=[r for r in site['shrubs'] if r!=[-107.82,54.12,1.5]]
# The Curtin Road walk supplies these trees in its own local coordinates.
path_trees={(188,-606.3),(193.6,-615.3),(200.1,-610.2),(201.1,-597.6),(193.9,-601.5)}
site["trees"]=[r for r in site["trees"] if tuple(r[:2]) not in path_trees]
# Use the six survey trees represented by the more detailed Berkey group.
def berkey_tree(row):
    x,z=row[0]-229.300653,row[1]+630.309011
    a=2.198592654
    u,v=math.cos(a)*x+math.sin(a)*z,math.cos(a)*z-math.sin(a)*x
    return any(math.hypot(u-i,v-j)<.085 for i,j in [(-8.01,-4.07),(8.23,-4),(16.67,-3.94),(25.24,-4.23),(32.9,4.29),(34.28,-4.37)])
site["trees"]=[r for r in site["trees"] if not berkey_tree(r)]
survey=json.dumps(site,ensure_ascii=False,separators=(',',':'))[:-1]
del site
import mall
additions=mall.load()
import placements
survey+=',"outdoor":'+json.dumps(placements.in_game(additions),separators=(',',':'))
import interiors,library
rooms=interiors.load()
import hub_shell,creamery_shell
from room_lightfield import prepare
survey+=',"creamStudy":'+json.dumps(prepare(creamery_shell.make()),separators=(',',':'))
survey+=',"hubShell":'+json.dumps(prepare(hub_shell.make()),separators=(',',':'))
import study_east
rooms['eastDouble']=prepare(study_east.make())
import study_cafe
rooms['paterno']=prepare(study_cafe.make())
import study_garden
rooms['garden']=prepare(study_garden.make())

from reading_room import hall
rooms['reading']=hall()
west=here.parent/'WestPattee'
rooms['west']=json.loads(read(west/'room.json'))
next(a for a in additions if a['name']=='library')['west']=library.WEST_DOOR

# Interior clearances in metres. Each rectangle is [x0,x1,z0,z1,underside]
# with an optional sixth value for deck top. Never span a stairwell cutout.
def add_interior_ceilings(key,g):
    if g.get('ceilings'):
        for row in g['ceilings']:
            assert len(row) in (5,6) and row[0]<row[1] and row[2]<row[3] and (len(row)==5 or row[4]<=row[5]),(key,row)
        return
    caps=[]
    def slab(x,z,w,d,under,top=None):
        raw=[x-w*.5,x+w*.5,z-d*.5,z+d*.5,under]
        if top is not None:raw.append(top)
        caps.append([round(v,5)for v in raw])
    for x,z,y,w,d,h,col,*rotation in g['boxes']:
        lo,hi=y-h*.5,y+h*.5
        if rotation and rotation[0]:continue
        if key=='reading':
            # Floor slabs and suspended ceilings in the three-level Pattee
            # study. Keep both stair wells open by following the actual boxes.
            if abs(y+4.93)<.0001 and col=='e8e5da':
                slab(x,z,w,d,lo,-4.68)
            elif w*d>1.8 and col in ('f2e9d7','ede8dc','dbc48e'):
                slab(x,z,w,d,lo,0 if lo<0 else hi)
            elif abs(y+.07)<.001 and abs(h-.14)<.001 and w*d>8:
                slab(x,z,w,d,lo,0)
            elif abs(y+4.75)<.001 and abs(h-.14)<.001 and w*d>8:
                slab(x,z,w,d,lo,-4.68)
            elif -0.7<lo<-.30 and w*d>5 and h<=.42:
                slab(x,z,w,d,lo,0)
            elif (lo>=1.90 or -2.74<=lo<=-0.75 or -6.47<=lo<=-5.0) and w*d>.09 and h<1.1:
                # Signs, lighting and door headers cannot overhang a stair run.
                if x<5.5 or x>12:slab(x,z,w,d,lo,hi)
        elif key=='west':
            # The open stair treads and their nosings are supports, not a
            # second ceiling just above a visitor's shoes.
            if abs(z+5.4)<.002 and 0<x<7.50 and hi<3.75 and w<.33:continue
            if lo>1.91 and h<1 and w*d>.045:
                slab(x,z,w,d,lo,3.74 if col in ('475765','cec7ba') and 3.45<lo<3.74 else hi)
        elif key in ('eastDouble','garden','paterno','stacks'):
            if lo>=1.90 and w*d>=.021:slab(x,z,w,d,lo,hi)
    # Flat overhead light fittings. No collision on thin wires or cords.
    for x,z,y,X,Z,Y,r,col,*extra in g.get('rods',[]):
        if x!=X or z!=Z or r<.045 or abs(Y-y)>.25:continue
        lo=min(y,Y)
        if key in ('garden','eastDouble','paterno','west') and lo>1.9:
            slab(x,z,2*r,2*r,lo,max(y,Y))
        elif key=='reading' and ((x<5.5 and -1.21<lo<-.85) or (5.8<x<6.1 and abs(z)<.35 and lo>=2.34)):
            slab(x,z,2*r,2*r,lo,max(y,Y))
    if key=='reading':
        slab(0,0,2*g['halfWidth'],2*g['halfLength'],5.89)
        for z in g['fixed']['piers']:slab(0,z,11,1.06,4.9905)
    # Group equal surfaces and prune duplicates hidden in a larger coplanar slab.
    unique=[]
    for row in sorted(caps,key=lambda s:(s[4],-(s[1]-s[0])*(s[3]-s[2]))):
        a,b,c,d,y,t=row if len(row)==6 else [*row,row[4]]
        if any(cut[0]<=a and cut[1]>=b and cut[2]<=c and cut[3]>=d and cut[4]<=y and cut[-1]>=t for cut in unique):continue
        unique.append(row)
    if unique:g['ceilings']=unique
for _key,_g in rooms.items():
    add_interior_ceilings(_key,_g)
survey+=',"rooms":'+json.dumps(rooms,separators=(',',':'))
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
foyer=json.loads(local('foyer.json'))
from FloorSections import make as floor_sections
foyer['maps']=floor_sections(foyer)
foyer['paintings']={f.stem:'data:image/jpeg;base64,'+b64encode(f.read_bytes()).decode() for f in sorted((here/'Fresco').glob('*.jpg'))}
survey+=',"foyer":'+json.dumps(foyer,ensure_ascii=False,separators=(',',':'))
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
  const bar=barAt(...relative(x,z,oldX,oldZ,oldA),r>.7?r+.035:.16,y)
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
  const bar=barAt(a,b,.16,feet)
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
  if(!room?.space?.study&&!room?.space?.pattee&&abs(camera.fov-67)>.01){camera.fov=mix(camera.fov,67,1-Math.exp(-dt*5));camera.updateProjectionMatrix()}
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
js['buildings']=change(js['buildings'],'if(id===318||','if([445,183,1138,909,1103,1137,825,988,1113,1172,1203,555,186,556,639,1042,456,620,1147,781].includes(id)||id===984||id===319||id===318||')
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
js['oldmain']=local('outdoor.js')+'\n'+local('mall.js')+'\n'+local('carnegie.js')+'\n'+local('returns.js')+'\n'+local('grounds.js')+'\n'+local('schwab.js')+'\n'+js['oldmain']
js['play']=change(js['play'],'studyMaterials();skyInit();','studyMaterials();groundMaterials();skyInit();')
js['play']=change(js['play'],'applyMaterials(bank)','applyMaterials(bank);updatePaving()')
js['motion']=change(js['motion'],'if(!schMove(x*t,z*t)&&!walkCourt','if(!caMove(x*t,z*t)&&!returnMove(x*t,z*t)&&!schMove(x*t,z*t)&&!walkCourt')
js['streets']=local('well.js')+'\n'+change(js['streets'],'  for(const [u,w]of [[x,z],[x,z+9]',"  if(x>=-54&&x<=-27&&z>=324&&z<=360){trimWell(b,x,z,v);continue}\n  for(const [u,w]of [[x,z],[x,z+9]")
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
js['play']=change(js['play'],'landmarks();furniture();','landmarks();buildSchwab();sharedOutside();furniture();')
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
west_code=local('w003.js')
if 'FIELD_BYTES' in west_code:west_code=west_code.replace('FIELD_BYTES',b64encode((west/'light.gz').read_bytes()).decode())
js['oldmain']='\n'.join(local(name+'.js') for name in ('desk','lounge','room_light','reading'))+'\n'+west_code+'\n'+local('room_studies.js')+'\n'+local('public.js')+'\n'+local('hub_world.js')+'\n'+local('cream_world.js').replace('BREWER_BADGE_PNG',b64encode((here/'public-seal.png').read_bytes()).decode())+'\n'+js['oldmain']
js['motion']=change(js['motion']," const idx=['hall'", " if(a.view){publicView(a.view,a);return}\n const idx=['hall'")
js['motion']=change(js['motion'],'function groundAt(x,z,y){','function groundAt(x,z,y){\n if(room?.space)return publicSupport(room.space,x,z,y)')
js['motion']=change(js['motion'],'function moveAxis(x,z){','function moveAxis(x,z){\n if(room?.space)return publicStep(x,z)')
js['motion']=change(js['motion'],'const zoom=room?', 'const zoom=room?.space?0:room?')
js['motion']=change(js['motion'],' weatherTick(dt)',' if(room?.space){drawPublic();return}\n weatherTick(dt)')
js['motion']=change(js['motion'],'if(!mallMove(x*t,z*t)','if(room?.space||!mallMove(x*t,z*t)')
js['motion']=change(js['motion'],'if(room?.space||!mallMove(x*t,z*t)', 'if(readingTransition(x*t,z*t)||westCrossing(x*t,z*t))return; if(room?.space||!mallMove(x*t,z*t)')
js['play']=change(js['play'],'const inside=location.hash.slice(1)',"if(location.hash==='#west-terrace'){westTerrace();return} const inside=location.hash.slice(1)")
js['motion']=change(js['motion'],'p.y=oldFloor(p.x,p.z,roomExit.feet);return','p.y=oldFloor(p.x,p.z,roomExit.feet);hud();return')
js['atlas']=change(js['atlas'],"room?'Interior sketch　 /　 E to exit'", "room?.space?'Photo study  ·  E to exit':room?'Interior sketch　 /　 E to exit'")
js['play']=change(js['play'],'window.explore={additions','window.explore={publicView,additions')
html=html.replace('<div id="hud">','<div id="hud"><div id="roomViews" role="group" aria-label="Interior views" hidden></div>')
html=html.replace('</style>','''#roomViews:not([hidden]){display:flex;position:absolute;left:50%;transform:translateX(-50%);bottom:110px;gap:3px;background:#102838ec;color:white;pointer-events:auto;border-radius:24px;padding:4px;z-index:3;white-space:nowrap}
#roomViews button{cursor:pointer;border:0;border-radius:21px;font:600 14px system-ui;color:#fff;padding:8px 13px;background:none}
#roomViews button:hover,#roomViews button.here{background:#fff2d6;color:#162c40}
#hud.insideRoom #shotbar,#hud.insideRoom #comparison,#hud.insideRoom #guide{display:none!important}
#hud.insideRoom.inFoyer #guide:not([hidden]){display:block!important;bottom:119px;pointer-events:none}
#hud.insideRoom #roomViews{bottom:58px;width:max-content;max-width:95%;flex-wrap:wrap;justify-content:center}
#roomViews button.leap{background:#f6ca7c;color:#122b39;font-weight:750}
#hud.inFoyer #roomViews{max-width:min(94vw,920px);border-radius:17px;gap:1px;padding:3px}
#hud.inFoyer #roomViews button{font-size:13px;padding:6px 11px}
#hud.insideRoom.inFoyer #guide:not([hidden]){bottom:146px}
@media(max-width:800px){#hud.insideRoom.inFoyer #guide:not([hidden]){bottom:194px}}
@media(max-width:760px){#roomViews:not([hidden]){bottom:143px}#roomViews button{font-size:12px;padding:6px}}
</style>''')
js['buildings']=change(js['buildings']," let first=fronts[0]",""" let first=fronts[0]
 if((id===418&&data.rooms.eastDouble)||(id===1171&&data.rooms.garden)){
   housingEntry(id);return
 }""")
js['motion']=change(js['motion']," const head=p.y+extraEye+"," const head=room?.space?indoorEye(room.space,p.y+(room.space.study?1.576:1.71)):p.y+extraEye+")
js['motion']=change(js['motion'],'  p.vy-=t*19.7;p.y+=p.vy*t',"""  const top=room?.space?publicCeiling(room.space,p.x,p.z,p.y)-indoorBodyHeight:Infinity
  p.vy-=t*19.7;p.y+=p.vy*t
  if(p.y>top&&p.vy>0){p.y=top;p.vy=0}
""")

js['play']=change(js['play'],'climate();initGame();initShots();','climate();initGame();hcInstall();ccInstall();initShots();')
js['play']=change(js['play'],'window.explore={publicView','window.explore={cc,ccHere,ccWorld,ccXZ,ccCeil,ccWalkable,ccAim,hc,hcAim,hcXZ,hcWorld,hcInside,hcWalking,hcDeck,hcHead,hcCan,publicView')
js['play']=change(js['play'],'if(installSch())return', "if(Object.hasOwn(cc.g.views,location.hash.slice(1))){installSch();ccAim(location.hash.slice(1));return} if(Object.hasOwn(hc.g.views,location.hash.slice(1))){installSch();hcAim(location.hash.slice(1));return} if(installSch())return")
js['motion']=change(js['motion'],' if(room?.space)return publicSupport(room.space,x,z,y)',' if(room?.space)return publicSupport(room.space,x,z,y)\n if(ccHere(x,z,y))return cc.base+ccFoot(...ccXZ(x,z),y-cc.base)\n if(hc.ready&&mode===\'walk\'&&y<hc.base+14&&hcInside(x,z))return hc.base+hcDeck(...hcXZ(x,z),y-hc.base)')
js['motion']=change(js['motion'],'if(room?.space||!mallMove(x*t,z*t)','if(room?.space||!ccStep(x*t,z*t)&&!hcMove(x*t,z*t)&&!mallMove(x*t,z*t)')
js['motion']=change(js['motion'],'-indoorBodyHeight:Infinity','-indoorBodyHeight:ccHere(p.x,p.z,p.y)?ccHead()-indoorBodyHeight:hcWalking()?hc.base+hcHead(...hcXZ(p.x,p.z),p.y-hc.base)-indoorBodyHeight:Infinity')
js['motion']=change(js['motion'],'const zoom=room?.space?0:', 'const zoom=room?.space||ccHere(p.x,p.z,p.y)||hcWalking()?0:')
js['motion']=change(js['motion'],' const head=room?.space?', ' const head=ccHere(p.x,p.z,p.y)?min(ccHead()-.15,p.y+ccEye()):hcWalking()?min(hc.base+hcHead(...hcXZ(p.x,p.z),p.y-hc.base)-.155,p.y+(hc.hold&&hc.current==="hubShell"?1.383:1.66)):room?.space?')
js['motion']=change(js['motion'],'if((u||v||keys.Space||keys.ControlLeft||keys.ControlRight)&&activeShot)', 'if(u||v||keys.Space||keys.ControlLeft||keys.ControlRight)hc.hold=false; if((u||v||keys.Space||keys.ControlLeft||keys.ControlRight)&&activeShot)')
js['motion']=change(js['motion'],'if(!room?.space?.study&&!room?.space?.pattee&&abs(camera.fov-67)','if(!hc.hold&&!room?.space?.study&&!room?.space?.pattee&&abs(camera.fov-67)')
js['motion']=change(js['motion'],' weatherTick(dt)',' ccTick();if(hc.ready){hc.group.visible=hypot(p.x-hc.x,p.z-hc.z)<174;hc.shader.uniforms.dark.value=[0,.04,.13,.42,.81,1][time];hc.shader.uniforms.ao.value=occlusionOn?1:0} weatherTick(dt)')
js['buildings']=splice(js['buildings']," section='Berkey Creamery'"," section='Allen Street • Memorial Gateway'"," frame()\n")
js['buildings']=change(js['buildings'],'pt(a,b,top),tint,style,','pt(a,b,top),tint,id===819?"red":style,')
js['buildings']=change(js['buildings'],'if(id===464)base=hi+3.6','if(id===464)base=hi+3.6\n if(id===819)top=terrain(179.96-30*sin(-.7745),166.44+30*cos(-.7745))+.157+8.50694+15.936')
# HUB bookmarks now use the continuous campus. Keep the generic engine's
# room numbers stable, including the indices of the coffee shop and store.
js['campus']=change(js['campus']," for(const [j,type]of rooms.entries()){"," for(const [j,type]of rooms.entries()){\n  if(type==='commons')continue")
js['play']=change(js['play'],"scActive=['hub','food','gallery'].includes(spot)?63:90","scActive=90")
js['play']=change(js['play'],'if(installSch())return',"if(location.hash.startsWith('#inside-')&&Object.hasOwn(hubBookmarks,location.hash.slice(8))){installSch();hcAim(hubBookmarks[location.hash.slice(8)]);return} if(installSch())return")
# Keep the original geometry and AO ordering. Omit only removed faces from the drawing index.
js['oldmain']='\n'.join(local('foyer_'+part+'.js') for part in ('view','lower','wings','north','rear','bays','arcade','suite','south','groundwing','groundends','jump','support','court','level','upper','cellar','bstairs','bexit','rooftrim','roof','walk','map'))+'\n'+js['oldmain']
js['oldmain']=change(js['oldmain'],"if(label==='Portico • Columns')registerPortico(vertices,faces)","""if(/^(Roof •|Rear • Brick arch|Portico • Entablature|Portico • Upper tablet|Halls • Continuous cores|Access • Lanterns)/.test(label))addFloor(vertices,faces,omRoofs)
   if(label==='Portico • Columns')registerPortico(vertices,faces)""")
js['oldmain']=change(js['oldmain'],'function clipCourt(b){','function clipCourt(b){\n clipRect(b,-7.70,7.70,12.49,15.42,138,234,113,212)\n clipRect(b,-7.74,7.74,-20.50,15.35,100,265,55,254)\n clipRect(b,-25.52,25.52,-.16,15.04,100,265,55,254)\n clipRect(b,25.32,35.13,-7.5,18.82,100,265,55,254)\n clipRect(b,-35.13,-25.32,-7.5,18.82,100,265,55,254)\n clipRect(b,35.02,36.11,6.225,7.837,100,265,55,254)\n clipRect(b,-36.00,-28.89,18.72,21.34,100,265,55,254)\n for(const z of [-10.26,-7.1,-3.99,-.817,5.428,8.578,11.776])clipRect(b,-36.864,-35.04,z+4.01,z+5.71,100,265,55,254)\n for(const x of [-33.17,-30.15,-27.13])clipRect(b,x-.85,x+.85,-9.464,-7.4,100,265,55,254)')
js['oldmain']=change(js['oldmain'],'\n buildCourt()','\n buildCourt();omStart()')
js['oldmain']=change(js['oldmain'],'  const m=new T.Mesh(g,clay)',"""  const masked=new Set(data.foyer.remove[kind]||[])
  if(masked.size)g.setIndex(new T.BufferAttribute(g.index.array.filter(index=>!masked.has(Math.floor(index/3))),1))
  omRoofTrim(g,kind)
  const m=new T.Mesh(g,clay)""")
js['oldmain']=change(js['oldmain'],'function setPublicBar(){','function setPublicBar(){\n if(omNav())return')
js['buildings']=change(js['buildings'],'function collision(x,z,y,r=.34,bottom=1.72){',"""function collision(x,z,y,r=.34,bottom=1.72){
 if(!room&&mode==='walk'&&abs(x-oldX)<41&&abs(z-oldZ)<41){const a=omLocal(x,z,y);if(omZone(...a))return omBlock(...a)?{name:'Old Main'}:null}""")
js['buildings']=change(js['buildings'],";entrance(a,b,oldA,'Old Main','hall')","")
js['motion']=change(js['motion'],'if(room?.space||!ccStep(x*t,z*t)','if(room?.space||!omStep(x*t,z*t)&&!ccStep(x*t,z*t)')
js['motion']=change(js['motion'],'function groundAt(x,z,y){',"""function groundAt(x,z,y){
 if(!room&&mode==='walk'&&abs(x-oldX)<41&&abs(z-oldZ)<41){const a=omLocal(x,z,y);if(onOmRoof()){const s=omSkin(a[0],a[1]);if(isFinite(s))return oldBase+2.424+s}else if(omZone(...a))return oldBase+2.424+omFloor(...a)}""")
js['motion']=change(js['motion'],'const top=room?.space?', 'const top=omHere()?oldBase+2.424+omTop(...omLocal())-1.72:room?.space?')
js['motion']=change(js['motion'],'const zoom=room?.space||ccHere','const zoom=room?.space||omHere()||ccHere')
js['motion']=change(js['motion'],' const head=ccHere',' const head=omHere()?p.y+1.64+(om.lift||0):ccHere')
js['motion']=change(js['motion'],'if(!hc.hold&&!room?.space?.study','if(!om.inspect&&!hc.hold&&!room?.space?.study')
js['motion']=change(js['motion'],'hc.hold=false; if((u||v||keys.Space',"{hc.hold=false;om.inspect=false;om.lift=0;om.shot=''} if((u||v||keys.Space")
js['motion']=change(js['motion'],' clearShot();extraEye=0;leaveRide();room=null;', " om.air=null;om.roof=false;om.returnHere=null;om.lift=0;om.inspect=false;om.shot='';clearShot();extraEye=0;leaveRide();room=null;")
js['motion']=change(js['motion'],'function step(dt){','function step(dt){\n if(om.air){omLeapTick(dt);return}')
# The east exterior treads turn tightly. Limit each physics update to less
# than half a tread even at low frame rates or while running.
js['motion']=change(js['motion'],'dt*max(1,abs(p.speed))/.28', "dt*max(1,abs(p.speed))/(mode==='walk'&&!room&&abs(p.x-oldX)<54&&abs(p.z-oldZ)<54?.118:.28)")
js['atlas']=change(js['atlas'],"if(e.code==='Space'&&!ride&&mode!=='fly'", "if(e.code==='Space'&&!ride&&omJump())return\n  if(e.code==='Space'&&!ride&&mode!=='fly'")
js['motion']=change(js['motion']," if(a.view){publicView(a.view,a);return}", """ if(a.kind==='hall'&&a.name.startsWith('Old Main · ')){omAim('foyer');return}
 if(a.view){publicView(a.view,a);return}""")
js['motion']=change(js['motion'],'function draw(dt=.01){','function draw(dt=.01){\n omTick(dt);omMapUpdate()')
js['motion']=change(js['motion'],'function interact(){','function interact(){\n if(omInteract())return')
js['motion']=change(js['motion'],'function transport(next){','function transport(next){\n if(om.air||omHere()||onOmRoof()&&next!=="fly")return')
js['motion']=change(js['motion'],"if(before==='fly')landClear(mode==='kart'?1:.46)","if(before==='fly'&&!(mode==='walk'&&roofFromFlight()))landClear(mode==='kart'?1:.46)")
js['motion']=change(js['motion'],"p.x=clamp(p.x+x*dt,-2248,2248)","const rx0=p.x,rz0=p.z,rh0=p.y;p.x=clamp(p.x+x*dt,-2248,2248)")
js['motion']=change(js['motion'],"terrain(p.x,p.z)+.64,880)","terrain(p.x,p.z)+.64,880);roofFly(rx0,rz0,rh0)")

js['atlas']=change(js['atlas'],"$('guide').textContent=info","$('guide').textContent=info&&e?.name?.startsWith('Old Main · ')?'E   View foyer   ·   Shortcut':info;omHint()")
js['sky']=change(js['sky'],'particles.visible=!room&&weather>=2','particles.visible=!room&&omHere()!==1&&weather>=2')
js['play']=change(js['play'],' const set=ride?',""" const set=omHere()?[['WASD','Walk'],['Shift','Run'],['Space','Jump'],['M','Floor map']]:ride?""")
js['play']=change(js['play'],'sel.onchange=()=>{const i=+sel.value;',"""sel.add(new Option('Old Main · Foyer','-2'));sel.add(new Option('Clock balcony','-3'))
 sel.onchange=()=>{const i=+sel.value;if(i===-2||i===-3){omAim(i===-2?'foyer':'omDeck');sel.blur();$('view').focus();return}""")
js['play']=change(js['play'],'if(installSch())return',"if(!location.hash||Object.hasOwn(omViews,location.hash.slice(1))){installSch();omAim(location.hash.slice(1)||'foyer');return} if(installSch())return")
js['play']=change(js['play'],'window.explore={','window.explore={roofHop,omSkin,onOmRoof,transport,upperAt,cellarZone,levelBlock,oldA,wingShift,omSupport,om,omAim,omWorld,omLocal,omZone,omFloor,omBlock,omTop,omHere,omStep,omTick,omViews,omJump,omRoofs,surfaceTop,')
html=html.replace('</style>',local('foyer_map.css')+'</style>')
js['atlas']=change(js['atlas'],"if(e.code==='KeyM')mini=!mini","if(e.code==='KeyM'){if(omHere())omMapToggle();else mini=!mini}")
js['atlas']=change(js['atlas'],"if(e.code==='Escape'){menu(!paused);return}","if(e.code==='Escape'){if(!paused&&omHere()&&omGuide.open)omMapToggle();else menu(!paused);return}")
js['atlas']=change(js['atlas'],"$('minibox').hidden=!mini||!!room;if(mini&&!room)drawMap()","$('minibox').hidden=!mini||!!room||!!omHere();if(mini&&!room&&!omHere())drawMap()")
code='<script>/*\n'+asset('LICENSE')+'\n*/\n'+asset('three.min.js')+'</script>\n<script>\n(async()=>{\n'
code+='\n'.join('\n// '+name+'\n'+js[name] for name in names)+'\n})().catch(fail)\n</script>'
html=html.replace('University Park · Library Walk | RetroCart','Campus3D-AI · Penn State University Park')
html=html.replace('href="../Notes.md"', 'href="https://github.com/jpw5567/Campus3D-AI/blob/main/Penn-State-University-Park/Notes.md"')
out=destination/'Walk.html'
out.write_text(html.replace('DATA_HERE',payload).replace('<!--SCRIPTS-->',code),encoding='utf-8',newline='\n')
print(out,round(out.stat().st_size/1048576,2),'MiB')
