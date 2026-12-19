"""Old Main stair hall. Coordinates in metres (x, lawnward z, elevation).
The lower flight runs toward -z and the two returns towards ±x.
"""
from math import sin,cos,pi,hypot
H=4.32
L=2.34
T=.3
START=-1.10
END=START-13*T
START_X=1.55
END_X=4.85
R=.18

# The historic gallery view (columns.jpg) supplied the profile and harp.
# Use the six floral pickets in the Johnson & Griffiths gallery close-up,
# slide 8, between the plain uprights framing each pair of scroll panels.
# Three floral pickets separate stair panels (north.jpg and entry.jpg).
# The scroll crosspieces stay level beneath the raking stair handrails.
GRIP=.922
BAND=.108
METAL='iron'
BOSS='45332a'

def _grip(g,samples):
 # Sweep the same milled section around both corners. A sample is a point
 # on the grip centreline and a horizontal unit normal to the railing.
 for profile,m in [
   ([(-.037,-.021),(-.045,-.005),(-.041,.013),(-.025,.024),
     (.025,.024),(.041,.013),(.045,-.005),(.037,-.021)],'oak'),
   ([(-.029,-.021),(-.029,-.032),(.029,-.032),(.029,-.021)],METAL),
   ([(-.012,-BAND+.005),(-.012,-BAND-.005),(.012,-BAND-.005),(.012,-BAND+.005)],METAL)]:
  prev=None
  for x,z,y,nx,nz in samples:
   row=[(x+nx*u,z+nz*u,y+v) for u,v in profile]
   if prev is not None:g.loft(prev,row,m,False)
   prev=row

def _rose(g,pt,y,r,upper=False):
 # Pressed metal faces, with a scalloped outline and a shallow boss.
 # Two opposed relief fans rather than a sphere on every spindle.
 n=12 if upper else 16
 row=[]
 for k in range(n):
  a=2*pi*k/n
  rad=r*(.865 if k%2 else 1)
  row.append(pt(rad*cos(a),y+rad*sin(a),0))
 for s in [-1,1]:
  apex=pt(0,y,s*r*.61)
  for k in range(n):
   tri=[row[k-1],row[k],apex]
   g.face(tri if s==1 else tri[::-1],METAL if k%2 else BOSS)

