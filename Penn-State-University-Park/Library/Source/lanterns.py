"""The pair of pendant lanterns between Old Main's three south entrances.

Dimensions and metal profiles are visual approximations in local metres.
The four faces share a small taper. The eye and hook are independent solids.
"""
from math import pi, cos, sin, hypot


def _skin(g, rings, closed=False):
    n = len(rings[0])
    verts = [v for loop in rings for v in loop]
    end = len(verts)
    faces = []
    for j in range(len(rings) if closed else len(rings)-1):
        a, b = n*j, (n*(j+1)) % end
        for k in range(n):
            l = (k+1) % n
            faces.append((a+k, a+l, b+l, b+k))
    if not closed:
        faces.extend(((0, *range(n-1,0,-1)), tuple(range(end-n,end))))
    g.mesh(verts, faces)


def _scroll(g, x, start, curves, radius):
    """Sweep a slender round bar tangent to a sequence of cubic arcs."""
    path = []
    for a,b,c,n in curves:
        for i in range(n):
            t = i/n
            u = 1-t
            path.append(tuple(u**3*p+3*u*u*t*q+3*u*t*t*r+t**3*s
                              for p,q,r,s in zip(start,a,b,c)))
        start = c
    path.append(start)
    loops = []
    for j,(y,z) in enumerate(path):
        y0,z0 = path[max(0,j-1)]
        y1,z1 = path[min(len(path)-1,j+1)]
        dy, dz = y1-y0, z1-z0
        scale = radius/hypot(dy,dz)
        loops.append([(x+radius*cos(k*pi/3), y+scale*dz*sin(k*pi/3),
                       z-scale*dy*sin(k*pi/3)) for k in range(6)])
    _skin(g, loops)


def build(g):
    # Seven recessed fittings visible from below the south entablature
    # in Abby Williams' Onward State view. The lip is below the soffit.
    g.group('Lanterns • Recessed portico lights')
    for i in range(-3,4):
        x=2.98*i
        g.ring(x,21.03,14.289,.168,.137,.026,20)
        g.ring(x,21.03,14.287,.139,.074,.014,20)
        g.group('Lanterns • Frosted glass')
        g.rod((x,21.03,14.290),(x,21.03,14.302),.075,16)
        g.group('Lanterns • Recessed portico lights')
    y = 16.415
    corners = ((-1,-1),(1,-1),(1,1),(-1,1))
    for x in (-1.595, 1.595):
        def square(levels):
            _skin(g, [[(x+a*w/2, y+b*w/2, z) for a,b in corners]
                      for z,w in levels])

        def turned(levels):
            _skin(g, [[(x+r*cos(i*pi/4), y+r*sin(i*pi/4), z) for i in range(8)]
                      for z,r in levels])

        g.group('Lanterns • Frosted glass')
        square([(4.830,.314),(5.450,.380)])

        g.group('Lanterns • Corner straps')
        # A folded L section hugs both edges of each pane.
        for a,b in corners:
            profile = [(.005,.005), (-.014,.005), (-.014,-.001),
                       (-.001,-.001), (-.001,-.014), (.005,-.014)]
            if a*b < 0:
                profile = profile[:1]+profile[:0:-1]
            _skin(g, [[(x+a*(w/2+u),y+b*(w/2+v),z) for u,v in profile]
                      for z,w in ((4.830,.314),(5.450,.380))])

        g.group('Lanterns • Cast flanges and pitched hood')
        square([(4.731,.098),(4.770,.307),(4.770,.345),(4.779,.356),
                (4.790,.356),(4.795,.341),(4.819,.341),(4.824,.354),(4.830,.354)])
        square([(5.450,.414),(5.459,.424),(5.465,.424),(5.470,.410),
                (5.493,.410),(5.499,.438),(5.510,.438),(5.518,.410),
                (5.669,.136),(5.672,.146),(5.681,.146)])

        g.group('Lanterns • Vented cupolas')
        square([(5.681,.087),(5.735,.087)])
        for a,b in corners:
            g.box(x+a*.053,y+b*.053,5.708,.012,.012,.054)
        for z in (5.697,5.717):
            square([(z-.004,.121),(z+.004,.105)])
        square([(5.735,.160),(5.744,.160),(5.771,.039)])

        g.group('Lanterns • Finials smooth')
        turned([(4.695,.007),(4.700,.016),(4.713,.020),
                (4.724,.015),(4.724,.032),(4.731,.032)])
        turned([(5.771,.024),(5.781,.024),(5.786,.013),(5.796,.021),
                (5.806,.023),(5.817,.016),(5.823,.011)])

        g.group('Lanterns • Wall plates')
        g.box(x,16.052,5.570,.132,.024,.410,.009)
        g.box(x,16.071,5.570,.100,.014,.369,.004)
        for z in (5.410,5.730):
            g.rod((x,16.078,z),(x,16.087,z),.012,8)
        for z in (5.476,5.629):
            g.rod((x,16.078,z),(x,16.105,z),.028,10)

        g.group('Lanterns • Forged scrolls and suspension eyes smooth')
        # The scroll passes through an eye set across the plane of the hook.
        loops = []
        for j in range(14):
            a = 2*pi*j/14
            loops.append([(x+(.036+.008*cos(t))*cos(a),y+.008*sin(t),
                           5.861+(.036+.008*cos(t))*sin(a))
                          for t in [i*pi/3 for i in range(6)]])
        _skin(g,loops,True)
        _scroll(g, x, (16.104,5.629), [
            ((16.206,5.629),(16.126,5.865),(16.239,5.934), 9),
            ((16.349,6.001),(16.491,5.959),(16.491,5.889), 8),
            ((16.491,5.830),(16.351,5.830),(16.359,5.878), 9),
            ((16.362,5.902),(16.384,5.905),(16.389,5.884), 5)
        ], .010)
        _scroll(g, x, (16.104,5.476), [
            ((16.181,5.476),(16.096,5.630),(16.208,5.640), 7),
            ((16.313,5.650),(16.304,5.778),(16.170,5.778), 7)
        ], .008)
