"""Willard Building 1203. Dimensions in metres, heights relative to Old Main.
+Y faces Willard Steps. +X faces Pollock Road. See References/willard.
"""
from kit import Kit,pi,sin,cos

X,Z,A=54.47268679,254.12513028,-.7745-pi/2
SHOTS=[
 ['willard','Willard',-3.5,54.2,5.64,-3.5,37.3,7.75,65],
 ['wisteps','Steps',-8.67,48,3.2,-3.4,39.45,3.14,57],
 ['widoors','Doors',-4.78,42.64,4.55,-3.68,37.25,4.397,60],
 ['wiend','Ramp',36.8,34,4.2,27.4,27.8,4.44,56],
 ['wimedia','Media',64,-19.67,8.3,34,-19.67,8.91,52],
 ['wipillars','Portal',43.75,-21,5.86,34.58,-19.66,7.484,61],
 ['wiglass','Link',40.3,9.75,6.44,23.84,7.45,8.05,59],
 ['wicourt','Court',-23,1.8,10.4,6,5.56,5.9,53],
 ['wiroof','Roof',46,39,106,0,0,7,52]]
SOLIDS=[]
RAILS=[]
TEXTS=[]
parts={}
brick='ffffff BotBrick'
stone='d8cab2 Stone'
trim='ebe2ce Trim'
frame='e2e2dd Steel'
shadow='ada696 Concrete'
dark='24282e Iron'
gold='ac8349 Brass'
grey='b7b0a5 Concrete'
pave='b9b3a9 Paving'
glass='586f7f Glass'
blue='40596f Glass'
roof='77777a Slate'
tar='70676a Slate'
copper='687a7b Steel'
def start(n):
 global k
 k=Kit(n)
 parts[n]=k.groups
def b(m,x,y,h,w,d,t,r=0):
 k.group(m)
 k.box(x,y,h,w,d,t,r)
def slab(m,x,y,base,top,w,d):
 b(m,x,y,(base+top)/2,w,d,top-base)
def tube(m,x,y,h,r,d,t=None,n=10):
 k.group(m)
 k.cyl(x,y,h,r,d,n,t)
def rod(m,a,z,r,n=6):
 k.group(m)
 k.rod(a,z,r,n)
def orient(angle):
 c,s=round(cos(angle)),round(sin(angle))
 for vv,_ in k.groups.values():
  for i,(x,y,h) in enumerate(vv):vv[i]=(x*c-y*s,y*c+x*s,h)


M=-3.48
P=19.66
LH=2.86
LAMP=(M,39,5.78)
ROUTES=[['Willard steps',[[-4.65,47.8],[-4.65,38.15]],LH],
        ['Willard Pollock',[[48,-18.01],[35.4,-18.01]],3.31],
        ['Willard west door',[[34,25.04],[28,25.04]],LH]]
def volume(a,b_,c,d,z,mat=brick,rooftop=roof):
 x,y,w,t=(a+b_)/2,(c+d)/2,b_-a,d-c
 SOLIDS.append([x,y,w,t,-4,z])
 slab(mat,x,y,-4,z-.11,w-.37,t-.37)
 b(rooftop,x,y,z-.064,w+.07,t+.07,.128)
 for s in (-1,1):
  b(copper,x+s*(w/2-.03),y,z+.075,.138,t+.055,.154)
  b(copper,x,y+s*(t/2-.03),z+.075,w+.055,.138,.154)

def skin(x,y,w,top=15.67,low=1.88,m=brick):
 # Offset the field brick slightly so glazing sits behind the projecting piers.
 slab(m,x,y-.175,low,top,w,.13)
 slab(grey,x,y-.1,-4,low,w,.2)
 b(stone,x,y-.039,low-.093,w,.19,.186)
 b(trim,x,y-.059,top-.362,w+.016,.19,.714)
 b(frame,x,y,top-.024,w+.05,.267,.118)

