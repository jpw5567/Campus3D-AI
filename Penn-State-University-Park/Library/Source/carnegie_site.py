"""Carnegie entrances. Local (X, Z, H), metres above Old Main approach.

Survey profiles, axes and uncertainties are recorded in CarnegieRefs/lidar.
The narrow return at X -15.60..-6.44, Z 20.32..21.56 requires clipping
the old terrain as well as sampling these Paving triangles for foot support.
"""
from kit import Kit

PAVE='d1c7b6 Paving'
CAP='e2d7c1 Paving'
STONE='f4e9d1 Stone'
CONCRETE='adaeac Concrete'
IRON='292c33 Iron'
JOINT='ad9c87 Joint'
RAIL_X=(-1.81,.12,2.05)
SIDE_Z=(-5.65,-3.07)

def bridge(x):
    return 5.55-.025*(x-15.4)

def front_rail(z):
    return 6.305-1.25*min(1,max(0,(z-21.63)/2.61))

def make():
    result={}
    def start(name):
        nonlocal g
        g=Kit(name)
        result[name]=g.groups
    def box(m,x,z,h,w,d,t,b=0):
        g.group(m)
        g.box(x,z,h,w,d,t,b)
    def rod(a,b,r=.024,n=8):
        g.group(IRON)
        g.rod(a,b,r,n)
    def slab(quad,base,mat=PAVE,edge=CONCRETE):
        # Plan vertices in perimeter order. Top alone carries collision.
        if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(quad,quad[1:]+quad[:1]))<0:quad=quad[::-1]
        lower=[(x,z,base(x,z,h) if callable(base) else base) for x,z,h in quad]
        g.group(mat)
        g.poly(quad)
        g.group(edge)
        g.poly(lower[::-1])
        for i in range(len(quad)):
            g.poly([lower[i-1],lower[i],quad[i],quad[i-1]])
    def run(x0,x1,a,b,h0,h1,base):
        slab([(x0,a,h0),(x0,b,h0),(x1,b,h1),(x1,a,h1)],base)
    def rail(p,q,nposts,profile=.032):
        # Cap profile is embedded a radius below the measured ride line.
        def point(u,off=0):
            a,b,h=(a+(b-a)*u for a,b in zip(p,q))
            return (a,b,h-profile-off)
        rod(point(0),point(1),profile,10)
        rod(point(0,.72),point(1,.72),.018,6)
        for j in range(nposts+1):
            f=j/nposts
            thick=j%6==0 or j==nposts
            rod(point(f,.99 if thick else .73),point(f),.025 if thick else .0125,6)
            if thick:rod(point(f,.13),point(f,.18),.035,8)
    g=None

    # Layer 7/2048. Width follows the inner edge of each curled stair cheek.
    start('30  Mall stair')
    flank=[(20.23,2.21),(22.49,2.21),(22.86,2.26),(23.22,2.39),
           (23.56,2.57),(23.88,2.8),(24.15,3.08),(24.24,3.10)]
    def width(z):
        for (a,u),(b,v) in zip(flank,flank[1:]):
            if z<=b:return u+(v-u)*(z-a)/(b-a)
        return flank[-1][1]
    # One landing, seven treads, eight risers. Closed step noses avoid holes
    # where the flared edge meets the lower cheek.
    for i in range(8):
        a=20.20 if i==0 else 21.63+2.61*(i-1)/7
        b=21.63+2.61*i/7
        h=5.37-1.26*i/8
        u,v=width(a)+.023,width(b)+.023
        slab([(.12-u,a,h),(.12+u,a,h),(.12+v,b,h),(.12-v,b,h)],3.14)
        box(STONE,.12,b-.008,h-.038,2*v+.016,.048,.059,.005)
        for j in (-1,1):
            box(JOINT,.12+j*(.92+.22*(i%2)),(a+b)/2,h+.0004,.009,b-a-.024,.0015)
    # Join the sloping crosswalk. Final edge elevations track the campus DEM.
    slab([(-3,24.24,4.11),(3.24,24.24,4.11),(3.25,26.81,4.075),(-3,26.81,3.87)],3.31)
    for side in (-1,1):
        # Carry each pair of portico column feet to grade. The door sill and
        # plinth from the main wall stop short of the projecting outer bases.
        for u,w in ((2.617,1.425),(4.238,1.448)):
            x=.12+side*u
            box(CONCRETE,x,21.37,4.166,w,1.374,2.118)
            box(STONE,x,21.37,5.244,w+.049,1.422,.194,.015)
            box(CAP,x,21.366,5.333,w+.031,1.413,.052)
        # 14/155 and 156 cap curves. A continuous level cap ties the rounded
        # end to the inner cheek and follows the line of the entrance.
        ends=[(2.21,20.36,3.00,20.36),(2.21,21.74,2.93,21.74),
              (2.21,22.46,2.92,22.46),(2.26,22.86,3.00,22.79),
              (2.39,23.22,3.10,23.07),(2.57,23.56,3.22,23.32),
              (2.80,23.88,3.33,23.56),(3.08,24.15,3.38,23.80)]
        for a,b in zip(ends,ends[1:]):
            pts=[(a[0],a[1]),(a[2],a[3]),(b[2],b[3]),(b[0],b[1])]
            slab([(.12+side*x,z,5.30) for x,z in pts],3.12,CONCRETE)
            slab([(.12+side*(x+(-.028 if j in (0,3) else .028)),z,5.443)
                  for j,(x,z) in enumerate(pts)],5.277,CAP,STONE)
        x=.12+side*3.23
        for radius,bot,top,m in ((.535,3.29,5.31,CONCRETE),(.568,5.30,5.39,STONE),(.554,5.39,5.46,CAP)):
            g.group(m)
            g.cyl(x,23.595,(bot+top)/2,radius,top-bot,18)
    for x in RAIL_X:
        for a,b,n in [(21.28,21.63,2),(21.63,24.24,18),(24.24,24.58,2)]:
            rail((x,a,front_rail(a)),(x,b,front_rail(b)),n)

    # The side walk stands well above the lower ground, particularly at the
    # door. Keep its underside visible and blend to the path beyond the rail.
    start('31  Side bridge')
    a,b=-5.8,-2.92
    run(14.88,25.43,a,b,5.55,bridge(25.43),lambda x,z,h:h-.28)
    slab([(25.43,a,bridge(25.43)),(25.43,b,bridge(25.43)),(29.2,b,5.035),(29.2,a,5.025)],3.75)
    for z in SIDE_Z:
        rail((15.43,z,bridge(15.43)+1.075),(25.42,z,bridge(25.42)+1.075),66)
        run(15.40,25.43,z-.11,z+.11,bridge(15.40)+.115,bridge(25.43)+.115,lambda x,z,h:h-.185)
        for x in (15.52,20.49,25.32):
            box(CONCRETE,x,z,(bridge(x)+1.57)/2,.34,.25,bridge(x)-1.74)
    for j in range(1,7):
        x=15.4+j*1.48
        box(JOINT,x,-4.36,bridge(x)+.0008,.012,2.31,.002)

    # The narrow front return drops toward a low opening. The garden at
    # Z 22 sits a full two metres above it. Do not level this path to the bed.
    start('32  Front return')
    slab([(-17.50,19.65,3.89),(-15.60,19.65,3.89),
          (-15.60,21.56,3.89),(-17.50,21.56,3.89)],1.52)
    slab([(-17.50,21.56,3.89),(-15.60,21.56,3.89),
          (-15.60,26.82,3.43),(-17.50,26.82,3.34)],1.58)
    segments=[(-15.6,3.89),(-15.30,3.89),(-12.0,3.08),(-9.0,2.28),(-7.70,1.94),(-6.44,1.93)]
    for (a,u),(b,v) in zip(segments,segments[1:]):
        run(a,b,20.32,21.56,u,v,1.13)
    for z,d in ((21.665,.21),(20.235,.17)):
        box(CONCRETE,-10.87,z,2.74,9.20,d,2.25)
        box(CAP,-10.87,z,3.898,9.23,d+.033,.084,.006)
    box(CONCRETE,-6.35,20.94,2.86,.18,1.24,2.28)
    # Dark pickets visible along the sunken approach in the college's corner view.
    rail((-15.36,21.665,4.94),(-6.35,21.665,4.94),60)
    rail((-6.35,21.665,4.94),(-6.35,20.40,4.94),8)

    # Rear 7/1911. In the original coarse terrain the bottom is 0.20m
    # higher than surveyed, so the first landing shares the local DEM edge.
    start('33  Rear stair')
    run(7.18,9.28,-27.95,-25.84,2.722,2.843,1.52)
    for i in range(4):
        a=9.28+1.74*i/4;b=a+1.74/4
        h=max(2.855,2.58+.16*(i+1))
        run(a,b,-27.95,-25.84,h,h,1.52)
        box(STONE,a+.012,-26.895,h-.026,.041,2.105,.048,.004)
    run(11.02,13.10,-27.95,-25.84,3.22,3.125,1.52)
    # Landing at the door and the slight slope down toward the back walk.
    slab([(-1.78,-20.79,2.615),(1.61,-20.79,2.615),(1.60,-22.36,2.59),(-1.79,-22.36,2.59)],1.43)
    slab([(-1.79,-22.36,2.59),(1.60,-22.36,2.59),(1.61,-26.55,2.492),(-3.1,-26.55,2.431)],1.43)
    return {k:{m:d for m,d in v.items() if d[1]} for k,v in result.items()}
