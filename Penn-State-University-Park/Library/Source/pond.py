"""George Gilbert Pond Laboratory. OPP 620. See ../References/pond.
The long decorated lawn facade looks toward negative local Y. The basement
wings project beyond both ends of the hipped roof, as on the 1993 plan.
"""
from math import cos,sin,pi,hypot
from kit import Kit
X,Z,A=66.99089346,-21.86598753,.79629632679
SOLIDS=[];RAILS=[];TEXTS=[];ROUTES=[];parts={}
LAMP=9.576,-5.251,7.35
SHOTS=[
 ['pond','Pond',30,-22,7,8,-4,11.2,57],
 ['psteps','East walk',17.61,-13.44,0,11,-3.97,8,56],
 ['pdoors','Doors',12.32,-7.79,0,10.79,-4.15,6.5,62],
 ['pwreath','Relief',6.63,-9.59,13.57,3.16,-4.5,13.4,44],
 ['pcornice','Cornice',26,-10,19.54,19.44,-3.86,18.1,50],
 ['psouth','South end',56.44,-8.15,6.33,34.61,2.75,11.6,51],
 ['prear','Service side',8,30,7,-5,11,11,57],
 ['pnorth','West annex',-47,-16,12,-34,-3,11,52],
 ['proof','Roof',6,12,80,0,2.6,10,50]]
stone='e4cfb1 PondStone';ash='c4af92 PondStone';cream='f1e0c6 Trim';fine='e6d4b8 PondStone'
shade='847562 Joint';dark='524e49 Iron';gold='b39052 Iron';bronze='4a544f Iron'
tile='d4c9b8 Paving';field='626e35 Turf';sand='baa98d PondStone'
slate='646465 Shingle';cap='858583 Iron';silver='a7afb2 Iron';vent='42494b Iron'
paint='dad7c7 Trim';glass='384b5a Glass';steel='8f999b Iron';blue='25374d Iron'
eye='b2ccbf Glass'
F=4.935
# In the field image the taller top window and the lower one share a stone reveal.
SILL=9.56; EAVE=19.675;RIDGE=20.16
def start(k):
 global g
 g=Kit(k);parts[k]=g.groups
def block(m,x,y,h,w,d,t,b=0):
 g.group(m);g.box(x,y,h,w,d,t,b)
def rod(m,p,q,r,n=7):
 g.group(m);g.rod(p,q,r,n)
def body(u,v,a,b,h,mat=ash,base=-4,collide=True):
 block(mat,(u+v)/2,(a+b)/2,(base+h)/2,v-u,b-a,h-base)
 if collide:SOLIDS.append([(u+v)/2,(a+b)/2,v-u,b-a,base,h])
