"""Old Main lobby ornaments. All positions in metres, in (x,z,y) order.

Models interpreted from the Penn State photographs north.jpg, pugh.jpg
and chandelier.jpg collected in OldMainInterior, and the university's
Atherton Award photograph. No image data is embedded here. Both portraits
are small sculptural studies. The profiles, hardware and chain lengths are
estimates, including parts hidden in the front views.
"""
from math import cos, sin, pi, exp, sqrt, radians

BRASS = 'a37335'
DARK = '664322'
EDGE = 'd9a957'
IRON = '382a24'


def _face(g, points, mat):
    # Curved profiles here are wound in (x,y,z) order. Model.face expects
    # object-space (x,z,y) winding before the exporter's reversal.
    g.face(points[::-1],mat)


def _join(g, a, b, mat):
    """Connect corresponding loops. Both wind from +z towards +x."""
    for j in range(len(a)):
        _face(g,[a[j-1], a[j], b[j], b[j-1]], mat)


def _turn(g, x, z, y, rings, n=12, close=True):
    """Turned parts. Stations (elevation, radius, finish on the band below)."""
    last = None
    for h, r, mat in rings:
        ring = [(x+r*sin(i*2*pi/n), z+r*cos(i*2*pi/n), y+h) for i in range(n)]
        if last is not None:
            _join(g, last, ring, mat)
        elif close:
            _face(g,ring[::-1], mat)
        last = ring
    if close:
        _face(g,last, mat)


def _wire(g, path, radius, mat, n=5):
    """Continuous, mitered tube. Curves must be planar or gently twisting."""
    def unit(v):
        d = sqrt(sum(e*e for e in v))
        return tuple(e/d for e in v)
    def cross(a,b):
        ax,az,ay=a
        bx,bz,by=b
        return ay*bz-az*by, ax*by-ay*bx, az*bx-ax*bz
    loop, normal = None, None
    for i, p in enumerate(path):
        f = path[min(len(path)-1, i+1)]
        b = path[max(0,i-1)]
        tangent = unit(tuple(t-a for t,a in zip(f,b)))
        if normal is None:
            normal = (1,0,0) if abs(tangent[0]) < .8 else (0,1,0)
        bi = unit(cross(tangent,normal))
        normal = cross(bi,tangent)
        ring = [tuple(v+radius*(a*cos(j*2*pi/n)+b*sin(j*2*pi/n))
                      for v,a,b in zip(p,normal,bi)) for j in range(n)]
        if loop is not None:
            _join(g,loop,ring,mat)
        loop=ring


