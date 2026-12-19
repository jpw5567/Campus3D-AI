"""Edward Steidle Building. OPP 1147. Coordinates in metres from Old Main.
The lower masonry, drum and glass panes are independently editable skins.
Reveals, ornaments and hidden wall thickness are visual approximations.
"""
from math import sin,cos,pi,sqrt,radians,atan2,hypot
from kit import Kit
X,Z,A=-23.88,311.69,-.7785
U,V=4.94,-19.018
F=3.347
SOLIDS=[];RAILS=[];TEXTS=[];ROUTES=[];parts={}
LAMP=(U,-22.95,5.44)
SHOTS=[
 ['steidle','Steidle',4.94,-56,6.4,4.94,-17,10.58,61],
 ['ststeps','Steps',1.1,-32,0,4.85,-21,7.3,69],
 ['stdoors','Portico',4.95,-25.43,0,4.94,-21.48,5.457,71],
 ['stdome','Dome',-6.5,-33,16,5,-19,16.1,46],
 ['stside','East',47,12,6.2,35,0,6.3,68],
 ['stglass','Addition',5.4,40,4.85,5.4,21,8.65,78],
 ['strear','Rear doors',-1,30,0,6,22,2.6,65],
 ['stlink','Hosler',-40.44,27.6,15.02,-30.67,6.78,3.81,61],
 ['stroof','Roof',-12,30,79,0,0,8,54]]
brick='eddacd BotBrick';deep='cdb5ab BotBrick';terra='dfc4b0 BotBrick'
cream='eadbc1 PondStone';pale='f7ecd3 PondStone';dull='c6b398 PondStone';shadow='917e68 PondStone'
joint='806f5b Trim';ash='b8aea0 Paving';tread='d7c6ac Paving';white='fff4d4 Trim'
metal='3a4245 Iron';iron='353536 Iron';tin='a3a8a5 Iron';gold='ad8547 Iron'
roof='c5c5c1 Shingle';jade='88afae Iron';verd='54787c Iron';navy='152c45 Trim'
glass='31414a Glass';pane='5d8aa0 Glass';ref='427187 Glass';spandrel='a4ccd0 Trim'
REVEAL=.125
def start(label):
 global g
 g=Kit(label);parts[label]=g.groups
def box(m,x,y,h,w,d,t,b=0):
 g.group(m);g.box(x,y,h,w,d,t,b)
def solid(x,y,w,d,a,b):SOLIDS.append([x,y,w,d,a,b])
def mass(m,l,r,a,b,z0,z1,hit=False):
 box(m,(l+r)*.5,(a+b)*.5,(z0+z1)*.5,r-l,b-a,z1-z0)
 if hit:solid((l+r)*.5,(a+b)*.5,r-l,b-a,z0,z1)
def cy(m,x,y,a,b,r,R=None,n=32):
 g.group(m);g.cyl(x,y,(a+b)*.5,r,b-a,n,top=R)
def rod(m,a,b,r=.026,n=7):
 g.group(m);g.rod(a,b,r,n)
def point(theta,r,h):return U+r*sin(theta),V-r*cos(theta),h
def drum(m,z,Z,r,R=None,n=64):
 cy(m,U,V,z,Z,r,R,n)
