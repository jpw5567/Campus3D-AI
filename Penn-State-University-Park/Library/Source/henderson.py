"""Henderson Building, Office of Physical Plant 988.

+Y faces southwest over the forecourt. All heights use the Old Main datum.
The 1961 plans and 2025 laser profiles are in References/henderson.
"""
from math import pi,cos,sin
from pathlib import Path
import json
from kit import Kit
from mcallister import Face,row,arc

X,Z,A=306.83583579569,110.69046598776,pi/2-.7745
SHOTS=[
 ['henderson','Henderson',-.5,47,.37,0,13.3,3.58,41],
 ['hendsteps','Steps',-9.4,28.3,-1.59,0,16,1.92,51],
 ['hendurn','Urns',5,21.6,7.14,1.72,14,6.88,44],
 ['hendbay','Lantern',-.37,18.55,-.28,0,12.51,1.47,64],
 ['henddoor','Doors',.42,16.59,-.13,0,11.45,.32,55],
 ['hendwing','South wing',13,32,1.29,21,16,2.21,53],
 ['hendcourt','Court',14.23,-22.98,-1.953,12.83,-5.01,1.07,56],
 ['hendrear','Apse',-4,-31,1.75,0,-13,.76,56],
 ['hendroof','Roof',6,17,75,0,0,4,51]]
TEXTS=[[8.486,19.166,-2.207,1.61,.202,'HENDERSON',True],[8.486,19.166,-2.51,1.326,.197,'BUILDING',True]]
LAMP=(0,13.07,2.743)
SOLIDS=[[0,4.59,38.56,13.94,-8,7.76],[0,-8.39,12.48,12.36,-8,7.78],[0,-15.81,8.47,2.54,-8,-2.03],[0,-17.84,6.28,1.54,-8,-2.03],[13.66,26.46,.224,.224,-6.5,.64]]
for side in [-1,1]:
 SOLIDS += [[side*24.625,0,10.908,40.22,-8,7.79],
            [side*10.847,12.294,16.636,3.054,-8,7.78],
            [side*2.27,11.86,.821,.636,-8,7.78],
            [side*1.695,11.579,.531,.277,-8,7.78],
            [side*12.625,18.879,13.34,.541,-7.71,-1.668],
            [side*5.569,16.541,1.042,5.59,-7.71,-1.159],
            [side*2.884,14.44,1.135,1.148,-1.93,6.47],
            [side*1.844,13.53,.802,.82,-1.93,6.38]]
RAILS=[]
for x in [-2.21,2.21]:
 for a,b,h,k in [(17.882,18.867,-.992,-.992),(18.867,21.644,-.992,-2.228),(21.644,22.033,-2.228,-2.228)]:
  RAILS.append([x,a,h,x,b,k])
ROUTES=[['Henderson portico',[[0,27.22],[0,21.8],[0,18],[0,12.1]],-1.907],
        ['Henderson outer steps',[[3.66,26.7],[3.66,21.7],[3.66,16.72]],-1.907]]
RED='ffffff BotBrick'
PINK='bd8876 Brick'
STONE='d9c9b2 Stone'
CAP='aba091 Stone'
RIM='e4d8c5 Stone'
DARK='8d8073 Stone'
WHITE='eee4d3 Trim'
GLASS='2b4046 Glass'
BLACK='292d33 Iron'
METAL='877f77 Iron'
BRASS='79654e Brass'
PALE='c7b69a Paving'
WALK='b6ab9c Paving'
SLATE='535760 Shingle'
TOP='3e4147 Slate'
FLASH='75857e Copper'
SOD='657637 Turf'

