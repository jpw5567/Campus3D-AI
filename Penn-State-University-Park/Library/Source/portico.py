"""Old Main, University Park. Stonework above the porch deck, metres.

The ten Corinthian columns follow the Penn State library's historical guide
https://digital.libraries.psu.edu/digital/api/collection/digitalbks2/id/18353/download#page=18
and the dates and portico details follow the leadership page and Schreyer
Honors College entrance photograph (https://www.psu.edu/about/leadership
and https://www.shc.psu.edu/img/feature/old_main_close.jpg).
Dimensions use the local oldmain.js model. Profiles, relief and soffit are
interpretations. The large central dedication uses a simple relief outline.
"""
from math import cos, sin, pi, hypot


def _turned(g, x, y, steps, profile):
    """Solid turned moulding, with shared rims and no interior end caps."""
    v, f = [], []
    for j, (h, radius) in enumerate(profile):
        for i in range(steps):
            a = (i + .5) * 2*pi / steps
            v.append((x + radius*cos(a), y + radius*sin(a), h))
            if j:
                k = (j-1)*steps
                p, q = k+i, k+(i+1)%steps
                f.append((p, q, q+steps, p+steps))
    f.append(tuple(reversed(range(steps))))
    f.append(tuple(range(len(v)-steps, len(v))))
    g.mesh(v, f)


def _leaf(g, x, y, angle, width, profile):
    """A fold down each acanthus leaf catches the low light at the capital."""
    verts, faces = [], []
    cs, sn = cos(angle), sin(angle)
    for j, (z, r, spread, fold) in enumerate(profile):
        for u in (-1, 0, 1):
            a, b = r + (0 if u else fold), u*width*spread
            verts.append((x + a*cs-b*sn, y + a*sn+b*cs, z))
        if j:
            k = 3*j-3
            for i in (k, k+1):
                faces.append((i,i+1,i+4,i+3))
            faces.append((k,k+3,k+5,k+2))
    faces.extend([(0,1,2), (len(verts)-1,len(verts)-2,len(verts)-3)])
    g.mesh(verts, faces)


def _flared_bell(g,x,y):
    """Tall scalloped water leaves above the low acanthus band.

    The Ames column closeups and WJE's drone view show a flared upper
    course rather than large corner scrolls. The flute count is estimated.
    """
    n=24
    # Shared circular rims. Vary the height of the crown with each flute.
    rows=[(13.32,.579,.006,0),(13.53,.604,.016,0),
          (13.79,.642,.024,0),(13.924,.698,.029,.012),
          (14.004,.759,.033,.035),(14.018,.788,.018,.070),
          (14.034,.751,0,.063)]
    verts=[];faces=[]
    for j,(z,r,rib,rise) in enumerate(rows):
        for i in range(4*n):
            a=i*pi/(2*n)
            q=(0,.74,1,.74)[i%4]
            rad=r+q*rib
            verts.append((x+rad*cos(a),y+rad*sin(a),z+rise*q))
            if j:
                k=(j-1)*n*4
                a=k+i;b=k+(i+1)%(4*n)
                faces.append((a,b,b+4*n,a+4*n))
    g.mesh(verts,faces)


def _column(g, x, y, detailed):
    if detailed:
        g.box(x,y,2.54,1.68,1.68,.28,.022)
        # Attic base, taper with a very slight entasis, neck and bell.
        _turned(g,x,y,40,[
            (2.674,.786),(2.70,.809),(2.75,.834),(2.79,.83),
            (2.843,.772),(2.86,.73),(2.9,.702),(2.938,.711),
            (2.95,.754),(2.994,.773),(3.028,.747),(3.044,.712),
            (3.106,.688),(3.19,.669),(6.95,.65),(10.45,.605),
            (12.878,.554),(12.917,.593),(12.967,.603),(12.994,.568),
            (13.19,.57),(13.58,.592),(13.83,.626),(13.996,.694),
            (14.024,.748),(14.093,.754),(14.126,.735)])
        _flared_bell(g,x,y)
        # Compact curled leaves below the much taller fluted section.
        for i in range(8):
            a = i*pi/4
            _leaf(g,x,y,a,.214,[(13.005,.54,.34,.061),
                (13.259,.584,.91,.078),(13.44,.644,1,.082),
                (13.466,.736,.42,.04),(13.394,.762,.16,.015)])
            _leaf(g,x,y,a+pi/8,.177,[(13.048,.549,.24,.032),
                (13.26,.574,.66,.081),(13.36,.61,1,.049),
                (13.399,.678,.57,.027),(13.354,.713,.17,.013)])
        g.box(x,y,14.128,1.616,1.616,.102,.021)
        g.box(x,y,14.227,1.765,1.765,.148,.026)
    else:
        g.box(x,y,2.614,1.956,1.956,.428,.089)
        _turned(g,x,y,10,[(2.82,.862),(2.894,.958),(3.089,.939),
            (3.211,.81),(3.319,.766),(11.89,.644),(12.651,.625),
            (12.7,.725),(12.904,.725),(12.976,.629),(13.371,.68),
            (13.807,.952),(13.964,.955)])
        for i in range(8):
            _leaf(g,x,y,pi*i/4,.293,[(12.945,.592,.21,.118),
                (13.55,.799,.9,.18),(13.712,.97,.6,.09),
                (13.631,1.031,.17,.039)])
        g.box(x,y,14.08,2.002,2.002,.442,.094)