class Face:
 # e is the horizontal tangent, n the outward normal.
 def __init__(self,x,y,q=0):
  self.x,self.y,self.c,self.s,self.q=x,y,cos(q),sin(q),q
 def pt(self,u,v,h):return self.x+u*self.c+v*self.s,self.y+u*self.s-v*self.c,h
 def fill(self,m,u,v,h,w,d,t):
  g.group(m)
  if abs(self.s*self.c)<1e-7:
   if abs(self.s)>.5:w,d=d,w
   g.box(*self.pt(u,v,h),w,d,t)
  else:
   g.loft(*[[self.pt(u+i*w*.5,v+j*d*.5,H) for i,j in ((-1,1),(1,1),(1,-1),(-1,-1))] for H in [h-t*.5,h+t*.5]])
 def sign(self,u,v,h,w,t,s,dark=True):
  x,y,_=self.pt(u,v,h)
  TEXTS.append([x,y,h,w,t,s,dark,pi+self.q])
 def arch(self,m,u,h,w,rise,v,thick):
  p=lambda i,j:self.pt(u+i*w*.5,v,h+rise*(1-i*i)+thick*j)
  g.group(m)
  for i in range(-4,4):
   a,b=i/4,(i+1)/4;g.poly([p(a,0),p(b,0),p(b,1),p(a,1)])
 def window(self,u,z,w=1.5,t=2.21,top=False,base=False,cut=False):
  B=self.fill;h=z+t/2
  B('443934 Trim',u,.015,h,w+.185,.07,t+.19)
  B(glass,u,.061,h,w,.06,t)
  for side in [-1,1]:
   B(white,u+side*(w+.048)*.5,.095,h,.068,.085,t+.09)
   B(white,u,.096,h+side*t*.5,w+.092,.083,.058)
  for j in (-1,0,1):
   B(white,u+w*j/4,.104,h,.022 if j else .03,.029,t)
   B(white,u,.105,h+t*j/4,w,.032,.026 if j else .046)
  B(cream,u,.098,z-.087,w+.28,.279,.112)
  if top or base:
   self.arch(glass,u,z+t,w,.131,.087,0.01)
   self.arch(cream if cut else deep,u,z+t+.017,w+.21,.142,.108,.185)
   self.arch(white,u,z+t,w+.06,.136,.118,.047)
  if top:
   B(deep,u,.032,16.02,w+.18,.073,.12)
   B(terra,u,.064,16.084,w+.29,.107,.042)
  if z>7 and z<10 and not cut:
   B(terra,u,.043,z+t+.202,w+.26,.117,.282)
   B(cream,u,.106,z+t+.228,.226,.15,.298)
   B(pale,u,.14,z+t+.39,.285,.164,.043)
  if 3<z<6:
   B(cream,u,.035,z-.508,w+.113,.119,.761)
   B(dull,u,.107,z-.523,w-.134,.041,.523)
   B(cream,u,.134,z-.523,w-.234,.035,.427)
 def section(self,centers,end=False,below=True):
  B=self.fill
  for u in centers:
   if below:self.window(u,.545,1.47,1.862,base=True)
   if end:
    B(cream,u,.018,7.12,3.961,.05,8.745)
    for s in [-1,1]:
     B(cream,u+s*1.75,.105,7.16,.53,.205,8.55)
     B(pale,u+s*1.75,.13,11.132,.646,.311,.18)
     for k in [-1,0,1]:B(shadow,u+s*1.75+.143*k,.212,10.84,.035,.034,.36)
   self.window(u,4.093,1.459,2.294)
   self.window(u,8.047,1.459,2.283,cut=end)
   self.window(u,12.48,1.527,2.317,top=True,cut=end)
   if end:B(cream,u,.062,15.7,1.65,.191,.515)
 def door(self,u,z,w=2.1,t=2.76,stone=False):
  B=self.fill;h=z+t/2
  finish=cream if stone else tin
  B(metal,u,.029,h,w+.185,.137,t+.168)
  for f in [-1,1]:
   a=u+f*w*.25
   B(finish,a,.097,h,w*.493,.09,t)
   if stone:
    for k in range(5):
     b=z+.27+k*.404
     B(dull,a,.156,b,w*.398,.04,.342)
     B(pale,a,.19,b,w*.354,.034,.267)
    B(glass,a,.166,z+2.38,w*.412,.063,.401)
    for k in [-1,0,1]:B(white,a+k*w*.098,.212,z+2.38,.029,.04,.426)
   else:
    B(glass,a,.135,h+.057,w*.425,.041,t-.285)
    B(metal,u+f*.145,.215,z+1.18,.041,.09,.49)
   x=u+f*.137
   rod(gold if stone else tin,self.pt(x,.255,z+.835),self.pt(x,.255,z+1.36),.024,9)
   for j in [.85,1.338]:rod(gold if stone else tin,self.pt(x,.167,z+j),self.pt(x,.26,z+j),.028)
   B(finish,u+f*(w*.5+.102),.129,h,.166,.27,t+.285)
  B(finish,u,.137,z+t+.1,w+.388,.28,.203)
  B(pale if stone else metal,u,.162,z+t+.237,w+.554,.372,.086)
  B(ash,u,.147,z+.009,w+.257,.388,.018)
def radial(t,r):
 x,y,_=point(t,r,0);return Face(x,y,t)
