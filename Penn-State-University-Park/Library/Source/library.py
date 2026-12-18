from kit import Kit
from math import sin,cos,pi,hypot,atan2,sqrt,ceil

SOLIDS=[];TEXTS=[];RAILS=[];ROUTES=[];parts={}
brick='e5d2af Brick'
br2='d0bd9e Brick'
iron='26313b Iron'
steel='5f6469 Steel'
chrome='c5c8c5 Zinc'
white='e2e1dc Trim'
roof='393d48 Slate'
rubber='545862 Slate'
concrete='b3aa9e Concrete'
stone='d6c8b4 Stone'
terr='aa533b Trim'
groove='71372a Trim'
slate='525056 Fieldstone'
clear='7797a0 DoorGlass'
blue='394952 Glass'
glaze='618694 Glass'
light='eadcac Globe'
walk='ccc1b1 Paving'
tile='b88068 Paving'
dark='38404a Iron'
def section(name):
    global g
    g=Kit(name)
    parts[name]=g.groups
def B(m,x,y,h,w,d,t,b=0):
    g.group(m);g.box(x,y,h,w,d,t,b)
def C(m,x,y,h,r,t,top=None,n=12):
    g.group(m);g.cyl(x,y,h,r,t,n,top)
def rod(m,p,q,r=.025,n=6):
    g.group(m);g.rod(p,q,r,n)
def solid(x,y,w,d,a,b):SOLIDS.append([x,y,w,d,a,b])
def lerp(p,q,f):
    return tuple(a+(b-a)*f for a,b in zip(p,q))
def face(m,v):
    g.group(m);g.poly(v)
def cap(m,v):
    if sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(v,v[1:]+v[:1]))<0:v=v[::-1]
    face(m,v)
def prism(m,pts,l,h,top=None):
    """Convex wall footprint, level cap. Use the cap material for walking."""
    if sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
    for p,q in zip(pts,pts[1:]+pts[:1]):
        face(m,[(*p,l),(*q,l),(*q,h),(*p,h)])
    face(top or m,[(*p,h) for p in pts])
    face(m,[(*p,l) for p in reversed(pts)])
def linebox(m,p,q,width,lo,hi):
    x,y=q[0]-p[0],q[1]-p[1]
    if hypot(x,y)<.00001:return
    a,b=-y*width/(2*hypot(x,y)),x*width/(2*hypot(x,y))
    prism(m,[(r[0]+s*a,r[1]+s*b) for r,s in [(p,-1),(q,-1),(q,1),(p,1)]],lo,hi)
def floorpoly(pts,base,m=walk):
    cap(m,pts)
    for p,q in zip(pts,pts[1:]+pts[:1]):
        face(concrete,[(*p[:2],base),(*q[:2],base),q,p])
        face(concrete,[(*q[:2],base),(*p[:2],base),p,q])
def strips(poly,hi,step=1.35,lo=-25):
    # A stack of tight horizontal slices follows oblique and curved walls
    # without filling adjacent paths with a single solid bounding box.
    a=min(p[1] for p in poly);b=max(p[1] for p in poly)
    n=max(1,ceil((b-a)/step));step=(b-a)/n
    for j in range(n):
        y=a+(j+.5)*step
        xs=sorted(p[0]+(y-p[1])*(q[0]-p[0])/(q[1]-p[1])
                  for p,q in zip(poly,poly[1:]+poly[:1]) if min(p[1],q[1])<=y<max(p[1],q[1]))
        for u,v in zip(xs[::2],xs[1::2]):
            if v>u:solid((u+v)/2,y,v-u,step+.002,lo,hi)
def block(poly,hi,mat=brick,rmat=roof,clip=True):
    prism(mat,poly,-10,hi,rmat)
    for p,q in zip(poly,poly[1:]+poly[:1]):
        linebox(chrome,p,q,.226,hi-.095,hi+.177)
    if clip:strips(poly,hi)
def rail(p,q,n=None,m=steel):
    RAILS.append([*p,*q])
    a,b=[(x,y,h-.024) for x,y,h in (p,q)]
    rod(m,a,b,.029,8)
    count=n or max(1,round(hypot(p[0]-q[0],p[1]-q[1])/1.65))
    for j in range(count+1):
        x,y,h=lerp(a,b,j/count)
        C(m,x,y,h-.512,.022,1.028,n=7)
    rod(m,(*a[:2],a[2]-.52),(*b[:2],b[2]-.52),.018)

class Wall:
    """Surface-local axes. Horizontal u runs left to right as seen from outdoors."""
    def __init__(self,a,b):
        self.a=a;self.b=b
        dx=b[0]-a[0];dy=b[1]-a[1];self.w=hypot(dx,dy)
        self.c=dx/self.w;self.s=dy/self.w
    def p(self,u,d=0):return self.a[0]+self.c*u-self.s*d,self.a[1]+self.s*u+self.c*d
    def box(self,m,u,v,l,h,d=0,t=.12):
        linebox(m,self.p(u,d),self.p(v,d),t,l,h)
    def label(self,u,h,w,t,s,d=.26,engraved=False):
        TEXTS.append([*self.p(u,d),h,w,t,s,engraved,atan2(self.s,self.c)])
    def panels(self,u,v,l,h,n,r=2,d=.083,m=blue,metal=steel):
        self.box(m,u,v,l,h,d,.066)
        for j in range(n+1):
            x=u+(v-u)*j/n
            self.box(metal,x-.042,x+.042,l,h,d+.077,.135)
        for j in range(r+1):
            z=l+(h-l)*j/r
            self.box(metal,u-.046,v+.046,z-.039,z+.039,d+.078,.124)
    def clay(self,u,v,l,h,d=.158):
        self.box(terr,u,v,l,h,d,.212)
        n=max(1,round((h-l)/.347))
        for j in range(1,n):
            z=l+(h-l)*j/n
            self.box(groove,u,v,z-.011,z+.011,d+.107,.012)
        for j in range(1,max(1,round((v-u)/1.52))):
            x=u+(v-u)*j/round((v-u)/1.52)
            self.box(groove,x-.011,x+.011,l,h,d+.109,.013)
    def doors(self,u,z,n=2,d=.13,m=chrome):
        a=u-.528*n
        self.box(iron,a-.117,a+n*1.056+.117,z,z+2.803,d,.175)
        for j in range(n):
            x=a+.528+1.056*j
            self.box(m,x-.513,x+.513,z+.045,z+2.286,d+.123,.101)
            self.box('3f5862 Glass',x-.427,x+.427,z+.228,z+2.194,d+.193,.063)
            self.box(blue,x-.481,x+.481,z+2.308,z+2.745,d+.089,.067)
            self.box(m,x-.518,x+.518,z+1.064,z+1.161,d+.23,.078)
            t=x+(.353 if j%2==0 else -.353)
            rod(m,(*self.p(t,d+.353),z+.846),(*self.p(t,d+.353),z+1.352),.024,8)
            for k in (.861,1.338):
                rod(m,(*self.p(t,d+.256),z+k),(*self.p(t,d+.353),z+k),.023,7)
            self.box(white,x-.187,x+.187,z+1.434,z+1.54,d+.236,.028)
        self.box(stone,a-.143,a+n*1.056+.143,z-.031,z+.031,d+.20,.464)