def bust(g,x,z,y,side):
    """Pugh on the viewer's left, Atherton on the right. Local +z faces the doors."""
    pugh = side < 0
    # Solid, plain granite plinth with narrow bevels. Lettering sits on the stone.
    g.box(x,z,y+.707,.582,.582,1.414,'898078')
    g.box(x,z,y+1.419,.572,.572,.012,'b2a797')
    g.box(x,z,y+1.428,.558,.558,.008,'a79c90')
    g.label(x,z+.293,y+1.278,.264 if pugh else .474,.073,
            'PUGH' if pugh else 'ATHERTON','322c29')
    y += 1.432
    patina, bronze, rim, shadow, hair, recess = (
        ('5a6250','505546','71715b','3c4338','414739','292f26') if pugh else
        ('514739','463f35','655a45','352e27','332d28','24201e'))
    # Portrait stations below in millimetres, relative to the granite. Model a
    # single cast surface even across eyelids and lips so vertex normals can
    # be shared across those transitions.
    # Modeled after Allen Harris's 1962 Pugh (PA430030) and 1963 Atherton
    # (PA430023). Smithsonian National Portrait Gallery approximate bust
    # heights, widths, depths are .565/.455/.300 and .530/.435/.295 m.
    # https://npg.si.edu/object/npg_PA430030
    # https://npg.si.edu/object/npg_PA430023
    # Keep the granite monument outside the portrait's measured bounds.
    scale_x,scale_y,scale_z=(.986,.79017,.8502) if pugh else (.9325,.78921,.82586)
    c,s=cos(.119*side),sin(.119*side)
    def point(u,v,h):
        return x+.001*scale_x*(c*u+s*v),z+.001*scale_z*(c*v-s*u),y+.001*scale_y*h
    def smooth(t):
        t=min(1,max(0,t))
        return t*t*(3-2*t)
    def ridge(t):
        return exp(-t*t) if abs(t)<3.3 else 0.

    # Tall, narrow neck, asymmetric folded collar and the short diagonal cut
    # at the base of the shoulders, with the front point below the shoulder.
    _turn(g,x,z,y,[(0,.068,shadow),(.012,.068,bronze),(.022,.057,shadow)],16)
    torso = [(17,55,50,-2,0),(30,78,63,-2,3),(90,161,104,-6,43),
             (164,227,126,-11,83),(171,234,129,-13,84),
             (178,232,130,-14,84),(191,199,129,-14,79),
             (198,166,122,-16,76),(201,163,118,-17,72),
             (206,159,117,-18,70),(210,143,110,-20,64),
             (216,132,102,-22,52),(222,119,95,-23,39),
             (234,110,93,-25,32),(251,91,81,-26,24),
             (280,81,79,-29,11),(312,76,77,-32,0),
             (358,75,79,-32,0),(407,87,85,-30,0),(460,84,85,-22,0)]
    last=None
    for j,(h,w,d,shift,section_dip) in enumerate(torso):
        cur=[]
        for i in range(38):
            a=2*pi*i/38
            u,v=sin(a),cos(a)
            dip=section_dip
            drop=max(0,v)**2.15
            if v>0 and pugh:
                # The dark robe of Pugh's portrait has a sharp V below
                # the throat, rising nearly to the trapezius at each side.
                drop=(1-abs(u)) if j<=11 else (1-abs(u))**1.15
                if 2<=j<=12:dip+= [0,0,2,21,21,21,23,26,26,25,21,15,8][j]
            if not pugh and 4<=j<=11:
                drop+=.08*ridge((u+.34)/.25)*max(v,0)
            # Feather the robe around the shoulders and draw tendons from the
            # jaw into the clavicle without a cylindrical joint in the neck.
            fold=0
            if j>11:
                fold=(6*ridge((abs(u)-.51-.0026*(h-272))/.15)
                     +5*ridge((h-283)/27)*ridge(u/.16))*max(v,0)
                if pugh:fold+=7*ridge((h-292)/76)
            elif j>3:
                fold=sin(10*a+j*.17)*3.0
                if pugh and j in (7,8):fold+=6.0*max(0,v)
            k=h-dip*(drop+.19*max(0,-v)**2)-.034*w*u
            cur.append(point((w+fold)*u,shift+(d+fold)*v,k))
        if last is None:_face(g,cur[::-1],shadow)
        else:
            mat=shadow if j<6 or j==9 else bronze if j<=11 else patina
            if pugh:
                mat=shadow if j<=7 or j==9 else bronze if j==8 or j==10 else patina
            _join(g,last,cur,mat)
        last=cur
    _face(g,last,bronze)

    # Shape of the chin and beard, then height, half-width, front and back
    # of skull in profile. The angular sampling is finest near the nose.
    lower=([ (286,23,128,82),(290,49,147,51),(295,63,157,31),
             (303,74,165,-3),(313,83,170,-35),(323,90,171,-63),
             (332,97,168,-72),(343,104,160,-82),(352,108,151,-94),
             (363,111,145,-101),(372,113,138,-107),(380,114,133,-112),
             (388,115,130,-116),(395,116,131,-119)] if pugh else
           [ (203,21,127,90),(211,46,145,42),(228,70,161,-11),
             (249,89,171,-57),(271,99,174,-72),(293,106,175,-86),
             (314,112,173,-98),(332,117,169,-105),(351,120,163,-111),
             (370,119,156,-116),(387,119,149,-119),(395,119,143,-121)])
    levels = lower+[
        (400,117,132,-121),(404,118,132,-122),(408,118.6,132,-124),
        (412,119,132,-126),(415,119.4,132,-127),(418,120,132,-128),
        (422,121,132,-130),(426,122,132,-132),(431,123,132,-134),
        (437,124,132,-137),(442,125,132,-139),(446,126,132,-141),
        (450,127,132,-143),(454,128,132,-145),(458,129,132,-147),
        (462,130,132,-149),(466,131,132,-151),(471,132,132,-153),
        (476,133,132,-155),(482,134,132,-157),(489,135,132,-159),
        (494,136,132,-160),(499,136.7,132,-161),(503,137,132,-162),
        (506,137.2,132,-162.6),(509,137.3,132,-163),(512,137.4,132,-163.5),
        (515,137.5,132,-164),(518,137.6,132,-164.4),(521,137.7,132,-165),
        (525,138,132,-165.4),(529,138,133,-166),(534,138,134,-166.5),
        (540,138,135,-167),(546,138,136,-167.3),(554,138,136,-167.6),
        (562,138,136,-168),(574,137,135,-168),(585,136,134,-167),
        (598,134,131,-165),(610,132,127,-162),(622,129,122,-157),
        (636,123,116,-150),(650,114,107,-141),(663,103,98,-130),
        (675,89,85,-116),(686,73,69,-97),(694,53,49,-77),
        (699,31,28,-57),(701,10,-4,-24)]
    if pugh:
        refined=[]
        for j,q in enumerate(levels):
            if q[0]>=585:
                refined.append(tuple((t+r)*.5 for t,r in zip(q,levels[j-1])))
            refined.append(q)
        levels=refined
    positive=[2.1,4.2,6.3,8.4,10.5,12.6,14.7,16.8,18.9,21,23.1,25.2,27.4,29.7,
              32.1,35,38.2,42,46.5,52,59,66,74,83,92,103,115,128,141,154,167]
    angles=[radians(t) for t in [-180]+[-i for i in positive[::-1]]+[0]+positive]
    def surface(level,t):
        h,w,front,back=level
        A=abs(t)
        C,S=cos(t),sin(t)
        if not pugh:
            w*=1.04
            if h<452:w+=5*smooth((452-h)/63)
            if 395<h<452:front+=9*smooth((452-h)/38)
            front+=4*ridge((h-620)/90)
        u=w*S
        X=abs(u)
        v=(front+back)*.5+(front-back)*C*.5
        k=h
        # Jaw rolls upward below the ears. The eyes align with the top of
        # each ear and the cheekbone rounds into the lower lid.
        if h<490:
            k+=(28 if pugh else 43)*ridge((h-351)/75)*(1-C)*.5
        if C>0:
            def hill(x0,h0,wx,wh):
                return ridge((X-x0)/wx)*ridge((h-h0)/wh)
            # Orbital cavity and the sloping superciliary ridge.
            dx=(X-51)/26
            dy=h-511-1.6*dx
            eye=0
            if 463<h<565:
                v-=20*hill(53,513,32,22)+5*hill(31,523,10,13)
                v+=11.7*hill(49,541-4.9*dx,36,13)+5*hill(23,539,16,18)
                v-=4*hill(35,527,17,3)
                if abs(dx)<1.45:
                    # Lens, tucked under the brow. The aperture narrows to
                    # a point at each canthus. A tiny inset represents bronze
                    # irises, not white eyeballs or individual lines.
                    r=max(.04,1-dx*dx)
                    opening=smooth(1.38-abs(dx))
                    eye=(dy<8.8*r and dy>-7.5*r and abs(dx)<1.)
                    v+=opening*(15*ridge(dy/12)
                       +6.7*ridge((dy-8*r)/4.6)
                       +4.0*ridge((dy+6.5*r)/4.)
                       -2.8*ridge((dy-14*r)/3.5))
                    v-=5.9*hill(51,511,7.,7.2)
                    k+=opening*2.4*r*ridge(dy/11)
            # Bridge and nasal tip, wings and cut-in nostrils.
            v+= ( (11+20*smooth((539-h)/75))*smooth((h-439)/27)
                  *smooth((562-h)/34)*ridge(X/(14+3*ridge((h-461)/12)))
                  +15*hill(0,461,15,11)+15*hill(22,457,10.5,8.5)
                  -5*hill(18,451,5,3.2)-3*hill(31,454,5,9))
            # Cheek, temple, hollow below the zygomatic arch, nasolabial fold.
            v+=12*hill(70,485,38,24)+4*hill(57,494,28,6)
            v-=3.1*hill(86,439,25,35)+7*hill(101,554,28,32)
            if pugh:
                v+=4*hill(75,447,45,23)+5*hill(0,450,12,8)
                v-=8*hill(0,320,82,51)
            v-=4.3*hill(34+(453-h)*.43,433,5,27)
            # Philtrum, cupid's bow and rounded lower lip.
            v+=3.6*hill(9,434,6,11)
            lip=h-414+2.7*(X/39)**2
            v+=ridge(X/35)*(11*ridge((lip-5-2*ridge((X-10)/6))/6)
                          +10*ridge((lip+7)/6.5)-6*ridge(lip/2.2))
            v-=3.5*hill(39,411,6,4)+4*hill(12,397,30,6)
            if not pugh:
                # Full moustache and curled ends merge into the older beard.
                v+= 19*hill(28,438-.27*X,27,12)+10*hill(54,415,10,20)
                v+=7*hill(15,416,56,36)
        else:eye=False

        # Raised bronze locks belong to the surface. No floating linework.
        # Pugh's swept hair is parted above the brow. Atherton has a bare crown.
        scalp= (628-117*smooth((A-.16)/1.59)-73*smooth((A-1.83)/1.25)
                +9*sin(4.7*t)+5*sin(9*t))
        hairline=smooth((h-scalp+5)/15)
        if not pugh:hairline*=smooth((A-1.0)/.62)*smooth((628-h)/43)
        # Striations follow the part down over the temples, with a
        # narrow incised groove between the broader swept-back locks.
        phase= .272*(h-631+51*A**1.27)+1.45*sin(5.1*t+h*.029)
        if pugh:phase+=1.7*sin(7*t-.013*h)+.53*cos(13*t+.076*h)
        crest=sin(phase)+.34*sin(phase*2)
        tuft=hairline*(8.5+(1-.77*smooth((A-1.22)/1.4))*(3*crest+1.8*sin(phase*.58)
                    +1.2*sin(phase*1.47)-3*ridge((t-.12)/.138)))
        tuft*=smooth((702-h)/33)
        u+=tuft*S
        v+=tuft*C
        k+=hairline*(14 if pugh else 6)*smooth((h-540)/140)
        if pugh:
            v+=1.6*hairline*sin(t*17.6+.053*h)
            u+=1.95*hairline*sin(t*11.3+.071*h)*sin(t*7.1-.021*h)
            # Sweep the crown away from the brow, including the temple in profile.
            crown=smooth((h-537)/161)
            u*=1-.066*crown
            v-=(front+14)*crown*.108*max(C,0)
            k-=14*ridge((h-633)/46)*smooth((702-h)/50)
            k+=hairline*ridge((h-667)/35)*(5.5*sin(2*t)+3*crest)*smooth((701-h)/14)
            k+=ridge((h-648)/24)*4.6*cos(4*t)*hairline
        beard_start=(382 if pugh else 402)+53*smooth((A-.29)/.90)+43*ridge((A-1.38)/.21)
        beard=smooth((beard_start-h+4)/12)*smooth((1.82-A)/.45)
        if not pugh:beard=max(beard,smooth((h-397)/10)*smooth((445-h-12*smooth(A/.5))/6)*smooth((.63-A)/.21))
        phase=t*31+1.2*sin(t*6+h*.063)+h*.016
        relief=beard*(3.5+1.9*sin(phase)+1.35*sin(phase*1.74)+2.1*sin(t*11+h*.027))
        u+=relief*S
        v+=relief*C
        k+=beard*(2*sin(phase*.51)+sin(phase*1.3))
        # Subtle planar asymmetry, especially at the cheeks and lips.
        k+=1.8*S*ridge((h-440)/87)+.4*sin(t*7+2.3)*ridge((h-511)/60)
        v+=.53*sin(h*.31+t*7)*sin(h*.143-t*15)
        if not pugh:k*=.958
        mat=patina

        if eye:
            mat=bronze
            if abs(dx)<.31 and abs(dy)<6:mat=recess
        if C>0 and 449<h<455 and 13<X<24:mat=bronze
        if C>0 and 410<h<417 and X<34:mat=bronze
        return point(u,v,k),mat
    old=None
    for j,row in enumerate(levels):
        samples=[surface(row,a) for a in angles]
        cur=[q[0] for q in samples]
        if old is None:_face(g,cur[::-1],bronze)
        else:
            for i,(b,mat) in enumerate(samples):
                _face(g,[old[i-1],old[i],b,cur[i-1]],mat)
        old=cur
    _face(g,old,bronze if pugh else patina)

    # Cup-shaped ears with a rolled helix around the depression.
    for sign in (-1,1):
        prev=None
        for r,projection in [(1,118),(.98,136),(.88,150),(.745,153),(.56,143),(.44,146),(.31,142),(.14,135)]:
            points=[]
            for j in range(18):
                t=sign*2*pi*j/18
                a=r*cos(t); b=r*sin(t)
                h=481+55*a+6*b
                u=projection+8*a-3*b+5*ridge((a+.22)/.15)*ridge((b-.4)/.23)
                v=-25+31*b*(1+.275*a)-12*a-3*ridge((a-.04)/.25)
                points.append(point(sign*(u+(0 if pugh else 6)),v,h if pugh else h*.958))
            if prev is not None:_join(g,prev,points,bronze if r<.5 else patina)
            prev=points
        _face(g,prev,bronze)


