"""McAllister Building, OPP 825. Local +Y points southwest to the main portico.

Dimensions in metres relative to the Old Main stair foot. See the 1952
inventory, 2025 study photographs and survey notes in References/mcallister.
The envelope is exterior only. Keep the service side editable independently.
"""
from kit import Kit
from math import pi, cos, sin, sqrt, atan2
from pathlib import Path
import json

X,Z,A = 232.31304966,47.44217123,pi/2-.7745
SHOTS = [
    ['mcallister','McAllister',-4.7,48,3.34,0,10.1,8.32,45],
    ['mcsteps','Steps',-10.6,30.7,2.41,-.26,20.7,5.1,55],
    ['mcfan','Fanlight',.30,25.66,3.51,0,21.38,5.68,63],
    ['mcwing','Pollock',-29,31,3.25,-11,9,8.08,45],
    ['mcend','South wing',40,7.3,18.1,20.9,-4.5,10.68,51],
    ['mcyard','Court',1,-42,19.42,0,-9,12.7,47],
    ['mchigh','Dormers',6,31,16.2,0,11.2,14.5,36],
    ['mcroof','Roof',-13,13,61,0,0,8,56],
    ['mclawn','Lawn',15.2,40.6,3.17,4,12,7.8,48]
]
TEXTS=[
    [0,21.645,7.896,1.24,.172,'McALLISTER'],
    [0,21.645,7.649,1.09,.168,'BUILDING']
]
# Small rectangular intervals trace the canted vestibule. The stair landing
# starts outside the last one so both lateral flights meet a clear path.
SOLIDS = [[0,-4.7,42.04,31.57,-2.7,13.45],
          [0,12.25,12.94,2.48,-2.7,13.45],
          [0,15.64,11.36,4.53,-2.7,8.71]]
for i in range(12):
    SOLIDS.append([0,17.90+.263*(i+.5),11.42-.526*(i+.5),.269,-2.7,8.75])
RAILS = []
for side,a,b,z in [(-1,1.97,4.04,.403),(1,2.19,4.60,.232)]:
    for y in (23.052,24.515):
        RAILS.append([a*side,y,2.768,b*side,y,z+.969])
RAILS += [[-1.97,24.515,2.768,2.19,24.515,2.768],
          [-1.91,23.04,2.79,-1.91,21.48,3.124],
          [1.94,23.04,2.79,1.94,21.48,3.124]]

BRICK='e1ccb0 Brick'
LOW='c7ad8c Brick'
ASH='dac9af Stone'
PALE='eee1ca Stone'
CAP='b6a996 Stone'
LIME='e7ddbd Trim'
HONEY='c2ab81 Trim'
JAMB='857966 Trim'
SHADOW='574e43 Solid'
IRON='293039 Iron'
TIN='63584b Copper'
PIPE='644a37 Gutter'
OXIDE='71847a Copper'
GLASS='394b50 Glass'
SLATE='646267 Shingle'
LEAD='505457 Slate'
TREAD='c7bcaa Paving'
CEMENT='a99b89 Concrete'
BLACK='2a2b30 Slate'
RIDGE=18.43
EAVE=13.61


class Face:
    """U axis across one façade, B measured outward from the wall."""
    def __init__(self,g,x=0,y=0,angle=0):
        self.g=g
        self.x=x
        self.y=y
        self.a=cos(angle)
        self.b=sin(angle)
    def p(self,u,b,h):
        return (self.x+u*self.a-b*self.b,self.y+u*self.b+b*self.a,h)
    def surface(self,m,*v):
        self.g.group(m)
        self.g.poly([self.p(*p) for p in v])
    def rect(self,m,x,y,z,w,d,h):
        self.g.group(m)
        self.g.loft(*[[self.p(x+s*w*.5,y+t*d*.5,z+j*h*.5)
                       for s,t in ((-1,-1),(1,-1),(1,1),(-1,1))] for j in (-1,1)])
    def bar(self,m,p,q,r,n=6):
        self.g.group(m)
        self.g.rod(self.p(*p),self.p(*q),r,n)
    def slab(self,m,x,y,z,w,h):
        self.surface(m,(x-w/2,y,z-h/2),(x-w/2,y,z+h/2),
                     (x+w/2,y,z+h/2),(x+w/2,y,z-h/2))
    def molding(self,m,points,back,front):
        if sum(a*d-b*c for (a,b),(c,d) in zip(points,points[1:]+points[:1]))>0:
            points=points[::-1]
        self.g.group(m)
        self.g.loft(*[[self.p(a,v,b) for a,b in points] for v in (back,front)])