def sash(f,x,lo,hi,w=1.42,key=True,shadow=False):
 """Steel casement. Narrow post pairs divide the larger fixed lights."""
 z=(lo+hi)/2
 h=hi-lo
 b=f.rect
 b('4c443b Solid',x,-.168,z,w,.055,h)
 f.slab(GLASS,x,-.128,z,w-.07,h-.059)
 for s in (-1,1):
  b(WHITE,x+s*(w/2-.022),-.102,z,.044,.096,h)
  b(WHITE,x,-.098,z+s*(h/2-.027),w,.08,.054)
  b(WHITE,x+s*w*.239,-.101,z,.023,.041,h-.061)
 b(WHITE,x,-.093,z,.052,.071,h-.06)
 for j in range(1,4):
  b(WHITE,x,-.082,lo+h*j/4,w-.058,.055,.048 if j==3 else .022)
 if shadow:
  b('5b514d Gutter',x,-.049,hi-h*.132,w-.069,.048,h*.246)
  for i in range(6):b(BLACK,x,-.013,hi-(i+.7)*h*.04,w-.09,.034,.015)
 b(RIM,x,.004,lo-.04,w+.123,.261,.088)
 if key:
  f.molding(STONE,[(x-.146,hi),(x+.146,hi),(x+.232,hi+.459),(x-.232,hi+.459)],-.044,.061)
  # Thin angled courses of brick around the limestone key.
  for i in [-5,-4,-3,-2,-1,1,2,3,4,5]:
   s=1 if i>0 else -1
   u=abs(i)-.5
   a=x+s*(.155+.109*u)
   c=x+s*(.231+.117*u)
   f.molding(PINK,[(a-.047,hi+.012),(a+.047,hi+.012),(c+.051,hi+.377),(c-.051,hi+.377)],-.018,.008)

def trim(f,w,ornate=False):
 b=f.rect
 for z,t,d,m in [(-1.931,.188,.151,STONE),(-1.787,.088,.211,RIM),
                 (6.646,.143,.073,CAP),(6.82,.221,.121,STONE),
                 (7.011,.071,.253,DARK),(7.105,.119,.307,CAP),
                 (7.207,.094,.38,RIM),(7.796,.096,.067,CAP),
                 (7.858,.049,.113,FLASH)]:
  b(m,0,d/2-.105,z,w+d*1.43,d+.222,t)
 if ornate:
  n=round(w/.368)
  for j in range(n):b(STONE,w*((j+.5)/n-.5),.219,6.91,.134,.315,.235)

def wall(f,w,xs,keys=False,limestone=False,under=False,vents=False):
 """The waist trim follows a common absolute level across the sloping site."""
 m=STONE if limestone else RED
 b=f.rect
 b('463d38 Solid',0,-.310,-.136,w,.16,15.89)
 last=-8
 for level,(z1,z2) in enumerate([(-5.21,-2.64),(-.973,1.621),(3.218,5.766)]):
  if level==0 and not under:continue
  mat=STONE if level==0 else m
  if level==1 and last<-1.85:
   row(f,w,last,-1.85,[],STONE)
   last=-1.85
  row(f,w,last,z1,[],mat)
  width=1.333 if level==0 else 1.431
  row(f,w,z1,z2,[(u,width/2)for u in xs],mat)
  for j,u in enumerate(xs):
   sash(f,u,z1,z2,width,(keys and level>0 and not limestone),
        vents and level==1 and j==1)
   if level==1:
    b(STONE,u,.009,-1.414,width+.026,.099,.716)
    if limestone:
     arc(f,u,.054,1.663,.771,.113,STONE,.055)
     arc(f,u,.017,1.663,.738,.034,DARK,.042)
  last=z2
 row(f,w,last,7.833,[],m)
 trim(f,w,limestone)

def elevations(g):
 # Five windows per side of the entrance, then a single window and
 # double-height masonry pilasters at each projecting end.
 for s in [-1,1]:
  wall(Face(g,12.706*s,13.662),12.98,[-5.168,-2.579,0,2.579,5.168],True,False,True,s==1)
  wall(Face(g,s*24.637,20.139),10.946,[])
  wall(Face(g,s*24.637,20.501),5.244,[0],False,True)
  b=Face(g).rect
  b(STONE,24.637*s,20.203,2.875,5.202,.147,9.794)
  b(STONE,s*24.637,20.426,7.625,5.441,.388,.831)
  b(RIM,s*24.637,20.418,8.105,5.556,.527,.139)
  for k in [-1,1]:pilaster(g,s*24.637+k*2.106,20.544)
  wall(Face(g,s*19.186,16.894,s*pi/2),6.495,[-1.36,1.36],True)
  wall(Face(g,s*24.637,-20.109,pi),10.946,[0],False,False,True)
  wall(Face(g,s*24.637,-20.412,pi),5.304,[0],False,True,True)
  wall(Face(g,s*19.186,-11.195,s*pi/2),17.871,[-6.884,-4.227,-1.548,1.224,3.952,6.528],False,False,True)
  wall(Face(g,s*12.696,-2.294,pi),12.982,[-4.863,-1.273,2.22,4.928],False,False,True)
  wall(Face(g,s*6.231,-8.402,-s*pi/2),12.296,[-3.952,-1.342,1.319,3.961],False,False,True)
 wall(Face(g,0,-14.525,pi),12.552,[-3.158,0,3.158],False,False,False)
 # The shallow curved projection appears at ground level alone.
 f=Face(g)
 for j in range(20):
  u=j*pi/20
  v=(j+1)*pi/20
  p=(4.525*cos(u),-14.463-4.525*sin(u))
  q=(4.525*cos(v),-14.463-4.525*sin(v))
  for a,b,m in [(-7.4,-4.954,STONE),(-4.954,-2.58,GLASS if j%2 else STONE),(-2.58,-2.131,STONE),(-2.131,-2.041,RIM)]:
   f.surface(m,(*p,a),(*p,b),(*q,b),(*q,a))
  f.surface(CAP,(0,-14.463,-2.041),(*q,-2.041),(*p,-2.041))
  f.bar(METAL,(*p,-2.024),(*q,-2.024),.043,5)
  f.bar(WHITE,(*p,-4.951),(*p,-2.57),.036,5)