# Both OPP rings in one local frame. Positive Y points down the Mall.
X,Z,A=-76.8466252,-9.62423182,-.7745
MX=-26.905
PL=12.683
MID=11.368
ENTRANCE=(MX,28.74)
# Heading uses atan2(dv,du). Stand outside the two pairs of glazed doors.
WEST_DOOR=(-68.438,22.582,-pi/2)
LAMP=(MX,30.315,22.36)
SHOTS=[
 ['library','Pattee',-27.02,89.51,13.978,MX,25.45,19.676,40],
 ['lsteps','Mall steps',-19.84,51.74,0,-26.96,31.84,16.72,61],
 ['lportico','Colonnade',-22.45,39.31,0,MX,27.619,16.814,66],
 ['lcarving','Relief',-12.44,40.56,15.67,-14.94,32.62,16.421,49],
 ['lwest','West Pattee',-86.75,33.49,0,-69.382,21.661,13.736,62],
 ['lpaterno','Paterno',23.106,41.237,14.869,36.251,26.451,18.372,70],
 ['least','East doors',25.6,-24.63,0,19.092,-4.37,16.198,61],
 ['lcurtin','Curtin Rd',49.284,-56.347,20.816,64.827,-32.426,21.748,54],
 ['lsky','Roof',28.17,155.26,124.94,-7.252,2.006,21.61,49]]
limestone='d8c9ae Stone'
ash='bdad97 Stone'
pale='ebe1ce Stone'
wall='f8eace Brick'
base='aa9b88 Fieldstone'
muntin='322f2b Iron'
glass='484f53 Glass'
bronze='494439 Iron'
copper='91ad9e Zinc'
seam='709383 Zinc'
sill='b6ada0 Stone'
gilt='b09a72 Zinc'
black='2b2724 Iron'
pad='c9bda6 Paving'
def rect(mat,x0,x1,y0,y1,z0,z1,clip=False,b=0):
    B(mat,(x0+x1)*.5,(y0+y1)*.5,(z0+z1)*.5,x1-x0,y1-y0,z1-z0,b)
    if clip:solid((x0+x1)*.5,(y0+y1)*.5,x1-x0,y1-y0,z0,z1)
def boxwall(x0,x1,y0,y1,h,mat=wall,top=rubber,lo=2,clip=True):
    rect(mat,x0,x1,y0,y1,lo,h,clip)
    rect(top,x0-.02,x1+.02,y0-.02,y1+.02,h,h+.043)
    for y in [y0,y1]: rect(sill,x0-.12,x1+.12,y-.128,y+.128,h-.217,h+.24)
    for x in [x0,x1]: rect(sill,x-.128,x+.128,y0-.1,y1+.1,h-.217,h+.24)
def hip(x0,x1,y0,y1,e,r):
    # Green standing seam with shallow four-sided hips.
    p=[(x0,y0,e),(x1,y0,e),(x1,y1,e),(x0,y1,e)]
    c=(x0+x1)/2;v=(y0+y1)/2
    s=max(0,(x1-x0-(y1-y0))/2);u=max(0,(y1-y0-(x1-x0))/2)
    q=[(c-s,v-u,r),(c+s,v-u,r),(c+s,v+u,r),(c-s,v+u,r)]
    for i in range(4):
        cap(copper,[p[i-1],p[i],q[i],q[i-1]])
        rod(seam,p[i],q[i],.062)
        if q[i]!=q[i-1]:rod(seam,q[i-1],q[i],.052)
        if i%2==1 and s>.01:
            n=round((x1-x0)/.716)
            for j in range(1,n):
                a=lerp(p[i-1],p[i],j/n)
                f=min(1,abs(a[0]-p[i-1][0])/((y1-y0)/2),abs(p[i][0]-a[0])/((y1-y0)/2))
                b=(a[0],a[1]+(v-a[1])*f,e+(r-e)*f)
                rod(seam,a,b,.016,4)
def frame(w,u,dx,lo,hi,n=4,r=8,d=.074,fill=glass,m=muntin,thick=.032):
    a=u-dx/2;b=u+dx/2
    w.box(black,a-.095,b+.095,lo-.071,hi+.074,d-.04,.155)
    w.box(fill,a,b,lo,hi,d+.042,.054)
    # Preserve thin dark steel glazing bars on the long reading-room lights.
    for j in range(n+1):
        t=a+dx*j/n
        w.box(m,t-thick,t+thick,lo,hi,d+.103,.074)
    for j in range(r+1):
        h=lo+(hi-lo)*j/r
        w.box(m,a,b,h-thick,h+thick,d+.102,.075)
    w.box(limestone,a-.175,b+.175,lo-.159,lo-.046,d+.027,.343)
def coping(w,lo,u=0,v=None,d=.08):
    v=w.w if v is None else v
    for mat,a,b,t in [(ash,0,.086,.26),(limestone,.087,.221,.387),(pale,.221,.288,.554),
                     (stone,.289,.39,.483),(limestone,.39,.524,.851),(iron,.525,.571,.94)]:
        w.box(mat,u-(t-.26)*.36,v+(t-.26)*.36,lo+a,lo+b,d,t)
def disc(m,x,y,z,r,depth,n=20):
    rod(m,(x,y-depth/2,z),(x,y+depth/2,z),r,n)

def cartouche(x,y,z,r):
    """Eight-lobed carved limestone boss. The rim sinks into the jamb."""
    for i in range(16):
        a=pi*i/8;b=a+pi/8
        t,v=(r,.74*r) if i%2==0 else (.74*r,r)
        p=(x+t*cos(a),y,z+t*sin(a))
        q=(x+v*cos(b),y,z+v*sin(b))
        face(pale if i%2 else sill,[p,(x,y+.042,z),q])

def lamp_emblem(x,y,z,s):
    """Paired classical oil lamps cut into the frieze above the portal."""
    def P(u,h,d=.037):return x+u*s,y+d,z+h
    g.group(ash)
    g.extrude([(x+u*s,z+h) for u,h in [(-.206,.047),(.209,.047),(.101,-.042),(-.066,-.054)]],y-.01,y+.032)
    for u,h,d,r in [(0,.047,.019,.061),(0,-.085,.026,.05),(.204,.089,.021,.024)]:
        disc(limestone,x+s*u,y+d,z+h,r,.058,9)
    rod(pale,P(-.085,-.113),P(.08,-.113),.019)
    rod(limestone,P(-.08,.005),P(-.204,.064),.023)
    rod(pale,P(.111,.016),P(.202,.063),.021)