def arc(f,x,y,z,r,t,m,w=.05,n=16):
    """Curved rim with front fillet and the visible underside of the reveal."""
    def q(i,u,v):
        a=pi*i/n
        return (x+u*cos(a),v,z+u*sin(a))
    for i in range(n):
        f.surface(m,q(i,r,y),q(i+1,r,y),q(i+1,r+t,y),q(i,r+t,y))
        f.surface(m,q(i,r,y-w),q(i+1,r,y-w),q(i+1,r,y),q(i,r,y))
        f.surface(m,q(i,r+t,y),q(i+1,r+t,y),q(i+1,r+t,y-w),q(i,r+t,y-w))


def sash(f,x,y,z,w,h,ny=2,wide=False):
    """Sash recess is 0.14 m behind the wall face, sill projects beyond it."""
    b=f.rect
    b(SHADOW,x,y-.139,z,w,.042,h)
    f.slab(GLASS,x,y-.113,z,w-.106,h-.12)
    for s in (-1,1):
        b(LIME,x+s*(w/2-.036),y-.088,z,.071,.137,h)
        b(LIME,x,y-.089,z+s*(h/2-.034),w-.14,.112,.069)
    for j in range(1,ny):
        thick=.068 if j*2==ny else .029
        b(LIME,x,y-.065,z+h*(j/ny-.5),w-.115,.074,thick)
    for s in (-1,1):
        b(LIME,x+s*(w-.10)/6,y-.088,z,.026,.032,h-.112)
    b(PALE,x,y-.022,z-h/2-.041,w+.185,.33,.096)
    if wide:
        for s in (-1,1):
            b(ASH,x+s*(w/2+.045),y-.024,z,.092,.27,h)
    else:
        b(ASH,x,y-.041,z+h/2+.035,w+.15,.217,.085)


def light(f,x,z,r,y,door=False):
    # Six radial panes with a circular center and a second glazing bead.
    for i in range(16):
        a,b=i*pi/16,(i+1)*pi/16
        f.surface(GLASS,(x,y-.11,z),(x+r*cos(b),y-.11,z+r*sin(b)),
                  (x+r*cos(a),y-.11,z+r*sin(a)))
    arc(f,x,y-.041,z,r-.061,.067,LIME,.106)
    if door:arc(f,x,y-.071,z,r*.52,.019,LIME,.024)
    arc(f,x,y-.066,z,r*.173,.03,LIME,.046,10)
    for i in range(1,6):
        u,v=cos(i*pi/6),sin(i*pi/6)
        f.bar(LIME,(x+u*r*.196,y-.066,z+v*r*.196),
              (x+u*(r-.048),y-.066,z+v*(r-.048)),.013 if door else .019,4)
    f.rect(LIME,x,y-.048,z,r*2,.145,.084)


def arched(f,x,low=2.51,top=5.31,r=.797,accent=True):
    sash(f,x,0,(low+top)/2,2*r,top-low,4,True)
    light(f,x,top,r,0)
    arc(f,x,.078,top,r,.115,ASH,.231)
    arc(f,x,.027,top,r+.115,.145,LOW,.07)
    if accent:
        f.molding(PALE,[(x-.087,top+r-.03),(x-.152,top+r+.33),
                       (x+.152,top+r+.33),(x+.087,top+r-.03)],.002,.152)
    for s in (-1,1):f.rect(PALE,x+s*(r+.164),.106,top,.21,.171,.109)
    # Close the masonry between the segmented arch and rectangular wall cut.
    for i in range(12):
        a,b=i*pi/12,(i+1)*pi/12
        u,v=x+r*cos(a),x+r*cos(b)
        f.surface(BRICK,(u,0,top+r*sin(a)),(v,0,top+r*sin(b)),
                  (v,0,top+r+.009),(u,0,top+r+.009))


