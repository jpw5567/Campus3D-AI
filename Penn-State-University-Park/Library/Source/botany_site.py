"""Old Botany walks and landings in local (X,Y,H), metres.

Penn State OPP polygons 7/263 and 7/2248, 2025 laser profiles and Onward
State's 2023 and 2025 exterior photos. See BotanyRefs/lidar/notes.md.
Both Paving and Turf triangles supply foot support. The two rail tops
are analytic. This file is independent of the campus DEM at runtime.
"""
from kit import Kit

PAVE='d1c7b6 Paving'
TREAD='c5b09a Paving'
CONCRETE='ada69a Concrete'
IRON='292c33 Iron'
TURF='809350 Turf'
JOINT='a99f91 Joint'
RAIL_X=(-1.01,1.22)

def rail_top(y):
    return 5.92-.64*(y-5.51)/1.43

def make():
    result={}
    g=None
    def section(name):
        nonlocal g
        g=Kit(name)
        result[name]=g.groups
    def face(material,pts):
        # Winding of the upper face matters to both Blender and the foot sampler.
        if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(pts,pts[1:]+pts[:1]))<0:
            pts=pts[::-1]
        g.group(material)
        g.poly(pts)
        return pts
    def slab(pts,material=PAVE):
        pts=face(material,pts)
        g.group(CONCRETE)
        for i,b in enumerate(pts):
            a=pts[i-1]
            g.poly([(a[0],a[1],a[2]-1.14),(b[0],b[1],b[2]-1.14),b,a])
    def bank(edge,foot):
        # Turf turns down to the coarser campus ground below its visible edge.
        assert len(edge)==len(foot)
        for i in range(1,len(edge)):
            face(TURF,[edge[i-1],edge[i],foot[i],foot[i-1]])
    def joint(a,b):
        x,y,h=a
        u,v,k=b
        g.group(JOINT)
        g.rod((x,y,h-.002),(u,v,k-.002),.005,6)

    section('50  Front approach')
    left,right=-1.333,1.378
    # The main door sits at y=5.09. A shallow penetration prevents cracks at
    # the sill. Five 160 mm risers land on a continuously sloped concrete walk.
    edges=[4.97,5.68,6.04,6.40,6.77,7.14]
    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        h=5.05-.16*i
        slab([(left,a,h),(right,a,h),(right,b,h),(left,b,h)],TREAD)
        g.group('d7c5ac Stone')
        g.box((left+right)/2,b-.005,h-.011,right-left+.004,.019,.022,.004)
    walk=[(7.14,4.25),(7.5,4.245),(10,4.12),(13,3.97),(16,3.78),
          (20,3.50),(24,3.25),(27.5,3.04)]
    for (y,h),(v,k) in zip(walk,walk[1:]):
        slab([(left,y,h),(right,y,h),(right,v,k),(left,v,k)])
        if y>=10:joint((left+.02,y,h),(right-.02,y,h))
    for x,side in ((left,-1),(right,1)):
        strip=[(x,5.08,4.255)]+[(x,y,h-.036) for y,h in walk]
        bank(strip,[(x+side*w,y,h-.31) for (x,y,h),w in
                    zip(strip,[4.4,4.2,4,3.4,3.1,3.0,2.5,1.9,.48])])

    section('51  Side landing')
    # Gently graded slab, highest along the wall, falling away to the SW.
    ll=(-12.40,-.60,4.98)
    lr=(-8.14,-.60,5.025)
    ul=(-12.39,-4.60,4.948)
    um=(-10.34,-4.59,4.969)
    ur=(-8.14,-4.59,4.994)
    slab([ul,um,(-10.34,-.60,4.999),ll])
    slab([um,ur,lr,(-10.34,-.60,4.999)])
    joint(um,(-10.34,-.60,4.999))
    joint((-12.395,-2.6,4.964),(-8.14,-2.6,5.0095))

    section('52  Front rails')
    # Both sides are simple dark pipe with a post on each end. The SW post
    # is farther from the edge than the NE post in both recent photographs.
    g.group(IRON)
    for x in RAIL_X:
        p,q=[(x,y,rail_top(y)-.023) for y in (5.51,6.94)]
        g.rod(p,q,.025,10)
        for pt,h in ((p,5.05),(q,4.41)):
            a,b,k=pt
            g.rod((a,b,h-.01),(a,b,k+.008),.0235,10)
            g.cyl(a,b,h+.008,.046,.018,12)
            g.cyl(a,b,h+.022,.032,.014,10)

    section('53  Side walk')
    # Paired edges follow the surveyed curve behind the SW corner. The last
    # 4.5 m transition to the existing path. No unverified side guardrails.
    lo=[um,(-10.53,-5.22,4.948),(-10.76,-5.84,4.930),(-11.04,-6.43,4.914),
        (-11.39,-6.99,4.892),(-11.78,-7.54,4.876),(-12.21,-8.04,4.858),
        (-12.68,-8.49,4.837),(-13.19,-8.89,4.814),(-13.74,-9.25,4.79),
        (-14.32,-9.56,4.760),(-15.44,-10.14,4.720),(-17.77,-11.48,4.627),
        (-19.81,-12.60,4.528),(-21.75,-13.67,4.403)]
    hi=[ur,(-8.37,-5.29,4.981),(-8.85,-6.29,4.956),(-9.36,-7.35,4.933),
        (-9.73,-7.96,4.914),(-10.16,-8.54,4.889),(-10.63,-9.09,4.868),
        (-11.16,-9.59,4.845),(-11.71,-10.05,4.824),(-12.34,-10.49,4.801),
        (-13.13,-10.99,4.770),(-14.49,-11.72,4.741),(-17.01,-13.12,4.653),
        (-19.05,-14.25,4.562),(-21,-15.33,4.463)]
    for i in range(1,len(lo)):
        slab([lo[i-1],lo[i],hi[i],hi[i-1]])
        if i in (3,6,9,12,13):joint(lo[i],hi[i])
    # Small sloping banks around the path allow stepping off the raised
    # platform without a half-metre drop to the original nine-metre grid.
    def lip(p):return (p[0],p[1],p[2]-.045)
    bank([lip(p) for p in (lr,ll,ul,um)],
         [(-8.14,2.98,4.13),(-15.0,2.4,4.11),(-15.20,-5.74,4.16),(-12.86,-5.73,4.18)])
    bank([lip(p) for p in lo],[
        (-12.86,-5.73,4.18),(-12.98,-5.93,4.18),(-13.12,-6.16,4.18),
        (-13.29,-6.39,4.18),(-13.55,-6.63,4.18),(-13.91,-6.88,4.18),
        (-14.28,-7.11,4.18),(-14.6,-7.34,4.18),(-14.97,-7.56,4.17),
        (-15.37,-7.81,4.17),(-15.85,-8.10,4.17),(-16.72,-8.59,4.16),
        (-18.66,-9.78,4.15),(-20.45,-11.41,4.15),(-21.96,-13.30,4.15)])
    bank([lip(p) for p in hi],[(u+1.92,v-2.58,4.19) for u,v,_ in hi])
    return {k:{mat:d for mat,d in groups.items() if d[1]} for k,groups in result.items()}
