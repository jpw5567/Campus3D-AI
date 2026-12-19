"""Old Main foyer supports. All dimensions are in metres, in foyer space.

The paired stair capitals in chandelier.jpg show a smooth shaft, torus,
upright veined leaves with rolled tips, a bead, egg-and-dart and square
abacus. columns.jpg shows this order continuing onto the flat pier faces.
The stepped pier corners and dark plinths are visible in entry.jpg and
north.jpg. None of these photos shows a belt on the pier at gallery height.
The rosettes sit on the separate entablature above. Dimensions and repeat
counts are estimates from these views, constrained by the existing plan.
"""
from math import sin, cos, pi


HONEY = "d7b476"
LEAF = "c4a36b"
LIGHT = "e9ca91"
TROUGH = "8e6e47"
VEIN = "a98554"


def _square(r, notch):
    """CCW plan of one pier, with a small return at each corner."""
    if not notch:
        return [(r,r),(-r,r),(-r,-r),(r,-r)]
    a = r-notch
    return [(a,r),(-a,r),(-a,a),(-r,a),(-r,-a),(-a,-a),
            (-a,-r),(a,-r),(a,-a),(r,-a),(r,a),(a,a)]


def _profile(g, x, z, stations, form, underside=False, top=False):
    """Connect profile rings once, avoiding stacked cylinders' hidden caps."""
    lower = None
    for h,r,mat in stations:
        upper = [(x+u,z+w,h) for u,w in form(r)]
        if lower is None:
            if underside:
                g.face(upper[::-1],mat)
        else:
            g.loft(lower,upper,mat,False)
        lower = upper
    if top:
        g.face(upper,mat)


def _carving(g, pt):
    """One relief unit. pt takes fractional panel width, projection, height.

    The shell behind this patch is continuous. Its contrasting tone is
    visible through the narrow recesses between leaves and behind the dart.
    """
    def face(material, *pts):
        # Front of the panel points outwards. Local U increases to the right.
        g.face([pt(*p) for p in reversed(pts)],material)

    # A central fold and two shoulders narrow into an overhanging lip.
    # Cross-sections are (height, half width, projection at side and midrib).
    rows = [(8.263,.44,-.002,.013), (8.443,.438,.003,.019),
            (8.488,.447,.009,.034), (8.473,.365,.032,.056),
            (8.486,.337,.049,.062), (8.509,.376,.033,.044)]
    prior = None
    for i,(h,w,d,r) in enumerate(rows):
        row = [(-w,d,h),(0,r,h-.008 if i in (3,4) else h),(w,d,h)]
        if prior:
            for side in (0,1):
                mat = (HONEY if side else LEAF) if i<3 else (
                    TROUGH if i==3 else LIGHT if i==4 else HONEY)
                face(mat,prior[side],prior[side+1],row[side+1],row[side])
        prior = row
    # Three low diagonal ridges and a slim upright vein. A split triangle
    # catches the grazing light without adding tiny separate cylinders.
    for side in (-1,1):
        for i in range(3):
            h = 8.292+.048*i
            v = .017+i*.0015
            a,b,c,d = ((side*.035,v,h), (side*.406,.005+i*.001,h+.043),
                       (side*.215,.018+i*.001,h+.033), (side*.035,v+.001,h+.018))
            if side<0:
                a,d=d,a
            face(VEIN,a,b,c)
            face(HONEY,c,b,d)
        a,b,c = (0,.020,8.284), (side*.025,.022,8.463), (0,.027,8.469)
        face(VEIN,*( (a,b,c) if side>0 else (a,c,b) ))

    # A raised seed with a darker incised rim. The high shoulder sits
    # beneath the abacus. The dart in the next gap closes the rhythm.
    egg = [(-.296,.062,8.646),(-.29,.045,8.607),(-.173,.028,8.568),
           (0.,.023,8.554),(.173,.028,8.568),(.29,.045,8.607),
           (.296,.062,8.646),(.216,.067,8.657),(-.216,.067,8.657)]
    # A second shoulder rounds the oval at grazing angles. Keep the relief
    # close to the swept backing. Pointed cones read as teeth from the floor.
    inner = [(-.205,.077,8.639),(-.196,.066,8.608),(-.106,.057,8.588),
             (0.,.053,8.583),(.106,.057,8.588),(.196,.066,8.608),
             (.205,.077,8.639),(.14,.077,8.649),(-.14,.077,8.649)]
    centre = (0.,.082,8.624)
    for i,p in enumerate(egg):
        face(LEAF,egg[i-1],p,inner[i],inner[i-1])
        face(HONEY,inner[i-1],inner[i],centre)
    for side in (-1,1):
        tail = (side*.50,.045,8.555)
        crest = (side*.50,.077,8.648)
        tip = (side*.354,.069,8.654)
        face(HONEY,*( (tail,crest,tip) if side>0 else (tail,tip,crest) ))