def row(f,w,z0,z1,holes,m=BRICK):
    """Expose the real jambs of the openings while keeping one wall backing."""
    a=-w/2
    for x,r in sorted(holes)+[(w/2,0)]:
        b=x-r
        if b>a+.001:f.rect(m,(a+b)/2,-.103,(z0+z1)/2,b-a,.206,z1-z0)
        a=x+r


def quoin(f,x,s,h0,h1,small=False):
    n=round((h1-h0)/.376)
    inc=(h1-h0)/n
    for j in range(n):
        w=(.48 if j%2 else .78) if small else (.79 if j%2 else 1.14)
        f.rect('e6d4bc HandBrick',x-s*w*.5,.021,h0+(j+.5)*inc,w+.01,.089,inc-.039)


def elevation(f,w,xs,base=None,top=None,main=True,ends=True,first=True,wide=.65):
    low=xs if base is None else base
    up=xs if top is None else top
    if first:
        row(f,w,-2.35,.32,[],LOW)
        row(f,w,.32,1.02,[(x,.603) for x in low],LOW)
        for x in low:sash(f,x,0,.67,1.206,.70,1)
        row(f,w,1.02,2.51,[],LOW)
        f.rect(ASH,0,.031,2.092,w+.043,.182,.343)
        f.rect(PALE,0,.063,2.288,w+.064,.214,.072)
        if main:
            row(f,w,2.51,6.116,[(x,.797) for x in xs])
            for x in xs:arched(f,x)
        else:
            row(f,w,2.51,3.08,[])
            row(f,w,3.08,5.54,[(x,.62) for x in xs])
            for x in xs:sash(f,x,0,4.31,1.24,2.46,3)
            row(f,w,5.54,6.116,[])
        row(f,w,6.116,7.78,[])
    for z,h,limit in [(7.78,1.70,10.97),(10.97,1.575,13.249)]:
        row(f,w,z,z+h,[(x,wide) for x in up])
        for x in up:sash(f,x,0,z+h/2,2*wide,h)
        row(f,w,z+h,limit,[])
    f.rect(ASH,0,.026,10.52,w+.02,.133,.115)
    f.rect(PALE,0,.04,10.595,w+.044,.16,.041)
    if ends:
        for s in (-1,1):quoin(f,s*w/2,s,2.35 if first else 7.86,13.036)


def cornice(f,w,d=1.13):
    for h,y,t,m in [(13.069,.123,.086,ASH),(13.158,.222,.132,ASH),
                    (13.286,.333,.147,PALE),(13.438,d,.14,ASH),
                    (13.532,d+.051,.07,TIN),(13.585,d+.087,.07,PIPE)]:
        f.rect(m,0,y*.5-.041,h,w+.012,y+.105,t)
    n=max(1,round(w/.625))
    for j in range(n):
        x=w*((j+.5)/n-.5)
        f.rect(PALE,x,d*.56,13.303,.105,d*.76,.184)
    for j in range(n*2):
        f.rect(ASH,w*((j+.5)/n/2-.5),.113,13.056,.095,.145,.114)


def shell(g):
    f=Face(g)
    # First floor formerly held the full-width dining room. A lower service
    # roof covers that room between the tall wings, visible from the air.
    for s in (-1,1):
        f.rect(BRICK,14.612*s,-4.655,5.431,12.39,31.13,15.66)
    f.rect(BRICK,0,4.705,5.43,16.96,12.41,15.65)
    f.rect(BRICK,0,12.083,5.43,12.55,2.4,15.65)
    f.rect(LOW,0,-10.74,2.657,16.79,18.11,10.18)
    f.rect(BLACK,0,-10.91,7.787,16.85,18.13,.164)
    for s in (-1,1):
        f.rect(LEAD,s*6.85,-18.035,8.034,.27,4.05,.46)
    f.rect(LEAD,0,-19.905,8.01,13.77,.235,.445)
    # Grouped rooftop equipment represented as simple boxes. The laser
    # measures the tops near H 9.8 but does not identify individual units.
    for x,y,w,d,h in [(-2.15,-8.69,2.61,4.9,9.86),(2.11,-8.36,1.08,2.23,9.72),
                      (-1.31,-12.53,.97,2.94,8.41)]:
        f.rect('aaa9a1 Steel',x,y,(7.87+h)/2,w,d,h-7.87)
        f.rect('cbc9bb Steel',x,y,h,w+.05,d+.05,.057)
        for j in range(4):f.rect('676766 Iron',x+w/2,y,h-.215-j*.077,.048,d*.82,.039)
    f.rect('a6a5a0 Steel',0,-14.74,8.831,13.95,.142,2.00)
    for x in [-5,0,5]:f.rect('98978e Steel',x,-14.5,8.02,.18,.74,.334)
    # Four overlapping corner returns under the projecting roof.
    for s in (-1,1):
        for y in (11.62,-20.88):
            f.rect(ASH,21.516*s,y,13.43,1.28,1.39,.156)
        f.rect(ASH,7.10*s,13.57,13.425,1.36,1.97,.17)


