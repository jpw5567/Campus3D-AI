"""Carnegie Building • roof above H 16.10 and the recessed low deck.

Local XY is the Carnegie OPP survey plane, Y toward the Mall. The third
coordinate is in metres above Old Main's bottom step. See the 2025 profiles
in References/lidar and the aerial Carnegie2025.jpg. Metal profiles and the
clerestory grid are approximations. Ridge ornaments appear in image PSU182.
"""
from math import hypot, pi, sin, cos
from kit import Kit

BRICK = 'ecd6b3 Brick'
STONE = 'f4e9d1 Stone'
CAP = 'c9bfa9 Stone'
FLASH = '737e80 Flashing'
COPPER = '80a9aa Copper'
SEAM = '384655 Seam'
DECK = '848889 Membrane'
GLASS = '31434a Glass'

# Clockwise. Collinear survey samples merged, corners squared to the wall.
PLAN = [(14.54,20.34),(14.54,15.13),(15.4,15.13),(15.4,-16.08),
        (10.16,-16.08),(10.16,-20.95),(-10.32,-20.95),(-10.32,-15.93),
        (-15.4,-15.93),(-15.4,14.71),(-14.31,14.71),(-14.31,20.34),
        (-5.10,20.34),(-5.10,20.96),(5.26,20.96),(5.26,20.34)]


def inset(d,h):
    def normal(p,q):
        x,y = q[0]-p[0],q[1]-p[1]
        size = hypot(x,y)
        return y/size,-x/size
    normals = [normal(p,q) for p,q in zip(PLAN,PLAN[1:]+PLAN[:1])]
    return [(x+d*(normals[i][0]+normals[i-1][0]),
             y+d*(normals[i][1]+normals[i-1][1]),h)
            for i,(x,y) in enumerate(PLAN)]


def parapet(g):
    # A continuous mitred wall with a projecting, shadowed coping.
    a = inset(.53,16.08)
    for d,h,mat in [(.53,16.18,STONE),(.59,16.24,STONE),(.59,17.13,BRICK),
                    (.57,17.13,CAP),(.57,17.17,CAP),(.505,17.17,SEAM),
                    (.505,17.33,CAP),(.545,17.37,STONE),(1.07,17.37,CAP),
                    (1.10,17.34,CAP),(1.10,17.17,CAP),(1.04,17.17,CAP),
                    (1.04,16.085,BRICK),(.53,16.08,BRICK)]:
        g.group(mat)
        b = inset(d,h)
        for i in range(len(a)):
            g.poly([a[i-1],b[i-1],b[i],a[i]])
        a = b
    # Thin brick surrounds seen in the February 2024 photograph.
    loop = inset(.586,16.68)
    for i,(x,y,h) in enumerate(loop):
        u,v,_ = loop[i-1]
        w,d = x-u,y-v
        length = hypot(w,d)
        if length < 3:
            continue
        n = max(1,round(length/4.35))
        for j in range(n):
            cx,cy = u+w*(j+.5)/n,v+d*(j+.5)/n
            rw = min(2.42,length/n-.6)
            g.group('dfc9a6 Brick')
            for s in (-1,1):
                g.box(cx,cy,h+s*.28,rw if w else .066,.066 if w else rw,.09)
                g.box(cx+(s*(rw-.11)/2 if w else 0),
                      cy+(s*(rw-.11)/2 if d else 0),h,
                      .11 if w else .066,.066 if w else .11,.47)


def rect(w,back,front,h):
    return [(-w,back,h),(w,back,h),(w,front,h),(-w,front,h)]


def sides(g,low,high):
    for i in range(4):
        g.poly([low[i-1],low[i],high[i],high[i-1]])