class Elevation:
 def __init__(self,side,y):
  self.side=side;self.y=y
 def p(self,u,v,h):
  if abs(self.side)==1:return (u,self.y+self.side*v,h)
  return (self.y+self.side*.5*v,u,h)
 def b(self,m,u,v,h,w,d,t,r=0):
  if abs(self.side)==2:w,d=d,w
  block(m,*self.p(u,v,h),w,d,t,r)
 def bar(self,m,a,b,r,n=6):
  rod(m,self.p(*a),self.p(*b),r,n)
 def crest(self,u,h,w=.31):
  b=self.b
  b(silver,u,-.136,h,1.54,.162,1.09)
  for i in (-1,1):
   b(paint,u,-.022,h+i*.486,1.55,.079,.065)
   b(paint,u+i*.64,-.029,h,.097,.071,.792)
   for k in (-1,1):b(cream,u+i*.54,-.018,h+k*.313,.104,.064,.105,.019)
  # Small molded wreath in the metal spandrel, with projecting ties.
  def pt(i):
   a=2*pi*i/12
   return (u+w*cos(a),-.002,h+w*1.06*sin(a))
  for i in range(12):self.bar(paint,pt(i),pt(i+1),.055,5)
  for i in (-1,1):self.bar(cream,(u,-.012,h+.24),(u+i*.233,.006,h+.425),.042)
 def pane(self,u,h,z,w,seed):
  b=self.b;t=z-h;mid=(z+h)*.5
  b(glass,u,-.264,mid,w,.067,t)
  for x in (-.5,0,.5):b(silver,u+x*w,-.207,mid,.064,.078,t)
  for H in [h+.01,z-.42,z-.026]:b(silver,u,-.202,H,w+.075,.085,.068)
  width=w*.49
  for i in (-1,1):
   f=((seed*7+i*11)%8)
   if f<4:continue
   for j in range((f-3)*3):
    b('978e7b Iron',u+i*w*.25,-.219,z-.501-j*.073,width-.07,.031,.047)
  b(dark,u,-.188,z+.07,w+.03,.07,.14)
  for i in range(2):b(steel,u,-.148,z+.033+i*.064,w,.035,.013)
 def window(self,u,seed,narrow=False,door=False):
  b=self.b
  w=1.12 if narrow else 1.664
  if not door:
   self.pane(u,5.707,8.04,w,seed)
   b(fine,u,-.085,5.655,w+.135,.453,.105)
   b(shade,u,-.2,8.247,w+.012,.031,.121)
  if narrow:
   self.pane(u,SILL+.035,12.39,w,seed+1)
   self.pane(u,14.12,EAVE-1.45,w,seed+2)
   b(stone,u,-.16,13.285,w+.12,.316,1.481)
   b(stone,u,-.164,EAVE-1.087,w+.116,.312,.388)
  else:
   for s in (-1,1):
    b(cream,u+s*(w/2+.099),.033,(SILL+EAVE-1.01)*.5,.135,.139,EAVE-SILL-1.01)
    b(cream,u+s*(w/2+.105),.081,SILL+.083,.229,.218,.164)
   self.pane(u,SILL+.051,12.687,w,seed+1)
   self.pane(u,13.933,EAVE-1.28,w,seed+2)
   self.crest(u,13.392)
   b(cream,u,.059,EAVE-1.01,w+.427,.186,.117)
 def pier(self,a,c,rough=False):
  b=self.b;u=(a+c)*.5;w=c-a
  b('837362 PondStone',u,-.205,6.482,w,.31,3.96)
  for i in range(9):
   h=4.811+i*.409
   split=rough and w>1.28 and i%2==0
   if split:
    for k in (-1,1):b(stone,u+k*w*.25,-.063,h,w*.5-.019,.154,.387)
   else:b(stone,u,-.063,h,w-.012,.154,.383)
  b(stone,u,-.169,(SILL+EAVE-1)/2,w,.338,EAVE-SILL-1)
  if rough:
   for i in range(17):
    H=(EAVE-SILL-1)/17
    b(fine,u,.019,SILL+(i+.5)*H,w-.013,.065,H-.029)
 def door(self,u,side):
  b=self.b
  # Painted paired leaves with small glazed panels, bronze pulls and a transom.
  b(dark,u,-.275,F+1.661,1.947,.08,3.343)
  for i in (-1,1):
   b(paint,u+i*.436,-.176,F+1.231,.854,.118,2.456,.01)
   b(paint,u+i*.915,-.143,F+1.62,.102,.173,3.272,.012)
   for j in range(4):
    for k in (-1,1):
     v=u+i*.436+k*.172;h=F+.419+j*.529
     b(silver,v,-.105,h,.31,.043,.426)
     b(glass if j==2 else paint,v,-.085,h,.261,.044,.367,.012)
   x=u+i*.12
   self.bar(gold,(x,.026,F+.847),(x,.026,F+1.277),.024,8)
   for H in (F+.85,F+1.27):self.bar(bronze,(x,-.126,H),(x,.03,H),.023)
  for j in range(4):b(glass,u+(j-1.5)*.436,-.147,F+2.837,.4,.045,.531)
  for z in (2.478,3.196):b(paint,u,-.123,F+z,1.803,.16,.116)
  b(silver,u,-.085,F+.018,1.889,.504,.052)
  v=u+side*1.346
  b(bronze,v,.097,F+1.446,.505,.088,.614,.02)
  b('b7a27a Trim',v,.15,F+1.446,.441,.028,.55)
  for k in range(6):b(dark,v,.17,F+1.576-k*.06,.198 if not k else .317,.017,.018)
  b(bronze,v,.106,F+2.629,.156,.11,.41)
  self.bar(bronze,(v,.111,F+2.633),(v,.618,F+2.766),.044)
  self.bar(bronze,(v,.136,F+2.468),(v,.444,F+2.707),.026)
  b(eye,v,.56,F+2.374,.218,.214,.51)
  for z in [2.103,2.641]:b(bronze,v,.56,F+z,.313,.298,.061,.019)
  for i in [-1,1]:
   for j in [-1,1]:b(bronze,v+i*.111,.56+j*.105,F+2.375,.023,.026,.541)
 def run(self,a,c,bays):
  b=self.b;w=c-a;u=(a+c)/2
  b(sand,u,-.34,F-1.2,w,.744,2.42)
  for h,d,t,m in [(F+.02,.626,.166,ash),(F+.169,.38,.135,fine),(8.51,.318,.22,fine),(8.949,.221,.666,stone),(9.321,.32,.082,sand),(9.429,.535,.13,cream),(9.535,.458,.061,fine),(EAVE-.793,.28,.413,stone),(EAVE-.544,.368,.091,cream),(EAVE-.39,.407,.218,ash),(EAVE-.213,.628,.147,fine),(EAVE-.069,.706,.13,cream)]:
   if bays and any(e[1]=='door' for e in bays) and h<6:continue
   b(m,u,(d-.439)/2,h,w,d,t)
  for i in range(round(w/.38)):
   b(fine,a+(i+.5)*w/round(w/.38),.097,EAVE-.404,.163,.171,.17)
  prev=a
  for j,(x,kind) in enumerate(bays):
   size={'bay':.88,'small':.609,'door':.972}[kind]
   self.pier(prev,x-size,j==0 or kind!='bay')
   if kind=='door':self.door(x,-1 if x>0 else 1)
   self.window(x,j+round(a),kind!='bay',kind=='door')
   if kind=='door':
    for k in (-1,1):b(stone,x+k*.789,-.152,(SILL+EAVE-1)*.5,.365,.314,EAVE-SILL-1)
   prev=x+size
  self.pier(prev,c,True)
  # Pierced acroteria at the perimeter of each hip.
  count=round(w/1.15)
  for i in range(count):
   x=a+(i+.5)*w/count
   b(fine,x,.18,EAVE+.074,.69,.212,.139)
   for k in (-1,1):
    self.bar(cream,(x+k*.284,.188,EAVE+.128),(x+k*.055,.188,EAVE+.343),.079,6)
   b(stone,x,.205,EAVE+.332,.136,.129,.168)

