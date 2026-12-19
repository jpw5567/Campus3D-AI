"""Old Main interior and tower public viewpoint. All units in metres.
Local (x,z,y) relative to the first-floor column ring. Measurements, proxies
and photographic checks are listed in the accompanying notes."""
from foyer_mesh import *
import foyer_art as art,foyer_stair as stair
from foyer_stair import H
import base64
ROOT=Path(__file__).resolve().parent
ORIGIN=4.86
from foyer_columns import columns
from foyer_ceiling import cornice
from foyer_finish import finish
from foyer_seating import seating
from foyer_wings import wings
import foyer_cross
from foyer_lower import lower
def frescoes(g):
 B=g.box
 g.group('Fresco | north wall')
 # Central mural rises into a shallow arch in the back vault.
 bottom=4.39;top=9.37; arch=7.94
 def panel(a,b,t,u):
  def base(x):return 3.457+min(.933,max(0,abs(x)-1.52)*.601)
  g.face([(a,-7.605,base(a)),(b,-7.605,base(b)),(b,-7.605,u),(a,-7.605,t)],'north',[(.5+a/10.76,(base(a)-3.457)/(top-3.457)),(.5+b/10.76,(base(b)-3.457)/(top-3.457)),(.5+b/10.76,(u-3.457)/(top-3.457)),(.5+a/10.76,(t-3.457)/(top-3.457))])
 for s in [-1,1]:
  for l,r in [(1.67,3.073),(3.073,5.38)]:panel(*sorted((s*l,s*r)),arch,arch)
  g.rod((s*1.53,-7.565,3.44),(s*3.082,-7.565,4.374),.035,'rim')
 for i in range(30):
  def arc(j):return (1.67*sin(pi*(j/30-.5)),arch+1.43*cos(pi*(j/30-.5)))
  (a,t),(b,u)=arc(i),arc(i+1)
  panel(a,b,t,u)
  g.rod((a,-7.58,t),(b,-7.58,u),.043,'cream',7)
 for s in [-1,1]:
  # The rear return above the steps turns into the side-wall paintings.
  g.group('Fresco | '+('west' if s<0 else 'east')+' wall')
  mat='west' if s<0 else 'east'
  for a,b,bot in [(-7.63,-1.44,bottom),(-1.44,1.44,7.23),(1.44,7.635,bottom)]:
   if s<0 and a>0:continue
   rect=[(a,bot),(b,bot),(b,arch),(a,arch)]
   g.face([(s*7.615,z,h) for z,h in rect],mat,[(.5+s*(z+.0)/15.265,(h-bottom)/(arch-bottom)) for z,h in rect])
  for y,d,m in [(bottom-.016,.055,'wood'),(arch+.038,.076,'cream')]:
   B((4.228 if y<5 else 3.525)*s,-7.58,y,2.32 if y<5 else 3.72,.146,d,m)
   for a,b in ([(-7.63,-1.44),(1.44,7.635)] if y<5 else [(-7.63,7.635)]):
    if s<0 and a>0:continue
    if s<0 and y>=5:b=4.50
    B(7.584*s,(a+b)*.5,y,.124,b-a,d,m)
  B(s*5.405,-7.57,6.171,.054,.15,3.626,'rim')
  if s>0:B(s*7.57,7.654,6.171,.16,.061,3.632,'rim')
 # Central panel continues below the side paintings behind the half landing.
 # Preserve the lower silhouettes via a separately framed dado.
 for y,d,m in [(3.07,.18,'trim'),(3.227,.088,'rim'),(3.36,.178,'cream')]:
  B(0,-7.56,y,3.024,.18,d,m)
def casing(g,x,z,y,w,h,sign):
 for d in [-1,1]:
  g.box(x+d*(w*.5+.062),z,y+h/2,.124,.185,h,'cream')
  g.box(x+d*(w*.5+.148),z,y+h/2,.047,.221,h,'rim')
 g.box(x,z,y+h+.106,w+.44,.237,.212,'cream')
 g.box(x,z,y+h+.236,w+.59,.322,.055,'rim')
 g.box(x,z,y+h+.277,w+.64,.326,.043,'trim')
