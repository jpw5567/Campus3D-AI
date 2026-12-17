"""Biobehavioral Health, OPP 1042, as built envelope and pedestrian entries.
+Y is the Old Main Lawn side. Coordinates are relative to the Old Main stair.
See ../References/bbh for the design evidence and the elevation datum.
"""
from math import pi,sin,cos,atan2,sqrt,hypot
import json
from pathlib import Path
from kit import Kit
from mcallister import Face,row
X,Z,A=357.5824978427172,135.98622232051818,pi/2-.7745
SHOTS=[
 ['bbh','BBH',-5.43,62.3,-3.76,2.04,33.95,2.11,45],
 ['bbhdoor','Entrance',3.85,43.67,-4.6,4.198,35.75,-3.43,46],
 ['bbhstone','Limestone',8.9,46.7,1.69,4.166,35.99,3.87,55],
 ['bbhwest','West wing',-22.31,27.28,-3.02,-10,14.56,.298,58],
 ['bbhterrace','Terrace',-25.62,-32.47,-4.98,-6.32,-20.73,1.98,50],
 ['bbhglass','Glass entry',-15.74,-18.38,-4.6,-5.82,-15.2,-2.51,52],
 ['bbhgreen','Green roof',-24,14.06,16.87,-4.7,1.97,7.53,52],
 ['bbhtower','East end',9.76,-56.7,-3.46,2.46,-35,2.01,57],
 ['bbhroof','Overview',-67.14,-25.91,67.2,0,0,1,42]]
TEXTS=[[4.206,35.691,-2.945,2.523,.118,'BIOBEHAVIORAL HEALTH BUILDING',True],
       [7.29,36.119,-5.454,.414,.123,'2012',True]]
RAILS=[[-12.76796,-43.56346,-5.532,-12.62668,-45.84198,-6.106],
       [-25.363575,-42.6121,-5.532,-26.09385,-44.60205,-6.106],
       [-32.31728,-39.04664,-5.532,-32.60584,-41.02072,-6.106]]
ROUTES=[['BBH lawn entrance',[[4.21,45.7],[4.21,41.45],[4.21,36.31]],-6.184],
        ['BBH terrace entrance',[[-15.92,-15.785],[-10.358,-15.785],[-6.36,-15.785]],-6.19]]
LAMP=(4.21,35.941,-3.434)
RED='ffffff BotBrick'
SABLE='9e7460 HandBrick'
ASH='d8cbb5 Stone'
DARK='938b7c Stone'
PALE='e8dfcb Stone'
GREY='aca595 Stone'
LINEN='e1ded3 Trim'
LEAD='48545e Slate'
IRON='373b3f Iron'
GLASS='2e424c Glass'
GLAZE='425f6f Glass'
PANE='46606d DoorGlass'
TIN='aeb5b4 Gutter'
PAVE='c7bfb1 Paving'
SOLIDS=[[4.008,-.52,9.7,70.694,-13,12.94],[-2.995,3.43,4.421,45.345,-13,11.153],
        [-2.044,-25.274,2.511,14.425,-13,11.12],
        [-8.644,2.816,7.011,29.497,-13,6.908],[11.409,-2.708,5.314,44.615,-13,11.14],
        [13.106,6.762,4.861,38.521,-13,6.895],[11.383,-24.957,4.793,10.786,-13,6.913],
        [-9.755,18.504,4.89,2.864,-13,6.76],[3.97,35.83,2.912,.44,-2.851,12.93]]
for s in (-1,1):
 SOLIDS += [[4.205+3.082*s,35.689,3.373,.841,-12.6,12.54],
            [4.205+s*2.117,36.151,1.393,.724,-12,10.03],
            [4.205+s*2.357,38.087,.827,3.52,-9,-5.713]]
for i in range(10):
 v=-12.978-i*2.155
 SOLIDS.append([(-5.251+.1067*(v+11.9)-2.653)*.5,v,2.58-.1067*(v+11.9),2.191,-11.5,11.18])