def front(g):
    for s in (-1,1):
        face=Face(g,s*13.76,11.102)
        elevation(face,14.55,[-4.43,0,4.43])
        cornice(face,14.55)
        face.bar(PIPE,(-6.99*s,.12,.11),(-6.99*s,.12,13.36),.078,8)
        face=Face(g,s*6.49,12.282,-s*pi/2)
        row(face,2.36,-2.27,13.29,[])
        cornice(face,2.36)
    face=Face(g,0,13.46)
    elevation(face,12.98,[],top=[-3.88,-.939,.939,3.88],first=False)
    row(face,12.98,-2.32,7.782,[])
    cornice(face,12.98)


def side(g,s):
    # Six ordinary bays and a middle bay under the decorated gable.
    f=Face(g,21.035*s,-4.658,-s*pi/2)
    xs=[s*a for a in (-13.18,-9.07,-5.09,0,5.09,9.07,13.18)]
    elevation(f,31.52,xs,base=xs[::2])
    cornice(f,31.52)
    for x in [-2.48,2.48]:
        f.bar(PIPE,(x,.109,-.15),(x,.109,13.31),.071,8)
    f=Face(g,8.163*s,-11.155,s*pi/2)
    elevation(f,18.53,[-6.72,-4.04,-.03,3.55,6.78],first=False,ends=False)
    cornice(f,18.53)


def rear(g):
    for s in (-1,1):
        f=Face(g,14.599*s,-20.418,pi)
        elevation(f,12.88,[-3.85,-.27,3.84],main=False)
        cornice(f,12.88,.849)
    f=Face(g,0,-1.897,pi)
    elevation(f,16.34,[-6.33,-3.72,0,3.72,6.33],first=False,ends=False)
    cornice(f,16.34,.852)
    f=Face(g,0,-19.95,pi)
    row(f,16.29,-2.37,7.84,[],LOW)
    f.rect(CAP,0,.045,7.73,16.37,.16,.161)
    for x in [.08,3.1]:
        f.rect(SHADOW,x,.015,1.055,2.55,.064,3.46)
        f.rect('89877c Steel',x,.062,1.004,2.33,.044,3.32)
        for i in range(18):
            f.rect('74736b Steel',x,.102,-.47+i*.173,2.33,.034,.04)