def _spindle(g,pt,foot,top,plain=False):
 # pt is local (distance along span, absolute elevation, depth normal to span).
 # The turned middle is flanked by flared sleeves at both ends.
 def ring(h,w):
  return [pt(a*w,h,b*w) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 if plain:
  w=.009 if plain==2 else .012
  g.loft(ring(foot,w),ring(top,w),METAL,False)
  return
 g.loft(ring(foot,.0085),ring(top,.0085),METAL,False)
 mid=top-.497
 _rose(g,pt,mid,.043)
 for start,stop,k in [(foot,mid-.148,1),(top,mid+.148,-1)]:
  # The shorter pickets adapt to the stair nosing below each one.
  if (stop-start)*k<.032:continue
  g.loft(ring(start,.012),ring(stop-k*.033,.011),METAL,False)
  for side in [-1,1]:
   g.face([pt(side*.011,stop-k*.047,0),pt(side*.023,stop,0),
           pt(side*.008,stop-k*.005,0),pt(side*.008,stop-k*.043,0)],METAL)

def _curl(g,pt,path,w,depth,mat):
 # A folded strip has a visible edge at grazing angles. Sharing the leading
 # ridge between the two facets saves half the faces of a four-sided sweep.
 prev=None
 for i,(u,v) in enumerate(path):
  x,y=path[max(0,i-1)]
  a,b=path[min(len(path)-1,i+1)]
  scale=.5*w/hypot(b-y,a-x)
  dx,dv=(b-y)*scale,(x-a)*scale
  row=[pt(u+dx,v+dv,-depth),pt(u-dx,v-dv,0),pt(u+dx,v+dv,depth)]
  if prev:
   for j in range(2):g.face([prev[j],prev[j+1],row[j+1],row[j]],mat)
  prev=row

def _scroll(g,pt,foot,top,pitch):
 # Four opposed curls on each side of a leafed spine. The lowest pair
 # bends upwards to sit directly above the straight transom.
 span=top-foot
 g.loft([pt(u,foot+v,d) for u,v,d in [
  (-pitch,-.008,-.009),(pitch,-.008,-.009),(pitch,-.008,.009),(-pitch,-.008,.009)]],
  [pt(u,foot+.008,d) for u,d in [(-pitch,-.009),(pitch,-.009),(pitch,.009),(-pitch,.009)]],METAL,False)
 for s in [-1,1]:
  for stem,w,h,turn in [(.77,.61,.163,1),(.526,.79,.193,1),(.275,.921,.21,1),(.185,.85,.17,-1)]:
   path=[]
   for u,v in [(0,0),(.061,.445),(.14,.69),(.27,.863),(.424,.963),(.596,1),
               (.751,.974),(.886,.889),(.975,.764),(1,.615),(.961,.465),(.861,.36),
               (.73,.322),(.607,.354),(.542,.445),(.55,.55),(.632,.61),(.721,.577)]:
    path.append((s*pitch*w*u,foot+(stem+turn*h*v)*span))
   _curl(g,pt,path,.0095,.0065,METAL)
  for f in [.038,.246,.508,.754,.942]:
   y=foot+f*span
   g.face([pt(s*u,y+v,0) for u,v in [(0,-.043),(.013,-.011),(.028,.005),(.021,.012),(0,.009)]],METAL)
   g.face([pt(s*u,y+v,0) for u,v in [(.021,.012),(.034,.012),(.04,.0),(.028,.005)]],METAL)

def _straight(g,p,q,count,centres,base):
 x,z,y=p;X,Z,Y=q
 dx,dz=X-x,Z-z
 length=hypot(dx,dz)
 tx,tz=dx/length,dz/length
 pitch=length/count
 _grip(g,[(x,z,y,-tz,tx),(X,Z,Y,-tz,tx)])
 frames={k+s for k in centres for s in [-1,1]}
 for i in range(count+1):
  t=i/count;u=x+t*dx;v=z+t*dz;top=y+t*(Y-y)-BAND
  def pt(d,h,b):return (u+tx*d-tz*b,v+tz*d+tx*b,h)
  _spindle(g,pt,base(i)-.003,top,2 if i in centres else i in frames)
  # Discs ride directly above the pickets on the rake. A raised boss
  # bridges the thin steel strip and the underside of the timber.
  _rose(g,pt,top+.037,.039,True)
  if i in centres:
   bottom=max(base(i-1)+.045,base(i)+.057,base(i+1)+.036,top-.656)
   _scroll(g,pt,bottom,top-(.018 if y!=Y else .005),pitch)

def _bay(g,p,q,middle=False):
 # End the ironwork against the columns instead of building through them.
 count=22 if middle else 15
 _straight(g,(*p,H+1.008),(*q,H+1.008),count,
           (2,11,20) if middle else (3,12),lambda i:H)

def _newel(g,s):
 # Volute wrapped over the rounded second tread and turned back into the
 # original torch centre. Pickets follow its arc, rather than a straight chord.
 level=.36+GRIP
 curve=[(1.297,-1.625),(1.297,-1.579),(1.302,-1.535),(1.316,-1.496),
        (1.342,-1.469),(1.377,-1.458),(1.418,-1.463),(1.47,-1.48),
        (1.511,-1.51),(1.546,-1.55),
        (1.568,-1.588),(1.572,-1.63),(1.551,-1.658),(1.511,-1.672),
        (1.468,-1.664),(1.437,-1.643),(1.423,-1.605),(1.429,-1.548),(1.433,-1.48)]
 samples=[]
 for i,(x,z) in enumerate(curve):
  a,b=curve[max(0,i-1)];A,B=curve[min(len(curve)-1,i+1)]
  d=hypot(A-a,B-b);tx,tz=s*(A-a)/d,(B-b)/d
  samples.append((s*x,z,level,-tz,tx))
  if i in (3,8,10,13,15):
   def pt(u,y,v):return (s*x+tx*u-tz*v,z+tz*u+tx*v,y)
   _spindle(g,pt,.356,level-BAND)
   _rose(g,pt,level-.071,.038,True)
 _grip(g,samples)
 # The lamp standard sits on the centre of this dark turned newel.
 x,z=s*1.433,-1.48
 profile=[(.352,.051),(.406,.051),(.438,.037),(.68,.033),(.704,.05),(.752,.053),
          (.778,.036),(1.124,.034),(1.159,.049),(1.228,.048),(1.237,.067),(1.282,.067)]
 for (lo,r),(hi,r2) in zip(profile,profile[1:]):
  g.rod((x,z,lo),(x,z,hi),r,'oak' if hi>1.25 else METAL,10,r2)

def _bend(g,s,upper=False):
 # Quarter-turn from central stair to the side flight, then a short
 # level return into the corner pier. The top and bead turn together.
 samples=[]
 for i in range(13):
  t=i/12;a=t*pi/2
  if upper:
   x,z=4.775+.101*sin(a),-5.109+.194*(1-cos(a))
   tx,tz=.101*cos(a),.194*sin(a)
   y=H+GRIP
  else:
   x,z=1.297+.328*(1-cos(a)),-4.625-.484*sin(a)
   tx,tz=.328*sin(a),-.484*cos(a)
   y=2.16+GRIP+.27*(t+.095*sin(2*pi*t))
  d=hypot(tx,tz);tx,tz=s*tx/d,tz/d
  if i==0:tx,tz=(s,0) if upper else (0,-1)
  if i==12:tx,tz=(0,1) if upper else (s,0)
  samples.append((x*s,z,y,-tz,tx))
  if i in ((5,) if upper else (2,4,6,8,10)):
   def pt(u,h,v):return (s*x+tx*u-tz*v,z+tz*u+tx*v,h)
   floor=H if upper else L
   _spindle(g,pt,floor-.004,y-BAND)
   _rose(g,pt,y-.071,.038,True)
 _grip(g,samples)

def _corbel(g,x,s,h):
 # Volute brackets under the projecting tread ends (pugh.jpg). The large
 # boss sits at the low end and the smaller countercurl towards the high end.
 def pt(u,y,d):return (x+s*u,-4.944+d,h+y)
 g.box(x,-4.963,h-.054,.294,.042,.017,'cream')
 g.box(x-.126*s,-4.963,h-.109,.031,.041,.103,'trim')
 for sign,centre,w,k in [(1,-.055,.057,1),(-1,.065,.041,.725)]:
  path=[(centre+sign*w*u,-.104+(.019 if sign<0 else 0)+w*k*v)
         for u,v in [(1.57,.835),(.81,.68),(.37,.23),(.32,-.19),(.13,-.5),
                     (-.36,-.65),(-.75,-.55),(-.99,-.17),(-.92,.29),
                     (-.59,.54),(-.17,.52),(.015,.215),(-.09,-.061),(-.34,-.096),(-.447,.109)]]
  _curl(g,pt,path,.013,.014,'trim')
 g.rod(pt(-.074,-.097,-.007),pt(-.074,-.097,.01),.014,'cream',8,.009)

def _apron(g,s):
 # This raking moulding has the same pitch as every nosing, including
 # the short portion that disappears into the corner pier.
 def pt(x,h,z):return (s*x,z,L+(x-START_X)*R/T+h)
 edge=[(-.086,-4.948),(-.091,-4.921),(-.119,-4.916),(-.14,-4.931),(-.149,-4.946),
       (-.229,-4.946),(-.238,-4.931),(-.254,-4.916),(-.278,-4.916),(-.304,-4.954)]
 for i,((a,b),(c,d)) in enumerate(zip(edge,edge[1:])):
  g.face([pt(1.392,a,b),pt(4.902,a,b),pt(4.902,c,d),pt(1.392,c,d)],
         'limestone' if i==4 else 'cream')
 # Small square fret recessed in the diagonal band.
 for j in range(42):
  x=1.45+j*.0815
  loop=[(.0,-.156),(.07,-.156),(.07,-.221),(.018,-.221),(.018,-.181),(.045,-.181)]
  for (u,v),(a,b) in zip(loop,loop[1:]):
   w,d=(.005,0) if u==a else (0,.005)
   g.face([pt(x+u-w,v-d,-4.943),pt(x+a-w,b-d,-4.943),
           pt(x+a+w,b+d,-4.943),pt(x+u+w,v+d,-4.943)],'c0a47a')

def make(g):
 import foyer_art as art
 B=g.box
 g.group('Grand stair | central stringers')
 # The brick floor is visible outside the curved first steps.
 for i in range(13):
  h=(i+1)*R; z=START-T*i
  w=[3.58,3.27,2.95][i] if i<3 else 2.86
  if i<3:
   radius=[.397,.344,.224][i]
   def ring(y,m):
    return [(s*(w*.5-radius+(radius+m)*cos(j*pi/16)),z-radius+(radius+m)*sin(j*pi/16),y) for s in [1,-1] for j in (range(9) if s>0 else range(8,-1,-1))]+[(-w*.5-m,z-radius-.15,y),(w*.5+m,z-radius-.15,y)]
   # Stop the masonry under the nosing. Coincident cream and stone
   # faces used to flicker along every exposed edge of the runner.
   g.loft(ring(0,0),ring(h-.032,0),'limestone')
   g.loft(ring(h-.035,.016),ring(h,.016),'cream')
  else:
   B(0,z-.15,(h-.033)/2,w,.3,h-.033,'limestone')
   depth=.327 if i==12 else .344
   B(0,z+.027-depth/2,h-.018,w+.036,depth,.036,'cream')
  g.group('Grand stair | aubergine runner')
  B(0,z-.145,h+.006,2.26,.344,.012,'runner')
  B(0,z+.023,h-.086,2.26,.017,.183,'runner')
  B(0,z+.025,h-.011,2.27,.028,.02,'665046')
  for s in [-1,1]:
   B(1.095*s,z-.145,h+.013,.015,.34,.003,'896a4a')
  g.group('Grand stair | central stringers')
 g.group('Grand stair | landing')
 B(0,-6.39,L/2,3.1,2.78,L,'limestone')
 B(0,-6.36,L+.007,3.1,2.71,.014,'runner')
 for s,side in [(-1,'West'),(1,'East')]:
  g.group('Grand stair | '+side+' return')
  for i in range(11):
   x=s*(START_X+i*.3+.15);h=L+(i+1)*R
   # At the last tread the stone meets the gallery slab edge to edge.
   # The carpet bridges this joint, its own top above the stone finish.
   B(x,-6.35,(h-.035)*.5,.3,2.7,h-.035,'limestone')
   depth=.322 if i==10 else .344
   B(x-s*(.344-depth)*.5,-6.35,h-.019,depth,2.7,.038,'cream')
   B(x,-6.35,h+.004,.344,1.81,.012,'runner')
   B(x-s*.17,-6.35,h-.09,.015,1.81,.19,'runner')
   B(x,-4.995,h-.016,.343,.069,.065,'trim')
   B(x,-4.978,h-.12,.306,.05,.15,'d3b481')
   _corbel(g,x,s,h)
  # Plaster cheek wall following the return.
  g.face([(s*1.39,-4.98,0),(s*4.9,-4.98,0),(s*4.9,-4.98,4.19),(s*1.39,-4.98,2.08)],'plaster')
  _apron(g,s)
  g.group('Balustrade | '+side+' lower flight')
  _straight(g,(s*1.297,-1.625,.36+GRIP),(s*1.297,-4.625,2.16+GRIP),20,
            (1,7,13,19),lambda i:R*(2+(i+1)//2))
  _newel(g,s)
  g.group(side+' | stair torch')
  art.torchiere(g,s*1.433,-1.48,1.282)
  g.group('Balustrade | '+side+' return')
  _bend(g,s)
  _straight(g,(s*1.625,-5.109,L+.09+GRIP),(s*4.775,-5.109,H+GRIP),21,
            (1,7,13,19),lambda i:L+R*(1+i//2))
  _bend(g,s,True)
  g.group(side+' | gallery balustrade')
  _bay(g,(s*2.083,4.53),(s*4.065,4.53))
  for a,b in [(-4.096,-2.083),(-1.387,1.387),(2.083,4.096)]:
   _bay(g,(s*4.48,a),(s*4.48,b),a==-1.387)
  g.group('Evan Pugh | bronze and plinth' if s<0 else 'George Atherton | bronze and plinth')
  art.bust(g,s*2.87,-3.75,0,s)
  # Bronze dedication tablets visible above the two plinths. Inscription unresolved.
  g.group(side+' | wall tablet')
  # The face projects only slightly from the plaster below the return.
  B(s*2.912,-4.925,1.767,.903,.131,.561,'503b2a')
  B(s*2.912,-4.85,1.767,.87,.03,.528,'463328')
  for dx in [-.401,.401]:
   for dh in [-.225,.225]:g.ball(s*2.912+dx,-4.828,1.767+dh,.01,.006,.01,'brass',6)
 g.group('South | gallery balustrade')
 _bay(g,(-1.387,4.53),(1.387,4.53),True)