def front(g):
 B=g.box
 g.group('Entrance | vestibule')
 # Main doors are at +10.96 and the inner glazed screen is one bay behind.
 # foyer_windows.fit builds the adjoining plaster around the actual sashes.
 B(0,10.466,3.45,15.51,.22,1.38,'plaster')
 for s in [-1,1]:
  g.group('Entrance | vestibule')
  B(s*.991,10.687,1.395,.132,.554,2.79,'wood')
  B(s*7.773,9.102,4.73,.245,2.698,9.56,'plaster')
  B(s*2.125,9.048,1.987,.12,2.788,3.986,'plaster')
  # Inward-facing relief and pushes move with the salvaged portico leaf.
  g.group('SlideL' if s<0 else 'SlideR')
  for yc,ht in [(.66,.824),(1.532,.69),(2.27,.624)]:
   B(s*.467,10.865,yc,.715,.062,ht,'rim')
   B(s*.467,10.828,yc,.611,.04,ht-.112,'b18c62')
  B(s*.463,10.798,1.123,.842,.055,.072,'brass')
 g.group('Entrance | glazed inner doors')
 casing(g,0,10.391,0,1.878,2.739,1)
 B(0,10.731,2.818,2.12,.69,.143,'wood')
 B(0,7.794,3.57,15.44,.221,.912,'plaster')
 B(0,7.794,2.69,2.057,.146,.117,'cream')
 B(0,7.823,3.031,2.071,.11,.211,'cream')
 for s in [-1,1]:
  B(1.581*s,7.794,1.564,1.1,.226,3.144,'plaster')
  B(.998*s,7.795,1.353,.102,.172,2.7,'cream')
  B(s*3.128,7.794,2.887,2.073,.199,.496,'plaster')
  # The clay paving gives way to the unrecorded stair finish here.
  # Set the continuous saddle just above both sides of the joint.
  B(3.13*s,7.794,-.008,1.665,.245,.026,'limestone')
  B(3.13*s,7.696,.005,1.61,.012,.003,'brass')
 B(0,9.181,.013,2.246,2.388,.025,'carpet')
def shell(g):
 B=g.box
 g.group('Foyer | clay tile')
 B(0,.017,-.083,15.56,15.554,.166,'tile')
 # Stop the narrow tiled neck at the original beveled exterior sill.
 # Its top is at y=0 from z=10.820 to 11.324. The recessed backing
 # keeps the reveal closed even when the exterior mesh is culled.
 B(0,9.110,-.083,4.236,2.632,.166,'tile')
 B(0,10.623,-.083,2.044,.394,.166,'tile')
 B(0,11.062,-.057,2.041,.514,.098,'limestone')
 # The lower gallery is an open square, with two separate return flights at the rear.
 g.group('Gallery | floors')
 for s in [-1,1]:
  B(s*6.127,.07,H-.17,3.406,9.215,.34,'tile')
  B(s*6.309,-6.084,H-.17,2.918,3.246,.34,'tile')
  B(s*4.63,-4.755,H-.17,.44,.492,.34,'tile')
  B(s*4.47,0,H-.182,.19,9.1,.307,'cream')
  B(s*6.15,.07,H-.366,3.412,9.14,.057,'cream')
  B(s*6.305,-6.085,H-.366,2.914,3.20,.057,'cream')
  for y,thick,mat in [(H-.066,.048,'brass'),(H-.31,.071,'trim')]:
   B(4.36*s,0,y,.075,9.05,thick,mat);B(0,4.346,y,8.798,.081,thick,mat) if s==1 else None
 B(0,7.432,H-.17,15.48,6.01,.34,'tile')
 B(0,7.432,H-.361,15.475,6.01,.057,'cream')
 B(0,4.48,H-.17,8.96,.178,.336,'cream')
 g.group('Rear | plaster')
 # foyer_rear now builds this wall around both gallery openings.
 for s in [-1,1]:
  for high in [False,True]:
   low=H if high else 0; top=9.573 if high else H
   g.group('Gallery | surrounds' if high else 'Foyer | surrounds')
   for side in [-1,1]:
    if not high and (s,side) in foyer_cross.CENTRES:continue
    B(s*7.775,side*4.593,low+(top-low)/2-.003,.232,6.372,top-low+.006,'plaster')
    for y,thick,mat in [(.09,.18,'base'),(.206,.046,'trim'),(.906,.076,'rim')]:
     if high and side==-1:continue
     if high and y>.5:continue
     B(s*7.593,side*4.591,low+y,.134,6.358,thick,'332921' if high and s<0 and y<.2 else mat)
   if not high:continue
   B(s*7.771,0,(low+2.781+top)/2,.236,2.825,top-low-2.781,'plaster')
   B(s*7.654,0,low+2.841,.248,3.057,.137,'cream')
   for d in [-1,1]:
    B(s*7.684,d*1.464,low+1.387,.327,.143,2.786,'cream')
 # North doors stand behind the two free-standing rear piers.
 import foyer_lanterns
 foyer_lanterns.fit(g)
