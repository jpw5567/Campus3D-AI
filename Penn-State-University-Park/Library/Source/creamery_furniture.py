"""Berkey outdoor furniture in room coordinates, in metres.

F0_0 and F0_2 show the chair mounts, triangular base arches and waste station.
F0_7 and G0_21 show the uncovered rib tips and the overlapping blue vents.
These are approximate profiles. Angles use the room's positive-Z convention.
"""
from math import cos, sin, pi

_ALLOY = '^bfc5c7'
_RIM = '^d3d6d7'
_FRAME = '^858e93'
_MESH = '^a7b4bf'  # Reserved for the perforated chair panels in the renderer.


def _frame(x, z, y, angle):
    s, c = sin(angle), cos(angle)
    def point(u, v, h):
        return [x + c*u + s*v, z - s*u + c*v, y+h]
    return point


def _box(r, p, angle, u, v, h, width, depth, height, color):
    r.box(*p(u, v, h), width, depth, height, color)
    if angle:
        r.d['boxes'][-1].append(angle)


def _shade(r, x, z, y, angle):
    """A segmented market umbrella with two raised vent laps and wood battens."""
    faces = r.d.setdefault('faces', [])
    def shaft(lo, hi, radius, color, n=10):
        r.rod(x, z, y+lo, x, z, y+hi, radius, color, n)
    shaft(.732, 2.694, .022, '@b48146')
    shaft(.746, .782, .041, _FRAME)
    shaft(1.994, 2.074, .044, '@83552f')
    shaft(2.042, 2.077, .079, '@b68243')
    shaft(2.626, 2.714, .061, '@8c623c')
    shaft(2.699, 2.729, .048, '@cb975b')
    shaft(2.729, 2.752, .032, '@af7548')
    shaft(2.752, 2.796, .043, '@c99253')
    shaft(2.796, 2.81, .031, '@e1b376')
    # Only the pole has a collision volume above the tabletop.
    r.block(x, z, y+1.78, .046, .046, 2.06)
    def rib(t, radius, height):
        return [x+sin(t)*radius, z+cos(t)*radius, y+height]
    # Each lap starts under the one above it. A small sag at mid-panel
    # shapes the hem between ribs. The lowest visible edge is 2.08 m.
    tiers = [(.026, 2.705, .472, 2.535, .025),
             (.409, 2.524, .936, 2.347, .034),
             (.884, 2.325, 1.476, 2.127, .043)]
    for j in range(8):
        a = angle + j*pi/4
        b = angle + (j+1)*pi/4
        color = ('~1d48b6', '~204bb9', '~1f48b3', '~214dbb')[j % 4]
        def row(radius, height, dip=0.):
            return [rib(a, radius, height),
                    rib((a+b)/2, radius*cos(pi/8), height-dip),
                    rib(b, radius, height)]
        for i, (inner, h0, outer, h1, dip) in enumerate(tiers):
            top, edge = row(inner, h0, .011 if i else 0), row(outer, h1, dip)
            for k in range(2):
                faces.append([[top[k],top[k+1],edge[k+1],edge[k]], color])
                r.rod(*edge[k], *edge[k+1], .004, '~113782', 4)
            r.rod(*top[0], *edge[0], .004, '~345ac5', 4)
        tip = rib(a, 1.466, 2.112)
        r.rod(*rib(a,.04,2.628), *tip, .012, '@b68a52', 6)
        r.rod(*rib(a,.04,2.06), *rib(a,.67,2.4), .011, '@a47545', 6)
        r.rod(*rib(a,1.429,2.125), *tip, .014, '^d8b273', 6)