def pattee_portal(w,u,j):
    # Onward State, March 2024. A glass center bay flanked by two timber
    # pairs. The pediment and carved words belong to the center bay only.
    x=MX+j*4.454
    oak='865633 Trim'
    colour=oak if j else bronze
    w.box(black,u-1.084,u+1.084,PL,16.104,.111,.122)
    w.box(bronze,u-1.014,u+1.014,PL+.01,16.043,.174,.084)
    for s in (-1,1):
        a=u+.491*s
        w.box(colour,a-.483,a+.483,PL+.018,PL+2.317,.231,.088)
        z=PL+(.566 if j else .119)
        w.box(glass,a-.369,a+.369,z,PL+2.18,.288,.037)
        w.box(colour,a-.017,a+.017,z,PL+2.184,.317,.026)
        if j:
            for h in (PL+1.121,PL+1.666):
                w.box(oak,a-.371,a+.371,h-.017,h+.017,.318,.026)
            w.box('5c3725 Trim',a-.351,a+.351,PL+.146,PL+.451,.289,.037)
            w.box(oak,a-.296,a+.296,PL+.194,PL+.4,.311,.03)
        else:
            w.box(bronze,a-.369,a+.369,PL+1.045,PL+1.131,.327,.045)
        t=u+s*.093
        rod(gilt,(*w.p(t,.401),PL+.868),(*w.p(t,.401),PL+1.277),.021,8)
        for h in (PL+.887,PL+1.258):
            rod(bronze,(*w.p(t,.264),h),(*w.p(t,.401),h),.022,6)
    w.panels(u-.987,u+.987,15.229,15.949,4,1,.194,glass,bronze)
    w.box(stone,u-1.5,u+1.5,16.037,17.059,.218,.36)
    w.box(ash,u-1.573,u+1.573,17.041,17.143,.248,.47)
    w.box(pale,u-1.611,u+1.611,17.143,17.222,.273,.546)
    w.box(limestone,u-1.242,u+1.242,15.968,16.143,.305,.347)
    for s in (-1,1):
        v=u+1.284*s
        w.box(ash,v-.233,v+.233,PL,16.063,.194,.39)
        t=u+1.135*s
        w.box(limestone,t-.089,t+.089,PL,16.11,.314,.331)
        for i in range(14):
            cartouche(x+s*1.135,28.094,15.823-.221*i,.072)
        lamp_emblem(x+.834*s,28.012,16.554,s)
        if not j:
            w.box(iron,v-.188,v+.188,13.731,14.407,.471,.163)
            w.box(pale,v-.137,v+.137,13.783,14.347,.551,.029)
    for i in range(-5,6):
        cartouche(x+i*.227,28.094,16.057,.072)
    if j:
        # A shallow book motif on the outer lintels.
        for k in range(-2,3):
            B(ash,x+k*.086,28.025,16.573,.061,.067,.258)
        return
    w.label(u,16.695,.475,.167,'T H E',.41,True)
    w.label(u,16.434,1.094,.19,'L I B R A R Y',.41,True)
    for s in (-1,1):
        for i in range(3):
            a=u+s*(.347+.074*i)
            w.box(ash,a-.022,a+.022,16.649,16.755,.418,.033)
    # Central shell and two pairs of scrolls. Only the shallow carved
    # surfaces project past the frame, leaving the transom unobstructed.
    g.group(ash)
    g.extrude([(x-1.54,17.225),(x+1.54,17.225),(x,17.752)],27.753,28.025)
    for s in (-1,1):
        rod(limestone,(x,28.052,17.75),(x+s*1.541,28.052,17.253),.048,8)
        for center,radius,h in [(.272,.184,17.434),(.736,.091,17.344)]:
            def point(i):
                a=i*.468
                r=radius*(1-.041*i)
                return (x+s*(center+r*sin(a)),28.067,h-r*cos(a))
            for k in range(19):rod(pale,point(k),point(k+1),.015,5)
        for k in range(5):
            a=k*.262
            rod(stone,(x,28.056,17.468),(x+s*.209*sin(a),28.112,17.546+.25*cos(a)),.026,5)

def figure(x,y,s):
    # Low-relief scholar and open book. Faces and hands are deliberately
    # simplified. The inscription and position are visible in PSU 576 and 589.
    rect(ash,x-.883,x+.883,y+.079,y+.168,13.83,16.52)
    rect(limestone,x-.798,x+.798,y+.166,y+.199,13.927,16.431)
    def P(u,h,d=.24):return x+s*u,y+d,h
    def polygon(m,q,d=.24):
        g.group(m)
        g.extrude([(x+u*s,z) for u,z in q],y+.189,y+d)
    polygon('c4b398 Stone',[(-.36,14.15),(-.473,14.93),(-.195,15.91),(.09,16.013),(.477,15.738),(.429,14.237)])
    polygon(pale,[(-.26,15.79),(.04,16.01),(.33,15.83),(.13,15.17),(-.249,14.78),(-.382,15.09)],.252)
    # Both scholars look toward the porch. On the west panel the figure
    # wears a mortarboard and holds up a scroll. On the east he reads.
    polygon(stone,[(-.075,16.168),(.112,16.243),(.267,16.067),(.131,15.9),(-.03,15.837),(-.121,15.977)],.338)
    rod(ash,P(-.091,16.077,.345),P(.078,16.063,.349),.017)
    rod(pale,P(-.055,16.063,.344),P(-.107,15.994,.382),.026)
    rod(ash,P(-.087,15.94,.342),P(.029,15.938,.346),.011)
    if s<0:
        polygon(limestone,[(-.244,16.147),(.166,16.124),(.36,16.284),(-.136,16.314)],.369)
        rod(sill,P(.317,16.253,.378),P(.333,15.965,.379),.018)
        rod(stone,P(.333,15.965,.379),P(.353,15.873,.38),.032)
    else:
        disc(ash,x+.156,y+.281,16.184,.163,.126,14)
        for i in range(5):
            rod(stone,P(.016+.043*i,16.19,.363),P(.067+.046*i,16.083,.364),.019)
    for j in range(5):
        q=[P(.36-.07*j,15.86-.074*j,.289),P(.003-.045*j,15.15-.056*j,.29),P(-.37,14.93-.046*j,.285)]
        rod(stone,q[0],q[1],.025);rod(stone,q[1],q[2],.023)
        rod(pale,P(.426-.099*j,14.278,.271),P(.229-.064*j,14.883,.271),.029)
    if s<0:
        polygon(pale,[(-.728,16.219),(-.397,16.213),(-.11,14.986),(-.551,15.034)],.324)
        for i in range(3):
            rod(stone,P(-.69+i*.104,16.17,.341),P(-.436+i*.101,15.117,.341),.016)
        rod(ash,P(-.728,16.219,.349),P(-.397,16.213,.349),.059)
        rod(stone,P(.097,15.046,.344),P(-.292,15.453,.402),.087,8)
        for i in range(4):
            rod(pale,P(-.242,15.361+.033*i,.419),P(-.386,15.435+.039*i,.418),.018)
    else:
        polygon(pale,[(-.724,15.535),(-.45,15.423),(-.167,15.601),(-.154,15.421),(-.461,15.227),(-.74,15.344)],.329)
        for u in [-.707,-.173]:
            rod(stone,P(-.463,15.389,.361),P(u,15.563,.361),.042)
        rod(stone,P(-.146,14.83,.316),P(-.462,15.214,.349),.094,8)
        for i in range(4):
            rod(pale,P(-.539,15.203+.033*i,.385),P(-.394,15.266+.034*i,.373),.018)
    top='THE TRUE UNIVERSITY' if s>0 else 'THE LIBRARY IS A SUMMONS'
    bottom='IS A COLLECTION OF BOOKS' if s>0 else 'TO SCHOLARSHIP'
    for z,t in [(16.873,top),(16.715,bottom)]:TEXTS.append([x,y+.161,z,1.848,.116,t,True])