def panel(x,y,h,w,t,level,mat=glass):
 b(mat,x,y-.055,h,w,.067,t)
 for s in [-1,1]:
  b(frame,x+s*(w/2-.038),y+.002,h,.076,.158,t)
  b(frame,x,y+.007,h+s*(t/2-.048),w-.149,.153,.096)
 if level==0:b(frame,x,y+.008,h+.397,w,.155,.064)
 b(trim,x,y+.035,h-t/2-.026,w+.035,.168,.064)

def strip(x,y,n=2,w=1.26,doors=False):
 slab(shadow,x,y-.099,2.14,15.18,n*w,.075)
 for i in range(n):
  a=x+(i-(n-1)/2)*w
  for j,h in enumerate([4.38,8.45,12.56]):
   if not j and doors:continue
   panel(a,y,h,w,2.58 if j else 2.44,j,blue if (2*i+j)%4==0 else glass)
 for i in range(n+1):
  a=x+(i-n/2)*w
  slab(stone,a,y+.036,2.44 if not doors else 5.88,15.14,.093,.203)
  if doors:slab(frame,a,y+.03,LH,5.86,.089,.177)
 if not doors:return
 for i in range(n):
  a=x+(i-(n-1)/2)*w
  inner=(0<i<n-1)
  b(blue,a,y-.039,4.34,w-.055,.078,2.95)
  for h,t in [(5.83,.093),(5.084,.093),(2.928,.127)]:
   b(frame,a,y+.048,h,w,.095,t)
  if inner:
   for s in (-1,1):b(trim,a+s*(w/2-.12),y+.084,4,.135,.093,2.154)
   b(trim,a,y+.082,3.075,w-.092,.107,.229)
   b(trim,a,y+.082,4.978,w-.092,.107,.136)
   b(frame,a,y+.064,3.922,w-.21,.084,.065)
   hnd=a+w*.5-.126
   rod(dark,(hnd,y+.246,3.786),(hnd,y+.246,4.091),.022,8)
   for h in [3.785,4.09]:rod(dark,(hnd,y+.11,h),(hnd,y+.249,h),.023)
 b(frame,x,y+.024,2.876,n*w,.351,.042)

def hall():
 skin(M,37.3,61.62)
 for s in (-1,1):
  for t in [6.34,11.61,16.88,22.15,27.42]:
   strip(M+s*t,37.3,2,1.259)
 strip(M,37.3,5,1.052,True)
 b(frame,M,38.603,6.002,9.788,2.875,.298,.032)
 b('898985 Concrete',M,38.642,5.843,9.482,2.639,.041)
 for i in range(3):
  b('97948e Steel',M,40.048,5.911+i*.083,9.7,.016,.017)
 for a in [M-2.29,M,M+2.29]:
  b(dark,a,39.241,5.805,.347,.297,.067)
  b('ffedc9 Globe',a,39.241,5.769,.268,.24,.038)
 # Low plinth sign near the landing.
 x,y=M-3.846,37.37
 b('183653 Steel',x,y,4.443,1.323,.146,.642,.022)
 for h,w,t,line in [(4.546,.904,.174,'WILLARD'),(4.312,1.021,.165,'BUILDING')]:
  TEXTS.append([x,y+.078,h,w,t,line,False,0])
 skin(13.635,.751,40.54,16.25,3.19)
 sashrun(-6.65,.751,6,3.193)
 for a in [25.66,28.69,31.75]:
  for j in range(3):sash(a,.751,j)
 for i in range(6):panel(-5.05+i*3.193,.818,1.174,1.418,1.584,0)
 skin(-24.02,15.59,9.39,15.69,1.44)
 skin(18.852,15.536,9.98,15.691,1.45)
 