def cornice(f,l,r):
 B=f.fill;u=(r+l)*.5
 for h,y,d,t,m in [(2.92,.022,.214,.224,dull),(3.072,.036,.273,.09,cream),(11.625,.041,.184,.123,shadow),(11.798,.124,.31,.255,dull),(11.994,.147,.493,.147,cream),(12.134,.169,.56,.123,shadow),(12.205,.166,.583,.059,cream),(16.44,.013,.22,.13,deep),(16.669,.031,.203,.134,dull),(16.79,.055,.244,.136,cream)]:
  B(m,u,y,h,r-l+.17,d,t)
def pitched(l,r,v,w,ridge,at=16.359,peak=16.84,swap=False):
 def p(x,y,z):return (y,x,z) if swap else (x,y,z)
 g.group(roof)
 for a,b,za,zb in ((v,ridge,at,peak),(ridge,w,peak,at)):
  g.loft(*[[p(x,y,h-k) for x,y,h in ((l,a,za),(r,a,za),(r,b,zb),(l,b,zb))] for k in [.13,0]])
def hall():
 start('170 Historic masonry and wings')
 # Window setbacks on Pollock are retained from the original unsimplified ring.
 for l,r,a,b in [(-26.2,-15.58,-19.8,20.18),(-15.58,-4.63,-19.35,-4.4),(-4.63,14.55,-19.7,-4.4),(14.55,25.99,-19.343,-4.4),(25.99,35.96,-19.775,20.18),(-15.58,-13.81,-5,20.13),(24.61,25.99,-5,20.19)]:
  mass(cream,l,r,a,b,-2,2.96,True)
  mass(brick,l,r,a,b,2.96,16.335,True)
  mass(brick,l,r,a,a+.99,16.33,16.72)
  mass(dull,l,r,a+.01,a+.99,16.72,16.81)
  cornice(Face(0,a),l,r)
 for s in [-1,1]:
  l,r=((-26.2,-13.81) if s<0 else (24.61,35.96))
  x=l if s<0 else r
  pitched(-4.6,20.16,l,r,(l+r)*.5,swap=True)
  mass(brick,l,r,19.19,20.18,16.32,16.72)
  mass(brick,x-.84*(s>0),x+.84*(s<0),-19.76,20.18,16.32,16.72)
  cornice(Face(0,20.18,pi),-r,-l)
  cornice(Face(x,0,s*pi/2),-19.76,19.76)
  a=U+s*26.6
  Face(0,-19.8 if s<0 else -19.775).section([a],True,False)
  Face(0,-19.35 if s<0 else -19.343).section([U+s*t for t in (11.28,14.086,16.963,19.79)],below=False)
  Face(0,-19.7).section([U+s*8.16],below=False)
  f=Face(0,-19.7);f.window(U+s*4.86,4.093);f.window(U+s*4.86,8.047)
  for t in (8.16,11.28,14.086,16.963,19.79,26.6):
   basement=Face(0,-19.82 if t>21 else -19.7 if t<10 else -19.35)
   basement.window(U+s*t,1.08,1.426,1.449,base=True,cut=True)
  f=Face(0,20.18,pi);f.section([-U-24.9*s-1.971,-U-24.9*s+1.971])
  # high vertical strip behind the outside return
  chimney=l+1.01 if s<0 else r-1.01
  mass(brick,chimney-.49,chimney+.49,18.04,19.85,16.3,18.938)
  box(cream,chimney,18.961,18.979,1.112,1.942,.123)
  f=Face(x,0,s*pi/2)
  ys=[.24+3.445*k for k in range(-5,6)]
  f.section([s*t for t in ys if (s>0 or t>4.04) and abs(t)>.5])
  if s>0:f.section([.24],below=False)
  if s<0:
   for y in ys:
    if y<=4.04:
     f.window(-y,4.093);f.window(-y,8.047);f.window(-y,12.48,top=True)
  f.door(.24*s,.17 if s>0 else -.29,1.826,2.361)
  f.fill(cream,.24*s,.22,2.866,2.587,.475,.172)
 pitched(-26.18,35.92,-19.45,-4.1,-11.13)