def pattee():
    section('130  Pattee colonnade')
    boxwall(-62.23,8.23,12.14,27.616,23.958)
    w=Wall((-62.23,27.616),(8.23,27.616))
    for s in [-1,1]:
        x=MX+11.818*s
        u=MX+8.26*s;v=MX+15.91*s
        a,b=sorted([u,v])
        rect(wall,a,b,27.526,32.74,3,23.958,True)
        rect(base,a-.048,b+.048,27.582,32.882,4.5,13.271)
        for z,h,t in [(13.25,13.485,.192),(13.481,13.516,.244),(13.519,13.76,.154)]:
            rect(limestone,a-.067,b+.067,27.498,32.77+t,z,h)
        w0=Wall((a,32.74),(b,32.74))
        frame(w0,x-a,2.039,17.28,22.506,4,6,.134,glass,muntin,.023)
        for t in [-1,1]:
            xx=x+1.167*t
            rect(ash,xx-.066,xx+.066,32.742,32.876,13.78,22.53)
        rect(stone,x-1.071,x+1.071,32.739,32.885,13.771,17.109)
        figure(x,32.74,s)
        # Arched return jambs and relief panel surrounds.
        for u in [x-1.061,x+1.061]:
            rect(limestone,u-.052,u+.052,32.811,32.956,13.56,17.09)
        # Three tall sash bays on each flank in the straight-on Mall views.
        for j in range(3):
            xx=MX+s*(18.08+5.754*j)
            frame(w,xx+62.23,2.16,13.78,22.269,4,12,.073,glass,muntin,.023)
            w.box(stone,xx+61.044,xx+63.416,13.486,13.738,.12,.384)
            for t in [-1,1]:
                u=xx+62.23+t*1.194
                w.box(brick,u-.051,u+.051,13.658,22.454,.151,.244)
        low,hi=sorted([MX+s*15.83,MX+s*35.024])
        w.box(base,low+62.23,hi+62.23,6,13.416,.06,.177)
        w.box(limestone,low+62.23,hi+62.23,13.383,13.609,.104,.308)
        w.box(stone,low+62.23,hi+62.23,22.43,23.484,.046,.235)
        coping(w,23.398,low+62.23,hi+62.23)
        hip(low-.21,hi+.23,12.118,27.979,24.096,25.465)
    # The 1940 porch is open through to the back wall. Pillar spacing follows
    # the original first floor plan. The entrance is over 4 m inside the line.
    rect(limestone,MX-15.916,MX+15.916,27.12,32.868,22.589,24.233)
    rect(stone,MX-16.127,MX+16.127,27.516,33.091,24.224,24.493)
    front=Wall((MX-15.916,32.862),(MX+15.916,32.862))
    coping(front,23.734)
    for j in range(54):
        x=MX+(.5+j-27)*.5822
        B(ash,x,33.081,23.835,.347,.334,.105)
    for u in [-6.61,-2.204,2.204,6.61]:
        x=MX+u
        rect(limestone,x-.576,x+.576,31.457,32.748,12.534,22.662,True,.033)
        for h,xw,hh in [(12.764,1.298,.162),(22.295,1.198,.083),(22.382,1.255,.103),(22.548,1.42,.222)]:
            B(stone,x,32.112,h,xw,xw+.092,hh,.022)
        disc(ash,x,32.942,23.153,.391,.118,24)
        disc(limestone,x,33.01,23.153,.316,.039,24)
        for j in range(10):
            a=pi*j/5
            disc(pale,x+.253*cos(a),33.052,23.153+.253*sin(a),.046,.07,7)
    section('131  Entrance and reading rooms')
    for j in [-1,0,1]:
        x=MX+j*4.454;u=x+62.23
        frame(w,u,2.178,17.897,22.316,4,6,.118,glass,muntin,.023)
        pattee_portal(w,u,j)
        C(bronze,x,30.315,22.57,.162,.054,n=12)
        C(light,x,30.315,22.539,.12,.013,n=12)
    # Reading room rises a full storey above the copper roofs.
    a=MX-10.12;b=MX+10.12
    boxwall(a,b,11.865,27.649,32.429)
    for w in [Wall((a,27.65),(b,27.65)),Wall((b,11.865),(a,11.865)),
              Wall((a,11.865),(a,27.65)),Wall((b,27.65),(b,11.865))]:
        n=5 if w.w>18 else 3
        for j in range(n):
            u=w.w/2+(j-(n-1)/2)*3.062
            frame(w,u,2.103,24.443,30.973,4,10,.077,glass,muntin,.024)
            if j!=n//2:
                for k in (5,6):
                    for col in range(4):
                        uu=u-1.023+col*.52575
                        w.box(blue,uu,uu+.47,24.473+k*.653,25.066+k*.653,.153,.01)
        w.box(ash,0,w.w,30.939,31.109,.073,.352)
        coping(w,31.95)
    hip(a-.244,b+.244,11.647,27.864,32.593,33.827)


def ramp(x0,x1,y0,y1,h0,h1,bot=5,mat=pad):
    floorpoly([(x0,y0,h0),(x1,y0,h0),(x1,y1,h1),(x0,y1,h1)],bot,mat)