def _name(g, detailed):
    # A common space at x=0 allows either half to be rendered on its own.
    # Cross-sections of the curved glyphs have continuous open counters.
    y0, y1, z = 22.096, 22.237, 14.916
    thick = .098 if detailed else .131
    def face(points):
        g.extrude([(x,h+z) for x,h in points],y0,y1)
    def rect(x,h,w,t):
        face([(x-w/2,h-t/2),(x+w/2,h-t/2),(x+w/2,h+t/2),(x-w/2,h+t/2)])
    def serif(x,base=True):
        if detailed:
            rect(x, -.274 if base else .274,.208,.05)
    def bowl(x,d):
        n = 20 if detailed else 10
        def curve(r):
            rx, rz = .294-r, .303-r
            if not d:
                return [(x+rx*cos(2*pi*i/n),rz*sin(2*pi*i/n)) for i in range(n)]
            return [(x-rx,-rz)] + [(x+.022+(rx-.022)*cos(pi*i/n),
                rz*sin(pi*i/n)) for i in range(-n//2,n//2+1)] + [(x-rx,rz)]
        out, ins = curve(0), curve(thick)
        for i in range(len(ins)):
            face([out[i-1],out[i],ins[i],ins[i-1]])
    bowl(-2.395,False)
    x=-1.811
    rect(x,0,thick,.6)
    serif(x,False)
    rect(x+.193,-.251,.448,.098)
    if detailed:
        face([(x+.313,-.223),(x+.411,-.223),(x+.411,-.122),(x+.39,-.122)])
    bowl(-.831,True)
    # M
    x=.551
    for side in (-1,1):
        leg=x+side*.269
        rect(leg,0,thick,.60)
        serif(leg)
        serif(leg,False)
        q=[(x,-.18),(x+side*(.269+.5*thick),.3),
           (x+side*(.269-.53*thick),.3),(x,.049)]
        face(q if side==1 else q[::-1])
    # A
    x=1.395
    for side in (-1,1):
        foot=x+side*.241
        q=[(x,.213),(foot-side*thick*.54,-.30),
           (foot+side*thick*.58,-.30),(x+side*.039,.30),(x,.30)]
        face(q if side==1 else q[::-1])
        serif(foot)
    rect(x,-.085,.295,.077)
    # I and N
    rect(2.04,0,thick,.60)
    for h in (-.26,.26):
        rect(2.04,h,.286,.08)
    x=2.646
    for leg in (x-.22,x+.22):
        rect(leg,0,thick,.60)
        serif(leg)
        serif(leg,False)
    face([(x-.252,.3),(x+.22-thick*.51,-.3),
          (x+.252,-.3),(x-.22+thick*.51,.3)])


def _dates(g, detailed):
    # Thin path lettering in the two smaller fields, in metres.
    letters={
        'B':['00065665645303','5362615000'],
        'U':['060110506166'],'I':['3630','1656','1050'],
        'L':['060060'],'T':['0666','3630'],'E':['66060060','0353'],
        'R':['00065665645303','3360'],
        '1':['153630','1050'],'2':['0516566564010060'],
        '3':['065665644353625000'],'5':['66060353625000'],
        '7':['066620'],'8':['135364655616050413021050626353'],
        '6':['66160501105061625303'],'9':['00506165561605041363'],
        '0':['105061655616050110'],'-':['0363']}
    letters.update({'A':['003660','1353'],'N':['00066066'],'D':['00064665516000'],
                    'O':['105061655616050110'],'P':['00065665645303'],
                    'M':['0006336660'],'C':['65160501105061']})
    letters.update({'S':['66160504135362615000'],'V':['063066'],
                    'F':['000666','0353'],'H':['0006','0363','6066'],
                    'Y':['063366','3330'],'G':['661605011050616333'],
                    'K':['0006','660360'],'W':['0610335066']})
    def line(string,center,h,scale,tablet=False):
        for j,ch in enumerate(string):
            x=center+(j-(len(string)-1)/2)*scale*.988
            for path in letters.get(ch,[]):
                pts=[(x+(int(u)-3)*scale*.113, h+(int(v)-3)*scale/6)
                    for u,v in zip(path[::2],path[1::2])]
                for (ax,ah),(bx,bh) in zip(pts,pts[1:]):
                    ux,uz=bx-ax,bh-ah
                    s=((.0096 if detailed else .014) if tablet else (.0127 if detailed else .0161))/hypot(ux,uz)
                    a,b=ux*s,uz*s
                    g.extrude([(ax-a+b,ah-b-a),(bx+a+b,bh+b-a),
                               (bx+a-b,bh+b+a),(ax-a-b,ah-b+a)],22.02,22.092 if tablet else 22.102)
    for side,heading,years in [(-1,'BUILT','1857-1863'),(1,'REBUILT','1929-1930')]:
        line(heading,side*6.917,15.076,.218)
        line(years,side*6.917,14.759,.246)
    # The tablet is rendered as architectural lettering rather than
    # a pasted photograph. Line breaks are adapted to the available stone.
    line("TO PROMOTE LIBERAL AND PRACTICAL EDUCATION",0,17.704,.245,True)
    line("IN THE SEVERAL PURSUITS AND PROFESSIONS OF LIFE",0,17.345,.237,True)
    line("AND THE FAITH OF THE STATE IS HEREBY PLEDGED TO CARRY THE SAME INTO EFFECT",0,17.001,.198,True)


def build(g,detailed=True):
    g.group('Portico • Columns')
    axes=[(i-3.5)*2.98 for i in range(8)]
    for x in axes:
        _column(g,x,21.03,detailed)
    for x in (axes[0],axes[-1]):
        _column(g,x,17.7,detailed)

    g.group('Portico • Soffit')
    # Full bearings over both ranks and a shallow recess in each bay.
    for y in (16.88,21.03):
        g.box(0,y,14.378,23.112,1.83,.16,.019)
    for x in axes:
        g.box(x,18.921,14.384,.337 if detailed else .483,2.445,.16,.022)
    if detailed:
        for x in axes:
            g.box(x,18.954,14.445,.469,2.494,.084,.015)
        for y in (17.84,20.072):
            g.box(0,y,14.436,23.034,.151,.102,.014)
    g.group('Portico • Entablature')
    # Wide courses run all the way across the split. Keep the same profile
    # through x = 0, including the underside exposed from the steps.
    for w,d,bottom,top,bevel in [
            (23.54,6.12,14.439,14.522,.018),
            (23.35,6.03,14.512,15.321,.012),
            (23.57,6.183,15.31,15.419,.017),
            (23.644,6.222,15.407,15.64,.013),
            (24.112,6.56,15.621,15.797,.018),
            (24.307,6.696,15.792,15.892,.022),
            (24.446,6.74,15.879,16.092,.037),
            (23.72,6.35,16.081,16.364,.032),
            (23.111,5.96,16.349,18.302,.022),
            (23.37,6.195,18.286,18.472,.023),
            (23.391,6.251,18.461,18.58,.017)]:
        g.box(0,19.005,(bottom+top)/2,w,d,top-bottom,bevel)
    # Centre the continuous dentil rhythm on an open interval.
    n=34 if detailed else 21
    for s in (-1,1):
        for i in range(n):
            g.box(s*(i+.5)*11.813/n,22.181,15.519,
                  .189 if detailed else .327,.221,.227)
        for i in range(9 if detailed else 6):
            g.box(s*11.87,22.102-(i+.5)*(6.2/(9 if detailed else 6)),15.519,
                  .213,.352 if detailed else .578,.227)
    g.group('Portico • Inscription')
    g.box(0,22.057,14.917,6.768,.105,.756,.016)
    _name(g,detailed)
    _dates(g,detailed)
    g.group('Portico • Upper tablet and bosses')
    g.box(0,21.99,17.336,16.166,.101,1.435,.032)
    for s in (-1,1):
        x=s*9.541
        n=24 if detailed else 10
        for radius,y1,y2 in [(.596,21.955,22.062),(.506,22.05,22.094),
                              (.425,22.089,22.151)]:
            g.rod((x,y1,17.34),(x,y2,17.34),radius,n)
        if detailed:
            # Small leaf pairs read as the twin wreaths on the upper tablet.
            for i in range(24):
                t=2*pi*(i+.5)/24
                if abs(cos(t))<.24 and sin(t)>0:continue
                for r,sign in ((.432,-1),(.509,1)):
                    way=1 if cos(t)>0 else -1
                    def pt(dt,dr,y):
                        a=t+way*dt
                        return (x+(r+dr)*cos(a),y,17.34+(r+dr)*sin(a))
                    g.mesh([pt(-.143,-sign*.038,22.106),pt(.025,-.047,22.103),
                            pt(.166,sign*.049,22.12),pt(.02,.052,22.103),pt(.01,.003,22.185)],
                           [tuple(reversed(face)) if way>0 else face for face in
                            ((0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0))])
        for x1 in (3.943,9.915):
            g.rod((s*x1,22.008,14.92),(s*x1,22.103,14.92),.238,n)
            g.rod((s*x1,22.098,14.92),(s*x1,22.142,14.92),.158,n)
        g.box(7.949*s,22.053,17.336,.084,.082,1.318,.012)
    for z in (16.699,17.973):
        g.box(0,22.053,z,15.856,.082,.086,.012)