def sash(x,y,j,arch=True):
 z=5.219+j*4.024
 w=1.591;t=2.381
 b('373d40 Iron',x,y-.065,z,w+.127,.083,t+.1)
 b(blue if j==0 else glass,x,y-.021,z,w,.067,t)
 for i in range(5):
  outer=i==0 or i==4
  b(trim,x+(i-2)*w/4,y+.062,z,.098 if outer else .037,.096 if outer else .04,t+.055)
 for i in range(7):
  outer=i in (0,3,6)
  b(trim,x,y+.066,z+(i-3)*t/6,w+.078,.089 if outer else .042,.087 if outer else .038)
 b(stone,x,y+.027,z-1.289,w+.299,.356,.141)
 if j==0:
  b(stone,x,y-.012,z-1.616,1.811,.171,.526)
  b(shadow,x,y+.078,z-1.616,1.53,.028,.37)
 if j<2:
  b('975341 Brick',x,y+.007,z+1.418,1.998,.204,.335)
  k.group(trim)
  k.extrude([(x-.107,z+1.23),(x+.107,z+1.23),(x+.183,z+1.653),(x-.183,z+1.653)],y+.01,y+.143)
 elif arch:
  for i in range(9):
   def pt(n,d):
    a=(n/9-.5)*.974
    return x+sin(a)*(1.995+d),z-.513+cos(a)*(1.995+d)
   k.group('995744 Brick' if i!=4 else stone)
   k.extrude([pt(i,0),pt(i+.975,0),pt(i+.975,.257),pt(i,.257)],y-.117,y+.105)

def sashrun(a,y,n,pitch):
 for i in range(n):
  x=a+(i+.5)*pitch
  for j in range(3):sash(x,y,j)
def stringcourses(x,y,w):
 for z,t,dep,m in [(3.175,.209,.313,stone),(11.12,.237,.321,stone),(11.283,.083,.419,trim),(15.393,.204,.221,shadow),(15.65,.204,.423,trim),(16.1,.136,.548,stone)]:
  b(m,x,y-.029,z,w,dep,t)

def historic():
 skin(P,33.885,40.716,16.255,3.14)
 for s in (-1,1):
  for u in [5.858,8.985,12.119,15.26,18.397]:
   x=P+s*u
   for j in range(3):sash(x,34.17 if u<8 else 33.885,j)
  b(brick,P+s*6.61,33.9,9.693,3.88,.331,12.84)
  stringcourses(P+s*14.46,33.891,11.808)
  stringcourses(P+s*6.691,34.164,3.677)
 b(brick,P,34,13.735,9.756,.431,4.809)
 stringcourses(P,34.318,9.761)
 for a in [-2.835,0,2.835]:
  x=P+a
  sash(x,34.33,2)
  b(stone,x,34.054,7.103,2.806,.49,7.946)
  sash(x,34.36,1)
  b(shadow,x,34.364,7.058,1.988,.091,1.064)
  b(stone,x,34.427,7.058,1.812,.079,.91)
  b('b3a690 Stone',x,34.484,7.058,1.62,.045,.705)
  b(dark,x,34.339,4.812,2.153,.067,3.046)
  for s in [-1,1]:
   u=x+s*.493
   b('d7cfbd Trim',u,34.409,4.465,.965,.117,2.266)
   for h,t in [(3.916,.837),(4.986,.968)]:
    b(shadow,u,34.475,h,.739,.051,t)
    b(trim,u,34.51,h,.636,.051,t-.097,.018)
   b(gold,u,34.48,3.428,.871,.054,.141)
   v=x+s*.131
   b(gold,v,34.506,4.421,.133,.076,.423)
   rod(gold,(v,34.621,4.26),(v,34.621,4.58),.026,8)
   for h in [4.26,4.58]:rod(gold,(v,34.51,h),(v,34.629,h),.026)
  b(glass,x,34.426,6.046,1.985,.085,.765)
  for i in range(7):b(trim,x+(i-3)*.323,34.498,6.046,.041,.068,.765)
  for h in [5.68,6.049,6.418]:b(trim,x,34.509,h,1.997,.094,.075)
 for u in [-4.253,-1.417,1.417,4.253]:
  x=P+u
  slab(stone,x,34.454,3.269,10.918,.595,.538)
  for h,w,d,t in [(3.416,.791,.663,.246),(3.657,.696,.612,.213),(10.261,.67,.606,.127),(10.51,.756,.697,.251),(10.691,.899,.728,.111)]:
   b(trim,x,34.491,h,w,d,t)
 for h,w,t,d in [(10.78,9.638,.146,.934),(11.36,9.472,1.02,.859),(11.91,9.807,.154,1.003),(12.08,9.851,.209,1.145)]:
  b(stone,P,34.232,h,w,d,t)
 TEXTS.append([34.675,-P,11.337,4.689,.435,'WILLARD HALL',True,-pi/2])