def flight(cx,span,y,run,n,top,bottom,rails):
    step=run/n;rise=(top-bottom)/n
    for j in range(n):
        w=span+(1.398 if j>=n-2 else 0)
        z=top-j*rise
        rect(pad,cx-w*.5,cx+w*.5,y+j*step,y+(j+1)*step,z-.344,z)
        B(sill,cx,y+(j+1)*step+.003,z-.053,w+.014,.021,.039)
    for x in rails:
        x+=cx
        rail((x,y-.367,top+1.035),(x,y+.152,top+1.035),1,bronze)
        rail((x,y+.152,top+1.035),(x,y+run+.122,bottom+1.035),3,bronze)
        rail((x,y+run+.122,bottom+1.035),(x,y+run+.446,bottom+1.035),1,bronze)
def stairside(x1,x2,y0,y1,z,width):
    side=1 if x2>x1 else -1
    n=7
    for j in range(n):
        t0=x1+(x2-x1)*j/n;t1=x1+(x2-x1)*(j+1)/n
        rect(pad,min(t0,t1),max(t0,t1),y0,y1,6,MID-(MID-z)*j/n)
    for y in [y0+.104,y1-.104]:
        rail((x1,y,MID+1.028),(x2,y,z+1.037),2,bronze)
def mall():
    section('132  Library Mall flights')
    rect(pad,-35.47,-18.34,27.582,33.18,5,PL)
    flight(MX,14.55,33.18,3.235,9,PL,MID,[-7.032,-2.252,2.252,7.032])
    rect(pad,-40.076,-13.694,36.415,41.541,6,MID)
    flight(MX,26.34,41.541,3.234,9,MID,10.107,[-12.82,-6.716,0,6.716,12.82])
    ramp(-40.84,-13.0,44.775,47.31,10.107,9.47)
    for s in [-1,1]:
        # Cheek blocks, recessed panels and the raised planting beds.
        x=MX+s*8.514
        lo=x-1.251;hi=x+1.251
        rect(base,lo,hi,32.72,35.755,4,12.526,True)
        rect(limestone,lo-.08,hi+.08,32.782,35.824,12.471,12.704)
        B(ash,x,35.779,11.951,2.166,.054,.777)
        B(stone,x,35.812,11.951,2.046,.027,.68)
        for h,width,text in [(12.12,1.7,'PATTEE LIBRARY AND'),(11.95,1.49,'PATERNO LIBRARY'),(11.785,1.14,'Central Entrance')]:
            TEXTS.append([x,35.836,h,width,.136,text,True])
        x=MX+s*13.797
        rect(base,x-.557,x+.557,37.73,44.157,5,11.674,True)
        rect(stone,x-.608,x+.608,37.72,44.271,11.673,11.858)
        xa,xb=sorted([MX+s*7.285,MX+s*12.995])
        rect(pad,xa,xb,35.734,36.445,6,MID)
        xa,xb=sorted([MX+s*9.77,MX+s*15.863])
        rect('717947 Turf',xa,xb,32.92,35.694,6,11.68)
        for j in range(10):
            xx=xa+.31+j*(xb-xa-.52)/9
            C('586e3d Turf',xx,34.38,11.94,.598,.997,.437,9)
            C('73814b Turf',xx,34.38,12.409,.451,.219,.267,8)
    rect(pad,-69.735,-39.983,35.77,37.987,5,MID)
    rect(pad,-13.776,5.93,35.63,37.87,5,MID)
    for a,b in [(-69.665,-41.065),(-12.601,5.834)]:
        B(stone,(a+b)/2,37.924,11.444,b-a,.337,.16)
        rail((a,37.942,12.438),(b,37.942,12.438),None,bronze)
    stairside(-69.735,-72.05,35.77,37.987,10.148,2.22)
    stairside(5.93,9.037,35.63,37.87,9.928,2.24)
    floorpoly([(-72.05,35.77,10.148),(-72.05,37.987,10.148),(-75.38,37.987,9.463),(-75.38,35.77,9.57)],6)
    floorpoly([(9.037,35.63,9.928),(9.037,37.87,9.928),(11.462,37.87,9.441),(11.462,35.63,9.653)],6)
    for a,b in [(-62.07,-42.68),(-11.196,5.951)]:
        rect('78834c Turf',a,b,27.669,35.751,5,11.113)
        B(ash,(a+b)/2,35.664,11.215,b-a,.234,.45)
    for a in [-9.36,1.612]:
        rect(pad,a,a+5.47,27.855,35.73,6,11.375)
    # The long low bench on the edge of the lawn is visible from the
    # colonnade. The base follows the local DEM at the path intersection.
    # Make the slab a walkable top, so there is no invisible body collider.
    by=54.45
    for j in range(-2,3):
        B(sill,MX+j*1.932,by,9.011,.426,.414,.415,.022)
    B(pad,MX,by,9.282,8.844,.531,.233,.019)
    for j in range(-1,2):
        B(ash,MX+j*2.214,by,9.395,.024,.524,.013)
    # Curved access to the porch is out of the central lane of the rail.
    ROUTES.append(['Pattee Mall',[[MX+1.22,48.26],[MX+1.22,38.56],[MX,37.414],[MX,28.74]],PL])

def west_portal(w):
    # West Pattee has four brushed metal leaves. A narrow continuous
    # transom spans each pair. See the 2019 terrace and entrance views.
    u=WEST_DOOR[0]-w.a[0];z=9.49
    w.box(brick,33.09,u-2.204,8.793,12.44,.213,.493)
    w.box(blue,u-2.209,43.975,z,12.431,.084,.108)
    for end in [u-2.163,u+2.362,43.86]:
        w.box(steel,end-.034,end+.034,z,12.395,.186,.104)
    for i in range(4):
        a=u+(i-1.5)*.944
        w.box(white,a-.465,a+.465,z+.012,z+2.425,.178,.093)
        for lo,hi in [(.261,.873),(1.116,2.276)]:
            w.box(steel,a-.336,a+.336,z+lo-.018,z+hi+.018,.219,.043)
            w.box(glass,a-.323,a+.323,z+lo,z+hi,.246,.036)
        pull=a+(.379 if i%2==0 else -.379)
        rod(steel,(*w.p(pull,.326),z+1.016),(*w.p(pull,.326),z+1.362),.017,8)
        for h in (1.02,1.356):
            rod(steel,(*w.p(pull,.223),z+h),(*w.p(pull,.326),z+h),.016,6)
    for a in (u-1.92,u,u+1.92):
        w.box(white,a-.04,a+.04,z,12.297,.21,.097)
    w.box(white,u-1.946,u+1.946,z+2.43,z+2.496,.207,.11)
    w.box(white,u-1.946,u+1.946,z+2.729,12.382,.209,.113)
    w.box(stone,u+2.372,u+3.024,9.369,12.454,.369,.861)
    w.box(limestone,33.008,44.022,12.319,13.372,.37,.938)
    w.label(u,12.982,5.413,.223,'PATTEE LIBRARY AND PATERNO LIBRARY',.851,True)
    w.label(u,12.651,1.696,.176,'West Entrance',.852,True)
    for i in (-1,0,1):
        C(light,*w.p(u+2.72*i,.614),12.31,.071,.02,n=9)
    # Threshold mats are flush with the paving. Leave a continuous path
    # from the accessible approach to the west entry interaction point.
    for i in (-1,1):
        B(rubber,*w.p(u+i*.936,.878),9.498,1.798,1.192,.012)
    # Shared waste receptacle and seating are in outdoor_placements.json.