def make():
 g=Model()
 colors.update(paper='fffefa',pencil='506879',rule='bbc6c6')
 remove=extract_door(g,ORIGIN)
 shell(g);front(g);columns(g);stair.make(g);frescoes(g);cornice(g);finish(g);seating(g);wings(g);lower(g)
 import foyer_corner
 foyer_corner.panel(g);foyer_corner.furniture(g)
 if (ROOT/'foyer_tower.py').exists():
  import foyer_tower
  g.group('Tower | public overlook')
  foyer_tower.build(g)
  for k,cut in foyer_tower.cutouts().items():remove.setdefault(k,[]).extend(cut)
 import foyer_exits
 hinges=foyer_exits.install(g,remove,ORIGIN)
 import foyer_bays,foyer_rear,foyer_windows
 foyer_windows.fit(g,remove,ORIGIN)
 foyer_rear.fit(g,hinges,remove,ORIGIN)
 import foyer_north,foyer_northglass,foyer_205
 northDoors,northWalls=foyer_north.fit(g,hinges,remove,ORIGIN)
 import foyer_backdoor
 foyer_backdoor.fit(g,hinges,remove,ORIGIN)
 rearDoors,rearWalls=foyer_205.fit(g,hinges)
 lights=[(s,w,lvl) for s in (-1,1) for w in foyer_northglass.CENTRES for lvl in (0,1)]
 foyer_northglass.fit(g,remove,ORIGIN,lights)
 foyer_cross.fit(g,hinges)
 bays=foyer_bays.fit(g,remove,ORIGIN,hinges)
 import foyer_court
 foyer_court.fit(g,hinges,remove,ORIGIN)
 hinges.update(g.wing_hinges)
 import foyer_deck
 foyer_deck.fit(g)
 import foyer_neutral,foyer_cellar,foyer_upper,foyer_caps
 foyer_neutral.fit(g)
 cellar=foyer_cellar.fit(g,hinges,remove,ORIGIN)
 upper=foyer_upper.fit(g,hinges)
 if (ROOT/'foyer_highglass.py').exists():
  import foyer_highglass
  foyer_highglass.fit(g,remove,ORIGIN)
 import foyer_rearglass
 foyer_rearglass.fit(g,remove,ORIGIN)
 foyer_caps.fit(g,remove,ORIGIN)
 d=g.export()
 d.update(upper=upper,cellar=cellar,hipCuts=g.hipCuts)
 d['bays']=bays
 parts=rearDoors+g.arcade['doors']+g.south+northDoors+g.groundwing['doors']+[d for b in bays if len(b)>9 for d in b[9]]
 d.update(groundwing=g.groundwing,northDoors=northDoors,northWalls=northWalls)
 assert len(parts)==len([v for v in hinges.values() if v[3]=='partition'])
 d.update(rearDoors=rearDoors,rearWalls=rearWalls,partitions=parts,arcade=g.arcade,south=g.south)
 d.update(origin=ORIGIN,remove=remove,hinges=hinges)
 return d
if __name__=='__main__':
 d=make()
 (ROOT/'foyer.json').write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')),encoding='utf8')