def outside(g):
 for s in (-1,1):
  xs=[-17.25,-14.534,-11.86,-9.187,-6.49,-3.82,-1.12,1.553,4.23,6.91,9.58,12.28,14.96,17.57]
  f=Face(g,s*30.083,.011,-s*pi/2)
  wall(f,40.31,sorted([-s*k for k in xs]),True,False,True)
  # Downpipes at each change in projection
  for a in (-1,1):
   f.bar(DARK,(a*19.24,.127,-5.45),(a*19.24,.127,6.794),.064)
   for z in [-4,-1,1.94,4.94]:f.rect(METAL,a*19.24,.114,z,.176,.182,.042)

def medallion(g,x,y,z,r=.241):
 """Sunflower rosettes above the leaf capitals."""
 f=Face(g)
 for dy,rad,m in [(0,r,DARK),(.034,r*.932,RIM),(.065,r*.693,CAP),(.11,r*.28,STONE)]:
  f.bar(m,(x,y+dy,z),(x,y+dy+.038,z),rad,14)
 for i in range(8):
  a=i*pi/4
  f.bar(STONE,(x+.245*r*cos(a),y+.105,z+.245*r*sin(a)),
        (x+.623*r*cos(a),y+.084,z+.623*r*sin(a)),.149*r,5)

def leaves(g,x,y,r,angle):
 """Two crowns of tapering acanthus under a cast-stone volute."""
 f=Face(g,x,y,angle)
 for level,off,t,m in [(0,.70,.318,CAP),(1,.865,.65,STONE)]:
  w=.126 if r>.2 else .105
  q=5.33+.19*level
  f.surface(m,(-w*.74,r-.012,q),(0,r+.143,q+t),(w*.74,r-.012,q))
  f.surface(RIM,(-w*.74,r-.012,q),(0,r+.025,q+.018),(0,r+.143,q+t))
  f.bar(m,(0,r+.14,q+t-.007),(0,r+.169,q+t-.047),.044,5)
 f.bar(RIM,(-.065,r+.143,6.207),(.065,r+.143,6.207),.082,8)

def pilaster(g,x,y):
 f=Face(g,x,y)
 for z,w,h,d,m in [(-1.353,.817,1.136,.214,CAP),(-.801,.878,.125,.247,RIM),(-.683,.747,.131,.21,STONE),
    (2.299,.697,5.865,.177,STONE),(5.28,.761,.115,.204,RIM),(5.742,.778,.831,.23,STONE),
    (6.23,.953,.147,.332,RIM),(6.522,.872,.471,.166,STONE)]:
  f.rect(m,0,d/2-.065,z,w,d,h)
 for j in [-1,0,1]:leaves(g,x+.223*j,y,.119,-j*.35)
 medallion(g,x,y+.096,6.517,.205)