def roof(g):
    # One U-shaped hip with internal valleys. Coplanar overlapping planes
    # would flicker above the court, so each polygon shares an exact edge.
    def plane(*xy):
        pts=[(x,y,z) for x,y,z in xy]
        if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(pts,pts[1:]+pts[:1]))<0:
            pts.reverse()
        g.group(SLATE)
        g.poly(pts)
    e,r=EAVE,RIDGE
    plane((-22.22,12.31,e),(22.22,12.31,e),(14.61,4.72,r),(-14.61,4.72,r))
    plane((-7,-2.75,e),(7,-2.75,e),(14.61,4.72,r),(-14.61,4.72,r))
    for s in (-1,1):
        outer=(s*22.22,12.31,e)
        back=(s*22.22,-21.33,e)
        corner=(s*14.61,4.72,r)
        end=(s*14.61,-13.72,r)
        inner=(s*7,-21.33,e)
        valley=(s*7,-2.75,e)
        plane(outer,corner,end,back)
        plane(back,end,inner)
        plane(inner,end,corner,valley)
        g.group(OXIDE)
        for a,b in [(outer,corner),(corner,end),(back,end),(end,inner),(valley,corner)]:
            g.rod(a,b,.083,6)
    g.rod((-14.61,4.72,r),(14.61,4.72,r),.101,8)
    # Forward projecting hip, ending at the crossing of the two main slopes.
    peak=(0,7.416,18.229)
    plane((-7.29,14.68,e),(7.29,14.68,e),peak)
    for s in (-1,1):
        p=(7.29*s,14.68,e)
        plane(p,(7.29*s,10.93,e),(0,5.02,18.229),peak)
        g.group(OXIDE)
        g.rod(peak,p,.075,6)
    f=Face(g)
    f.rect(LEAD,0,4.78,13.538,44.44,15.04,.136)
    f.rect(LEAD,0,13.407,13.54,14.58,2.57,.136)
    for s in (-1,1):
        f.rect(LEAD,14.61*s,-12.053,13.54,15.22,18.616,.136)
    # Copper-covered square turret replacing the innermost right dormer.
    f.rect(BRICK,10.35,10.51,15.616,2.38,2.32,4.19)
    f.rect(OXIDE,10.35,10.51,17.738,2.64,2.65,.218)
    loop=[(10.35+a*1.32,10.51+b*1.325,17.834) for a,b in
          [(-1,-1),(1,-1),(1,1),(-1,1)]]
    g.group(OXIDE)
    for i in range(4):
        g.poly([loop[i-1],loop[i],(10.35,10.51,18.143)])
    f.rect(LEAD,10.35,11.683,16.405,.68,.05,.34)
    for j in range(5):
        f.rect(OXIDE,10.35,11.726,16.285+j*.057,.664,.05,.032)


def dormer(f,pair=False):
    b=f.rect
    w=4.29 if pair else 1.972
    h=16.52 if pair else 16.34
    b(BRICK if pair else LEAD,0,-1.516,(13.54+h)/2,w,2.63,h-13.54)
    # Return cheeks emerge from the slate slope.
    for s in (-1,1):
        b(SLATE,s*(w-.104)*.5,-1.884,14.927,.103,3.57,2.628)
    if not pair:
        # Small flat-faced dormers have a short hip on three edges.
        b(SLATE,0,-.105,14.984,w,.188,2.492)
        b(LIME,0,-.041,h-.142,w+.152,.282,.127)
        b(TIN,0,-.036,h-.034,w+.266,.354,.092)
        top=h+.237
        a=w*.5+.131
        f.surface(SLATE,(-a,.157,h),(a,.157,h),(0,-.893,top))
        for s in (-1,1):
            q=[(s*a,.157,h),(s*a,-4.159,h),(0,-4.419,top),(0,-.893,top)]
            f.surface(SLATE,*(q if s<0 else q[::-1]))
            f.bar(OXIDE,(s*a,.157,h),(0,-.893,top),.034,5)
            b(LIME,s*.647,.055,15.112,.097,.142,1.61)
        # The fronts project just through the roof on the low side.
        f.slab(SHADOW,0,.008,15.116,1.328,1.582)
        f.slab(GLASS,0,.021,15.116,1.15,1.455)
        for s in (-1,1):
            b(LIME,s*.194,.053,15.116,.031,.054,1.45)
            b(LIME,0,.066,15.116+.747*s,1.25,.107,.084)
        b(LIME,0,.067,15.116,1.247,.091,.075)
        b(PALE,0,.093,14.323,1.493,.257,.086)
        return
    # Decorated paired dormers have a curved parapet, a small upper
    # light, stepped shoulders, shallow stone tabbing and cap mouldings.
    b(BRICK,0,-.116,15.136,w,.062,2.743)
    b(BRICK,0,-.157,16.592,w,.326,.748)
    for s in (-1,1):
        sash(Face(f.g,*f.p(0,.137,0)[:2],angle=atan2(f.b,f.a)),
             s*.744,0,15.11,1.214,1.542)
        b(ASH,s*1.952,.014,16.919,.455,.413,.146)
        b(PALE,s*2.05,.025,17.03,.334,.468,.102)
        b(BRICK,s*1.752,-.092,17.081,.436,.237,.422)
        b(ASH,s*1.72,.018,17.292,.502,.378,.105)
    # Shallow circular crown spans the top of the projecting brick face.
    for i in range(18):
        a=pi*i/18
        v=pi*(i+1)/18
        u1,z1=1.63*cos(a),17.174+.824*sin(a)
        u2,z2=1.63*cos(v),17.174+.824*sin(v)
        f.surface(BRICK,(u1,.035,16.82),(u2,.035,16.82),(u2,.035,z2),(u1,.035,z1))
        f.surface(ASH,(u1,.035,z1),(u2,.035,z2),(u2,.113,z2),(u1,.113,z1))
        f.surface(ASH,(u1,.113,z1),(u2,.113,z2),(u2,.113,z2+.109),(u1,.113,z1+.109))
        f.surface(PALE,(u1,.113,z1+.109),(u2,.113,z2+.109),(u2,-.28,z2+.109),(u1,-.28,z1+.109))
    for s in (-1,1):
        f.surface(SLATE,(s*w/2,-.21,16.72),(s*w/2,-4.82,16.72),
                  (0,-5.681,17.905),(0,-.21,17.905))
    b(ASH,0,.057,17.104,.801,.116,.782)
    b(SHADOW,0,.123,17.104,.506,.037,.577)
    for i in range(6):b('877869 Gutter',0,.148,16.883+.086*i,.493,.043,.033)
    b(PALE,0,.097,16.727,.932,.208,.112)