def _shade(g,x,z,y,r,h):
    """Flared, frosted cylinder seated on a brass saucer."""
    _turn(g,x,z,y,[
        (-.32*r,.64*r,DARK),(-.14*r,1.05*r,BRASS),(-.054*r,1.05*r,EDGE),
        (0,.59*r,BRASS),(.15*h,.80*r,'glow'),(.80*h,.885*r,'glow'),
        (h,r,'glow')],10)


def chandelier(g,x,z,top):
    """Central octagonal lantern with eight curved arms and opal uplights."""
    def axis(rings,n=16):
        _turn(g,x,z,top,rings,n)
    def point(t,r,h):
        return x+r*sin(t),z+r*cos(t),top+h
    axis([(-.115,.038,DARK),(-.067,.085,BRASS),(-.033,.138,EDGE),
          (-.013,.138,BRASS),(0,.145,DARK)])
    for k in range(5):
        path=[]
        for i in range(11):
            t=2*pi*i/10
            u=.027*cos(t)
            path.append((x+(u if k%2 else 0),z+(0 if k%2 else u),top-.152-.119*k+.069*sin(t)))
        _wire(g,path,.007,BRASS,5)
    axis([(-1.487,.04,BRASS),(-1.3,.026,EDGE),(-1.236,.041,BRASS),
          (-1.16,.025,BRASS),(-1.10,.061,EDGE),(-1.028,.038,BRASS),
          (-.99,.078,EDGE),(-.918,.062,BRASS),(-.826,.022,BRASS),
          (-.77,.07,EDGE),(-.721,.048,BRASS),(-.656,.018,DARK)],12)
    # Drum, rolled bands, shallow white diffuser and brass terminal.
    axis([(-2.800,.009,BRASS),(-2.764,.035,DARK),(-2.727,.039,EDGE),
          (-2.694,.019,BRASS),(-2.673,.074,EDGE),(-2.651,.077,BRASS),
          (-2.623,.117,BRASS),(-2.587,.23,'glow'),(-2.52,.353,'glow'),
          (-2.466,.397,'glow'),(-2.455,.444,DARK),(-2.435,.457,EDGE),
          (-2.41,.442,BRASS),(-2.375,.435,'glow'),(-2.35,.452,EDGE),
          (-2.333,.449,BRASS),(-2.304,.427,BRASS),(-1.493,.427,'glow'),
          (-1.474,.450,DARK),(-1.448,.457,EDGE),(-1.410,.428,BRASS),
          (-1.376,.434,'glow'),(-1.360,.446,EDGE),(-1.34,.421,BRASS),
          (-1.332,.37,BRASS)],24)
    for i in range(8):
        a=2*pi*(i+.5)/8
        def rib(path,r,mat):
            _wire(g,[point(a,rad,h) for rad,h in path],r,mat)
        rib([(.018,-.88),(.095,-.81),(.15,-.794),(.199,-.825),(.218,-.884),
             (.231,-1.165),(.243,-1.234),(.284,-1.295),(.374,-1.34)],.011,BRASS)
        rib([(.069,-2.65),(.216,-2.624),(.279,-2.599),(.34,-2.55),(.389,-2.46)],.011,BRASS)
        rib([(.421,-2.4),(.431,-1.38)],.012,DARK)
        rib([(.422,-2.354),(.498,-2.292),(.534,-2.229),(.566,-2.16),(.604,-2.116),
             (.646,-2.105),(.692,-2.123),(.721,-2.177),(.745,-2.264),(.771,-2.329),
             (.815,-2.367),(.852,-2.369),(.88,-2.353),(.9,-2.304),(.9,-2.254)],.012,BRASS)
        ox,oz,oy=point(a,.90,-2.245)
        _shade(g,ox,oz,oy,.102,.438)
        _turn(g,ox,oz,oy,[(-.063,.021,DARK),(-.05,.049,BRASS),(-.026,.056,BRASS)],8)
        # Small finials at the crown divide the drum panels.
        ox,oz,oy=point(a,.411,-1.34)
        _turn(g,ox,oz,oy,[(0,.019,BRASS),(.039,.014,BRASS),(.06,.024,EDGE),(.083,.005,BRASS)],7)