def window(f,x,z,w=1.402,h=2.199,n=4,m=LINEN,base=False,arch=False):
 """Recessed steel grid with a wide meeting stile and fine secondary bars."""
 b=f.rect
 z+=h/2
 b('33363a Solid',x,-.165,z,w,.054,h)
 f.slab(GLASS,x,-.131,z,w-.051,h-.06)
 for s in (-1,1):
  b(m,x+s*(w-.049)/2,-.095,z,.051,.113,h)
  b(m,x,-.089,z+s*(h-.052)/2,w,.109,.054)
 for i in range(1,n):
  b(m,x+w*(i/n-.5),-.094,z,.054 if i==n//2 else .025,.061,h-.061)
 ny=4 if n<6 else max(5,round(h/.436))
 for i in range(1,ny):
  b(m,x,-.091,z+h*(i/ny-.5),w-.055,.059,.028)
 b(PALE,x,-.023,z-h/2-.046,w+.142,.287,.094)
 if arch:
  for j in range(-5,6):
   a=x+j*(w+.2)/11
   f.molding(SABLE,[(a-.055,z+h/2+.007),(a+.055,z+h/2+.007),
                    (a+.058+.012*j,z+h/2+.188),(a-.058+.012*j,z+h/2+.188)],-.039,.004)
 if base:
  b(ASH,x,.021,z-h/2-.522,w+.093,.089,.825)
  b(GREY,x,.061,z-h/2-.535,w-.093,.028,.505)
  b(PALE,x,.081,z-h/2-.555,w-.167,.036,.452)

def crown(f,w,top,wide=True):
 b=f.rect
 layers=[(-.958,.096,.08,DARK),(-.821,.185,.142,ASH),(-.681,.087,.22,GREY),(-.59,.104,.359,PALE),(-.501,.073,.421,ASH),
         (-.053,.107,.086,GREY),(.037,.074,.128,PALE)] if wide else [(-.044,.11,.08,ASH),(.031,.057,.126,PALE)]
 for v,t,d,m in layers:
  b(m,0,d/2-.079,top+v,w+1.426*d,d+.168,t)

def brick(f,w,levels,xs,*,front=False,first=True,band=True,shade=False):
 top=6.875 if levels==3 else (12.946 if levels==5 else 11.155)
 b=f.rect
 b('4f433b Solid',0,-.325,(top-12)/2,w,.219,top+12)
 # Low limestone story and balanced four-light bays above on each wing.
 p=-12.
 for i,(a,h) in enumerate([(-5.578,2.084),(-1.401,2.255),(2.851,2.254),(7.026,2.343)]):
  if i==3 and levels==3:break
  m=ASH if i==0 else RED
  if i==1 and p<-2.104:
   row(f,w,p,-2.105,[],ASH)
   p=-2.105
  if i==0 and not first:continue
  row(f,w,p,a,[],m)
  r=.714 if not front else .754
  row(f,w,a,a+h,[(x,r)for x in xs],m)
  for x in xs:
   window(f,x,a,2*r,h,base=band and i==1,arch=shade and i>0)
  p=a+h
 row(f,w,p,top,[],RED)
 for v,t,d,m in [(-2.373,.128,.068,GREY),(-2.249,.124,.143,ASH),(-2.123,.131,.202,PALE),(-2.016,.065,.099,DARK)]:
  b(m,0,d/2-.061,v,w+d*1.297,d+.142,t)
 crown(f,w,top,levels!=4)

def wall(g,p,q,n,levels,**kw):
 x,y=p;a,b=q
 f=Face(g,(x+a)*.5,(y+b)*.5,atan2(b-y,a-x))
 w=hypot(x-a,y-b)
 xs=[w*((i+.5)/n-.5)for i in range(n)] if isinstance(n,int)else n
 brick(f,w+.025,levels,xs,**kw)

def wings(g):
 """Main brick strip and the planted lower office bars around it."""
 # Desktop windows in two rows give way to the glazed pavilion at the court.
 wall(g,(-12.18,19.79),(-7.26,19.79),1,3,front=True,shade=True)
 wall(g,(-12.18,-13.01),(-12.18,19.79),10,3,shade=True)
 wall(g,(-7.23,-12.99),(-12.18,-12.99),1,3)
 wall(g,(-7.245,19.79),(-7.245,17.25),[],3)
 wall(g,(-5.22,26.12),(-.87,26.12),1,4,front=True)
 wall(g,(-5.22,17.25),(-5.22,26.12),3,4)
 # The setback above the lower garden strip.
 brickwall=Face(g,-5.173,2.669,pi/2)
 brick(brickwall,29.23,4,[i*3.232 for i in range(-4,5)],first=False)
 b=Face(g).rect
 # A full-height glass joint separates the projecting bars at the lawn end.
 curtain(Face(g,-6.232,17.467),2.094,-6.368,6.77,3,2)
 wall(g,(8.826,25.031),(10.689,25.031),[],4)
 # The upper parapet continues behind the projecting lower roof.
 b(RED,12.236,24.864,8.825,3.312,.339,4.561)
 b(PALE,12.236,24.911,11.154,3.342,.411,.116)
 wall(g,(10.689,26.153),(15.589,26.153),1,3,front=True)
 wall(g,(15.589,26.153),(15.589,-12.358),12,3,shade=True)
 wall(g,(15.589,-12.358),(13.866,-12.358),[],3)
 wall(g,(13.875,25.008),(13.875,-19.804),13,4,first=False)
 wall(g,(13.774,-19.83),(13.774,-30.325),3,3)
 wall(g,(13.774,-30.325),(10.203,-30.325),1,3)
 wall(g,(10.202,-30.325),(10.202,-29.213),[],3)
 wall(g,(10.202,-29.213),(8.659,-29.213),[],3)
 wall(g,(10.634,25.027),(10.634,26.153),[],3)
 wall(g,(13.873,-19.799),(8.724,-19.799),1,4,first=False)
 # Close short rear and inside return faces.
 b(RED,9.652,-24.38,1.682,1.881,10.012,9.811)
 b(ASH,9.654,-24.38,-6.73,1.88,10.019,8.894)
 # Low windows at the light wells show where the service grade falls away.
 for x,y,w,d in [(-13.776,-7.951,3.245,10.49),(-13.854,11.349,3.414,7.456)]:
  b('675949 Concrete',x,y,-7.976,w,d,2.171)
  b(DARK,x-w/2,y,-6.921,.127,d,1.477)
  b(GREY,x-w/2,y,-6.196,.189,d,.087)
  for s in [-1,1]:b(GREY,x,y+s*d/2,-6.201,w,.147,.109)
  for i in range(round(d/.137)):b(IRON,x,y-d/2+.137*i,-6.241,w,.033,.061)

def portal(g):
 """Raised stone surround and stepped lintels at the lawn entrance."""
 x=4.205
 f=Face(g,x,36.019)
 b=f.rect
 b(ASH,-4.767,-.283,-5.56,.574,.549,6.912)
 b(RED,-4.766,-.281,5.339,.574,.549,15.08)
 # Projecting piers make a real recess for the pair of doors.
 for s in (-1,1):
  u=3.043*s
  b(ASH,u,-.308,-6.204,3.212,.602,8.093)
  b(RED,u,-.305,5.337,3.226,.602,15.134)
  for h,t,d,m in [(-2.393,.179,.121,GREY),(-2.242,.135,.183,ASH),(-2.124,.083,.227,PALE)]:
   b(m,s*3.12,.037,h,3.31,d,t)
  b(ASH,s*1.973,.12,2.786,1.19,.643,17.992)
  b(PALE,s*1.981,.283,1.952,.948,.412,8.044)
  for h,w,d,t,m in [(-2.816,1.437,.891,.092,GREY),(-2.657,1.413,.85,.207,ASH),(-2.481,1.59,.911,.135,PALE),
                     (5.976,1.25,.913,.097,GREY),(6.156,1.435,.982,.293,ASH),(6.339,1.503,1.045,.076,PALE)]:
   b(m,1.965*s,.125,h,w,d,t)
  b(ASH,s*2.173,.132,8.521,.921,.414,3.752)
  for k in range(2):
   b(GREY,s*2.356,.447,1.646+k*.174,.027,.018,.169)
 # Each tier steps back over an individual stone sill.
 for lo,h,v in [(-2.585,3.502,-.501),(2.593,2.711,-.065),(7.041,2.618,.061)]:
  t=Face(g,x,36.019+v)
  window(t,0,lo,2.298,h,n=6)
  for k in [-1,1]:t.rect(ASH,k*1.334,-.228,lo+h/2,.363,.557,h+.059)
  t.rect(ASH,0,-.27,lo+h/2,2.923,.155,h+.056)
 for h,w,d,t,v,m in [(-2.958,3.04,.472,.608,-.587,ASH),(-3.328,3.054,.708,.11,-.585,PALE),
    (1.605,3.126,.776,1.407,-.506,ASH),(2.355,3.151,.915,.169,-.433,PALE),
    (5.804,4.884,.661,1.067,-.168,ASH),(6.701,5.894,.844,.746,.057,ASH),
    (7.116,6.011,.981,.133,.048,PALE),(7.235,6.171,1.127,.113,.057,GREY),
    (7.351,6.338,1.216,.113,.062,PALE),(10.103,5.023,.599,1.028,.018,ASH),
    (10.694,5.452,.793,.185,.04,GREY),(10.833,5.731,.914,.141,.063,PALE),
    (11.378,5.662,.689,1.049,.019,ASH),(11.848,5.851,.87,.092,.046,PALE)]:
  b(m,0,v,h,w,d,t)
 for k in range(-20,21):b(GREY,.124*k,.374,11.348,.042,.052,.73)
 b(RED,0,-.257,12.403,5.224,.372,1.097)
 # Broad outer reveals around the high narrow windows.
 for s in (-1,1):
  b(PALE,1.415*s,-.238,-.708,.199,.901,3.804)
  b(ASH,1.398*s,.054,4.044,.379,.543,2.971)
  b(PALE,1.354*s,.132,8.754,.348,.412,3.275)
  b(ASH,1.283*s,-.651,-4.828,.484,1.567,3.004)
 b(ASH,0,-.726,-3.396,2.725,1.473,.122)
 b('ecd2a9 Globe',0,-.125,-3.47,.706,.156,.034)
 crown(f,9.731,12.942)
 b(ASH,0,-.725,-6.216,3.157,1.946,.15)
 double(Face(g,x,34.846),0,-6.184,2.182,2.966)
 # Front returns. First and last bays sit just inside the corners.
 wall(g,(-.86,26.101),(-.86,36.032),3,5,front=False)
 wall(g,(8.83,36.032),(8.83,24.976),3,5)
 for s in [-1,1]:b(GREY,s*4.571,-.015,4.829,.074,.072,14.102)

def double(f,x,z,w,h):
 b=f.rect
 b('283234 Solid',x,-.159,z+h/2,w+.294,.177,h)
 b(PANE,x,-.054,z+h/2,w,.08,h-.105)
 for s in (-1,1):
  u=x+s*w*.243
  for t in [-1,1]:b(LINEN,u+.224*w*t,.045,z+h*.37,.088,.145,h*.752)
  b(LINEN,u,.029,z+.124,w*.491,.128,.236)
  b(TIN,u,.061,z+.104,w*.486,.086,.127)
  b(LINEN,u,-.003,z+h*.408,.034,.058,h*.684)
  for k in range(1,4):b(LINEN,u,.006,z+.282+h*.158*k,w*.428,.058,.027)
  b(LINEN,x+s*.491*w,.046,z+h*.5,.076,.126,h)
  f.bar('867157 Brass',(x+s*.122,.195,z+.843),(x+s*.122,.195,z+1.304),.027,8)
  for v in (.845,1.303):f.bar(IRON,(x+s*.122,.053,z+v),(x+s*.122,.195,z+v),.023,6)
 for k in range(-2,3):b(LINEN,x+k*w/6,.008,z+.873*h,.025,.079,h*.252)
 for k in (0,.741,.872,1):b(LINEN,x,.046,z+h*k,w,.143,.074 if k!=.872 else .033)
 b(PAVE,x,.058,z-.047,w+.193,.342,.094)

def curtain(f,w,z,top,n,levels,steel=False):
 b=f.rect
 h=top-z
 b('283238 Solid',0,-.243,z+h/2,w,.143,h)
 for j in range(n):
  a=w*((j+.5)/n-.5)
  for i in range(levels):
   f.slab(GLAZE if (j+i)%4 else GLASS,a,-.086,z+h*(i+.5)/levels,w/n-.013,h/levels)
 for j in range(n+1):
  b(TIN,w*(j/n-.5),-.016,(top+z)/2,.054,.166,h)
 for j in range(3*levels+1):
  major=j%3==0
  b(GREY if major else TIN,0,.035 if major else -.047,z+h*j/(3*levels),
    w+(.216 if major else .008),.395 if major else .069,.135 if major else .031)
 if steel:
  for j in range(0,n,4):
   b(PALE,w*(j/n-.5),-.019,(top+z)/2,.228,.283,h)

def glass(g):
 # The terrace elevation is oblique to the other facades by just over 6 degrees.
 a=atan2(21.568,2.296)
 f=Face(g,-6.397,-22.688,a)
 w=hypot(21.568,2.296)
 curtain(f,w,-2.244,10.976,28,3)
 b=f.rect
 b(PALE,0,-.04,11.098,w+.235,.587,.218)
 b(ASH,0,-.034,-2.603,w+.152,.55,.541)
 b(GREY,0,-.044,-2.929,w+.261,.734,.131)
 curtain(Face(g,-6.223,-22.691,a),w,-6.255,-2.889,23,1)
 for j in range(6):
  b(ASH,-w/2+.443+j*3.277,-.085,-4.592,.31,.559,3.433)
 # Shadowed glass entry behind a thin cantilever.
 b(IRON,7.517,.096,-3.117,6.759,3.194,.087)
 b(TIN,7.517,.051,-3.018,6.624,3.269,.121)
 b('f4eadd Globe',7.492,.71,-3.178,4.227,.078,.039)
 double(Face(g,*f.p(7.063,.089,0)[:2],a),0,-6.19,2.536,3.087)
 b(IRON,9.51,.111,-4.096,.519,.129,.35)
 # The short southeast return and narrow end opening face the other approach.
 curtain(Face(g,-5.284,-33.716,pi-.105),4.532,-6.251,11.075,5,4)
 curtain(Face(g,-1.895,-32.548,pi),2.076,-6.27,11.096,3,4)
 curtain(Face(g,-2.862,-33.204,-pi/2),1.46,-6.211,11.111,2,4)
 curtain(Face(g,-2.879,-11.918,pi),4.817,-2.236,11.031,5,3)
 wall(g,(-.845,-32.444),(-.845,-35.892),1,5)
 wall(g,(8.618,-35.898),(8.618,-29.12),2,5)
 # The upper windows on the tower continue around the HUB-facing end.
 wall(g,(8.622,-35.889),(-.853,-35.889),[-2.707,0,2.707],5)
 f=Face(g,3.89,-36.006,pi)
 b=f.rect
 for s in [-1,1]:
  b(ASH,s*4.145,.001,2.832,1.158,.388,18.824)
  b(PALE,s*4.145,.177,-2.292,1.322,.519,.212)
  b(PALE,s*4.145,.162,11.48,1.32,.5,.209)
 # Recessed second public entry at the southeast corner of the glass bay.
 double(Face(g,9.425,-29.485,pi),0,-7.405,1.508,3.312)
 b=Face(g).rect
 b(IRON,10.123,-30.423,-3.888,2.816,2.446,.096)
 b(TIN,10.113,-30.408,-3.794,2.916,2.513,.103)
 b(PAVE,10.119,-30.182,-7.476,2.421,1.911,.134)

def roof(g):
 """Three levels of sedum beds and a long central slate hip."""
 f=Face(g)
 b=f.rect
 def plane(m,*pts):
  pts=list(pts)
  if sum(u[0]*v[1]-u[1]*v[0] for u,v in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
  g.group(m)
  g.poly(pts)
 # None of the aerial photos suggest a flat upper roof.
 e,r=12.887,16.332
 a,b1,c,d=(-.386,35.544,e),(8.486,35.544,e),(8.486,-35.483,e),(-.386,-35.483,e)
 p,q=(4.037,31.163,r),(4.037,-31.068,r)
 for pane in [(a,b1,p),(b1,c,q,p),(c,d,q),(d,a,p,q)]:plane('4c515b Shingle',*pane)
 for u,v in [(a,p),(b1,p),(d,q),(c,q),(p,q)]:f.bar('64686f Slate',u,v,.063,6)
 b(LEAD,3.996,.04,12.716,9.675,71.845,.332)
 b(RED,3.982,-.012,11.573,9.51,71.49,2.202)
 for s in (-1,1):
  b(ASH,s*4.628+3.973,.033,12.923,.308,71.74,.19)
  b(ASH,4.048,s*35.713,12.92,9.373,.358,.188)
 # Shallow planted decks. Sample tones only for broad muted green variation.
 beds=[(-12.17,-5.201,-12.921,19.779,6.77),(-5.206,-.871,-11.938,26.096,10.893),
       (8.824,13.85,-19.802,24.983,10.91),(10.165,13.802,-30.291,-19.756,10.883),
       (10.652,15.53,24.986,26.108,6.713),(13.811,15.545,-12.339,25.008,6.753)]
 def garden(x1,x2,y1,y2,h):
  x,y=(x1+x2)*.5,(y1+y2)*.5
  w,d=x2-x1,y2-y1
  b(LEAD,x,y,h-.104,w,d,.204)
  b('827b5b Turf',x,y,h,w-.641,d-.639,.063)
  for s in (-1,1):
   b(GREY,x+s*(w*.5-.099),y,h+.114,.203,d,.274)
   b(PALE,x+s*(w*.5-.099),y,h+.266,.245,d+.026,.067)
   b(GREY,x,y+s*(d*.5-.116),h+.134,w,.222,.26)
   b(ASH,x,y+s*(d*.5-.116),h+.277,w,.223,.053)
 for bed in beds:garden(*bed)
 # Following the skew of the curtain wall, this roof carries an elongated skylight.
 plane('6a674c Turf',(-7.529,-33.49,10.86),(-5.193,-11.919,10.86),
       (-.843,-11.929,10.86),(-.824,-32.498,10.86),(-2.917,-33.902,10.86))
 for x1,y1,x2,y2 in [(-7.529,-33.49,-5.193,-11.919),(-7.529,-33.49,-2.92,-33.83)]:
  f.bar(ASH,(x1,y1,11.147),(x2,y2,11.147),.11,6)
 b(GLAZE,-1.807,-24.921,11.156,1.679,14.893,.129)
 for i in range(13):b(TIN,-1.807,-32.363+1.235*i,11.241,1.687,.056,.089)
 for s in [-1,1]:b(TIN,-1.807+.828*s,-24.921,11.207,.074,14.978,.156)
 b(LEAD,-1.812,-24.925,11.04,1.778,14.919,.214)
 # Small equipment caps appear in the orthophoto, away from both entrances.
 for x,y,h in [(-2.921,-1.161,10.923),(11.094,-4.652,10.899),(11.169,-5.663,10.899)]:
  b(TIN,x,y,h+.233,.858,1.021,.442)
  g.group(LEAD)
  g.cyl(x,y,h+.498,.29,.086,10)
 # Base of the lower office wing on the southeast return.
 b(RED,11.823,-24.936,8.854,3.875,10.586,4.011)

def paving(g):
 """Survey and current photography show a flush entrance inside the mapped step polygon."""
 f=Face(g)
 b=f.rect
 def patch(x1,x2,y,h,x3,x4,v,k,m=PAVE):
  top=[(x1,y,h),(x2,y,h),(x4,v,k),(x3,v,k)]
  if v<y:top=top[::-1]
  g.group(m)
  g.loft([(x,y,-10.051)for x,y,z in top],top)
 patch(2.191,6.234,34.768,-6.183,2.192,6.235,39.791,-6.241)
 patch(1.463,6.983,39.784,-6.24,1.463,6.98,43.271,-6.194)
 patch(1.463,6.983,43.271,-6.194,1.395,7.112,45.364,-6.286)
 for s in (-1,1):
  x=4.205+s*2.396
  b(GREY,x,38.11,-7.117,.786,3.446,2.171)
  b(PALE,x,38.111,-5.903,.892,3.472,.261)
  b('bdb7aa Paving',x,38.116,-5.737,.897,3.534,.071)
  prev=(x,39.763)
  seq=[(6.982,39.891),(9.45,40.459),(11.778,41.352),(14.22,42.727)] if s==1 else [
       (1.464,39.892),(-.942,40.42),(-3.183,41.037)]
  for u,v in seq:
   a,c=prev
   h=-5.858
   wall=Face(g,(a+u)/2,(c+v)/2,atan2(v-c,u-a))
   w=hypot(u-a,v-c)
   wall.rect(ASH,0,0,h-.753,w+.053,.491,1.48)
   wall.rect(PALE,0,0,h,w+.064,.534,.114)
   prev=(u,v)
  # Blend beside the door where the terrain drops toward the southern path.
  u,v=sorted([4.21+2.746*s,4.21+7.4*s])
  patch(u,v,35.97,-6.267,u,v,39.273,-6.379,'556739 Turf')
 # Accessible terrace under the floating glass canopy.
 patch(-11.15,-4.863,-12.462,-6.184,-11.31,-4.981,-18.891,-6.21)
 patch(-11.314,-5.297,-18.891,-6.212,-11.037,-5.955,-21.932,-6.317)
 patch(-15.93,-11.048,-13.029,-6.193,-15.93,-11.052,-18.036,-6.247)
 patch(-11.31,-5.957,-21.932,-6.318,-10.854,-6.848,-33.911,-6.412)
 # Short entrance at the lower return.
 patch(8.825,11.392,-31.128,-7.408,8.42,11.616,-34.913,-7.609)
 for x in (-6.327,-5.459):
  b(TIN,x,-14.883,-6.21,.054,3.117,.023)

def terrace(g):
 """The welded arc of steps around the lawn follows OPP 7/2056.
    Keep low wall caps walkable and the green center clear."""
 # The base campus already supplies curved seating walls here.
 # The 2025 flight shows a drop from -6.53 to -7.27 at the low edge.
 # The final riser meets the existing campus path, which sits above survey.
 ring=[((-8.064,-42.229),(-8.322,-44.617)),((-18.29,-45.13),(-17.68,-47.28)),
       ((-18.83,-45.24),(-18.62,-47.47)),((-19.38,-45.27),(-19.48,-47.50)),
       ((-19.93,-45.22),(-20.34,-47.42)),((-20.45,-45.08),(-21.17,-47.20)),
       ((-20.96,-44.87),(-21.97,-46.87)),((-34.105,-38.13),(-34.28,-40.10)),
       ((-34.58,-37.84),(-35.41,-38.99)),((-35.,-37.48),(-36.,-38.50)),
       ((-35.36,-37.07),(-36.5,-37.92)),((-35.66,-36.60),(-36.91,-37.26)),
       ((-35.88,-36.09),(-37.22,-36.56)),((-36.03,-35.56),(-37.42,-35.82))]
 def point(k,t):
  (u,v),(x,y)=ring[k]
  return (u+(x-u)*t,v+(y-v)*t)
 def layer(pts,hs):
  g.group('bebbb6 Paving')
  g.loft([(x,y,-8.331)for x,y in pts],[(x,y,h)for (x,y),h in zip(pts,hs)])
 for i in range(len(ring)-1):
  def upper(i):
   x,y=point(i,0)
   return x+.249*(-22-x),y+.249*(-29-y)
  layer([point(i,0),point(i+1,0),upper(i+1),upper(i)],[-6.494,-6.494,-6.51,-6.51])
  for j in range(5):
   a=j/5
   b=(j+1)/5
   z=-6.494-j*.139
   layer([point(i,a),point(i,b),point(i+1,b),point(i+1,a)],[z]*4)
 # Railing lengths are inferred between visible rail tracks.
 for u,v in [(0,.46),(6,.335),(6,.864)]:
  def railpoint(d):
   x,y=point(u,d)
   a,b=point(u+1,d)
   return x+(a-x)*v,y+(b-y)*v
  a,b=railpoint(0),railpoint(1)
  f=Face(g)
  for h in [.962,.546]:
   f.bar(IRON,(*a,-6.527+h),(*b,-7.101+h),.033,7)
  for p,z in [(a,-6.527),(b,-7.101)]:
   f.bar(IRON,(*p,z-.155),(*p,z+.963),.032,7)

def cafe(g):
 """Movable furniture near the terrace, from the 2025 orthophoto."""
 f=Face(g)
 for j,(x,y,z) in enumerate([(-21.1,-41.96,-6.521),(-13.396,-42.190,-6.521),
     (-13.302,-27.442,-6.406),(-15.422,-22.682,-6.384),(-20.715,-19.36,-6.391),
     (-30.661,-24.383,-6.48)]):
  g.group(TIN)
  g.cyl(x,y,z+.773,.533,.068,16)
  g.cyl(x,y,z+.287,.06,.917,8)
  g.cyl(x,y,z+.018,.311,.047,12)
  for i in range(3):
   a=i*2*pi/3+j*1.331
   chair=Face(g,x-.817*sin(a),y+.817*cos(a),a)
   chair.rect('b6b8ad Trim',0,0,z+.442,.448,.406,.061)
   chair.rect('b6b8ad Trim',0,.176,z+.698,.454,.051,.267)
   for s in [-1,1]:
    chair.bar(TIN,(s*.17,.158,z-.18),(s*.17,.192,z+.829),.021,5)
    chair.bar(TIN,(s*.17,-.179,z-.18),(s*.17,-.145,z+.448),.021,5)

def make():
 out={}
 for key,fn in [('140  Office wings',wings),('141  Mall entrance',portal),
                ('142  Curtain wall',glass),('143  Slate and planted roofs',roof),
                ('144  Approaches',paving),('145  Terrace',terrace),('146  Cafe tables',cafe)]:
  g=Kit(key)
  fn(g)
  out[key]={k:v for k,v in g.groups.items()if v[1]}
 return out
if __name__=='__main__':
 result=make()
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,separators=(',',':')),encoding='utf8')
 print('BBH',sum(len(f)for d in result.values()for v,f in d.values()),'triangles')

