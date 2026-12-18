"""Berkey Creamery • six-seat garden table study. Distances in metres.

Photo match: Landscape Forms Mingle, 35 Collection. No purchase record.
https://www.landscapeforms.com/products/mingle
https://landscape-forms.files.svdcdn.com/production/uploads/products/35-collection/LF-35-Collection-Product-Data.pdf#page=2
Pages 2–3 give the 42 × 29 inch tabletop and 87 × 33 inch backed envelope.
https://landscape-forms.files.svdcdn.com/production/uploads/products/35-collection/LF-35-Collection-Brochure.pdf#page=4
The three shallow arches, paired runners and split seat shells distinguish
this frame from the Carousel. Seat spacing, tubes, pressing and attachment
details are photo estimates. The blue fabric shade is a separate item.

Local reference images: angleInterior/seat1.jpg (Anderson-Jussen, Onward
State, 27 April 2023) and seat2.jpg, seat3.jpg (Spiral View Photography).
https://onwardstate.com/2023/04/27/photo-story-best-outdoor-study-spots-across-campus/
https://www.spiralviewphoto.com/products/the-creamery-corner
"""
from math import sin, cos, pi, sqrt

TOP = 29 * .0254
TABLE_R = 21 * .0254
BACK_H = 33 * .0254
ENVELOPE_R = 43.5 * .0254
SEAT_R = .846
SEAT_HALF = .215    # rail centres, 460 mm across including the rails
RAIL = .015
BACK_R = sqrt((ENVELOPE_R-RAIL)**2-SEAT_HALF**2)
TUBE = .0157
PANEL = '^a7b4bf'
SATIN = '^b8c0c2'
EDGE = '^cbd1d1'
SHADE = '^879094'