def garrets(g):
    # Surveyed opening rhythm. Keep the six large dormers independent
    # from the small timber dormers on the two runs of slate.
    dormer(Face(g,0,13.68),True)
    dormer(Face(g,0,-1.827,pi),True)
    for s in (-1,1):
        for x in (10.24,14.404,18.31):
            if s==-1 or x>11:dormer(Face(g,s*x,11.25))
        for x in (3.302,6.18):
            dormer(Face(g,s*x,-1.78,pi))
        for y in (4.61,.676,-9.5,-13.568):
            dormer(Face(g,s*21.165,y,-s*pi/2))
        dormer(Face(g,s*21.235,-4.422,-s*pi/2),True)
        for y in (-5.12,-13.25):
            dormer(Face(g,s*7.946,y,s*pi/2))
        dormer(Face(g,s*7.906,-9.169,s*pi/2),True)
        dormer(Face(g,s*14.615,-20.332,pi))
        b=Face(g).rect
        b('8b8978 Brick',s*8.572,-19.408,15.82,1.39,1.608,4.581)
        b(OXIDE,s*8.572,-19.408,18.172,1.581,1.847,.165)


def entrance(g):
    """Faceted one-storey entrance based on the present curved fanlight.

    The entrance once had an open balustrade above the cornice and an
    elaborate arched pediment. Both are absent in the May 2025 photograph.
    """
    outline=[(-5.83,13.19),(-5.83,17.98),(-2.75,21.11),
             (2.75,21.11),(5.83,17.98),(5.83,13.19)]
    # Move along the outside from the left flank to the right flank.
    for j,((x0,y0),(x1,y1)) in enumerate(zip(outline,outline[1:])):
        w=((x1-x0)**2+(y1-y0)**2)**.5
        f=Face(g,(x0+x1)/2,(y0+y1)/2,atan2(y1-y0,x1-x0))
        row(f,w,-1.84,2.37,[],LOW)
        for h,d,t,m in [(2.168,.108,.218,ASH),(2.298,.165,.047,PALE),
                        (6.97,.13,.116,CAP),(7.073,.172,.091,ASH),
                        (7.166,.231,.077,PALE),(7.262,.268,.138,CAP),
                        (7.35,.297,.045,PALE),(8.588,.184,.116,CAP)]:
            f.rect(m,0,d/2-.103,h,w+d,d+.212,t)
        # Buff brick parapet enclosing the dark low roof.
        f.rect(LOW,0,-.119,7.875,w,.251,1.388)
        f.rect(BRICK,0,-.121,6.966,w,.236,.367)
        for s in (-1,1):
            quoin(f,s*w/2,s,2.383,6.97,True)
        if j==2:
            row(f,w,2.37,6.862,[])
            continue
        row(f,w,2.37,2.782,[])
        row(f,w,2.782,6.202,[(0,.838)],LOW)
        row(f,w,6.202,6.829,[],LOW)
        arched(f,0,2.782,5.356,.838,False)
        for s in (-1,1):
            f.rect(ASH,1.082*s,.055,5.372,.257,.14,.168)
            f.rect(PALE,1.082*s,.083,5.49,.355,.18,.061)
    # The vestibule has its own low deck behind the parapet.
    for v,h,m in [(.005,7.923,BLACK),(.006,1.9,LOW)]:
        g.group(m)
        g.poly([(x,y+v,h) for x,y in outline[::-1]])
    face=Face(g,0,21.406)
    b=face.rect
    b(LOW,0,-.118,7.924,4.07,.398,1.727)
    b(CAP,0,-.089,8.842,4.179,.541,.106)
    b('242a32 Iron',0,.151,7.775,1.569,.139,.694)
    # Keep the backing behind the entire fanlight. The masonry stays
    # outside the arc at every point, including the three central keys.
    b(LOW,0,-.342,6.598,4.029,.292,1.205)
    for i in range(26):
        a,c=pi*i/26,pi*(i+1)/26
        u,v=1.34*cos(a),1.34*cos(c)
        face.surface(LOW,(u,-.026,5.397+1.34*sin(a)),(v,-.026,5.397+1.34*sin(c)),
                     (v,-.026,7.08),(u,-.026,7.08))
    for s in (-1,1):
        b(LOW,s*1.716,-.139,4.512,.75,.32,5.28)
        for i in range(13):
            b('cab39b HandBrick',s*1.661,.048,2.37+i*.373,.686,.185,.306)
        for h,w,d,t,m in [(6.779,.568,.25,.152,ASH),(6.87,.677,.289,.068,PALE),
                          (6.946,.656,.256,.092,CAP),(7.06,.712,.321,.115,PALE),
                          (7.211,.782,.407,.151,CAP)]:
            b(m,1.702*s,.112,h,w,d,t)
    # The large semicircular transom is recessed, with six fan spokes.
    arc(face,0,.078,5.397,1.292,.143,LOW,.347,26)
    light(face,0,5.397,1.266,-.042,True)
    for i in range(13):
        a=i*pi/13+.008
        c=(i+1)*pi/13-.008
        t=1.91 if i==6 else 1.865 if 5<=i<=7 else 1.73
        face.molding(PALE if i==6 else ASH if i in (5,7) else LOW,
                     [(r*cos(k),5.397+r*sin(k)) for k,r in
                      [(a,1.354),(c,1.354),(c,t),(a,t)]],-.111,.126 if i==6 else .085)
    # Cream lintel, divided glazed leaves and a pair of lanterns.
    b(HONEY,0,-.112,4.955,2.602,.223,.867)
    for z,h,m,d in [(5.391,.091,PALE,.142),(5.29,.125,LIME,.132),
                    (5.119,.149,LIME,.045),(4.942,.074,HONEY,.092),
                    (4.869,.069,LIME,.116),(4.742,.144,LIME,.065),
                    (4.585,.145,LIME,.096)]:
        b(m,0,.006,z,2.626,d,h)
    for s in (-1,1):
        b(LIME,s*1.164,-.058,3.373,.249,.244,2.472)
        b(PALE,s*1.053,.041,3.373,.072,.106,2.472)
        b(HONEY,s*.507,-.09,3.353,1.006,.148,2.388)
        b(LIME,s*.508,-.029,3.352,.985,.055,2.373)
        b('273137 Glass',s*.499,.009,3.507,.646,.047,1.237)
        b(LIME,s*.499,.048,3.507,.036,.049,1.26)
        b(HONEY,s*.499,.011,4.293,.673,.057,.23)
        b(LIME,s*.499,.047,4.29,.59,.027,.168)
        b(HONEY,s*.499,.009,2.552,.678,.05,.455)
        b(LIME,s*.499,.043,2.55,.591,.03,.367)
        b(TIN,.503*s,.026,2.259,.969,.065,.132)
        b('ae854e Brass',.123*s,.047,3.104,.114,.056,.385)
        face.bar('c59e64 Brass',(.126*s,.134,3.048),(.126*s,.134,3.24),.027,8)
        for z in (3.047,3.241):
            face.bar('c59e64 Brass',(.126*s,.062,z),(.126*s,.134,z),.027,8)
        px=1.789*s
        b(IRON,px,.217,4.352,.137,.191,.403)
        face.bar(IRON,(px,.216,4.267),(px,.528,4.377),.05)
        for z,lo,hi,h,m in [(4.328,.058,.087,.146,IRON),(4.438,.138,.119,.098,IRON),
                              (4.664,.101,.161,.389,'dce9dc Globe'),(4.88,.207,.209,.05,IRON),
                              (4.951,.209,.042,.114,IRON),(5.044,.051,.017,.095,IRON)]:
            g.group(m)
            g.cyl(px,21.917,z,lo,h,6,hi)
        for i in range(6):
            u,v=cos(i*pi/3),sin(i*pi/3)
            face.bar(IRON,(px+.101*u,.511+.101*v,4.469),
                     (px+.17*u,.511+.17*v,4.879),.016,5)
    # Two returns at the entrance base and a stone threshold.
    b(ASH,0,-.063,1.63,4.046,.565,.994)
    b(TREAD,0,.111,2.162,2.611,.419,.033)


