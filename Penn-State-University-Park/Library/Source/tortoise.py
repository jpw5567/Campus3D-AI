"""Bronze turtle support for the 1966 Old Main armillary sphere.

Dimensions are in metres. Forward is +Y. Origin is the top of the plinth.
The extended head, patterned shell and four feet follow the Penn State
plaza photograph (www.police.psu.edu/sites/police/files/cemp-revised.pdf,
page 6). The individual scutes and facial details are interpretations.
"""
from math import pi, cos, sin, sqrt, hypot


def build(g):
    def circle(n):
        return [(cos(i*2*pi/n), sin(i*2*pi/n)) for i in range(n)]

    def skin(rows, tip=None, reverse=False):
        """Stitch closed contours, with optional converging final point."""
        n=len(rows[0])
        v=[p for row in rows for p in row]
        f=[tuple(reversed(range(n)))]
        for k in range(len(rows)-1):
            for i in range(n):
                a,b=k*n+i,k*n+(i+1)%n
                f.append((a,b,b+n,a+n))
        m=len(v)-n
        if tip is None:
            f.append(tuple(range(m,len(v))))
        else:
            j=len(v)
            v.append(tip)
            f.extend((m+i,m+(i+1)%n,j) for i in range(n))
        if reverse:
            f=[tuple(reversed(face)) for face in f]
        g.mesh(v,f)

    def across(profile,n=12,back=False):
        # Elliptical sections perpendicular to the front-to-back axis.
        skin([[(x+rx*c,y,z-rz*s) for c,s in circle(n)]
              for y,x,z,rx,rz in profile],reverse=back)

    def oval(x,y,z,rx,ry,rz,n=8):
        loops=[]
        for t in (-1.14,-.48,.28,.986):
            loops.append([(x+rx*cos(t)*c,y+ry*cos(t)*s,z+rz*sin(t)) for c,s in circle(n)])
        skin(loops,(x,y,z+rz))

    # Broad rolled rim, plastron and the underlying curved surface, visible
    # only in the narrow recessed seams between the individual shell plates.
    g.group('Turtle • Body and rolled shell rim smooth')
    def dome(x,y):
        return .077+.131*max(0.,1-x*x-y*y)**.67

    base=[(.47,.033),(.706,.039),(.865,.055),(.916,.060),(.979,.064),
          (1.,.071),(1.,.077)]
    cap=[(r,dome(r,0)) for r in (.989,.953,.898,.806,.676,.52,.34,.17)]
    skin([[(.19*r*c,.235*r*s,z) for c,s in circle(32)] for r,z in base+cap],
         (0,0,.208))

    # Five vertebral plates down the ridge, flanked by four pairs of large
    # costal shields. Clip cells to the oval shell before raising each bevel.
    g.group('Turtle • Carved vertebral and lateral shields')
    sites=[(0,y) for y in (-.744,-.395,0,.395,.744)]
    for side in (-1,1):
        sites.extend((side*x,y) for x,y in ((.455,-.569),(.618,-.194),(.618,.194),(.455,.569)))

    def plate(outline,cx,cy,h):
        loops=[]
        for r,lift in ((.977,-.004),(.977,.0014),(.902,.71*h),(.62,.888*h)):
            row=[]
            for vx,vy in outline:
                x,y=cx+r*(vx-cx),cy+r*(vy-cy)
                row.append((.19*x,.235*y,dome(x,y)+lift))
            loops.append(row)
        skin(loops,(.19*cx,.235*cy,dome(cx,cy)+h))

    for x,y in sites:
        cell=[(.889*c,.889*s) for c,s in circle(44)]
        for u,v in sites:
            if x==u and y==v:
                continue
            # The bisector of the nearest neighbouring growth centres.
            def dist(p):
                return (p[0]-(x+u)/2)*(x-u)+(p[1]-(y+v)/2)*(y-v)
            out=[]
            for p,q in zip(cell,cell[1:]+cell[:1]):
                a,b=dist(p),dist(q)
                if a>=0:
                    out.append(p)
                if a*b<0:
                    t=a/(a-b)
                    out.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
            cell=out
        outline=[]
        for p,q in zip(cell,cell[1:]+cell[:1]):
            outline.append(p)
            if hypot(p[0]-q[0],p[1]-q[1])>.26:
                outline.append(((p[0]+q[0])*.5,(p[1]+q[1])*.5))
        plate(outline,x,y,.01)

    g.group('Turtle • Marginal scutes')
    for i in range(22):
        t=i*pi/11
        def radial(r,j):
            return (r*cos(t+j*pi/22),r*sin(t+j*pi/22))
        outline=[radial(.893,-.952),radial(.989,-.952),radial(.998,0),
                 radial(.989,.952),radial(.893,.952),radial(.893,0)]
        plate(outline,*radial(.95,0),.0056)

    # The neck emerges low from below the front edge, then sweeps up.
    g.group('Turtle • Neck and head smooth')
    across([(.125,0,.091,.067,.052),(.184,0,.079,.060,.044),
            (.211,0,.076,.053,.041),(.233,0,.080,.05,.039),
            (.261,0,.093,.044,.039),(.285,0,.108,.040,.039),
            (.304,0,.124,.041,.039),(.316,0,.138,.045,.039),
            (.333,0,.154,.052,.043),(.354,0,.163,.055,.045),
            (.369,0,.166,.053,.0415),(.385,0,.167,.046,.035),
            (.398,0,.166,.037,.028),(.409,0,.163,.027,.021),
            (.419,0,.158,.019,.015),(.426,0,.151,.009,.008),
            (.427,0,.148,.003,.003)],16)
    # Distinct lower mandible, with a lip just behind the overhanging beak.
    across([(.312,0,.124,.034,.022),(.339,0,.128,.045,.022),
            (.363,0,.129,.047,.019),(.384,0,.133,.041,.016),
            (.402,0,.135,.028,.010),(.414,0,.138,.013,.006),
            (.417,0,.139,.006,.003)],12)

    g.group('Turtle • Eyelids and pupils smooth')
    for side in (-1,1):
        # Raised almond-shaped eyelid and central domed pupil. The relief
        # points both outward and forward, so the face reads in profile.
        def eye(u,v,w):
            return (side*(.046-.54*u+.842*w),.382+.842*u+.54*w,.176+v+.25*w)
        eye_rows=[]
        for width,height,offset in ((.019,.014,-.007),(.018,.013,.0005),
                                    (.015,.012,.0038),(.011,.0083,.003),
                                    (.009,.0074,.0018),(.0079,.0068,.0056),
                                    (.004,.004,.007)):
            eye_rows.append([eye(width*c,height*s*(1-.18*abs(c)),offset) for c,s in circle(12)])
        skin(eye_rows,eye(0,0,.008),reverse=side<0)
        # Two shallow nasal rims, picked out in the bronze.
        loops=[]
        for r,d in ((.0044,-.003),(.00375,.0011),(.0023,.0015)):
            loops.append([(side*.011+r*c,.4168+d*.78+r*s*.626,.174+d*.626-r*s*.78)
                          for c,s in circle(8)])
        skin(loops,(side*.011,.4168,.173))

    # Splayed claws follow the direction of each pad and stay on the support
    # plate. Each layer is an editable horizontal oval, from sole to shoulder.
    g.group('Turtle • Flared feet and shoulders smooth')
    for side in (-1,1):
        for front in (-1,1):
            if front==1:
                leg=[(0,.171,.156,.046,.045),(.007,.172,.158,.049,.046),
                     (.021,.17,.156,.046,.045),(.04,.167,.139,.037,.039),
                     (.061,.162,.12,.036,.042),(.078,.155,.103,.043,.047),
                     (.097,.135,.097,.049,.049),(.105,.107,.098,.04,.037)]
            else:
                leg=[(0,.145,.164,.045,.044),(.009,.145,.167,.049,.045),
                     (.024,.144,.164,.048,.044),(.041,.148,.15,.041,.042),
                     (.059,.143,.133,.044,.044),(.078,.13,.122,.048,.049),
                     (.094,.112,.113,.046,.048),(.101,.097,.101,.037,.038)]
            skin([[(side*x+w*c,front*y+h*s,z) for c,s in circle(12)] for z,x,y,w,h in leg])
            _,x0,y0,_,_=leg[0]
            for t in (-.37,.11,.58,1.03):
                dx,dy=side*sin(t),front*cos(t)
                # A bulging knuckle tapering down to a blunt nail.
                toe=[]
                for z,r,d in ((0,.009,.052),(.006,.0125,.048),(.016,.0135,.042),
                              (.025,.011,.035),(.029,.006,.031)):
                    toe.append([(side*x0+dx*d+r*c,front*y0+dy*d+r*s,z) for c,s in circle(8)])
                skin(toe)
            for j in range(3):
                oval(side*(x0+.032),front*(y0-.035+.016*j),.054-.008*j,
                     .0085,.011,.01)
    g.group('Turtle • Tapered tail smooth')
    across([(-.151,0,.069,.047,.035),(-.204,0,.06,.041,.027),
            (-.235,.007,.049,.029,.019),(-.261,.018,.038,.017,.013),
            (-.279,.034,.03,.010,.008),(-.287,.046,.028,.003,.003)],10,True)