def shell():
 start('160  Masonry and plinth')
 # Front and back panels are recessed into the solid spanning each bay.
 zones=[(-32.95,-12.14,-3.37,10.619),(-12.14,-9.18,-3.875,10.88),(-9.18,12.43,-4.623,11.691),(12.43,15.41,-3.888,10.755),(15.41,36.07,-3.467,10.466)]
 for i,(u,v,a,b) in enumerate(zones):
  body(u+(.369 if not i else 0),v-(.369 if i==4 else 0),a+.359,b-.359,EAVE-.117,shade)
  # Slender angled returns close the projecting bays, even seen from above.
  for x in [u+.068,v-.068]:
   for y in [a+.245,b-.245]:
    block(stone,x,y,11.493,.137,.481,14.126)
  for y in [a,b]:block(fine,(u+v)/2,y,EAVE-.55,v-u,.633,.927)
  if i:
   prev=zones[i-1]
   body(u-.162,u+.162,min(a,prev[2])+.005,max(b,prev[3])-.005,EAVE-.083,stone,collide=False)
 start('161  Long elevations and fan ornaments')
 for side in (-1,1):
  for i,(u,v,a,b) in enumerate(zones):
   lo,hi=u+.071,v-.071
   if i in (0,4):
    centers=([-28.02+j*2.568 for j in range(6)] if not i else [18.29+j*2.579 for j in range(6)])
    bays=[(x,'bay')for x in centers]
    if side>0 and not i:bays[0]=(centers[0],'door')
    if side>0 and i==4:bays[-1]=(centers[-1],'door')
   elif i==2:
    bays=[(-6.537,'door')]+[(-3.61+j*2.78,'bay') for j in range(5)]+[(10.922,'door' if side<0 else 'small')]
   else:bays=[((u+v)/2,'small')]
   edge=b if side==1 else a
   wall=Elevation(side,edge)
   wall.run(lo,hi,bays)
   if i in (0,4):
    x=-31.114 if i==0 else 34.231
    wall.b(ash,x,.028,13.709,1.184,.121,7.615)
    wall.b(fine,x,.096,13.147,.975,.076,6.38)
    wall.crest(x,16.91,.28)
   if i==2 and side<0:
    wall.b(blue,1.594,.217,8.925,2.507,.122,.308)
    TEXTS.append([1.594,-4.925,8.925,2.362,.196,'POND LABORATORY',False,pi])
 start('162  Short elevations')
 for side,edge,a,b in [(-2,-32.95,-3.35,10.62),(2,36.07,-3.46,10.45)]:
  w=Elevation(side,edge)
  w.run(a,b,[(y,'bay')for y in [.996,3.605,6.214]])
  for y in [-1.62,8.87]:
   w.b(stone,y,.06,13.43,1.089,.119,7.095)
   w.b(ash,y,.123,13.57,.94,.06,6.93)
   w.crest(y,16.927,.293)
 start('163  Hipped roof and monitor')
 x0,x1=-33.28,36.37;y0,y1=-3.83,10.99
 y=(y0+y1)/2;L=(x0,y0,EAVE);R=(x1,y0,EAVE);P=(x1,y1,EAVE);Q=(x0,y1,EAVE)
 l=(x0+7.36,y,RIDGE);r=(x1-7.36,y,RIDGE)
 g.group(slate)
 for f in [[L,R,r,l],[R,P,r],[P,Q,l,r],[Q,L,l]]:
  g.poly(f)
 for p,q in [(L,l),(R,r),(P,r),(Q,l),(l,r)]:
  rod(cap,p,q,.084)
 for a,b,e in [(-12.3,15.56,.551),(-9.39,12.56,1.257)]:
  for d in (-1,1):
   fy=y0-e if d<0 else y1+e
   g.group(slate);g.poly([(a,fy,EAVE),(b,fy,EAVE),(b,y,RIDGE+.075),(a,y,RIDGE+.075)][::-d])
   for x in [a,b]:
    g.poly([(x,fy,EAVE),(x,y,RIDGE+.075),(x,y,EAVE-.1)])
 for u in range(-25,29,2):
  for fy in (y0,y1):rod('747677 Iron',(u,fy,EAVE+.016),(u,y,RIDGE+.023),.013,4)
 block(cap,1.666,y,RIDGE+.224,14.51,3.14,.832)
 for i in (-1,1):
  block(vent,1.666,y+i*1.583,RIDGE+.27,14.21,.054,.507)
  for j in range(4):block(cap,1.666,y+i*1.61,RIDGE+.1+.094*j,14.2,.079,.035)
  for j in range(10):block(steel,-5.301+1.56*j,y+i*1.608,RIDGE+.28,.062,.09,.513)
 block('8c8a80 Iron',1.666,y,RIDGE+.687,14.944,3.448,.106)
 SOLIDS.append([1.63,3.5,55,7,EAVE-.45,RIDGE])
 SOLIDS.append([1.66,3.57,14.9,3.44,RIDGE,RIDGE+.702])
 for u,v in [(-11.95,6.55),(14.04,6.69),(12.81,7.12)]:
  z=RIDGE-abs(v-y)*.068
  block(silver,u,v,z+.311,1.08,1.433,.918)
  block('97968d Iron',u,v,z+.802,1.22,1.57,.14)