def torchiere(g,x,z,y):
    """One floor-level newel lamp, y at the top of the iron rail."""
    _turn(g,x,z,y,[(0,.038,IRON),(.058,.037,IRON),(.086,.026,IRON),
        (.112,.031,BRASS),(.129,.021,IRON),(.843,.019,IRON),
        (.861,.033,IRON),(.888,.027,BRASS),(.929,.055,IRON),
        (.944,.064,IRON),(.96,.064,BRASS),(1.004,.090,'glow'),
        (1.04,.103,'glow'),(1.293,.104,'glow'),(1.32,.110,'glow')],12)


def _lantern(g,x,z,y):
    _turn(g,x,z,y,[(-.168,.123,DARK),(-.157,.125,EDGE),
        (-.144,.119,BRASS),(-.139,.113,'glow'),(.139,.113,'glow'),
        (.144,.119,BRASS),(.155,.123,EDGE),(.168,.113,BRASS),
        (.215,.04,BRASS),(.244,.022,EDGE),(.272,.012,DARK)],12)
    for k in range(6):
        a=k*pi/3
        u=x+.114*sin(a);v=z+.114*cos(a)
        g.rod((u,v,y-.145),(u,v,y+.147),.006,BRASS,5)


def pendant(g,x,z,top,drop=1.3):
    """Small hanging lantern seen through the gallery and corridor openings."""
    assert drop>.31
    _turn(g,x,z,top,[(-.045,.019,DARK),(-.023,.047,BRASS),(0,.053,EDGE)],9)
    g.rod((x,z,top-drop+.257),(x,z,top-.04),.008,BRASS,6)
    _lantern(g,x,z,top-drop)


def sconce(g,x,z,y,angle=0):
    """Wall variant. The north photograph instead shows pendants in side bays."""
    u,v=sin(angle),cos(angle)
    g.box(x+u*.018,z+v*.018,y+.166,.111,.036,.24,BRASS,angle)
    _wire(g,[(x+u*t,z+v*t,y+h) for t,h in
             [(.024,.181),(.077,.221),(.157,.294),(.21,.295),(.235,.268)]],.011,BRASS,6)
    _lantern(g,x+u*.235,z+v*.235,y)
