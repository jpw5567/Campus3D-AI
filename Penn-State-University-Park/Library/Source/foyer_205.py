"""Upper north pavilion. Both plan sheets 5 (turned) and 6 show a
break in the back of the small west room, then three short branches.
Keep one list of wall runs and openings for the drawing, 3D and walking.
x increases east, z increases toward the portico. All dimensions in metres.
A plan break locates a passage. A swinging door here is a simulation choice.
"""
from foyer_northglass import EDGE, CENTRES
from foyer_rear import REAR, FLOOR as H, TOP, CX

# Directions indicate the estimated swing, not a required travel direction.
# New openings are cut through their original partition, not placed on it.
PORTALS = [
 (4.1,-21.06,1,0,'East short bay'), (4.1,-19.75,1,0,'East north'),
 (4.1,-16.96,1,0,'East middle'), (4.1,-13.01,1,0,'East south'),
 (3.08,-22.14,0,-1,'End turn'),
 (-2.03,-17.56,-1,0,'205 west north'),(-2.03,-16.29,-1,0,'205 west south'),
 (2.09,-11.62,-1,0,'South crossover east'),
 (-3.12,-10.81,0,1,'West room second door'),
 (-4.04,-11.61,-1,0,'West window bay'),
 (-2.03,-11.52,1,0,'South crossover west'),
 (-3.12,-14.50,0,-1,'West passage'),
 (-3.12,-16.94,0,-1,'West middle'),
 (-3.12,-20.58,0,-1,'West north'),
 (-2.03,-22.05,1,0,'North crossover west'),
 (2.09,-21.47,-1,0,'North crossover east')
]
# axis 0 means constant x. Gaps in intersecting lines must agree with the
# corresponding plan on the other side. Keep all west openings offset from
# the doors of 205 so that adjacent leaves clear one another.
WALLS = [
 (0,-2.03,-25.26,REAR),(0,2.09,-25.26,-19.68),(0,2.09,-14.50,REAR),
 (1,-10.81,-EDGE,-2.03),(0,-4.04,-14.50,-10.81),
 (1,-14.50,-EDGE,2.09),(1,-16.94,-EDGE,-2.03),
 (1,-20.58,-EDGE,-2.03),(1,-19.68,-2.03,2.09),
 (1,-10.61,4.10,EDGE),(0,4.10,-22.14,-10.61),
 (1,-14.60,4.10,EDGE),(1,-18.21,4.10,EDGE),(1,-20.51,4.10,5.29),(0,5.29,-22.14,-20.51),
 (1,-22.14,2.09,EDGE)
]

def split():
    sections=[]
    for axis,c,a,b in WALLS:
        centers=sorted(p[1-axis] for p in PORTALS if p[axis]==c and a<p[1-axis]<b and p[axis+2])
        for l,r in zip([a]+[t+.48 for t in centers],[t-.48 for t in centers]+[b]):
            assert r>l,(c,l,r)
            sections.append((axis,c,round(l,4),round(r,4)))
    assert len(sections)==len(WALLS)+len(PORTALS)
    return sections

def door(g,hinges,x,z,dx,dz,label,prefix='205',H=H,clear=3.36):
    """Local depth d is positive on the open-leaf side."""
    def box(u,d,y,w,depth,h,m):
        g.box(x+dx*d+abs(dz)*u,z+dz*d+abs(dx)*u,H+y,
              depth if dx else w,w if dx else depth,h,m)
    group=prefix+' | '+label
    g.group(group+' frame')
    box(0,0,(clear+2.20)*.5,.96,.114,clear-2.20,'paper')
    for k in (-1,1):
        box(k*.452,0,1.10,.056,.167,2.2,'rule')
        box(k*.432,-.044,1.07,.044,.023,2.14,'pencil')
        for s in (-1,1):
            box(k*.471,.077*s,1.111,.074,.029,2.222,'rule')
            box(k*.466,.094*s,1.109,.013,.009,2.218,'pencil')
    box(0,0,2.172,.85,.167,.056,'rule')
    for s in (-1,1):
        box(0,.077*s,2.21,1.016,.03,.05,'rule')
        box(0,.095*s,2.199,.94,.01,.01,'pencil')
    box(0,0,.004,.85,.188,.008,'rule')
    name=group+' leaf'
    g.group(name)
    # The approach from the gallery is oblique. Swing toward the
    # opposite jamb so that the leaf does not catch the approaching player.
    hand=-1 if label=='West room second door' else 1
    center=-.411*hand
    hinges[name]=[round(x+dx*.017+abs(dz)*center,4),round(z+dz*.017+abs(dx)*center,4),
                  hand*(dx if dx else -dz),'partition',x,z,H]
    box(0,.017,1.078,.822,.048,2.118,'paper')
    for s in (-1,1):
        # Inset outline and a lever, still white without photographic evidence.
        for k in (-1,1):
            box(.34*k,.017+s*.026,1.106,.009,.004,1.86,'rule')
        for y in (.18,2.032):
            box(0,.017+s*.026,y,.68,.004,.009,'rule')
        box(.301*hand,.017+s*.03,1.042,.057,.015,.172,'rule')
        box(.301*hand,.017+s*.056,1.045,.021,.05,.024,'pencil')
        box(.24*hand,.017+s*.086,1.045,.143,.021,.022,'pencil')
    for y in (.25,1.1,1.92):
        box(-.406*hand,.046,y,.017,.015,.125,'rule')