def annex():
 start('164  Basement wings and gratings')
 # The wings on the 1993 inventory form low decks. Preserve the open upper
 # end walls and separate roof seams on both sides of the main volume.
 for a,b,p,q,h in [(-45.167,-32.91,-11.692,5.143,5.077),(36.02,45.16,-4.907,9.89,5.134)]:
  body(a,b,p,q,h-.111,ash)
  w=b-a;d=q-p
  block('85837a Concrete',(a+b)/2,(p+q)/2,h-.049,w+.076,d+.075,.119)
  for y in [p,q]:block(fine,(a+b)/2,y,h-.169,w+.11,.174,.165)
  for i in range(1,int(w/1.238)):
   block('716f6b Joint',a+w*i/int(w/1.238),(p+q)/2,h+.012,.021,d,.008)
  for i in range(1,6):block('73726f Joint',(a+b)/2,p+d*i/6,h+.011,w,.024,.009)
  for j in range(4):
   x=a+.14+(w-.28)*(j+.5)/4
   block(sand,x,p-.039,h-.873,w*.247-.03,.16,1.112)
 # Northern plant, set back slightly from the slab.
 body(-41.88,-35.046,-8.218,2.2,6.718,'797979 Iron',5.07)
 block(cap,-38.47,-3.04,6.757,7.08,10.68,.101)
 for i in range(15):
  block(vent,-41.94,-3.11,5.269+.089*i,.126,9.674,.038)
 for j in range(4):
  x=-42.898;y=-7.574+2.75*j
  block(silver,x,y,5.517,1.722,1.913,.844)
  g.group(vent);g.cyl(x,y,5.963,.662,.064,16)
  for i in range(9):block(steel,x+.136*(i-4),y,6.011,.037,.694+.123*(4-abs(i)),.027)
 # A low roof along the rear wall appears in both orthophoto and LAS.
 body(-24.7,-9.536,12.261,18.984,8.71,'847873 Fieldstone')
 block(slate,-17.118,15.625,8.778,15.654,7.097,.139)
 for side in (-1,1):
  block(fine,-17.12,15.62+side*3.498,8.75,15.686,.132,.32)
  block(fine,-17.12+side*7.787,15.62,8.736,.134,7.122,.35)
 for i in range(9):
  block(dark,-23.99+i*1.712,19.11,6.481,1.436,.089,2.496)
  for j in range(15):
   block('675c53 Iron',-23.99+i*1.712,19.181,5.36+j*.157,1.42,.079,.064)
 for a,b,y0,y1,h in [(-39.3,-32.931,-13.053,-12.87,5.75),(-39.38,-39.21,-12.94,-11.739,5.75),(38.128,44.897,12.869,13.203,4.22)]:
  body(a,b,y0,y1,h,sand)
  block(fine,(a+b)/2,(y0+y1)/2,h+.035,b-a+.083,y1-y0+.088,.119)
 # The descending service wells sit below the resolution of the game DEM.
 for x,y,w,d in [(-36.27,-12.322,5.8,1.127),(-33.502,8.93,1.1,4.86)]:
  block(dark,x,y,5.152,w,d,.122)
  for j in range(14):
   block(cap,x-w/2+w*(j+.5)/14,y,5.217,.036,d,.032)
 start('165  Graded door approaches')
 def deck(a,b,y0,h0,y1,h1):
  g.group(tile);pts=[(a,y0,h0),(b,y0,h0),(b,y1,h1),(a,y1,h1)]
  if y0>y1:pts.reverse()
  g.loft([(u,v,min(h0,h1)-1.39) for u,v,z in pts],pts)
 for x,y,d,z,s,w,title in [
   (-6.538,-4.601,-11.652,4.63,-1,2.418,'Pond north walk'),
   (10.922,-4.592,-12.854,4.519,-1,2.489,'Pond south walk'),
   (-6.535,11.543,17.459,4.603,1,2.071,'Pond rear'),
   (31.185,10.4,15.383,4.204,1,2.061,'Pond service')]:
  k=y+1.46*s
  deck(x-w*.5,x+w*.5,y,F,k,F-.016)
  if x<30:
   deck(x-w*.5,x+w*.5,k,F-.016,d,z)
   ROUTES.append([title,[[x,d+s*1.95],[x,y+s*.54]],F])
  else:
   for i in range(4):
    v=k+.32*i
    deck(x-w*.5,x+w*.5,v,F-.17-i*.162,v+.321,F-.17-i*.162)
   deck(x-w*.5,x+w*.5,k+1.28,F-.67,d,z)
   ROUTES.append([title,[[x,d+.715],[x,y+.54]],F])
   for f in (-1,1):
    a=x+f*.977
    rail=[a,k-.205,F+.878,a,k+1.545,F+.131]
    rod(dark,rail[:3],rail[3:],.035,9)
    RAILS.append(rail)
    for t in (0,.31,.68,1):
     u=k-.205+t*1.75;H=F+.878-.747*t
     rod(dark,(a,u,H),(a,u,H-1.104),.028)
   for j in (-1,1):block(fine,x+j*1.109,k+.45,4.281,.181,2.697,.945)
 # Low light-well covers either side of the lawn doors.
 for u in (-4.21,8.6):
  block(ash,u,-5.39,4.883,1.578,1.382,.492)
  block(slate,u,-5.39,5.126,1.597,1.406,.059)
  for i in range(6):block(steel,u-.698+i*.279,-5.394,5.162,.019,1.394,.026)
def make():
 SOLIDS.clear();RAILS.clear();TEXTS.clear();ROUTES.clear();parts.clear()
 shell();annex()
 return {k:{m:r for m,r in groups.items() if r[1]}for k,groups in parts.items()}