def dining(r, x, z, angle=0, umbrella=False, y=0, gap=False):
    """Six backed seats, or five with the opening at angle + pi/3.

    Angles run from +Z toward +X. The user's sheltered window photograph
    shows the short return below the empty position. Its radius is estimated.
    """
    faces = r.d.setdefault('faces', [])

    def frame(t):
        c,s = cos(t),sin(t)
        def at(u,v,h):
            return [x+c*u+s*v, z-s*u+c*v, y+h]
        return at

    def tube(a,b,radius,col=SATIN,n=10):
        r.rod(*a,*b,radius,col,n)

    def path(points,radius,col=SATIN,n=9):
        # A short overlap hides the open joint between consecutive chords.
        for i,(a,b) in enumerate(zip(points,points[1:])):
            delta = [t-s for s,t in zip(a,b)]
            d = min(.16, .21*radius/sqrt(sum(v*v for v in delta)))
            left = [q-v*d for q,v in zip(a,delta)] if i else a
            right = [q+v*d for q,v in zip(b,delta)] if i+2<len(points) else b
            tube(left,right,radius,col,n)

    def strip(row1,row2,color):
        for a,b,c,d in zip(row1,row1[1:],row2[1:],row2):
            faces.append([[a,b,c,d],color])

    def ring(p, u, v, h, ru, rv, n):
        return [p(u+ru*sin(2*pi*i/n),v+rv*cos(2*pi*i/n),h) for i in range(n+1)]

    def axis(h0,h1,radius,color,n=20):
        r.rod(x,z,y+h0,x,z,y+h1,radius,color,n)

    # Table top with a rounded, rolled perimeter. The hub stops at the
    # crown of the three arches. There is no fourth leg down to the ground.
    p = frame(angle)
    hub = .198
    axis(hub-.01,TOP-.031,.030,SATIN)
    axis(hub-.014,hub+.019,.040,SHADE)
    axis(TOP-.064,TOP-.030,.066,SHADE)
    axis(TOP-.046,TOP-.029,.18,SATIN,36)
    axis(TOP-.033,TOP,.518,EDGE,60)
    old = ring(p,0,0,TOP-.033,.518,.518,60)
    for j in range(1,9):
        a = pi*j/8
        radius = .518+(TABLE_R-.518)*sin(a)
        row = ring(p,0,0,TOP-.0165*(1+cos(a)),radius,radius,60)
        strip(old,row,SATIN if j<4 else EDGE)
        old = row
    axis(TOP,TOP+.0015,.032,SHADE)
    if not umbrella:
        axis(TOP+.0015,TOP+.002,.023,'39464e')

    # Three independent rounded U frames, one per pair of seat posts. In
    # plan each runner follows the circle, then turns up through a 65 mm
    # bend at either end. Under each runner two shallow glides touch grade.
    floor = .019
    bend = .065
    half = pi/6
    arc = half-bend/SEAT_R
    for pair in range(3):
        p=frame(angle+pair*2*pi/3+half)
        short=gap and pair==0
        arch_r=SEAT_R
        def runner(phi,h):
            return p(SEAT_R*sin(phi),SEAT_R*cos(phi),h)
        pts=[]
        for sign in (-1,1):
            if short and sign>0:
                # The first runner stops halfway around. Roll it back in
                # toward its arch without leaving a stub in the open bay.
                curl=.048
                arch_r=sqrt(SEAT_R**2-curl**2)-curl
                pts += [runner(arc*(i/6-1),floor) for i in range(1,6)]
                for j in range(8):
                    t=pi*j/14
                    pts.append(p(curl*(sin(t)-1),arch_r+curl*cos(t),floor))
                tube(p(-curl,arch_r+curl,0),p(-curl,arch_r+curl,.009),.022,SHADE,10)
                break
            if sign>0:
                pts += [runner(arc*(i/6-1),floor) for i in range(1,12)]
            quarter=[runner(sign*(arc+bend*sin(pi*j/12)/SEAT_R),
                            floor+bend*(1-cos(pi*j/12))) for j in range(7)]
            quarter.append(runner(sign*half,.358))
            pts+=quarter if sign>0 else quarter[::-1]
            phi=sign*arc*.83
            tube(runner(phi,0),runner(phi,.009),.022,SHADE,10)
        path(pts,TUBE)
        # Nonlinear rise and horizontal tangent at the shared centre.
        path([p(0,arch_r*(i/10),hub-(hub-floor)*(i/10)**2)
              for i in range(11)],.0188,SATIN,10)

    # The back panel lifts clear of the seat pan. Only the two rounded
    # side frames bridge this lumbar opening. Both panels are perforated.
    for chair in range(6):
        if gap and chair==1:
            continue
        p=frame(angle+chair*pi/3)
        def spindle(h0,h1,radius,color,n=12):
            tube(p(0,SEAT_R,h0),p(0,SEAT_R,h1),radius,color,n)
        spindle(.329,.371,.022,SHADE)
        spindle(.354,.375,.036,SATIN)
        # Shallow, flaring underside of the pan seats on the collar.
        last=None
        for h,ru,rv in [(.365,.026,.026),(.374,.070,.047),(.388,.131,.091),
                        (.405,.182,.134),(.422,.204,.149)]:
            row=ring(p,0,SEAT_R-.009,h,ru,rv,16)
            if last:strip(last,row,SATIN)
            last=row
        tube(p(-SEAT_HALF,.839,.405),p(SEAT_HALF,.839,.405),.014,SATIN)
        # The gentle bowl rises to the front lip and to the two side rails.
        pan=[(.632,.446),(.656,.452),(.706,.449),(.795,.432),
             (.862,.425),(.917,.427),(.951,.436)]
        for sign in (-1,1):
            side=[p(sign*SEAT_HALF,v,h) for v,h in pan]
            # A smooth bend from the seat to the slightly reclined stile.
            for j in range(1,7):
                f=j/6
                side.append(p(sign*SEAT_HALF,
                    .951*(1-f)**2+2*.996*f*(1-f)+1.006*f*f,
                    .436*(1-f)**2+2*.443*f*(1-f)+.502*f*f))
            side.extend((p(sign*SEAT_HALF,1.020,.570),
                         p(sign*SEAT_HALF,BACK_R,BACK_H-RAIL)))
            path(side,RAIL,EDGE,10)
        def span(v,h,rad,col=EDGE):
            tube(p(-SEAT_HALF,v,h),p(SEAT_HALF,v,h),rad,col)
        span(.632,.446,.013)
        span(.951,.436,.011,SATIN)
        span(1.020,.570,.012)
        span(BACK_R,BACK_H-RAIL,RAIL)
        last=None
        for i,(v,h) in enumerate(pan):
            row=[p(SEAT_HALF*u,v,h-.007*(1-u*u)*sin(pi*i/(len(pan)-1)))
                 for u in (-1,-.5,0,.5,1)]
            if last:strip(last,row,PANEL)
            last=row
        # Small lateral bow in the back pressing, flush at the rails.
        last=None
        for q in (0,.33,.67,1):
            row=[p(SEAT_HALF*u,1.020+(BACK_R-1.020)*q+.008*(1-u*u)*sin(pi*q),
                   .570+(BACK_H-RAIL-.570)*q) for u in (-1,-.5,0,.5,1)]
            if last:strip(last,row,PANEL)
            last=row
        # Keep contact/collision separate from visual geometry. The gap
        # between neighbouring seats remains open for the inspection view.
        if hasattr(r,'block'):
            r.block(*p(0,SEAT_R,.226),.34,.34,.452)
            for u in (-.145,0,.145):
                r.block(*p(u,1.04,.647),.122,.122,.382)

    if hasattr(r,'block'):
        r.block(x,z,y+.36,.073,.073,.72)
        for w,d in ((.98,.59),(.59,.98)):
            r.block(x,z,y+TOP-.019,w,d,.038)
    if umbrella:
        from creamery_furniture import _shade
        _shade(r,x,z,y,angle)