def support(g,x,y,outer):
 b=Face(g).rect
 # Profiles follow the 1950s photograph, with the columns springing
 # from low, square plinths. The shaft tapers toward its capital.
 b(CAP,x,y,-1.34,1.075,1.075,1.168)
 b(RIM,x,y,-.728,1.154,1.154,.106)
 b(STONE,x,y,-.621,1.024,1.024,.117)
 for z1,z2,lo,hi,m in [(-.58,-.485,.525,.525,STONE),(-.485,-.436,.524,.462,CAP),(-.436,-.382,.462,.476,RIM),
  (-.382,5.169,.448,.373,STONE),(5.169,5.208,.379,.435,CAP),(5.208,5.277,.435,.435,RIM),
  (5.277,5.376,.435,.375,STONE),(5.376,5.913,.375,.467,STONE),(5.913,6.213,.467,.547,CAP)]:
  g.group('e4d4bc Stone' if m==STONE and not outer else m)
  g.cyl(x,y,(z1+z2)*.5,lo,z2-z1,18,hi)
 for i in range(10):
  leaves(g,x,y,.385,i*pi/5)
 for z,t,w,m in [(6.238,.092,1.083,STONE),(6.307,.048,1.164,RIM),(6.594,.544,.906,STONE),
                 (6.903,.075,1.083,RIM),(7.004,.131,1.173,STONE),(7.136,.127,1.253,CAP)]:
  b(m,x,y,z,w,w,t)
 medallion(g,x,y+.453,6.594,.231)
 if outer:
  for k in [-1,1]:b(RIM,x+.32*k,y+.506,7.125,.152,.184,.222)
  b(CAP,x,y,7.274,1.46,1.46,.153)
  b(STONE,x,y,7.399,1.514,1.514,.09)
  b(DARK,x,y,7.459,1.563,1.563,.047)
  urn(g,x,y+.088)

def urn(g,x,y):
 b=Face(g).rect
 b(CAP,x,y,7.562,.671,.66,.159)
 rings=[(.304,7.626),(.349,7.677),(.336,7.738),(.148,7.849),(.13,7.95),
        (.226,7.965),(.256,8.054),(.325,8.161),(.373,8.417),(.371,8.548),
        (.296,8.591),(.293,8.674),(.39,8.699),(.396,8.772),(.148,8.773)]
 for i,((r,h),(u,v)) in enumerate(zip(rings,rings[1:])):
  g.group([CAP,STONE,DARK,STONE][i%4])
  g.cyl(x,y,(h+v)*.5,r,v-h,14,u)
 f=Face(g)
 for i in range(14):
  a=i*pi/7
  f.bar(RIM,(x+.243*cos(a),y+.243*sin(a),8.07),
            (x+.37*cos(a),y+.37*sin(a),8.413+.055*cos(4*a)),.024,5)
 for s in [-1,1]:
  f.bar(CAP,(x+s*.328,y,8.577),(x+s*.439,y,8.647),.054,6)
  f.bar(STONE,(x+s*.439,y,8.647),(x+s*.366,y,8.404),.047,6)

def facade(g):
 """The plan has a two-storey concave recess. The entrance lies inside it."""
 f=Face(g)
 b=f.rect
 for s in (-1,1):
  wall(Face(g,s*4.498,13.947),3.614,[0],False,True)
  pilaster(g,5.838*s,14.007)
  support(g,s*2.871,14.436,True)
  support(g,s*1.841,13.463,False)
  # Cylindrical bay clipped to meet the flat door and upper sash.
  start=1.006
  for i in range(9):
   a=start*i/9
   e=start*(i+1)/9
   p=(s*2.887*cos(a),13.966-2.887*sin(a))
   q=(s*2.887*cos(e),13.966-2.887*sin(e))
   f.surface(STONE,(*p,-2),(*p,6.49),(*q,6.49),(*q,-2))
   for k in range(17):
    h=-1.61+.472*k
    f.bar(CAP,(*p,h),(*q,h),.009,3)
   f.surface(CAP,(*p,6.431),(*q,6.431),(0,13.969,6.431))
 b(STONE,0,11.307,2.256,3.27,.229,8.515)
 sash(Face(g,0,11.565),0,3.21,5.768,1.477,False)
 b(CAP,0,12.706,6.502,6.01,3.414,.138)
 # Parapet, dentils and reeded frieze running continuously over both tiers.
 for z,h,w,y,d,m in [(6.517,.42,12.465,13.78,.918,STONE),(6.782,.13,12.565,13.797,1.027,RIM),
  (6.928,.185,12.692,13.742,.974,CAP),(7.143,.251,12.959,13.775,1.146,STONE),
  (7.302,.07,13.102,13.806,1.238,RIM),(7.391,.108,13.313,13.828,1.301,DARK),
  (8.22,1.603,12.47,13.517,.757,STONE),(9.012,.108,12.556,13.524,.853,RIM),
  (9.131,.161,12.689,13.542,.924,CAP),(9.254,.086,12.754,13.564,1.011,STONE)]:
  b(m,0,y,z,w,d,h)
 for i in range(-19,20):b(STONE,i*.326,14.297,7.049,.148,.369,.231)
 for i in range(-68,69):b(CAP,i*.09,14.24,6.512,.019,.022,.458)
 for s in [-1,1]:
  for x in [2.85,5.782]:
   b(STONE,s*x,13.867,8.288,.791,.308,1.682)
   b(RIM,s*x,13.947,9.174,1.041,.329,.156)
  b(CAP,4.269*s,13.904,8.212,1.916,.062,.827)
  b(STONE,4.269*s,13.941,8.19,1.837,.048,.771)
 b(CAP,0,13.904,8.196,4.691,.062,.84)
 b(STONE,0,13.939,8.166,4.632,.047,.801)
 for i in range(-40,41):b(STONE,i*.155,13.991,8.922,.078,.111,.14)
 # The hanging lamp deliberately sits forward of the recessed window.
 x,y,z=LAMP
 f.bar(BLACK,(x,y,z+.31),(x,y,6.457),.019,6)
 for m,h,t,r,u in [(BLACK,-.406,.136,.059,.174),(BRASS,-.311,.053,.199,.199),
   ('fff0bd Globe',-.019,.546,.153,.273),(BLACK,.294,.076,.319,.292),
   (BLACK,.416,.175,.288,.058),(BRASS,.559,.111,.079,.032)]:
  g.group(m)
  g.cyl(x,y,z+h,r,t,6,u)
 for j in range(6):
  a=j*pi/3
  f.bar(BLACK,(x+.166*cos(a),y+.166*sin(a),z-.297),
              (x+.286*cos(a),y+.286*sin(a),z+.282),.022,5)

