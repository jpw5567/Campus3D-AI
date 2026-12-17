"""Old Botany roof in metres. Z uses the Old Main stair datum.

The Old Botany laser profile locates the eaves, slopes, ridge and four
eyebrows. The roof plan and colours follow the 2025 OPP aerial. For the
slate courses, sash proportions and snow rail see the two south-east views
in References/archive. The exact ceramic pattern is an approximation.
"""
from math import sin, cos, pi, sqrt
from kit import Kit

X, Y, E = 8.49, 5.355, 12.40
CAP = 'a6503a Copper'
CLAY = 'bd6348 Copper'
SLATE = ('454e60 Shingle','485262 Shingle','424b5a Shingle')
EDGE = '28313c Slate'
CORNICE = '543833 Copper'
BRONZE = '573c34 Gutter'
FRAME = 'e6dbc2 Trim'
SASH = '724338 Trim'


def level(y):
    # A slight bell near the foot of the hip, visible in transverse returns.
    t = 1.0 - abs(y)/Y
    return E + t*(4.57+.40*t)


def loop(x,y,z):
    return [(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]


def band(g,lo,hi):
    for i in range(4):
        g.poly([lo[i-1],lo[i],hi[i],hi[i-1]])


def hip(g):
    # A course is a continuous folded strip with a 10 mm projecting lip.
    # Texture supplies the staggered short joints in each course.
    g.group(EDGE)
    lower = loop(X,Y,E-.035)
    g.poly(lower[::-1])
    count = 38
    for i in range(count):
        y = Y*(1-i/count)
        top = loop(X-Y+y,y,level(y))
        g.group(EDGE)
        band(g,lower,top)
        y = Y*(1-(i+1)/count)
        lower = loop(X-Y+y,y,level(y)-.010)
        g.group(SLATE[(0,1,0,2,1,0,2,0,1)[i%9]])
        band(g,top,lower)


def eaves(g):
    # Mitred brown fascias and soffit. Continue the return slightly into
    # the top brick course so that the eaves seal against the wall.
    p = loop(7.965,4.795,12.012)
    for r,h,mat in [(.038,12.012,EDGE),(.038,12.066,CORNICE),
                    (.115,12.105,CORNICE),(.12,12.146,BRONZE),
                    (.36,12.188,CORNICE),(.425,12.22,CORNICE),
                    (.425,12.35,BRONZE),(.49,12.369,EDGE)]:
        q = loop(8+r,4.84+r,h)
        g.group(mat)
        band(g,p,q)
        p=q
    # Half-round copper gutter with rolled front lip. The low point
    # touches the separate downpipes at H 12.235.
    def trough(a,r):
        return loop(8.535-r*cos(a),5.40-r*cos(a),12.335-r*sin(a))
    chain = [trough(i*pi/8,.10) for i in range(9)]
    chain += [loop(8.642,5.507,12.352),loop(8.614,5.479,12.352)]
    chain += [trough(i*pi/8,.084) for i in range(8,-1,-1)]
    for i,(p,q) in enumerate(zip(chain,chain[1:]+chain[:1])):
        g.group('855449 Gutter' if i in (8,9,10) else BRONZE)
        band(g,p,q)


def brows(g):
    for side in (-1,1):
        for center in (-2.40,2.40):
            brow(g,center,side)


def brow(g,x,s):
    # The roof flows back into the main slate plane. Lift is greatest at
    # the nose and falls to zero at the sides and the uphill end.
    front = 3.505
    bottom = level(front)+.005
    def lift(u):
        return .559*(.5+.5*cos(pi*u))**1.25
    def strip(t,dz):
        v = 3.585 - t*1.81
        row = []
        for i in range(-10,11):
            u=i/10
            w=1.41*(1-.32*t)
            f=(1-t)**1.46
            # Bury both edges just below the main slates so the outer
            # sheets of the eyebrow never leave an open rim.
            row.append((x+s*w*u,s*v,level(v)+f*(lift(u)+.073*(1-u*u))-.016+dz))
        return row
    def ribbon(a,b):
        for i in range(1,len(a)):
            g.poly([a[i-1],b[i-1],b[i],a[i]])
    # Fold the leading strip downward over the outer molding.
    g.group(EDGE)
    a=strip(0,-.064)
    b=strip(0,0)
    ribbon(a,b)
    for i in range(10):
        a=b
        b=strip((i+1)/10,-.012)
        g.group(SLATE[(i+1)%3])
        ribbon(a,b)
        if i!=9:
            g.group(EDGE)
            a=b
            b=strip((i+1)/10,0)
            ribbon(a,b)
    # Recessed three-light sash with a light-coloured curved cap, narrow
    # dark glazing beads and two upright mullions.
    layers=[(0,front+.006,'253a46 Glass'),(.025,front+.014,SASH),
            (.088,front+.029,FRAME),(.15,front+.015,EDGE)]
    def face(u,d,v):
        return x+s*1.41*u,s*v,bottom+max(-.02,lift(u)-.167+d)
    a=[(x+s*1.41*i/16,s*(front+.006),bottom-.026) for i in range(-16,17)]
    for d,v,material in layers:
        b=[face(i/16,d,v) for i in range(-16,17)]
        g.group(material)
        ribbon(a,b)
        a=b
    # Shadow return, connecting the rolled leading edge to the glazing.
    g.group(EDGE)
    ribbon([face(i/10,.15,front+.015) for i in range(-10,11)],strip(0,-.064))
    g.group(FRAME)
    g.box(x,s*(front+.052),bottom+.007,1.98,.115,.057)
    for sign in (-1,1):
        h=lift(.343/1.41)-.120
        g.group(SASH)
        g.box(x+sign*.343,s*(front+.029),bottom+h/2,.108,.053,h)
        g.group(FRAME)
        g.box(x+sign*.343,s*(front+.045),bottom+h/2,.066,.042,h+.01)


def crest(g):
    # Short clay ridge cap with an open repeated crest and rolled scrolls.
    g.group(CAP)
    g.rod((-3.16,0,17.365),(3.16,0,17.365),.113,10)
    g.group(CLAY)
    g.box(0,0,17.427,6.34,.19,.048)
    for i in range(-5,6):
        x=i*.577
        g.group(CAP)
        g.extrude([(x-.12,17.427),(x-.073,17.475),(x,17.54),
                   (x+.073,17.475),(x+.12,17.427)],-.036,.036)
        g.group(CLAY)
        for s in (-1,1):
            g.extrude([(x+s*.052,17.45),(x+s*.122,17.546),
                       (x+s*.134,17.483),(x+s*.107,17.45)],-.029,.029)
    # A tapered flat-sided spiral turned back toward the ridge.
    for sign in (-1,1):
        g.group(CAP)
        g.rod((sign*2.985,0,17.437),(sign*3.069,0,17.607),.062,8)
        def section(t):
            a=pi*(1.03-2.24*t)
            r=.103-.088*t
            b=.033-.015*t
            return [(sign*(3.152+(r+d)*cos(a)),y,
                     17.576+(r+d)*sin(a)) for d,y in
                    ((-b,-.047),(b,-.047),(b,.047),(-b,.047))][::sign]
        prev=section(0)
        g.poly(prev)
        g.group(CLAY)
        for i in range(1,23):
            nxt=section(i/22)
            band(g,nxt,prev)
            prev=nxt
        g.poly(prev[::-1])
        g.group(CAP)
        g.rod((sign*3.152,-.058,17.576),(sign*3.152,.058,17.576),.038,8)
    # Two galvanized bars above the SE entrance, with twelve brackets.
    g.group('aeb8b8 Iron')
    v=4.744
    for dz in (.107,.184):
        g.rod((-2.47,v,level(v)+dz),(2.47,v,level(v)+dz),.021,8)
    for i in range(12):
        x=(i-5.5)*.419
        g.rod((x,v+.091,level(v+.091)-.018),(x,v,level(v)+.201),.019,6)
        g.rod((x,v-.165,level(v-.165)-.013),(x,v,level(v)+.151),.016,5)


def make():
    parts={}
    for section,build in [('45  Roof',hip),('46  Eaves',eaves),
                          ('47  Eyebrow dormers',brows),('48  Crest',crest)]:
        g=Kit(section)
        build(g)
        parts[section]={k:v for k,v in g.groups.items() if v[1]}
    return parts