def addition():
 start('175 2016 curtain wall and triple entrance')
 # Face locations from OPP. Eleven two-light bays separated by a stepped stone screen.
 l,r=-12.61,24.139;back=22.56;xc=(l+r)/2;dx=(r-l-.737)/11
 mass('35414c Trim',l,r,-4.5,22.075,-2,15.84,True)
 f=Face(0,22.129,pi);B=f.fill
 for j in range(11):
  x=xc+(j-5)*dx
  B(metal,-x,-.03,7.744,dx,.114,16.4)
  for k in range(4):
   b=[-.45,3.071,7.041,11.29][k];t=[2.408,6.667,10.858,15.849][k]
   if not k and abs(j-5)<2:
    f.door(-x,-.445,2.037,2.542)
    continue
   for s in [-1,1]:
    u=-x+s*dx*.216
    B(ref if (j+k+s)%3 else pane,u,.026,(b+t)*.5,dx*.413,.138,t-b)
    B(spandrel,u,.103,t-.497,dx*.413,.037,.98)
    if k==3:B(tin,u,.138,t-1.12,dx*.405,.08,.043)
   B(metal,-x,.115,(b+t)*.5,.083,.21,t-b)
  B(metal,-x,.117,9.243,.077,.21,12.487)
  for h in [2.741,6.981,11.151,15.916]:
   B(spandrel,-x,.085,h,dx,.064,.661)
  B(cream,-x,.211,15.772,dx,.399,.527)
  B(dull,-x,.211,15.468,dx-.3,.435,.064)
 for j in range(12):
  u=-l-.368-j*dx
  B(cream,u,.193,7.917,.45,.509,16.869)
  B(cream,u,.43,5.183,.659,.126,11.412)
  B(dull,u,.476,1.104,.689,.077,3.211)
  for i in range(14):
   B(dull,u,.498 if i<10 else .45,.363+i*1.086,.657 if i<10 else .45,.011,.012)
  if 4<=j<=7:
   B(metal,u,.601,1.922,.161,.193,.435)
   B(pale,u,.611,1.69,.118,.141,.027)
 B(cream,-xc,.251,2.722,r-l,.572,.758)
 B(cream,-xc,.184,16.266,r-l,.536,.679)
 B(pale,-xc,.226,16.633,r-l+.01,.545,.078)
 B(tin,-xc,-.21,16.598,r-l,.601,.142)
 f.sign(-xc,.561,2.735,7.4,.29,'E D W A R D  S T E I D L E  B U I L D I N G')
 # Vertical glazed reveals between the new bays and the old wings.
 for a,b in [(-13.83,l),(r,24.66)]:
  mass(ref,a,b,-4.51,19.663,-2,15.87,True)
  for h in (2.99,7.05,11.34,15.45):
   box(spandrel,(a+b)*.5,19.695,h,b-a,.105,.837)
  for j in [-1,1]:
   x=a+.06 if j<0 else b-.06
   box(metal,x,19.811,7.84,.104,.31,16.61)
 for x in [l,r]:
  box(cream,x,20.978,7.995,.165,3.238,17.217)
  solid(x,21.115,.232,3.006,-2,16.6)
 solid(xc,22.302,r-l,.473,-2,16.642)
 start('176 Mechanical penthouse and 110 foot skylight')
 mass('dbe1df Trim',-14.17,24.111,-4.33,18.712,15.82,18.914)
 # North sloping glazed ribbon. Measured 33.53 m span.
 a,b=U-16.765,U+16.765
 for l,r in [(-22.524,a),(b,32.38)]:
  mass(tin,l,r,-3.808,5.194,16.316,19.974)
  box(cream,(l+r)/2,-3.79,19.816,r-l,.162,.323)
 mass(tin,a,b,-4.321,-.224,18.84,20.121)
 g.group(pane)
 g.loft(*[[(a,-4.32,20.101+d),(b,-4.32,20.101+d),(b,-.127,21.122+d),(a,-.127,21.122+d)] for d in [-.107,0]])
 for i in range(30):
  x=a+i*(b-a)/29
  rod(tin,(x,-4.366,20.123),(x,-.107,21.157),.046)
 for l,r,d,e in [(-14.385,24.279,-.131,8.302),(-14.385,-11.831,8.302,18.674),(-2.735,12.851,8.302,18.674),(21.926,24.279,8.302,18.674),(-11.831,-2.735,17.113,18.674),(12.851,21.926,17.113,18.674)]:
  mass('dddeda Trim',l,r,d,e,18.863,21.418)
 box(cream,4.947,18.73,21.241,38.279,.15,.399)
 for j in range(17):
  x=-13+2.25*j
  box('d2d8d9 Trim',x,18.722,18.653,2.214,.17,4.562)
  box('9ca5ac Iron',x,18.861,17.634,2.029,.15,1.444)
  for k in range(11):box('c2c8cc Iron',x,18.966,17.021+.126*k,2.024,.086,.046)
 for x in [-6.957,17.54]:
  for j in [-1,0,1]:
   xx=x+j*2.68
   box('bcbfc3 Trim',xx,12.813,18.968,1.738,6.377,.145)
   for k in (12.77,):
    cy(tin,xx,k,18.986,19.246,.855,n=16)
    cy(metal,xx,k,19.236,19.253,.773,n=16)
    for l in range(8):
     t=l*pi/8;rod(tin,(xx-.78*sin(t),k-.78*cos(t),19.271),(xx+.78*sin(t),k+.78*cos(t),19.271),.018,4)