def deck(g):
    # The low deck nearly disappears behind the parapet. Grade to the two
    # internal valleys identified by the 2025 transverse laser profile.
    g.group(DECK)
    def sheet(x0,x1,y0,y1):
        xs = [x0]+[a for a in (-10,-8,8,10) if x0<a<x1]+[x1]
        def corner(x,y):
            z = 15.57 + min(.24,abs(abs(x)-10)*.058)
            return x,y,z+max(0,-y-15.4)*.14
        for a,b in zip(xs,xs[1:]):
            g.poly([corner(a,y0),corner(b,y0),corner(b,y1),corner(a,y1)])
    sheet(-9.68,9.49,-20.12,-15.2)
    sheet(-14.71,14.71,-15.2,14)
    sheet(-13.66,13.87,14,19.56)
    sheet(-4.44,4.56,19.56,20.18)
    skirt = rect(8.13,-14.13,12.92,15.70)
    collar = rect(5.02,-10.39,9.19,17.35)
    g.group(FLASH)
    sides(g,rect(8.13,-14.13,12.92,15.49),skirt)
    g.group('75777b Membrane')
    sides(g,skirt,collar)
    g.group(SEAM)
    for a,b in zip(skirt,collar):
        g.rod(a,b,.046,6)
    g.group(FLASH)
    g.box(0,-.6,17.36,10.16,19.69,.14)
    # Two raised copper-covered rectangles on the back slope.
    for x,y,w,d,z in [(-2.35,-11.6,2.30,1.78,18.13),
                      (3.17,-11.6,2.82,1.78,18.13)]:
        g.group(FLASH)
        g.box(x,y,(16+z)*.5,w,d,z-16)
        g.group(COPPER)
        g.box(x,y,z-.044,w+.08,d+.08,.09)
    # Circular tops in the OPP aerial, paired with the closest laser returns.
    for x,y,r,z in [(-5.48,-1.70,.39,18.35),(-5.15,12.07,.51,17.78),
                    (5.43,-12.08,.39,17.94),(-2.48,-13.31,.39,17.36)]:
        g.group(FLASH)
        g.cyl(x,y,(z+15.6)/2,r*.68,z-15.6,10)
        g.group('d2d7d7 Flashing')
        g.cyl(x,y,z-.093,r,.19,12,r*.86)
    g.box(-5.42,-13.59,16.02,1.18,.87,.82)


def lantern(g):
    # The scan resolves the band height and the hip profile. The narrow
    # vertical framing is deliberately separate from the measured mass.
    g.group(GLASS)
    g.box(0,-.6,18.1,9.47,19.05,1.53)
    g.group(SEAM)
    for s in (-1,1):
        for i in range(19):
            g.box(s*4.744,-.6+9.50*(i-9)/9,18.09,.09,.078,1.47)
        for i in range(1,9):
            g.box((i-4.5)*1.05,-.6+s*9.533,18.09,.078,.09,1.47)
    g.box(0,-.6,18.78,9.82,19.41,.15)
    g.group(FLASH)
    g.box(0,-.6,18.89,10.18,19.61,.13)
    eaves = rect(5.09,-10.405,9.205,18.95)
    a,b = (0,-5.55,20.88),(0,4.25,20.88)
    ridge = [a,a,b,b]
    g.group(COPPER)
    sides(g,eaves,ridge)
    # Standing seams meet the two diagonal hips on either side. The short
    # end faces run parallel to the ridge and have one visible center joint.
    g.group('4d777c Seam')
    for side in (-1,1):
        for i in range(32):
            y = -10.405+(i+.5)*19.61/32
            t = min(1,(y+10.405)/4.855,(9.205-y)/4.955)
            x1,x2 = 5.09*side,5.09*(1-t)*side
            z1,z2 = 18.973,18.973+1.93*t
            row = [(x1,y-.016,z1),(x1,y+.016,z1),(x2,y+.016,z2),(x2,y-.016,z2)]
            g.poly(row[::side])
    g.rod((0,-10.405,18.95),a,.023,5)
    g.rod((0,9.205,18.95),b,.023,5)
    g.group(SEAM)
    for p,q in zip(eaves,ridge):
        g.rod(p,q,.057,6)
    g.rod(a,b,.073,8)
    # Two matching clusters in the 2025 laser survey (class 5), each less
    # than half a metre inside the end of the ridge. PSU182 shows two capped
    # fittings at these positions. Their exact profiles are uncertain.
    for y in (-5.0,3.76):
        profile = [(20.68,.34),(21.06,.33),(21.10,.38),(21.15,.38),
                   (21.18,.26),(21.33,.24),(21.36,.32),(21.43,.32),
                   (21.51,.18),(21.56,.074)]
        loops = [[(r*cos(i*pi/5),y+r*sin(i*pi/5),z) for i in range(10)]
                 for z,r in profile]
        for j,(low,high) in enumerate(zip(loops,loops[1:])):
            g.group(FLASH if j in (1,5,7) else SEAM)
            for i in range(10):
                g.poly([low[i-1],low[i],high[i],high[i-1]])
        g.poly(loops[-1])
        g.poly(loops[0][::-1])


def make():
    result = {}
    for name,func in [('26  Parapet',parapet),('27  Roof',deck),
                      ('28  Clerestory',lantern)]:
        g = Kit(name)
        func(g)
        result[name] = {k:v for k,v in g.groups.items() if v[1]}
    return result