def _capital(g, x, z, square):
    # The round shaft ends at radius .326, the square pier at .435.
    # Distances below are offsets from this face, shared by all capitals.
    face = .435 if square else .326
    shape = (lambda r: _square(r,.055)) if square else _circle
    levels = [(8.189,0.,LEAF), (8.205,.010,LEAF), (8.22,.011,LIGHT),
              (8.222,.024,VEIN), (8.237,.034,HONEY), (8.253,.033,LIGHT),
              (8.267,.019,HONEY), (8.267,0.,VEIN), (8.5,.002,TROUGH),
              (8.513,.043,VEIN), (8.52,.051,HONEY), (8.536,.054,LIGHT),
              (8.547,.045,LEAF), (8.554,.020,TROUGH), (8.658,.066,VEIN)]
    _profile(g,x,z,[(h,face+d,m) for h,d,m in levels],shape)
    if square:
        # Six repeats across each visible pier face. Shaped corners meet
        # the moulding below the square pad above the carved band.
        for k in range(4):
            a = k*pi/2
            sn,cs = sin(a),cos(a)
            for j in range(6):
                def panel(u,d,h):
                    side = (j-2.5+u)*(.778+max(0.,h-8.55)*.72)/6
                    return x+side*cs+(face+d)*sn,z-side*sn+(face+d)*cs,h
                _carving(g,panel)
    else:
        for k in range(16):
            def panel(u,d,h):
                a = (k+u)*pi/8
                return x+(face+d)*sin(a),z+(face+d)*cos(a),h
            _carving(g,panel)
    # The bearing pad is 8.775 m at the underside of the cross beams.
    # On the square piers the pad is slightly wider than on the round ones.
    pad = .548 if square else .469
    _profile(g,x,z,[(8.654,pad,'cream'),(8.714,pad,'cream'),
                    (8.731,pad+.021,'trim'),(8.750,pad+.024,'cream'),
                    (8.755,pad+.038,LEAF),(8.777,pad+.038,'trim')],
             lambda r:_square(r,0.),True,True)


def _circle(r):
    return [(r*cos(i*pi/16),r*sin(i*pi/16)) for i in range(32)]


def _round(g, x, z):
    g.group('Round columns | '+('gallery' if z>0 else 'stair'))
    # Dark square foot and a rounded double moulding below the smooth
    # buff shaft. No grooves run down the shaft in the public hall views.
    g.box(x,z,.081,.98,.98,.162,'shadow')
    _profile(g,x,z,[(.161,.45,LEAF),(.179,.467,LEAF),(.206,.475,HONEY),
              (.227,.46,LIGHT),(.238,.43,HONEY),(.253,.418,LEAF),
              (.289,.411,LEAF),(.307,.43,HONEY),(.327,.443,HONEY),
              (.349,.438,LIGHT),(.362,.403,HONEY),(.382,.396,'marble'),
              (2.88,.388,'marble'),(5.32,.369,'marble'),(8.189,.326,'marble')],
             _circle)
    _capital(g,x,z,False)


def _pier(g, x, z):
    g.group('Square piers')
    _profile(g,x,z,[(0.,.51,'shadow'),(.174,.51,'shadow'),(.179,.497,'base'),
              (.182,.500,VEIN),(.198,.506,LEAF),(.226,.508,'cream'),
              (.248,.484,'trim'),(.257,.466,'cream'),(.282,.454,'cream'),
              (.322,.454,'plaster'),(.333,.472,'trim'),(.351,.485,'cream'),
              (.366,.479,'cream'),(.380,.444,'trim'),(.399,.435,'plaster'),
              (8.189,.435,'plaster')],lambda r:_square(r,.055))
    _capital(g,x,z,True)


def columns(g):
    """Foyer anchors and clear walking areas match the existing colliders."""
    for s in (-1,1):
        for f in (-1,1):
            _pier(g,s*4.48,f*4.52)
            _round(g,s*1.735,f*4.52)
            _round(g,s*4.48,f*1.735)