def west():
    section('133  West Pattee')
    boxwall(-106.25,-62.2,-19.26,21.681,23.946)
    boxwall(-84.62,-61.19,-16.667,5.47,27.78)
    for a,b in [((-106.254,-19.265),(-106.254,21.686)),((-106.25,21.686),(-62.217,21.686)),((-62.19,-19.26),(-106.25,-19.26))]:
        w=Wall(a,b)
        south=b[1]==21.686 and w.w>42;n=9 if south else 8
        w.box(ash,-.086,w.w+.092,12.316,13.354,.1,.347)
        w.box(limestone,-.135,w.w+.144,13.308,13.603,.123,.419)
        w.box(stone,-.312,w.w+.304,23.521,24.061,.183,.876)
        for j in range(n):
            u=(j+.5)*w.w/n
            if south:
                w.box(steel,u-.886,u+.886,13.567,22.626,.101,.147)
                for k in range(3):
                    z=13.667+k*2.95
                    w.panels(u-.813,u+.813,z,z+.688,4,1,.181,blue,chrome)
                    w.panels(u-.813,u+.813,z+.694,z+2.856,2,1,.183,glass,chrome)
            else:
                frame(w,u,1.628,13.882,22.376,3,9,.111,glass,muntin,.021)
            if not south:w.panels(u-1.077,u+1.077,22.614,23.482,2,1,.067,blue,steel)
            if not south and j%2==1:w.panels(u-.84,u+.84,10.653,12.614,2,2)
        if south:
            w.panels(.248,w.w-.228,22.642,23.432,32,1,.079,blue,steel)
            w.panels(.316,33.1,9.349,12.447,28,1,.138,blue,steel)
            w.box(copper,.336,33.016,10.098,10.372,.194,.033)
            w.box(stone,-.02,33.14,12.319,13.371,.369,.938)
            for j in range(8):
                u=.32+4.648*j
                w.box(white,u-.23,u+.23,8.74,12.538,.228,.596)
                if j>0:
                    w.box(iron,u-.074,u+.074,10.883,11.612,.542,.097)
                    w.box(light,u-.044,u+.044,10.916,11.571,.597,.042)
            west_portal(w)
    for x,y,z in [(-99.77,-4.75,24),(-97.79,-4.54,24),(-78.34,-7.21,27.78),(-68.65,-13.6,27.78)]:
        B(chrome,x,y,z+.276,1.63,1.62,.51)
        B(steel,x,y,z+.56,1.698,1.71,.134)
    # Curtin Road projecting canopy, plain underside
    rect(limestone,-85.92,-60.834,-27.643,-24.22,16.318,16.793)
    for x in [-85.51,-79.428,-73.367,-67.411,-61.01]:
        rect(base,x-.143,x+.143,-26.168,-25.603,11.649,16.465,True)
    section('134  Collaboration Commons')
    ramp(-105.84,-65.164,21.66,27.607,9.493,9.481)
    ramp(-105.84,-65.164,27.607,30.854,9.481,9.544)
    # From the 2019 Collaboration Commons terrace photos: a hedge against
    # the glazing, grass west of the seating area, and a paved entry lane.
    rect('6c854a Turf',-104.37,-84.345,25.193,30.183,9.436,9.566)
    rect('6a5141 Fieldstone',-105.452,-70.989,22.214,22.919,9.419,9.548)
    for i in range(51):
        x=-105.088+i*.674
        C('536834 Turf',x,22.582,9.699,.377,.354+.079*cos(i*13),.291,7)
    # The charging towers stand in this planting strip, above the pavement.
    rect('795643 Fieldstone',-84.319,-74.152,26.852,29.186,9.381,9.575)
    rect(ash,-104.863,-79.472,30.122,30.556,6,9.954,True)
    for i in range(14):
        x=-104.884+1.817*i
        rect(pad,x,x+1.811,30.102,30.572,9.916,10.062)
    for i in range(3):
        x=-79.44+1.599*i
        rect(pad,x,x+1.592,30.113,30.551,9.481,9.936-.129*i)
    ramp(-74.527,-66.12,30.854,34.96,9.544,9.951)
    ROUTES.append(['West Pattee',[[-70.11,27.516],[-68.43,22.582]],9.493])


def north():
    section('135  Stack Building and Curtin Road')
    boxwall(-62.204,6.31,-19.87,12.183,23.872)
    w=Wall((6.312,-19.87),(-60.592,-19.87))
    w.panels(1.384,65.992,12.921,23.015,38,8,.122,glass,bronze)
    for j in range(20):
        x=1.38+j*3.399
        w.box(steel,x-.061,x+.061,12.657,23.674,.211,.213)
    for h in [13.131,15.94,18.535,21.21,23.19]:
        w.box(bronze,1.228,66.33,h-.08,h+.091,.231,.196)
    w.box(ash,.028,66.75,11.044,13.045,.077,.42)
    w.box(stone,.028,66.75,23.211,23.814,.077,.49)
    # The 1950s stack block uses long banks of metal windows.
    w=Wall((6.304,1.026),(6.304,-19.877))
    for j in range(4):frame(w,2.947+4.439*j,2.168,13.784,22.57,4,12,.182,glass,muntin,.022)
    w.box(stone,0,w.w,13.522,13.739,.179,.413)
    # Bronze book-return canopy shown in the 2023 closure notice.
    w.box('36466b Slate',12.282,14.821,14.167,14.586,.642,1.379)
    w.label(13.572,14.372,1.92,.197,'BOOK RETURN',1.354)
    w.box(steel,13.359,13.767,13.619,13.849,.131,.328)
    w.box(iron,13.419,13.708,13.719,13.763,.311,.021)
    # Service wells and separate risers measured above the stack slab.
    boxwall(-37.44,-17.93,-15.624,-10.948,26.955,chrome,roof,23.899,False)
    boxwall(-31.263,-22.725,-18.693,-13.623,26.856,steel,roof,23.879,False)
    boxwall(-29.34,-22.797,-.719,5.371,26.565,chrome,rubber,23.875,False)
    for x,y,z in [(-14.548,-10.232,23.926),(-38.835,-.925,23.938),(-26.838,-5.186,23.963)]:
        B(chrome,x,y,z+1.298,5.438,2.845,2.674)
        B(steel,x,y,z+2.663,5.49,2.94,.184)
        for t in range(9):B(dark,x,y-1.467,z+.235+.245*t,4.778,.083,.122)
    for j in range(3):
        x=-36.255+4.76*j
        q=[(x+a,9.242+b,23.933) for a,b in [(-1.912,-1.884),(1.912,-1.884),(1.912,1.884),(-1.912,1.884)]]
        for k in range(4):
            cap(glass,[q[k-1],q[k],(x,9.242,25.679)])
            rod(chrome,q[k],(x,9.242,25.679),.041)
    # Joined patina transit shelters lie parallel to Curtin Road.
    for a,b in [(-85.888,-61.134),(85.41,98.49)]:
        y=-26.041 if a<0 else -30.432
        h=16.763
        B(steel,(a+b)/2,y,h-.211,b-a,3.38,.351)
        for t in [-1,1]:
            cap(copper,[(a,y,h+.154),(b,y,h+.154),(b,y+1.834*t,h-.123),(a,y+1.834*t,h-.123)])
        if a>0:
            for x in [85.823,92.07,98.05]:
                rect(steel,x-.148,x+.148,y-.116,y+.116,9.686,16.627,True)
    for sign in [-1,1]:
        signwall=Wall((-1.87,-24.344),(-5.31,-24.344))
        if sign<0:
            signwall=Wall((-5.31,-23.827),(-1.87,-23.827))
            boxwall(-5.314,-1.87,-24.344,-23.827,14.777,stone,limestone,11.405)
        signwall.label(1.72,14.412,2.524,.291,'Pattee Library',.027,True)
        signwall.label(1.72,13.912,2.578,.291,'Paterno Library',.027,True)