def ramps():
 start('177 Thresholds, pavement and flanking planters')
 def patch(q,h1,h2):
  g.group(ash)
  g.loft(*[[(x,y,h+k)for (x,y),h in zip(q,(h1,h1,h2,h2))] for k in [-.72,0]])
 patch([(0.099,22.175),(10.96,22.175),(10.96,24.187),(.099,24.187)],-.445,-.465)
 patch([(.099,24.187),(10.96,24.187),(10.96,26.05),(.099,26.05)],-.465,-.566)
 for a,b in [(-12.5,-.22),(11.247,23.87)]:
  mass(dull,a,b,22.56,23.59,-1.39,-.355)
  mass('617031 Turf',a+.14,b-.14,22.588,23.435,-.387,-.247)
  for j in range(24):
   x=a+.27+(b-a-.54)*j/23
   cy('596936 Turf' if j%3 else '758342 Turf',x,23.045,-.264,-.068+sin(j*14)*.043,.315,.196,6)
 ROUTES.append(['Rear doors',[[5.75,25.71],[5.75,23.172]],-.455])
 patch([(35.87,1.43),(35.87,-.956),(37.48,-.956),(37.48,1.43)],.178,.163)
 patch([(37.48,1.43),(37.48,-.956),(41.875,-.956),(41.875,1.43)],.163,-.117)
 ROUTES.append(['East',[[42.05,.23],[36.501,.23]],.171])
 start('178 Low connection toward Hosler')
 for l,r,v,w,h in [(-46.364,-26.22,-14.39,-5.126,3.141),(-41.266,-28.77,-5.126,4.016,3.336),(-36.193,-28.77,4.016,11.33,3.277)]:
  mass(brick,l,r,v,w,-1.072,h-.118,True)
  mass('a4a39c Shingle',l,r,v,w,h-.118,h)
 # Open recess is low in the laser data. Only perimeter parapets here.
 for l,r in [(-36.19,-35.78),(-29.16,-28.77)]:
  mass(brick,l,r,11.33,18.969,-1,3.72,True)
  mass(cream,l-.064,r+.064,11.33,18.986,3.72,3.845)
 for l,r in [(-36.19,-35.78),(-29.16,-28.77)]:mass(cream,l-.05,r+.05,4.04,11.36,3.271,3.811)
 mass(brick,-35.78,-29.16,18.53,18.97,-1,3.72,True)
 mass(cream,-35.78,-29.16,18.485,18.995,3.72,3.838)
 # The separate inner survey ring is an open well with a low bottom.
 mass(ash,-35.81,-29.16,11.215,18.539,-1.6,-1.3)
 mass(dull,-35.809,-29.15,11.13,11.322,-1.39,3.28,True)
 for x in [-35.842,-29.122]:mass(dull,x-.12,x+.12,11.21,18.54,-1.39,2.7)
 mass(dull,-35.86,-29.131,18.498,18.625,-1.39,2.7)
 for x in [-41.062,-36.45,-29.01]:
  mass(dull,x-.138,x+.138,-5.081,3.987,3.33,3.74)
 for v in (-5.05,3.91):mass(dull,-41.236,-28.82,v-.105,v+.101,3.28,3.712)
 Face(-36.195,0,-pi/2).door(-5.402,-.306,1.665,2.38)
 for u in (-31.32,-34.21,-38.995,-43.48):
  box(dull,u,-14.46,2.698,1.728,.156,.587)
  box(metal,u,-14.556,2.713,1.56,.085,.422)