def end(s):
 y=27.341 if s==1 else 34.302
 x=-26.463*s
 skin(x,y,21.749)
 strip(x+s*(-.66),y,6,1.194,True)
 for u in [x+s*6.26,x-s*7.127]:strip(u,y,2,1.18)
 if s==1:
  skin(-8.082,23.853,14.707,15.644,1.498)
  # The link follows a split grade. The curtain framing records the
  # taller proportions of this band without opening a walk-through.
  for i in range(7):
   a=-8.06+(i-3)*1.574
   for j in range(3):panel(a,23.9,4.46+4*j,1.575,3.696,1,blue if i%2 else glass)
 else:
  skin(8.077,-13.814,14.67,15.651,-1.43)
  for a in [3.1,8.1,12.522]:strip(a,-13.81,2,1.14)
  for a in [-32.47,-6.582]:
   skin(a,6.683,14.811,16.251,2.741)
   stringcourses(a,6.683,14.811)
   sashrun(a-7.404,6.683,4,3.703)
  skin(-19.46,12.338,10.961,12.662,1.271)
  for u in [-22.206,-19.46,-16.714]:
   for j in range(3):panel(u,12.37,1.986+3.846*j,2.452,2.878,j)
  skin(11.88,28.69,7.395,5.47,-.872)
  skin(14.59,19.33,1.934,15.68,1.661)
  for a in [-25.09,-13.82]:b(brick,a,3.67,13.697,.4,21.997,5.017)
 orient(-s*pi/2)

def back():
 skin(-13.571,39.953,40.606,16.24,3.11)
 stringcourses(-13.57,39.953,40.606)
 sashrun(-33.89,39.953,12,3.386)
 for i in range(12):
  u=-32.178+3.386*i
  panel(u,39.954,1.649,1.455,1.417,0)
 skin(24.019,-8.259,9.34,5.469,-.702)
 for i in [-1,1]:
  b(dark,24.02+2.1*i,-8.296,.883,3.14,.101,3.565)
  for j in range(13):b(copper,24.02+2.1*i,-8.22,-.624+j*.242,3.015,.076,.182)
 skin(-.841,-15.525,27.376,15.67,-1.31)
 skin(20.477,-13.641,16.646,15.678,.719)
 skin(31.487,-15.62,5.619,15.681,1.214)
 for x in [-11,-6.32,-1.63,3.06,7.75]:
  strip(x,-15.52)
  panel(x,-15.52,.721,2.32,2.092,0)
 for x in [15.09,20.43,25.74]:strip(x,-13.642)
 skin(9.512,24.967,5.678,12.663,1.186)
 orient(pi)

def mech():
 # Two bright roof runs with projecting vents and louvered ends.
 for y in [-12.12,-27.731]:
  b('c6c8cb Steel',24.68,y,17.975,8.926,12.22,3.391)
  b(frame,24.68,y,19.742,9,12.29,.15)
  for j in range(9):
   b('a3aaac Steel',24.68,y+1.34*(j-4),19.847,8.988,.052,.093)
  for s in [-1,1]:
   for j in range(11):
    b(copper,24.71,y+s*6.127,17.15+j*.168,7.746,.132,.108)
 for x,y,z,w,d,t in [(11.5,-19.48,13.58,6.912,10.865,.11),(-3.454,-32.1,19.07,4.062,4.791,2.791),
    (18.63,23.81,16.794,7.088,1.619,1.057),(-24.32,22.564,16.71,1.99,3.262,1.034)]:
  b('959696 Steel',x,y,z-t/2,w,d,t)
  b(frame,x,y,z+.09,w+.12,d+.12,.18)
 for i in range(4):
  y=19.4+i*4.001
  b(copper,M-6.273,y,16.945,.143,4.012,2.611)
  b(copper,M+6.273,y,16.945,.143,4.012,2.611)
 for y in (17.447,33.344):b(frame,M,y,16.95,12.591,.17,2.623)
 for x in [M-3,M,M+3]:
  tube(dark,x,24.8,16.03,.673,.731)
  tube(frame,x,24.8,16.513,.824,.21)
 for j in range(9):
  for y in [-4.6,-34.2]:b(frame,-3.55+j*4.029,y,16.396,.522,.493,.247)