def stairs(g):
    f=Face(g)
    b=f.rect
    # Stair geometry is also the walking surface. The two wings have
    # different lengths and rise counts because the ground slopes away.
    for x,y,w,d,h in [(0,21.968,4.03,1.312,2.171),(.016,22.813,3.98,.396,1.987),
                      (.111,23.775,4.172,1.568,1.809)]:
        b(CEMENT,x,y,(h-1.1)/2,w-.034,d-.024,h+1.02)
        b(TREAD,x,y,h-.047,w,d,.094)
    for side,start,end,z,n in [(-1,1.97,4.04,.403,8),(1,2.19,4.60,.232,9)]:
        d=(end-start)/n
        for i in range(n):
            h=1.809-(i+1)*(1.809-z)/n
            u=side*(start+d*(i+.5))
            b(CEMENT,u,23.773,(h-.745)/2,d,1.518,h+.616)
            b(TREAD,u,23.773,h-.054,d+.012,1.571,.109)
        # Short concrete apron where the OPP stair reaches existing pavement.
        b(TREAD,side*(end+.492),23.77,z-.058,.995,1.55,.115)
        b(CEMENT,side*(end+.492),23.77,z-.429,.994,1.548,.636)
    # Forged dark handrails. RAILS records the top of each tube rather
    # than its center line for standing and jumping.
    for x,y,h,u,v,k in RAILS:
        n=round(sqrt((u-x)**2+(v-y)**2)/.147)
        for delta,r in [(-.032,.032),(-.181,.019),(-.81,.019)]:
            f.bar(IRON,(x,y,h+delta),(u,v,k+delta),r,8)
        for i in range(n+1):
            t=i/n
            a=x+(u-x)*t
            d=y+(v-y)*t
            z=h+(k-h)*t
            post=i in [0,n,n//2]
            b(IRON,a,d,z-(.536 if post else .502),.044 if post else .022,
              .044 if post else .022,1.06 if post else .65)
        for a,d,z in [(x,y,h),(u,v,k)]:
            b(IRON,a,d,z-.032,.091,.091,.079)


def make():
    builders=[('80  Hall and court',shell),('81  Main frontage',front),
              ('82  Pollock side',lambda g:side(g,-1)),
              ('83  South side',lambda g:side(g,1)),('84  Service court',rear),
              ('85  Roof and copper',roof),('86  Dormers',garrets),
              ('87  Entrance',entrance),('88  Approach',stairs)]
    out={}
    for key,fn in builders:
        g=Kit(key)
        fn(g)
        out[key]={m:shape for m,shape in g.groups.items() if shape[1]}
    return out

if __name__=='__main__':
    result=make()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,separators=(',',':')),encoding='utf8')
    print('McAllister',sum(len(f) for p in result.values() for _,f in p.values()),'triangles')