def link():
    section('136  East colonnade')
    # This low link joins the protected rear forecourt with the Mall side.
    boxwall(6.236,33.24,.804,23.372,17.748)
    boxwall(14.171,24.903,-5.246,.881,17.777)
    w=Wall((24.903,-5.246),(14.171,-5.246))
    w.panels(.148,w.w-.148,12.757,16.658,12,2,.112,glass,bronze)
    for j in range(3):
        u=2.183+3.18*j
        w.doors(u,12.795,2,.284,bronze)
    for j in range(4):
        u=.585+j*3.182
        w.box(limestone,u-.315,u+.315,12.593,16.605,.361,.932)
        w.box(ash,u-.383,u+.383,12.681,12.997,.423,1.091)
        w.box(pale,u-.423,u+.423,16.199,16.351,.421,1.112)
        w.box(stone,u-.488,u+.488,16.339,16.571,.422,1.18)
    w.box(limestone,-.087,w.w+.087,16.537,17.603,.436,1.193)
    w.label(5.372,17.184,8.243,.276,'PATTEE LIBRARY AND PATERNO LIBRARY',1.046,True)
    w.label(5.372,16.821,2.376,.215,'East Entrance',1.052,True)
    coping(w,17.375,-.09,w.w+.09,.833)
    for a,b in [((33.1,.803),(24.919,.803)),((14.177,.802),(6.316,.802))]:
        r=Wall(a,b)
        r.panels(.245,r.w-.245,13.268,16.693,5,2,.115,blue,bronze)
        coping(r,17.351)
    w=Wall((6.294,23.371),(29.595,23.371))
    w.panels(.263,w.w-.344,10.323,16.887,17,4,.119,glass,bronze)
    w.doors(6.165,10.317,4,.319,bronze)
    for u in [.346,2.214,9.516,12.366,15.535,18.664,21.844]:
        w.box(limestone,u-.239,u+.239,8.11,17.264,.096,.733)
        w.box(stone,u-.354,u+.354,16.684,17.137,.126,.878)
    coping(w,17.311)
    rect(pad,8.668,16.221,23.323,24.201,6.476,10.317)
    flight(12.435,7.507,24.201,1.289,4,10.317,9.674,[-3.568,3.568])
    ramp(8.232,16.733,25.49,27.383,9.674,9.623)
    ramp(13.936,25.313,-16.84,-5.241,12.812,12.795)
    ramp(13.936,25.313,-21.63,-16.839,12.811,12.812)
    ramp(25.312,33.14,-17.29,.823,12.787,12.865)
    ramp(6.27,13.937,-17.3,-7.642,12.759,12.795)
    ramp(6.27,9.744,-7.642,.797,12.795,12.825)
    ramp(9.73,14.16,-7.652,.809,12.795,13.206)
    for x in [9.79,14.063]:
        rail((x,-7.644,13.855),(x,-.282,14.202),4,bronze)
    for s in [-1,1]:
        x=19.347+s*6.204
        C(iron,x,-12.63,14.978,.087,4.324)
        C(bronze,x,-12.63,12.99,.213,.686,.105)
        for t in [-1,1]:
            rod(iron,(x,-12.63,16.517),(x+.49*t,-12.63,16.997),.055)
            C(iron,x+.485*t,-12.63,16.974,.204,.107,n=10)
            C(light,x+.485*t,-12.63,17.297,.189,.549,.241,8)
            C(bronze,x+.485*t,-12.63,17.661,.297,.196,.07,8)
    ROUTES.append(['Library East',[[19.543,-16.256],[19.543,-6.673]],12.796])

