"""Old Main south entrance, in metres. Y faces the lawn and Z is up.

The landing, stair pitch and vent centres follow the campus blockout.
Stone joints, moulding profiles and metalwork are interpretive details.
"""
from math import sin, cos, pi, hypot


def build(g, fine=True):

    def block(x, y0, y1, bottom, top, width, edge=0):
        g.box(x, (y0+y1)/2, (bottom+top)/2, width, y1-y0, top-bottom, edge)

    def section(x, width, yz):
        """Solid with a counterclockwise section in the Y,Z plane."""
        n = len(yz)
        vertices = [(x+s*width/2, y, z) for s in (-1, 1) for y, z in yz]
        faces = [list(reversed(range(n))), list(range(n, 2*n))]
        faces += [(k, (k+1)%n, (k+1)%n+n, k+n) for k in range(n)]
        g.mesh(vertices, faces)

    def course(x, w, front, depth, z0, z1, count):
        # Shallow recessed mortar stays backed by the solid masonry core.
        pitch = w/count
        for i in range(count):
            block(x-w/2+pitch*(i+.5), front-depth, front,
                  z0+.007, z1-.007, pitch-.014)

    g.group('Terrace • Retaining walls')
    block(0, 15.95, 21.578, -4, 1.61, 72)
    block(0, 15.95, 21.32, 1.61, 2.30, 72)
    block(0, 21.32, 21.578, 1.61, 2.30, 28.8)
    block(0, 21.578, 24.976, -4, 2.30, 28.8)
    if fine:
        for j in range(4):
            for s in (-1, 1):
                course(s*25.2, 21.6, 21.6, .03, .01+j*.40, .41+j*.40, 13+j%2)
                course(s*9.20, 10.4, 25, .035, .01+j*.57, .58+j*.57, 7+j%2)
        for s in (-1, 1):
            block(s*25.2, 21.57, 21.644, 1.555, 1.625, 21.6, .01)

    g.group('Terrace • Recessed ventilation grilles')
    for s in (-1, 1):
        last = 14.4
        for j in range(6):
            u = 16.2 + 3.48*j
            x = s*u
            # Solid jambs and a real splayed opening. The dark backing is
            # the terrace wall itself, recessed 28 cm behind the face.
            block(s*(last+u-.40)/2, 21.32, 21.60, 1.61, 2.30, u-.40-last)
            last = u+.40
            block(x, 21.32, 21.60, 1.61, 1.70, .80)
            block(x, 21.32, 21.60, 2.22, 2.30, .80)
            if fine:
                # Loop clockwise viewed along -Y. Join the splayed stone
                # reveal to a short inner throat before the metal bars.
                def rim(y, a, b):
                    return [(x+i*a, y, 1.96+k*b)
                            for i,k in ((-1,-1),(1,-1),(1,1),(-1,1))]
                r = rim(21.60, .40, .26)+rim(21.49, .325, .207)+rim(21.32, .325, .207)
                g.mesh(r, [(k,k+4,(k+1)%4+4,(k+1)%4) for k in range(4)]
                       + [(k+4,k+8,(k+1)%4+8,(k+1)%4+4) for k in range(4)])
                for k in range(-2, 3):
                    block(x+k*.133, 21.424, 21.456, 1.75, 2.17, .024)
                block(x, 21.395, 21.43, 1.944, 1.976, .65)
            else:
                for k in (-1, 0, 1):
                    block(x+k*.204, 21.448, 21.53, 1.70, 2.22, .068)
        block(s*(last+36)/2, 21.32, 21.60, 1.61, 2.30, 36-last)

    g.group('Terrace • Landing')
    # No gap or bevel across the path from the last step to the doors.
    block(0, 15.95, 21.60, 2.30, 2.40, 72.16)
    block(0, 21.60, 25, 2.30, 2.40, 28.96)

    g.group('Terrace • Parapets and coping')
    for s in (-1, 1):
        block(25.2*s, 20.98, 21.60, 2.40, 3.36, 21.6)
        block(14.04*s, 21.60, 24.24, 2.40, 3.40, .72)
        block(9.635*s, 24.24, 25, 2.40, 3.40, 9.53)
        if fine:
            for j in range(3):
                course(25.2*s, 21.6, 21.625, .033, 2.40+j*.32, 2.72+j*.32, 12+j%2)
                course(9.635*s, 9.53, 25.025, .033, 2.40+j/3, 2.40+(j+1)/3, 6+j%2)
            block(25.2*s, 20.95, 21.66, 3.29, 3.36, 21.62)
            block(9.635*s, 24.20, 25.055, 3.33, 3.40, 9.53)
            for x, w, y, d, level, count in (
                    (25.2*s, 21.6, 21.29, .82, 3.36, 12),
                    (9.685*s, 9.61, 24.62, .96, 3.40, 6)):
                for j in range(count):
                    px = x-w/2+(j+.5)*w/count
                    g.box(px, y, level+.063, w/count-.008, d, .126, .012)
        else:
            block(25.2*s, 20.86, 21.73, 3.30, 3.49, 21.72, .043)
            block(9.68*s, 24.115, 25.125, 3.35, 3.54, 9.65, .043)
        block(14.04*s, 21.63, 24.16, 3.40, 3.53, .90, .012 if fine else .036)

        # Square piers astride a clear 8 m entrance.
        px = 4.435*s
        block(px, 24.17, 25.115, 2.24, 3.47, .87, .012 if fine else .035)
        if fine:
            block(px, 24.14, 25.15, 2.40, 2.57, .93, .014)
            block(px, 24.128, 25.16, 3.407, 3.48, .952, .012)
        block(px, 24.087, 25.204, 3.47, 3.64, 1.018, .018 if fine else .048)

    g.group('Stairs • Treads and nosings')
    run, rise = 5/16, 2.4/16
    for j in range(16):
        y, z = 30-j*run, (j+1)*rise
        thickness = .068
        block(0, y-run, y, -4, z-thickness, 8)
        # Match the entire transverse cut, including the underside of the nose.
        profile = [(y-run,z-thickness), (y+.018,z-thickness),
                   (y+.032,z-.054), (y+.032,z-.014),
                   (y+.020,z), (y-run,z)]
        if fine:
            for k in range(-2, 3):
                section(1.6*k, 1.594, profile)
        else:
            section(0, 8, profile)

    g.group('Stairs • Limestone stringers')
    for s in (-1, 1):
        u = 4.17*s
        def lip(y):
            return .225+.48*(30.108-y)
        section(u, .34, [(24.97,-4),(30.108,-4),
                          (30.108,lip(30.108)-.09),(24.97,lip(24.97)-.09)])
        pieces = 5 if fine else 1
        for k in range(pieces):
            a, b = 25+k*5.12/pieces, 25+(k+1)*5.12/pieces-.005
            section(u, .365 if fine else .40, [(a,lip(a)-.099),(b,lip(b)-.099),
                                                (b,lip(b)),(a,lip(a))])

    g.group('Stairs • Handrails')
    def pipe(x, path, radius, n):
        # Sweep one continuous tube so elbows cannot split at close range.
        verts, faces = [], []
        for j,(y,z) in enumerate(path):
            y0,z0 = path[max(j-1,0)]
            y1,z1 = path[min(j+1,len(path)-1)]
            dy,dz = y1-y0, z1-z0
            f = radius/hypot(dy,dz)
            for k in range(n):
                a = 2*pi*k/n
                verts.append((x+radius*cos(a), y+f*dz*sin(a), z-f*dy*sin(a)))
                if j:
                    l, r = j*n+k, j*n+(k+1)%n
                    faces.append((l-n,r-n,r,l))
        faces += [list(reversed(range(n))), list(range(len(verts)-n,len(verts)))]
        g.mesh(verts,faces)

    for x in (-3.86,-1.32,1.32,3.86):
        n = 8 if fine else 6
        for j in (0,4,8,12,15):
            y = 30-(j+.5)*run
            z = (j+1)*rise
            h = 1.05+.48*(30-y)-z
            g.cyl(x,y,z+h/2,.026 if fine else .047,h,n)
            g.cyl(x,y,z+.019,.078 if fine else .093,.038,n)
            if fine:
                g.cyl(x,y,z+.061,.052,.055,n,.035)
        if fine:
            path = [(29.844,.83),(30.14,.83)]
            path += [(30.14+.11*sin(k*pi/6),.94-.11*cos(k*pi/6)) for k in range(1,7)]
            path += [(30.035,1.05),(29.97,1.0644),(25.03,3.4356),(24.965,3.45),(24.86,3.45)]
            path += [(24.86-.11*sin(k*pi/6),3.34+.11*cos(k*pi/6)) for k in range(1,7)]
            path += [(25.156,3.23)]
        else:
            path = [(29.844,.83),(30.15,.83),(30.15,1.05),(30,1.05),
                    (25,3.45),(24.85,3.45),(24.85,3.23),(25.156,3.23)]
        pipe(x,path,.036 if fine else .061,n)