def fit(g,hinges):
    g.group('205 | continuous floor and soffit')
    def panel(l,r,a,b,y,t,mat='paper'):
        g.box((l+r)/2,(a+b)/2,y,r-l,b-a,t,mat)
    panel(-EDGE,EDGE,-25.26,REAR,H-.076,.152)
    panel(-EDGE,EDGE,-25.26,REAR,TOP+.072,.144)
    from foyer_rearglass import SASH,LOW,HIGH
    for a,b in zip([-EDGE]+[x+.54 for x in SASH],[x-.54 for x in SASH]+[EDGE]):
        panel(a,b,-25.38,-25.26,H+1.68,3.36)
    for x in SASH:
        panel(x-.54,x+.54,-25.38,-25.26,(LOW+H)/2,LOW-H)
        panel(x-.54,x+.54,-25.38,-25.26,(HIGH+TOP)/2,TOP-HIGH)
    panel(-EDGE,EDGE,-25.26,-25.237,H+.059,.118,'rule')
    for s in (-1,1):
        for lo,hi in [(0,CX-.946),(CX+.946,EDGE)]:
            panel(*sorted([lo*s,hi*s]),-7.899,-7.88,6.,3.36)
        panel(*sorted([(CX-.946)*s,(CX+.946)*s]),-7.899,-7.88,7.336,.688)
        # Each side has five window openings in the shell.
        left,right=sorted([s*EDGE,s*(EDGE+.124)])
        for a,b in zip([-25.26]+[t+.5425 for t in sorted(CENTRES)],
                       [t-.5425 for t in sorted(CENTRES)]+[REAR]):
            panel(left,right,a,b,H+1.68,3.36)
        for t in CENTRES:
            panel(left,right,t-.5425,t+.5425,H+.51625,1.0325)
            panel(left,right,t-.5425,t+.5425,7.60375,.1525)
        panel(*sorted([s*(EDGE-.018),s*EDGE]),-25.26,REAR,H+.059,.118,'rule')
    for x in range(-7,8):panel(x-.004,x+.004,-25.26,REAR,H+.0007,.0014,'e2eaf0')
    for z in range(-25,-7):panel(-EDGE,EDGE,z-.004,z+.004,H+.0011,.0022,'e2eaf0')
    sections=split()
    g.group('205 | shared wall runs')
    for axis,c,a,b in sections:
        def strip(d,e,y,h,m):
            if axis:panel(a,b,c+d,c+e,H+y,h,m)
            else:panel(c+d,c+e,a,b,H+y,h,m)
        strip(-.057,.057,1.68,3.36,'paper')
        for k in (-1,1):
            lo,hi=sorted([k*.057,k*.074])
            strip(lo,hi,.058,.116,'rule')
            strip(lo,hi,3.322,.042,'rule')
    # Preserve the two unidentified outlines without guessing furniture.
    for z,s in [(-14.50,-1),(-19.68,1)]:
        panel(-1.17,1.24,*sorted([z+s*.58,z+s*.60]),H+.004,.003,'rule')
        for x in (-1.17,1.22):
            panel(x,x+.02,*sorted([z,z+s*.58]),H+.004,.003,'rule')
    for p in PORTALS:door(g,hinges,*p)
    return [p[:4] for p in PORTALS],sections