def pedestal(r,x,z,y=0):
    """Separate round table next to the side doors, without fixed seating.

    The user's photograph and Spiral View Photography's Creamery Corner
    show a slim post, a round rim and four low, splayed cast feet. The make
    is unknown. Its 0.96 m diameter and 0.74 m height are visual estimates.
    """
    faces=r.d.setdefault('faces',[])
    def axis(h0,h1,radius,colour,n=20):
        r.rod(x,z,y+h0,x,z,y+h1,radius,colour,n)
    # Dark glides, four tapered blades, raised central casting and post.
    axis(.035,.101,.058,SATIN)
    axis(.088,.111,.050,EDGE)
    axis(.100,.705,.0385,SATIN)
    axis(.672,.698,.055,SHADE)
    axis(.687,.711,.150,SATIN,28)
    for i in range(4):
        a=pi/4+i*pi/2
        c,s=cos(a),sin(a)
        def P(u,v,h):
            return [x+c*u+s*v,z-s*u+c*v,y+h]
        tube=P(0,.379,0),P(0,.379,.021)
        r.rod(*tube[0],*tube[1],.018,'^555e62',10)
        r.rod(*P(0,.379,.018),*P(0,.379,.035),.020,SATIN,10)
        last=None
        for reach,w,bottom,top in [(.021,.036,.043,.099),(.08,.035,.035,.079),
                                    (.308,.025,.027,.052),(.384,.023,.027,.049),
                                    (.399,.018,.031,.045)]:
            row=[P(u,reach,h) for u,h in ((-w,bottom),(w,bottom),(w,top),(-w,top))]
            if last:
                for j in range(4):
                    faces.append([[last[j-1],last[j],row[j],row[j-1]],EDGE if j==3 else SATIN])
            last=row
        faces.append([row,SATIN])
    # Round slab, slightly rolled outer band, and a thin underskirt.
    axis(.698,.713,.443,SHADE,48)
    axis(.709,.740,.469,'^c6cccb',60)
    for i in range(60):
        def P(t,q):
            h=.7245-.0155*cos(q)
            rad=.469+.011*sin(q)
            return [x+rad*sin(t),z+rad*cos(t),y+h]
        a,b=pi*i/30,pi*(i+1)/30
        for j in range(6):
            u,v=pi*j/6,pi*(j+1)/6
            faces.append([[P(a,u),P(b,u),P(b,v),P(a,v)],EDGE if j>=3 else SATIN])
    if hasattr(r,'block'):
        r.block(x,z,y+.37,.084,.084,.74)
        for w,d in ((.88,.52),(.52,.88)):
            r.block(x,z,y+.722,w,d,.036)