def door(g):
 f=Face(g,0,11.493)
 b=f.rect
 b(BLACK,0,.024,-.291,1.961,.124,3.106)
 b('36464a DoorGlass',0,.089,.951,1.732,.034,.465)
 for j in range(-1,2):b(BRASS,.436*j,.119,.959,.035,.032,.493)
 b(DARK,0,.074,1.562,2.616,.335,.586)
 b(STONE,0,.133,1.562,2.538,.298,.523)
 for s in (-1,1):
  b(CAP,1.171*s,.022,-.251,.392,.358,3.568)
  b(STONE,1.171*s,.146,-.264,.278,.228,3.528)
  for h,w,d in [(-1.672,.461,.207),(-1.513,.39,.099),(1.263,.443,.104),(1.377,.498,.092),(1.759,.467,.195)]:
   b(RIM,s*1.192,.164,h,w,.336,d)
  b(BRASS,s*.447,.087,-.548,.871,.053,2.42)
  b('2c3b3f DoorGlass',s*.448,.126,-.432,.717,.039,1.91)
  b(BLACK,s*.449,.169,-.437,.032,.052,1.966)
  for j in range(1,4):b(BLACK,s*.448,.155,-1.383+j*.479,.74,.061,.029)
  b(BLACK,s*.463,.142,-1.582,.755,.052,.24)
  b('bb9967 Brass',s*.109,.169,-.536,.108,.058,.477)
  f.bar(BRASS,(s*.113,.274,-.659),(s*.113,.274,-.403),.027,6)
  for h in (-.659,-.403):f.bar(BRASS,(s*.113,.164,h),(s*.113,.274,h),.023)
 for h,d,w,t,m in [(1.869,.39,2.862,.149,STONE),(1.986,.474,3.016,.072,RIM),
                    (2.098,.519,3.137,.149,CAP),(2.204,.571,3.227,.092,RIM)]:
  b(m,0,.148,h,w,d,t)
 # Both rosettes are visible on the archival lintel. The current lettering
 # is obscured in the photo, so its historical text is deliberately omitted.
 for s in [-1,1]:medallion(g,s*.86,11.775,1.596,.116)
 b(PALE,0,.162,-1.848,2.462,.45,.144)