def toprail(x,a,y,h,p,q,r=.031,m=frame,side=False):
 u=(a,y,-x,h) if side else (x,a,x,y)
 startpoint=(a,-x,h) if side else (x,a,h)
 endpoint=(y,-x,p) if side else (x,y,p)
 RAILS.append([*startpoint,*endpoint])
 rod(m,(x,a,h-r),(x,y,p-r),r,8)

def flight(x,y,z,w,n,d,low,side=False,white=True):
 rise=(z-low)/n
 for i in range(n):
  h=z-i*rise
  slab(pave,x,y+(i+.5)*d,h-.246,h,w,d+.004)
  b(shadow,x,y+(i+1)*d+.003,h-.101,w,.014,.033)
 for s in [-1,0,1]:
  u=x+s*(2.418 if white and not side else w*.446)
  mat=frame if white else dark
  for t in [.114,n*d-.114]:
   h=z-rise*(t/d)
   b(mat,u,y+t,h+.482,.069,.069,1.106)
  if white:
   for q in [.373,.689,1.013]:
    for j in [-1,1]:
     a,b_=y-.11,y+n*d+.11
     if q>1:toprail(u+j*.109,a,b_,z+q+.037,low+q-.037,0,.03,frame,side)
     else:rod(frame,(u+j*.109,a,z+q+.01),(u+j*.109,b_,low+q-.068),.023)
    for t,h in [(y+.114,z-.055),(y+n*d-.114,low+.055)]:b(frame,u,t,h+q-.038,.297,.071,.032)
  else:
   toprail(u,y-.112,y+n*d+.114,z+1.058,low+.953,0,.035,dark,side)
   rod(mat,(u,y,z+.499),(u,y+n*d,low+.499),.025)
   for i in range(n*2):
    h=z-rise*(i+.5)*.5
    b(mat,u,y+(i+.5)*.5*d,h+.512,.028,.029,.928)

def deck(x,a,b_,z,w):
 slab(pave,x,(a+b_)/2,-3.5,z,w,b_-a)

def wall(x,y,z,w,d,side=False,red=True):
 slab(brick if red else stone,x,y,-3.581,z-.108,w,d)
 b(pave,x,y,z-.061,w+.076,d+.074,.122)
 SOLIDS.append([y,-x,d,w,-3.5,z] if side else [x,y,w,d,-3.5,z])

def approach():
 deck(M,37.169,40.001,LH,8.153)
 flight(M,40,LH,8.104,6,.249,2.008)
 deck(M,41.49,43.282,2.008,8.103)
 flight(M,43.28,2.008,8.104,6,.326,1.16)
 deck(M,45.231,46.304,1.16,8.104)
 for s in [-1,1]:
  x=M+s*4.459
  for a,b_,z in [(37.191,40.56,3.61),(40.56,43.63,2.93),(43.63,45.48,2.178)]:
   wall(x,(a+b_)/2,z,.801,b_-a)
  end=20.68 if s>0 else -21.04
  start=x+.413*s
  wall((start+end)/2,41.137,2.92,abs(end-start),.56)
  slab('556a3a Turf',(start+end)/2,39.052,-3.244,2.534,abs(end-start),3.722)
  wall(end,39.073,2.699,.391,4.175)
  # Cast lamp and bench
  a,y=M+s*7.263,43.752
  tube(dark,a,y,1.413,.265,1.877,.114)
  tube(dark,a,y,3.461,.087,2.927,.059)
  for i in range(9):
   u,v=i*pi/9,(i+1)*pi/9
   rod(dark,(a,y+.409*(1-cos(u)),4.85+.422*sin(u)),(a,y+.409*(1-cos(v)),4.85+.422*sin(v)),.043)
  tube(dark,a,y+.818,4.78,.221,.211,.067)
  tube('faebd2 Globe',a,y+.818,4.568,.128,.264,.192)
  tube(dark,a,y+.818,4.399,.084,.089,.164)
  a,y=M+s*9.75,42.1
  for i in range(13):
   b(dark,a,y+(i-6)*.04,1.376,2.269,.033,.057)
   b(dark,a,y-.239,1.705+(i-6)*.038,2.269,.055,.03)
  for j in [-1,1]:
   slab(dark,a+j*.863,y,-.581,1.39,.087,.345)
 a,y=M+5.72,45.167
 tube(dark,a,y,1.481,.288,1)
 for j in range(18):
  t=j*pi/9
  tube('42494a Steel',a+.309*cos(t),y+.309*sin(t),1.493,.025,.947,n=5)
 tube(dark,a,y,1.992,.36,.095)