def paterno():
    section('137  Paterno east wing')
    # Four-floor and five-floor sections have independent roof heights.
    boxwall(33.204,82.627,-19.836,25.137,31.196)
    boxwall(37.556,82.627,25.128,29.377,31.196)
    strips([(34.53,25.206),(37.558,28.241),(37.558,25.024)],31.153,.32)
    boxwall(53.618,75.989,-34.092,-19.574,31.162)
    boxwall(75.883,82.614,-27.384,-19.7,31.163)
    boxwall(82.593,106.157,-27.413,14.101,27.542)
    boxwall(90.718,106.24,14.064,15.498,27.521)
    boxwall(41.458,47.11,-22.239,-19.634,34.064)
    boxwall(81.494,85.065,15.142,20.951,34.034)
    boxwall(37.533,47.392,28.153,34.067,31.293)
    boxwall(26.52,33.228,-.671,10.957,31.815)
    # Tall stacked fins face the Mall. The older wing is emphatically
    # vertical. The later north and east stack extension is lower.
    w=Wall((47.323,29.377),(82.611,29.377))
    for j in range(6):
        u=.645+j*6.838
        w.box(br2,u-.512,u+.526,9.381,31.64,.12,.773)
        w.box(limestone,u-.563,u+.576,31.399,31.744,.176,.817)
        for k in range(5):
            h=10.618+k*4.132
            w.panels(u-.377,u+.377,h,h+3.079,1,2,.526,glass,muntin)
            w.box(ash,u-.512,u+.526,h+3.114,h+3.922,.417,.238)
    w.box(limestone,0,w.w,9.429,10.14,.062,.331)
    w=Wall((33.207,-19.764),(33.207,-.674))
    for u in [.654,6.834,13.64,18.66]:
        for k in range(4):
            h=13.321+4.17*k
            w.panels(u-.411,u+.411,h,h+3.247,1,2,.143,glass,muntin)
            w.box(ash,u-.501,u+.501,h+3.22,h+3.787,.09,.314)
    for a,b,n in [((53.643,-19.838),(33.227,-19.838),3),((82.631,14.086),(82.631,-27.385),6),
                  ((37.514,34.075),(47.367,34.075),2),((26.51,-.672),(26.51,10.971),2)]:
        w=Wall(a,b)
        for j in range(n):
            u=(j+.48)*w.w/n
            for k in range(4):
                h=13.657+4.132*k
                w.panels(u-.465,u+.465,h,h+2.891,1,2,.101,glass,muntin)
            w.box(br2,u+.522,u+1.077,12.32,30.853,.132,.567)
    for a,b,n in [((106.156,15.483),(106.156,-27.41),9),((90.717,15.502),(106.242,15.502),3),((106.158,-27.419),(75.98,-27.419),6)]:
        w=Wall(a,b)
        for j in range(n):
            u=(j+.5)*w.w/n
            if j in [0,n-1]:
                w.box(br2,u-1.894,u+1.894,11.47,27.123,.163,.411)
            for k in range(4):
                h=12.483+k*3.718
                frame(w,u,1.997,h,h+2.777,2,2,.413 if j in [0,n-1] else .172,blue,steel)
        w.box(stone,0,w.w,26.983,27.56,.107,.46)
    section('138  Paterno lantern and diagonal entrance')
    # The re-entrant corner is cut at 45 degrees beside the side stairs.
    for a,b,h in [((29.478,25.259),(34.535,25.259),35.482),
                  ((34.535,25.259),(37.562,28.286),35.482),
                  ((37.562,28.286),(37.562,33.991),35.482)]:
        w=Wall(a,b);u=w.w/2
        w.box(brick,0,w.w,8.522,h,-1.164,2.418)
        w.box(stone,-.088,w.w+.092,h-.296,h+.057,.19,.632)
        if abs(w.c)<.9 and abs(w.s)<.9:
            w.panels(.097,w.w-.097,10.371,h-.789,4,15,.186,glass,bronze)
            w.doors(u,10.353,2,.434,bronze)
            w.box(stone,-.154,w.w+.159,13.334,14.061,.462,1.263)
            w.label(u,13.741,3.441,.265,'PATERNO LIBRARY',1.108,True)
            w.box(stone,-.141,w.w+.137,30.181,30.675,.261,.765)
        else:
            for k in range(5):
                z=10.962+k*4.148
                frame(w,u,1.145,z,z+2.835,1,2,.131,glass,bronze)
    q=[(29.46,25.267),(34.566,25.267),(37.559,28.251),(37.559,33.946),
       (47.243,33.946),(47.243,29.153),(41.939,25.28),(41.939,14.374),(29.46,14.374)]
    # Split the L into clear spans to avoid crossed roof triangles.
    prism(brick,[q[0],q[1],(37.553,21.917),(37.553,14.374),q[8]],10,35.357,roof)
    strips([(29.445,23.387),(33.245,23.387),(33.25,25.228),(29.461,25.228)],35.39)
    prism(brick,[q[1],q[2],(41.939,24.234),(37.553,21.917)],10,35.531,roof)
    prism(brick,[(37.553,21.917),(41.939,24.234),(41.939,14.374),(37.553,14.374)],10,35.531,roof)
    prism(brick,[q[2],q[3],q[4],q[5],(41.939,24.234)],31.194,31.69,roof)
    boxwall(35.87,42.348,14.378,19.274,36.41,br2,rubber,31.143,False)
    boxwall(42.37,47.215,19.217,26.495,35.484,br2,rubber,31.162,False)
    w=Wall((34.551,25.261),(37.563,28.245))
    for d,e,h in [(0,4.426,10.353),(4.426,4.768,10.194),(4.768,5.11,10.034),(5.11,5.454,9.884),(5.454,5.793,9.72)]:
        prism(stone,[w.p(-.03,d),w.p(w.w+.03,d),w.p(w.w+.03,e),w.p(-.03,e)],7.628,h,pad)
    for u in [.132,w.w-.132]:
        rail((*w.p(u,3.95),11.392),(*w.p(u,5.912),10.63),2,bronze)
    rampPts=[(*w.p(-.03,5.793),9.72),(*w.p(w.w+.03,5.793),9.72),
             (*w.p(w.w+.03,7.83),9.481),(*w.p(-.03,7.83),9.413)]
    floorpoly(rampPts,7.24)
    ROUTES.append(['Paterno stairs',[list(w.p(w.w/2,8.62)),list(w.p(w.w/2,1.392))],10.353])
    # Long north curtain wall and jointed stone shoulders toward Curtin Road.
    w=Wall((75.984,-34.097),(53.614,-34.097))
    for t in [0,1]:
        u=t*(w.w-2.89)
        w.box(brick,u,u+2.884,11.846,31.394,.113,.454)
        for k in range(4):
            frame(w,u+1.28,1.382,13.227+4.228*k,16.302+4.228*k,2,2,.368,blue,bronze)
    w.panels(2.869,w.w-2.879,13.017,30.334,13,12,.191,glass,steel)
    for k in range(5):
        h=13.432+k*4.165
        w.box(steel,2.843,w.w-2.853,h-.112,h+.113,.327,.288)
    w.box(stone,2.801,w.w-2.811,30.318,31.133,.148,.606)
    w.label(w.w/2,30.688,8.623,.54,'PATERNO LIBRARY',.463,True)
    for x,y in [(54.48,-31.821),(74.334,-32.016),(80.115,-17.101),(77.334,-16.237)]:
        B(steel,x,y,31.832,1.527,1.714,1.322)
        B(chrome,x,y,32.458,1.672,1.921,.201)
        C(dark,x,y,32.748,.447,.351,n=14)
    for a,b in [((53.884,-32.503),(82.531,-4.318)),((53.882,-32.457),(53.913,13.813)),((75.407,-32.416),(75.386,10.59))]:
        linebox(chrome,a,b,.486,31.192,31.289)
def make():
    parts.clear();TEXTS.clear();SOLIDS.clear();RAILS.clear();ROUTES.clear()
    pattee();mall();west();north();link();paterno()
    return {k:{name:d for name,d in v.items() if d[1]} for k,v in parts.items()}

if __name__=='__main__':
    site=make()
    print(sum(len(f) for part in site.values() for v,f in part.values()),'triangles,',len(SOLIDS),'solids,',len(RAILS),'rails')
    print({k:sum(len(f) for v,f in part.values()) for k,part in site.items()})