def roof(g):
 """Slate hips on three intersecting axes. All valleys share endpoints."""
 f=Face(g)
 b=f.rect
 def plane(*pts,m=SLATE):
  g.group(m)
  if sum(u[0]*v[1]-u[1]*v[0]for u,v in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
  g.poly(pts)
 def seam(*nodes):
  for p,q in zip(nodes,nodes[1:]):f.bar(FLASH,p,q,.043,6)
 e=7.761
 c=(0,5.681,11.169)
 for x,y,w,d in [(0,5.678,38.56,16.06),(0,-8.361,12.512,12.388),
                  (-24.637,.011,10.94,40.31),(24.637,.011,10.94,40.31)]:
  b(TOP,x,y,e-.09,w,d,.18)
  b('615343 Solid',x,y,7.119,w-.061,d-.056,1.04)
 # The bright southwest pitch differs strongly from the other weathered slopes.
 plane((-19.86,12.918,e),(19.86,12.918,e),(24.637,5.681,11.169),(-24.637,5.681,11.169),m='b7b7af Shingle')
 seam((-24.637,5.681,11.169),(24.637,5.681,11.169))
 rear=(0,-8.43,10.795)
 for s in [-1,1]:
  a=(24.637*s,5.681,11.169)
  v=(19.86*s,12.918,e)
  w=(19.86*s,-1.538,e)
  p=(24.637*s,-14.576,10.486)
  q=(24.637*s,14.583,10.473)
  u=(19.86*s,-19.327,e)
  t=(29.393*s,-19.327,e)
  j=(19.86*s,19.324,e)
  k=(29.393*s,19.324,e)
  plane(u,t,p)
  plane(j,k,q)
  plane(t,k,q,a,p)
  plane(p,a,w,u)
  plane(q,a,v,j)
  seam(u,p,t)
  seam(j,q,k)
  seam(v,a,w)
  seam(q,a,p)
  m=(5.431*s,-1.538,e)
  n=(5.431*s,-13.816,e)
  plane(a,c,m,w)
  plane(c,rear,n,m)
  seam(n,rear)
  seam(c,m)
  # Sunken channels between the slate and the four parapets.
  for x in [s*30.022,s*19.29]:
   b(CAP,x,.015,7.713,.286,40.158,.261)
  for y in [-20.033,20.084]:
   b(CAP,s*24.68,y,7.715,10.842,.249,.267)
 plane((-5.431,-13.816,e),(5.431,-13.816,e),rear)
 seam(c,rear)
 # Low flues and square roof hatches from the 2025 orthophoto.
 for x,y,z,w,d in [(-21.53,-12.52,9.478,1.645,1.602),(21.632,-9.67,9.861,1.388,1.106),
            (-10.56,1.418,10.342,2.505,2.268),(12.23,1.821,10.224,1.142,2.31)]:
  b(DARK,x,y,(z+e)/2,w,d,z-e)
  b('cbceca Gutter',x,y,z,w+.176,d+.17,.109)
  b(FLASH,x,y,z+.061,.071,d+.144,.069)
 for x,y,z in [(-21.511,-10.622,10.061),(-21.411,-3.37,9.998),(-21.583,-2.341,10.198),
               (23.74,-7.992,10.664),(25.617,10.64,10.94),(-7.832,1.3,10.131),(13.88,.084,9.283),
               (.05,-10.134,11.297),(-11.823,12.745,8.816),(10.909,12.779,8.678)]:
  g.group('665c58 Gutter')
  g.cyl(x,y,(e+z)/2,.146,z-e,8)
  g.cyl(x,y,z,.196,.169,8)
  g.cyl(x,y,z+.124,.214,.116,8,.037)
 for s in [-1,1]:
  b(CAP,1.641*s,-2.146,9.776,.771,.849,2.76)
  b(STONE,1.641*s,-2.146,11.188,.954,.931,.149)
  b(DARK,1.641*s,-2.146,11.594,.494,.647,.707)
  b(CAP,1.641*s,-2.146,11.964,.681,.818,.14)

def court(g):
 """OPP wall 416 wraps the right cheek, 666 returns to the left wing."""
 b=Face(g).rect
 for s in [-1,1]:
  for x,y,w,d,h in [(5.587*s,16.611,1.046,5.444,-1.148),
                     (12.621*s,18.85,13.277,.481,-1.687)]:
   b(STONE,x,y,(h-7.869)*.5,w,d,h+7.869)
   b(DARK,x,y,h-.091,w+.054,d+.111,.183)
   b(CAP,x,y,h+.025,w+.084,d+.132,.054)
   b(CAP,x,y+d*.5,h-.674,w+.01,.036,.018)
  for k in range(8):
   b(CAP,(6.328+1.663*k)*s,19.096,-2.301,.014,.025,1.119)
  for k in range(5):
   b(CAP,5.055*s,14.64+.96*k,-1.559,.019,.014,.782)
  # Narrow rear wells remain lower than the head of the stair.
  b('8c7b69 Concrete',12.67*s,16.203,-5.339,12.986,4.92,.127)
 # Mark the opaque area behind the two-line name on the retaining wall.
 b('b5a998 Stone',8.486,19.096,-2.343,2.113,.061,.828)

def steps(g):
 """Solar exposure and slope differ on either side of the wide landing.
    Nine tapered treads mirror the historic plan and the 2025 photo."""
 f=Face(g)
 b=f.rect
 def deck(pts,h,m=WALK):
  g.group(m)
  g.loft(*[[(x,y,t)for x,y in pts]for t in (h-.111,h)])
  g.group(STONE)
  g.loft(*[[(x*.997,y-.019,t)for x,y in pts]for t in (-5.832,h-.105)])
 deck([(-5.071,13.698),(5.071,13.698),(5.071,18.875),(-5.071,18.875)],-1.907)
 deck([(-2.708,11.414),(2.708,11.414),(2.708,13.704),(-2.708,13.704)],-1.91)
 for j in range(9):
  y=18.865+.311*j
  h=-1.907-(j+1)*.1457
  # Treads begin between the cheeks then return along the outer edges.
  r=5.065 if j<2 else 5.055+.112*(j-1)
  q=r if j<2 else r+.118
  deck([(-r,y),(r,y),(q,y+.33),(-q,y+.33)],h,PALE)
  for s in [-1,1]:b(DARK,s*(q-.163),y+.181,h-.139,.177,.242,.089)
 for x,y,h,u,v,k in RAILS:
  for dy in [-.029,-.427]:
   f.bar(METAL,(x,y,h+dy),(u,v,k+dy),.031 if dy>-.1 else .021,8)
 for s in [-1,1]:
  for y,h,low in [(17.882,-.992,-1.403),(18.272,-.992,-1.932),(20.181,-1.577,-2.635),
                  (21.853,-2.228,-3.356),(22.033,-2.228,-2.645)]:
   f.bar(METAL,(s*2.21,y,h-.033),(s*2.21,y,low),.028,8)
   if y not in [17.882,22.033]:
    g.group(DARK)
    g.cyl(s*2.21,y,low+.046,.091,.128,8)
 # Narrow transition to the existing OPP concrete path and turf.
 def patch(x0,x1,y,h,x2,x3,v,k,m):
  top=[(x0,y,h),(x1,y,h),(x3,v,k),(x2,v,k)]
  g.group(m)
  g.loft([(x,y,-5.43)for x,y,z in top],top)
 # The two arms of path 2739 join in a broad paved fan before the
 # stair. Follow their outside edges and roll into the survey surface.
 patch(-8.749,8.219,21.661,-3.227,-8.933,8.933,23.024,-3.323,WALK)
 patch(-8.933,8.933,23.024,-3.323,-9.873,10.398,24.629,-3.414,WALK)
 patch(-9.873,10.398,24.629,-3.414,-12.118,12.171,26.412,-3.488,WALK)
 for s in (-1,1):
  a,b=sorted([s*5.048,s*7.861])
  c,d=sorted([s*5.867,s*(8.219 if s>0 else 8.749)])
  patch(a,b,19.39,-3.161,c,d,21.661,-3.227,WALK)
 for s in [-1,1]:
  def strip(a,p,b,q):
   x0,x1=sorted([a[0]*s,p*s])
   x2,x3=sorted([b[0]*s,q*s])
   patch(x0,x1,a[1],a[2],x2,x3,b[1],b[2],SOD)
  p=8.219 if s>0 else 8.749
  q=10.398 if s>0 else 9.873
  r=12.171 if s>0 else 12.118
  strip((6.04,19.077,-3.149),11.31,(6.04,19.39,-3.161),11.31)
  strip((7.861,19.39,-3.161),11.31,(p,21.661,-3.227),11.33)
  strip((p,21.661,-3.227),11.33,(8.933,23.024,-3.323),11.7)
  strip((8.933,23.024,-3.323),11.7,(q,24.629,-3.414),12.631)
  strip((q,24.629,-3.414),12.631,(r,26.412,-3.488),13.86)
  # Return each bank gradually to the coarser campus elevation grid.
  for (x1,y1,z1),(x2,y2,z2) in zip(
       [(11.31,19.077,-3.149),(11.33,21.661,-3.227),(11.7,23.024,-3.323),(12.631,24.629,-3.414)],
       [(11.33,21.661,-3.227),(11.7,23.024,-3.323),(12.631,24.629,-3.414),(13.86,26.412,-3.488)]):
   pts=[(s*x1,y1,z1),(s*19.222,y1,-5.416),(s*19.222,y2,-5.416),(s*x2,y2,z2)][::s]
   g.group(SOD)
   g.loft([(x,y,-6.622)for x,y,z in pts],pts)

def lightpost(g):
 """Scrolled walk light beside the lawn. The survey does not resolve the
 full shaft, so the anchor is estimated from the aerial pole shadow."""
 x,y=13.66,26.46
 f=Face(g,x,y)
 def turn(dx,z,h,r,t,m=BLACK):
  g.group(m)
  g.cyl(x+dx,y,z,r,h,12,t)
 turn(0,-3.586,.314,.285,.265,CAP)
 turn(0,-3.159,.702,.223,.114)
 turn(0,-2.843,.106,.151,.151)
 turn(0,-1.275,3.124,.085,.066)
 for h in [-2.682,-1.012,.164]:turn(0,h,.088,.115,.117)
 def curve(o,h,r,a,b,n,t=.045):
  for i in range(n):
   def p(k):
    u=a+(b-a)*k/n
    return (o+r*cos(u),0,h+r*sin(u))
   f.bar(BLACK,p(i),p(i+1),t,6)
 curve(-.488,.25,.488,0,pi,17,.054)
 curve(-.376,.482,.193,-pi*.44,pi*1.57,15,.019)
 curve(-.329,-.006,.312,.09,pi*.519,7,.019)
 curve(-.619,.254,.288,.92,pi,8,.018)
 for h,t,r,u,m in [(.101,.299,.102,.054,BLACK),(-.075,.071,.154,.139,BLACK),
    (-.166,.137,.237,.157,BLACK),(-.247,.047,.252,.244,BLACK),
    (-.34,.153,.134,.205,'d5d7cc Globe'),(-.445,.065,.06,.129,'d5d7cc Globe')]:
  turn(-.976,h,t,r,u,m)

def planting(g):
 """Low strap leaves along the masonry and curved apron seen in May 2025."""
 from random import Random
 rand=Random(988)
 for s in [-1,1]:
  # A narrow strip, with the surveyed bank rising slightly toward the wall.
  for j in range(15):
   u=j/15
   v=(j+1)/15
   def point(t,near):
    x=6.172+4.772*t
    y=19.15 if near else (19.379 if x<7.95 else 19.51+.678*(sin(pi*t)**.55))
    return (s*x,y,-3.129-.033*(y-19.077))
   g.group('735841 Floor')
   g.poly([point(u,True),point(v,True),point(v,False),point(u,False)][::s])
  for i in range(115):
   t=rand.random()
   x=s*(6.236+4.628*t)
   y=rand.uniform(19.201,19.36 if x*s<7.95 else 19.412+.641*sin(pi*t)**.55)
   z=-3.158-.033*(y-19.077)
   h=rand.uniform(.132,.379)
   for j in range(5):
    a=rand.random()*2*pi
    r=rand.uniform(.38,.77)*h
    dx,dy=cos(a)*r,sin(a)*r
    w=rand.uniform(.022,.045)
    p=(x-w*sin(a),y+w*cos(a),z)
    q=(x+w*sin(a),y-w*cos(a),z)
    mid=(x+.27*dx,y+.27*dy,z+h*.704)
    g.group(rand.choice(['5c733c Solid','536433 Solid','819257 Solid','697d46 Solid']))
    g.poly([p,q,mid])
    g.poly([q,(x+dx,y+dy,z+h),mid])

def make():
 out={}
 for key,fn in [('90  Front and wings',elevations),('91  Side elevations',outside),
                ('92  Portico and urns',facade),('93  Recessed doors',door),
                ('94  Hipped roof',roof),('95  Retaining walls',court),('96  Steps and railing',steps),
                ('97  Scrolled walk light',lightpost),('98  Border planting',planting)]:
  g=Kit(key)
  fn(g)
  out[key]={k:a for k,a in g.groups.items()if a[1]}
 return out

if __name__=='__main__':
 result=make()
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,separators=(',',':')),encoding='utf8')
 print('Henderson',sum(len(f)for d in result.values()for _,f in d.values()),'triangles')