def dining(r, x, z, angle=0, umbrella=False, y=0):
    """Four inward-facing seats on connected tubular bases. Radius under 1.06 m."""
    faces = r.d.setdefault('faces', [])
    def axis(lo, hi, radius, color, n):
        r.rod(x, z, y+lo, x, z, y+hi, radius, color, n)
    axis(.211, .706, .039, _FRAME, 10)
    axis(.194, .238, .061, _ALLOY, 10)
    axis(.674, .705, .143, _FRAME, 12)
    axis(.705, .739, .52, _ALLOY, 28)
    axis(.739, .745, .506, '^c8ced0', 28)
    axis(.745, .751, .042, _FRAME, 10)
    r.block(x, z, y+.356, .086, .086, .712)
    # Cross two thin slabs for a closer approximation to a circular support.
    for w, d in ((.94,.59),(.59,.94)):
        r.block(x, z, y+.725, w, d, .04)
    for j in range(4):
        t = angle+j*pi/2
        p = _frame(x,z,y,t)
        def tube(a,b,rad,col=_ALLOY,n=6):
            r.rod(*p(*a), *p(*b), rad, col, n)
        # A single post under each seat turns through a radiused bend to its
        # neighbor. Opposite arcs meet below the central table pedestal.
        tube((0,.77,.078),(0,.77,.408),.022)
        tube((0,.77,.386),(0,.77,.427),.048,_FRAME,8)
        tube((0,.77,.394),(0,.77,.424),.109,_ALLOY,10)
        path = [(0,.77,.082),(.015,.755,.039),(.052,.718,.024),
                (.718,.052,.024),(.755,.015,.039),(.77,0,.082)]
        for a,b in zip(path,path[1:]):tube(a,b,.02)
        tube((0,0,.213),(.191,.191,.17),.022,_FRAME)
        tube((.191,.191,.17),(.385,.385,.024),.022,_FRAME)
        # Bent outer rails wrap a shallow seat pan and continue into the back.
        side = [(.566,.457),(.86,.424),(.921,.439),(.951,.485),(1.006,.851)]
        for u in (-.217,.217):
            for (v,h),(V,H) in zip(side,side[1:]):
                tube((u,v,h),(u,V,H),.014,_ALLOY)
        for v,h in ((.566,.457),(.958,.532),(1.006,.851)):
            tube((-.22,v,h),(.22,v,h),.014,_RIM,8)
        for (v,h),(V,H) in zip(side[:3],side[1:3]):
            faces.append([[p(-.217,v,h),p(-.217,V,H),p(.217,V,H),p(.217,v,h)],_MESH])
        # The open reveal above the pan is visible from the back of the chair.
        # Segmented strips retain real light gaps in the lightweight export.
        for k in range(9):
            a,b = k/9,(k+.962)/9
            def at(u,q):return p(u,.958+.048*q,.532+.319*q)
            faces.append([[at(-.217,a),at(.217,a),at(.217,b),at(-.217,b)],_MESH])
        for u in (-.128,.128):
            tube((u,.959,.533),(u,1.007,.849),.0025,_FRAME,5)
        r.block(*p(0,.77,.225), .362,.362,.45)
        # Three narrow elements approximate each angled back without blocking
        # the entire space behind the seat when the unit is rotated.
        for u in (-.14,0,.14):r.block(*p(u,.978,.659),.099,.099,.396)
    if umbrella:_shade(r,x,z,y,angle)


def basket(r, x, z, y=0):
    """Flared dark metal litter basket with separated slats and a rain hood."""
    black='^1b1c21'
    def rim(lo,hi,radius,c=black):
        r.rod(x,z,y+lo,x,z,y+hi,radius,c,24)
    rim(.052,.109,.286)
    rim(.107,.767,.246,'17191c')
    rim(.748,.799,.289)
    rim(.86,.885,.329)
    rim(.885,.888,.302,'0d0f14')
    for i in range(24):
        t=i*pi/12
        p=_frame(x,z,y,t)
        _box(r,p,t,0,.271,.431,.041,.022,.681,black)
        r.rod(*p(0,.271,.779),*p(0,.315,.865),.019,black,5)
        if i%6==0:_box(r,p,t,0,.224,.029,.04,.058,.057,black)
        if i%12==0:r.rod(*p(0,.126,.887),*p(0,.126,.987),.017,black,6)
    rim(.972,.999,.154)
    rim(.999,1.017,.125)
    rim(1.017,1.031,.084)
    r.block(x,z,y+.5155,.523,.523,1.031)


def recycle(r, x, z, y=0, angle=0):
    """A brushed metal recycling cabinet. Its intake faces +Z at angle zero."""
    p=_frame(x,z,y,angle)
    def box(u,v,h,w,d,H,c):_box(r,p,angle,u,v,h,w,d,H,c)
    def disc(u,v,h,radius,c,n=20):
        r.rod(*p(u,v-.002,h),*p(u,v+.002,h),radius,c,n)
    box(0,0,.03,.308,.403,.06,'25252a')
    box(0,-.015,.532,.384,.432,.95,'^9a9fa2')
    box(0,.204,.529,.376,.016,.942,'^4f585e')
    box(0,.224,.533,.363,.024,.921,'^ccd0d2')
    box(0,-.011,1.011,.393,.457,.014,_RIM)
    disc(0,.239,.772,.119,'^757b80')
    disc(0,.244,.772,.111,'11141c')
    # The two pictograms identify the stream without guessing the fine print.
    box(0,.239,.477,.284,.005,.209,'f3f6f7')
    box(0,.243,.477,.269,.004,.194,'184daa')
    for u in [-.096,-.026,.044]:box(u,.246,.553,.055,.002,.006,'96c5ee')
    box(.05,.247,.47,.045,.003,.092,'f3f7f8')
    box(.05,.247,.527,.021,.003,.029,'f3f7f8')
    box(-.043,.247,.464,.047,.003,.076,'cce4ef')
    for h in (.425,.503):box(-.043,.247,h,.051,.003,.005,'f3f7f8')
    box(0,.247,.405,.197,.003,.006,'ccdeef')
    disc(.165,.239,.518,.012,'^72787d',8)
    w,d=abs(cos(angle)),abs(sin(angle))
    r.block(x,z,y+.509,.384*w+.449*d,.449*w+.384*d,1.018)
