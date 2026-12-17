"""Old Main, Penn State. Editable stonework, open belfry and lantern in metres.

All eight major transition levels and the centreline profile are shared.
The clock dials are modelled in relief, including hands, rings and hour marks.
References for appearance and the tower's relative rise, not surveyed sizes
https://www.psu.edu/news/university-park/story/clocks-return-old-main-bell-tower
https://www.masonrypreservation.com/wp-content/uploads/2023/04/Project-Penn-State-Old-Main.pdf
https://images.onwardstate.com/uploads/2022/08/old-main-ryan-parsons-7-scaled.jpg
https://images.onwardstate.com/uploads/2022/09/IMG_7092.jpg
https://www.psu.edu/news/campus-life/story/old-main-bell-tower
https://psu-gatsby-files-prod.s3.amazonaws.com/s3fs-public/4951767310.jpg
https://images.onwardstate.com/uploads/2025/04/DSC_4455.jpg
https://gradschool.psu.edu/assets/uploads/images/2023-PSU-UniversityPark-OldMain-7.jpg
"""
from math import pi, sin, cos, hypot


def build(g, fine=True):
    centre = 7.46
    turns = 2*pi
    clock_z = 26.34
    spring = 33.97
    throat = .704
    detail = 16 if fine else 8

    # Octagons use the apothem, keeping a true flat facing the lawn.
    def course(z, top, r, r1=None, sides=8):
        if r1 is None:
            r1 = r
        f = 1/cos(pi/sides)
        g.cyl(0, centre, (z+top)*.5, r*f, top-z, sides, r1*f, pi/sides)

    def lathe(x,y,profile,sides,apothem=False):
        # Build ledges and turned sections with shared rims. Only the ends
        # are capped so the dome has no hidden floors between the courses.
        scale=1/cos(pi/sides) if apothem else 1
        circle=[(scale*cos((i+.5)*turns/sides),scale*sin((i+.5)*turns/sides))
                for i in range(sides)]
        p=[(x+r*c,y+r*s,z) for z,r in profile for c,s in circle]
        f=[tuple(reversed(range(sides))),tuple(range(len(p)-sides,len(p)))]
        for layer in range(len(profile)-1):
            for i in range(sides):
                j=layer*sides+i
                k=layer*sides+(i+1)%sides
                f.append((j,k,k+sides,j+sides))
        g.mesh(p,f)

    def section(profile, sides=8):
        lathe(0,centre,profile,sides,True)

    def xyz(a,u,v,z):
        return (u*cos(a)+v*sin(a), centre-u*sin(a)+v*cos(a), z)

    # An ordered profile (transverse distance, height), in an arbitrary wall.
    def relief(a, back, front, profile):
        n=len(profile)
        p=[xyz(a,u,v,z) for v in (back,front) for u,z in profile]
        direction=sum(x*profile[(i+1)%n][1]-z*profile[(i+1)%n][0]
                      for i,(x,z) in enumerate(profile))
        faces=[tuple(range(n)),tuple(reversed(range(n,2*n)))]
        for j in range(n):
            k=(j+1)%n
            faces.append((j,j+n,k+n,k))
        if direction<0:
            faces=[tuple(reversed(f)) for f in faces]
        g.mesh(p,faces)

    def block(a,x,w,z0,z1,b,d):
        relief(a,b,d,[(x-w/2,z0),(x+w/2,z0),(x+w/2,z1),(x-w/2,z1)])

    def stroke(a,uv,uv2,b,d,w):
        u,z=uv
        v,y=uv2
        k=.5*w/hypot(y-z,v-u)
        l,m=(z-y)*k,(v-u)*k
        relief(a,b,d,[(u-l,z-m),(v-l,y-m),(v+l,y+m),(u+l,z+m)])

    def turn(a,u,v,profile,n):
        x,y,_=xyz(a,u,v,0)
        lathe(x,y,profile,n)

    def arc(a,zc,r,R,b,d,n,lo=0,hi=pi):
        # A single shared mesh with solid reveals and two end stones.
        p=[]
        f=[]
        full=hi-lo>turns-.001
        for j in range(n if full else n+1):
            t=lo+(hi-lo)*j/n
            for v,s in [(b,r),(d,r),(d,R),(b,R)]:
                p.append(xyz(a,s*cos(t),v,zc+s*sin(t)))
        for j in range(n):
            i=4*j
            k=4*((j+1)%n if full else j+1)
            for q in range(4):
                w=(q+1)%4
                f.append((i+q,i+w,k+w,k+q))
        if not full:
            f.extend([(3,2,1,0),tuple(range(n*4,n*4+4))])
        g.mesh(p,[tuple(reversed(face)) for face in f])

    def scroll(a,u):
        # Paired fluted corbels flanking each dial. The stepped edges
        # curl outward at the bottom and are tucked under the pediment.
        count=5 if fine else 1
        w=.318/count
        for k in range(count):
            x=u+(k-.5*count)*w
            depth=.033 if fine and k%2==0 else 0
            relief(a+pi/2,x,x+w,[(-3.355,26.138),(-3.592-depth,26.138),
                                 (-3.645-depth,26.835),(-3.355,26.963)])
            for r,z in [(.127,26.86),(.099,26.186)]:
                v=3.584+depth
                g.rod(xyz(a,x,v,z),xyz(a,x+w,v,z),r,12 if fine else 6)
        if fine:
            for r,z in [(.071,26.86),(.056,26.186)]:
                g.rod(xyz(a,u-.182,3.615,z),xyz(a,u+.182,3.615,z),r,8)

    # Broad lower landing, with the small baluster panels visible over the roof.
    g.group('Tower • Lower landing')
    course(17.35,21.36,4.87)
    section([(21.36,4.87),(21.55,5.02),(21.65,5.02),
             (21.65,4.91),(22.56,4.91),(22.56,5.00),(22.67,5.00)])
    if fine:
        course(21.32,21.38,4.936)
        course(21.63,21.73,4.96)
        course(22.5,22.57,4.955)
    for j in range(4):
        a=j*pi/2
        for sign in [-1,1]:
            block(a,sign*.93,.18,21.68,22.56,4.88,4.995)
        for i in range(-2,3):
            u=i*.312
            if fine:
                turn(a,u,4.988,[(21.68,.12),(21.85,.068),(22.01,.12),
                                (22.28,.063),(22.48,.105),(22.56,.108)],8)
            else:
                block(a,u,.144,21.68,22.56,4.88,5.076)
        block(a,0,2.09,22.54,22.67,4.96,5.131)
        block(a,0,2.09,21.57,21.71,4.93,5.131)

    g.group('Tower • Clock stage and pediments')
    course(22.635,26.81,3.035)
    section([(26.81,3.035),(27.08,3.27),(27.205,3.27),
             (27.205,2.911),(28.263,2.911),(28.263,2.994),(28.407,2.994)])
    if fine:
        course(26.765,26.835,3.115)
        course(27.005,27.086,3.239)
        course(27.235,27.326,2.982)
    for j in range(4):
        a=j*pi/2
        # A shadowed louvre sits between projecting stone jambs.
        for sign in [-1,1]:
            block(a,sign*1.05,.59,22.62,27.09,2.9,3.331)
            block(a,sign*1.205,.22 if fine else .32,22.62,26.88,3.31,3.431)
            block(a,sign*1.205,.35,26.77,27.104,3.27,3.482)
            if fine:
                block(a,sign*.751,.112,23.358,26.32,3.21,3.456)
                block(a,sign*1.205,.348,22.6,22.934,3.242,3.492)
                block(a,sign*1.205,.384,26.76,26.844,3.347,3.512)
        block(a,0,1.72,22.65,23.434,3.014,3.302)
        block(a,0,1.91,23.338,23.468,3.012,3.558)
        block(a,0,1.69,25.58,27.203,3.001,3.345)
        blades=12 if fine else 6
        for i in range(blades):
            z=23.45+i*2.239/blades
            step=2.239/blades
            if fine:
                # Slats project farther at their lower edge, throwing shadows.
                verts=[xyz(a,u,v,y) for u in (-.7635,.7635)
                       for v,y in [(3.005,z+.086),(3.269,z),(3.269,z+.061),(3.005,z+.156)]]
                g.mesh(verts,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
            else:
                block(a,0,1.527,z,z+.51*step,3.00,3.245)
        # Gable cap crouches just above the circular dial.
        relief(a,2.78,3.397,[(-1.585,27.09),(1.585,27.09),(0,28.032)])
        for sign in [-1,1]:
            stroke(a,(0,28.065),(sign*1.68,27.072),3.12,3.639,.152 if fine else .235)
            block(a,sign*1.413,.586,26.993,27.15,3.12,3.647)
            scroll(a,sign*1.273)
            if fine:
                stroke(a,(0,27.896),(sign*1.38,27.081),3.36,3.508,.072)
                stroke(a,(0,28.158),(sign*1.683,27.163),3.154,3.665,.046)

    # Set four analogue faces to 10:10. Each dial is proud of its gable.
    g.group('Tower • Cast clock faces')
    for j in range(4):
        a=j*pi/2
        n=48 if fine else 16
        face=[(1.02*cos(turns*i/n),clock_z+1.02*sin(turns*i/n)) for i in range(n)]
        relief(a,3.30,3.697,face)
        arc(a,clock_z,.991,1.055,3.668,3.796,n,0,turns)
        arc(a,clock_z,.542,.587,3.681,3.768,n,0,turns)
        if fine:
            arc(a,clock_z,1.034,1.088,3.613,3.731,n,0,turns)
            arc(a,clock_z,.859,.897,3.692,3.771,n,0,turns)
            for i in range(60):
                t=turns*i/60
                stroke(a,(.89*sin(t),clock_z+.89*cos(t)),
                       (1.006*sin(t),clock_z+1.006*cos(t)),3.684,3.749,
                       .043 if i%5==0 else .029)
        for i,glyphs in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
            t=i*turns/12
            def radial(u,r):
                return (r*sin(t)+u*cos(t),clock_z+r*cos(t)-u*sin(t))
            if fine:
                widths={'I':.041,'V':.121,'X':.123}
                offset=-(sum(widths[c] for c in glyphs)+.024*(len(glyphs)-1))*.5
                for c in glyphs:
                    width=widths[c]
                    mid=offset+width*.5
                    s=(width-.029)*.5
                    lines=[(0,0)] if c=='I' else ([(0,s),(0,-s)] if c=='V' else [(-s,s),(s,-s)])
                    for l,r in lines:
                        stroke(a,radial(mid+l,.578),radial(mid+r,.866),3.685,3.769,.037)
                    offset+=width+.024
            else:
                w=.109 if i%3==0 else .072
                relief(a,3.685,3.769,[radial(-w*.56,.581),radial(w*.56,.581),
                                     radial(w,.988),radial(-w,.988)])
        for t,L,w,b in [(10.16667*turns/12,.586,.073,3.81),(turns/6,.883,.054,3.916)]:
            if not fine:
                w*=1.55
            relief(a,b,b+.074,[radial(0,-.22),radial(-w,0),radial(-w*.54,L*.76),
                              radial(0,L),radial(w*.54,L*.76),radial(w,0)])
        g.rod(xyz(a,0,3.68,clock_z),xyz(a,0,4.053,clock_z),.108,detail)

    # Full corner piers close the diagonal faces. The four tall arches
    # between them are genuinely open from one side to the other.
    g.group('Tower • Open belfry')
    for j in range(4):
        a=j*pi/2
        # Penn State's oblique photograph shows closely paired shafts
        # carried on four projecting diagonal blocks, not eight arches.
        diag=a+pi/4
        block(diag,0,1.966,27.14,28.409,2.715,3.397)
        block(diag,0,2.056,27.08,27.255,2.855,3.459)
        block(diag,0,2.039,28.331,28.456,2.775,3.424)
        for sign in [-1,1]:
            block(a,sign*1.077,.754,28.371,35.87,1.84,2.692)
            block(a,sign*.776,.148,28.38,spring,2.621,2.81)
            block(a,sign*.799,.266,spring-.115,spring+.04,2.601,2.893)
            if fine:
                block(a,sign*.816,.18,spring-.223,spring-.161,2.59,2.83)
        block(diag,0,2.15,28.37,35.87,1.775,2.718)
        # Flat soffit and radiating cut stones above the opening.
        for i in range(detail):
            t0,t1=i*pi/detail,(i+1)*pi/detail
            x0,x1=throat*cos(t0),throat*cos(t1)
            relief(a,1.901,2.681,[(x1,spring+throat*sin(t1)),(x0,spring+throat*sin(t0)),
                                   (x0,35.886),(x1,35.886)])
        arc(a,spring,throat,throat+.157,2.579,2.81,detail)
        if fine:
            arc(a,spring,throat+.157,throat+.195,2.584,2.86,detail)
        relief(a,2.645,2.899,[(-.083,34.661),(.083,34.661),(.156,35.068),(-.156,35.068)])
        block(a,0,1.71,28.354,28.525,2.24,2.855)
        block(a,0,1.85,29.149,29.283,2.29,2.845)
        for index in range(-2,3):
            if fine:
                turn(a,index*.279,2.598,[(28.513,.092),(28.6,.102),(28.71,.061),
                                       (28.834,.098),(29.027,.05),(29.154,.089)],8)
            else:
                block(a,index*.279,.115,28.48,29.16,2.42,2.744)
        for sign in [-1,1]:
            u=sign*1.754
            if fine:
                profile=[(28.361,.419),(28.514,.419),(28.586,.374),(28.659,.397),
                         (28.71,.397),(28.816,.335),(34.718,.292),(34.77,.333),
                         (34.84,.329),(34.886,.302),(35.226,.43),(35.302,.447),
                         (35.355,.472)]
            else:
                profile=[(28.361,.5),(28.584,.5),(28.816,.395),
                         (34.718,.355),(35.12,.502),(35.355,.502)]
            turn(a,u,2.434,profile,detail)
            if fine:
                for k in range(8):
                    t=k*turns/8
                    g.rod(xyz(a,u+.318*cos(t),2.434+.318*sin(t),34.896),
                          xyz(a,u+.439*cos(t),2.434+.439*sin(t),35.251),.049,5)
        block(diag,0,2.028,35.334,35.49,2.262,3.466)
        block(diag,0,1.931,35.456,35.961,2.275,3.397)
        block(diag,0,2.107,35.937,36.215,2.424,3.488)
        block(diag,0,2.229,36.191,36.396,2.459,3.606)
        block(diag,0,2.328,36.372,36.546,2.565,3.726)
        if fine:
            for k in range(-4,5):
                block(a,.255*k,.146,35.819,36.008,2.72,2.98)
                block(diag,.225*k,.124,35.84,36.025,3.362,3.539)
            block(diag,0,2.177,36.099,36.177,2.281,3.569)

    g.group('Tower • Cornice and dome')
    section([(35.812,2.788),(35.971,2.788),(36.037,2.96),(36.178,2.96),
             (36.336,3.136),(36.437,3.136),(36.437,3.227),(36.546,3.227)])
    if fine:
        course(35.895,35.959,2.886)
        course(36.141,36.205,3.057)
        course(36.329,36.387,3.185)
    # All meridians share the line at x=0 even with different facets.
    shell_n=40 if fine else 8
    dome=[(36.532+3.557*sin(i*pi/24),2.861*cos(i*pi/24)) for i in range(11)]
    section(dome,shell_n)
    if fine:
        for z,r in dome[1:8:2]:
            course(z-.023,z+.013,r+.021,r+.006,shell_n)
    for k in range(4):
        a=pi/4+k*pi/2
        for s in (-1,1):
            block(a,s*.456,.543,36.516,36.666,2.814,3.154)

    g.group('Tower • Lantern')
    section([(39.868,.781),(39.966,.911),(40.107,.911),(40.185,.789)])
    for i in range(8):
        a=i*pi/4
        # Slim, deeply set slits in the lantern drum.
        block(a,0,.581,40.151,42.012,.23,.469)
        block(a+pi/8,0,.404 if fine else .455,40.151,42.012,.365,.773)
        block(a,0,.569,41.805,42.012,.348,.763)
        arches=6 if fine else 2
        for j in range(arches):
            p,q=pi*j/arches,pi*(j+1)/arches
            x0,x1=.124*cos(p),.124*cos(q)
            relief(a,.412,.762,[(x1,41.654+.124*sin(q)),(x0,41.654+.124*sin(p)),
                                 (x0,41.815),(x1,41.815)])
        if fine:
            block(a+pi/8,0,.408,41.812,42.04,.419,.817)
            block(a+pi/8,0,.395,40.175,40.334,.419,.805)
    section([(41.949,.781),(42.04,.947),(42.195,.947),(42.295,.797),
             (42.565,.544),(42.923,.355),(43.286,.247),(43.721,.197),
             (43.851,.175),(43.87,.027),(44.18,.018)])

    # Heights in metres from the base of the front stairs. The 2025 OPP
    # LiDAR bands constrain ledges and necks. Intermediate joins are fitted.
    # Shift the dial as a rigid element so its circular face remains round.
    anchors=[(17.35,17.35),(21.65,21.70),(22.67,22.84),
             (25.10,25.715),(27.205,27.82),(28.407,29.022),
             (35.334,36.318),(36.546,37.53),(39.868,41.09),
             (42.195,43.99),(43.851,45.24),(43.87,45.26),(44.18,46.04)]
    def elevation(z):
        for (x,y),(a,b) in zip(anchors,anchors[1:]):
            if z<=a:return y+(z-x)*(b-y)/(a-x)
        return z+1.86
    for name,(points,faces) in g.groups.items():
        if name.startswith('Tower •'):
            points[:]=[(x,y,elevation(z))for x,y,z in points]