def pollock():
 deck(P,34.232,39.723,3.31,7.004)
 flight(P,39.72,3.31,7,5,.302,2.467,True,False)
 deck(P,41.227,43.885,2.467,7.004)
 flight(P,43.88,2.467,7,5,.346,1.68,True,False)
 deck(P,45.604,46.75,1.68,7.004)
 for s in (-1,1):
  for a,b_,z in [(34.329,39.92,3.626),(39.92,41.31,3.244),(41.31,43.93,2.819),(43.93,45.641,2.448)]:
   wall(P+s*3.835,(a+b_)/2,z,.639,b_-a,True,False)
 x=-26.129
 deck(x,27.23,28.718,LH,4.964)
 flight(x,28.714,LH,4.963,4,.314,2.241,True,True)
 deck(x,29.964,30.89,2.241,4.965)
 # The campus DEM smooths the edge of this raised forecourt. Blend its toe.
 ramp(x,30.88,36.89,2.241,1.331,4.967)
 deck(-29.743,27.239,32.587,LH,2.289)
 orient(-pi/2)
def ramp(x,a,b_,h,q,w):
 k.group(pave)
 i,j=x-w/2,x+w/2
 k.poly([(i,a,h),(j,a,h),(j,b_,q),(i,b_,q)])
 for u in [i,j]:
  k.poly([(u,a,-2),(u,b_,-2),(u,b_,q),(u,a,h)])
def dogleg():
 ramp(31.735,30.882,38.302,LH,1.734,1.701)
 for x in [30.917,32.552]:
  toprail(x,30.782,38.37,LH+1,2.698,0)
  for i in range(5):
   b(frame,x,30.937+i*1.825,LH+.482-.277*i,.069,.069,1.077)
  rod(frame,(x,30.782,LH+.532),(x,38.37,2.23),.024)


def make():
 for a in [parts,SOLIDS,RAILS,TEXTS]:a.clear()
 start('110  Willard site and roofs')
 volume(-34.28,27.34,15.56,37.3,15.715,brick,tar)
 volume(13.83,23.85,.72,15.56,15.663,brick,tar)
 volume(-28.69,-12.14,13.635,15.555,15.702,brick,tar)
 volume(-28.69,-19.33,8.259,13.635,5.448,brick,tar)
 volume(-6.649,33.872,-39.962,-24.941,16.227)
 volume(-6.649,33.872,-13.962,.747,16.211)
 volume(18.657,33.878,-24.95,-13.928,16.226)
 volume(-12.338,.821,-24.958,-13.95,12.661)
 volume(.816,18.669,-24.958,-13.95,11.112,brick,copper)
 volume(8.048,15.113,-24.99,-13.895,13.578,brick,copper)
 SOLIDS.append([34.026,-P,.612,9.745,-3.5,16.222])
 mech()
 start('111  Classroom wing')
 hall()
 start('112  Bellisario entrance')
 historic()
 orient(-pi/2)
 start('113  Crossing and ramp entrance')
 end(1)
 start('114  Court elevations')
 end(-1)
 start('115  Service side')
 back()
 start('116  Willard Steps')
 approach()
 start('117  Pollock terraces')
 pollock()
 start('118  Access ramp')
 dogleg()
 for g in parts.values():g.pop('Structure',None)
 return parts

if __name__=='__main__':
 counts={n:sum(len(f) for v,f in groups.values()) for n,groups in make().items()}
 print(counts,sum(counts.values()))