def make():
 SOLIDS.clear();RAILS.clear();TEXTS.clear();ROUTES.clear();parts.clear()
 hall();porch();addition();ramps()
 return {k:{m:r for m,r in groups.items() if r[1]}for k,groups in parts.items()}


def porch():
 start('171 Curved forecourt and four rails')
 # The ring on the GIS façade is the overhanging drum. It is NOT a wall on the steps.
 F0=F
 def semi(r,h,a):
  g.group(tread)
  q=[point(-pi*.5+pi*i/56,r,h)[:2]for i in range(57)]
  g.loft(*[[(x,y,z) for x,y in q] for z in [a,h]])
 for j in range(10):
  r=9.402-.386*j;h=F0-(9-j)*.138
  semi(r,h,1.28 if j==0 else h-.198)
  g.group(ash)
  for i in range(56):
   a=-pi*.5+pi*i/56;b=a+pi/56
   g.poly([point(a,r+.006,h-.05),point(b,r+.006,h-.05),point(b,r+.006,h-.02),point(a,r+.006,h-.02)])
 for angle in [-52,-23,23,52]:
  a=radians(angle)
  x=point(a,5.988,F0+.902);y=point(a,9.455,F0-.422)
  rod(iron,x,y,.032,10);RAILS.append([*x,*y])
  for i in range(24):
   t=.014+.0422*i
   r=5.988+(9.455-5.988)*t
   h=x[2]+(y[2]-x[2])*t
   rod(iron,point(a,r,h-1.221),point(a,r,h),.012 if i%8 else .024,6)
  for low in [.314,.607]:
   rod(iron,point(a,6.1,x[2]-low),point(a,9.31,y[2]-low+.073),.014)
 ROUTES.extend([['Steidle Pollock center',[[U,-31.2],[U,-22.78]],F0],['Steidle left arc',[point(.576,r,0)[:2] for r in (10.98,5.357,3.755)],F0]])
 start('172 Rotunda and Mineral Industries doors')
 drum(cream,F0-.14,11.064,2.871)
 for k in range(-6,7):
  a=k*.434;b=sqrt(2.865**2-a*a)
  solid(U+a,V-b*.5,.449,b,-3,11.22)
 for lo,hi,r,m in [(F0,F0+.204,2.925,dull),(6.41,6.55,2.97,cream),(6.55,6.62,3.005,shadow),(7.52,7.584,2.91,dull),(10.664,10.973,2.958,dull)]:
  drum(m,lo,hi,r)
 front=radial(0,2.878)
 front.door(0,F0,1.692,2.743,True)
 front.fill(dull,0,.111,6.3,2.375,.229,.263)
 front.fill(cream,0,.232,6.48,2.292,.42,.198)
 front.sign(0,.449,6.473,1.972,.111,'EDWARD STEIDLE BUILDING')
 for j in [-1,0,1]:
  f=radial(.835*j,2.867)
  f.window(0,8.01,1.341,2.238)
  if j:
   f.window(0,4.13,1.334,2.254)
   t=.491*j
   x,y,_=point(t,3.256,0)
   rod(iron,point(t,2.801,5.616),point(t,3.276,5.616),.025)
   cy(iron,x,y,5.44,5.73,.232,.046,8);cy(iron,x,y,4.962,5.093,.021,.162,8)
   cy(pale,x,y,5.09,5.462,.148,.19,8)
   for k in range(4):
    a=k*pi*.5
    rod(iron,(x+.145*cos(a),y+.145*sin(a),5.088),(x+.19*cos(a),y+.19*sin(a),5.454),.016)
 for j,letter in enumerate('MINERAL INDUSTRIES'):
  if letter!=' ':radial((8.5-j)*.065,2.886).sign(0,.005,7.097,.19,.207,letter)
 for j in range(6):
  a=radians(-75+j*30)
  x,y,z=point(a,5.403,F0)
  cy(dull,x,y,z,z+.178,.647,n=16)
  for m,l,r,r1,r2 in [(cream,.178,.252,.613,.613),(shadow,.252,.291,.535,.535),(pale,.291,.404,.566,.509),(cream,.404,.479,.48,.473),(dull,.479,.531,.495,.495),(cream,.531,6.953,.47,.399),(dull,6.953,7.026,.421,.421),(cream,7.026,7.384,.409,.421),(pale,7.384,7.449,.46,.464),(cream,7.449,7.701,.455,.552),(dull,7.701,7.813,.581,.59)]:
   cy(m,x,y,z+l*.973,z+r*.973,r1,r2,24)
  for k in range(16):
   angle=k*pi/8
   rod(dull,(x+.443*cos(angle),y+.443*sin(angle),F0+7.276),(x+.55*cos(angle),y+.55*sin(angle),F0+7.523),.032)
  radial(a,5.403).fill(cream,0,0,10.979,1.118,1.113,.158)
  solid(x,y,1.005,1.005,F0,11.03)
 start('173 Frieze medallions and drum')
 for m,l,r,R in [(dull,11.028,11.127,6.303),(pale,11.127,11.222,6.381),(cream,11.222,11.829,6.282),(dull,11.829,11.892,6.372),(pale,11.892,11.978,6.468),(shadow,11.978,12.182,6.536),(brick,12.182,16.625,5.854),(deep,16.625,16.747,5.973),(shadow,16.747,16.814,6.002),(brick,16.814,18.133,5.633),(dull,18.133,18.254,5.691)]:
  drum(m,l,r,R)
 for i in range(-9,10):
  a=i*pi/20
  f=radial(a,6.28)
  for j in [-1,1]:
   f.fill(dull,j*.417,.042,11.521,.123,.079,.529)
   f.fill(pale,j*.375,.094,11.516,.026,.052,.494)
  rod(dull,point(a,6.235,11.521),point(a,6.331,11.521),.213,16)
  rod(cream,point(a,6.33,11.521),point(a,6.354,11.521),.183,16)
  for k in range(8):
   ang=k*pi/4
   rod(pale,f.pt(.04*sin(ang),.08,11.52+.04*cos(ang)),f.pt(.137*sin(ang),.081,11.52+.137*cos(ang)),.029,6)
 for i in range(-21,22):
  radial(i*pi/44,6.308).fill(cream,0,.078,11.833,.184,.302,.184)
 for i in [-1,0,1]:
  a=i*pi/3;f=radial(a,5.86)
  f.window(0,12.386,1.367,2.505,True,cut=True)
  for s in [-1,1]:f.fill(cream,.85*s,.055,13.73,.163,.183,2.826)
  f.fill(cream,0,.084,15.872,1.469,.164,.832)
  rod(shadow,point(a,6.027,15.805),point(a,6.106,15.805),.37,16)
  rod(pale,point(a,6.1,15.805),point(a,6.128,15.805),.301,16)
  rod(dull,point(a,6.125,15.805),point(a,6.148,15.805),.224,16)
 for i in range(12):
  f=radial(i*pi/6,5.633)
  f.fill(dull,0,.019,17.5,1.451,.06,.717);f.fill(cream,0,.06,17.5,1.29,.04,.596)
  for j in [-1,1]:rod(dull,f.pt(j*.6,.088,17.64),f.pt(0,.092,17.334),.027)
 start('174 Patinated dome and lantern')
 drum(metal,18.245,18.611,5.025)
 for i in range(48):
  radial(i*pi/24,5.04).fill(verd,0,0,18.47,.065,.093,.423)
 rings=[(18.59,5.071),(18.743,4.938),(18.774,4.56),*[(15.688+sqrt(5.329**2-r**2),r) for r in (4.37,3.85,3.25,2.72,2.13,1.623,1.092)]]
 for (a,r),(b,q) in zip(rings,rings[1:]):
  drum(jade,a,b,r,q)
  for j in range(32):
   ang=j*pi/16
   rod(verd,point(ang,r,a),point(ang,q,b),.019,5)
 drum(metal,20.91,21.288,1.121);drum(verd,21.288,21.39,1.152)
 drum(verd,21.39,21.584,1.141,.811);drum(verd,21.584,21.709,.811,.42)
 drum(verd,21.709,21.738,.42,.061)
