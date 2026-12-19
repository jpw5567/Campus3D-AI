"""West gallery wing chair, estimated from the horse panel photograph.

The profile and floral repeat are studies, not a claimed product match.
Local u runs across the chair and v runs toward its front (+x in the hall).
"""
from math import sin, cos, pi
from foyer_seating import _place, FLOOR


def build(g, x, z):
    place = _place(x, z, pi/2)
    def p(u, v, h):
        return place(u, v, h + (4.34-FLOOR))
    wood, cloth, piping = '33211c', '49332a', '866644'
    def part(name):
        g.group('West gallery | Wingback | ' + name)

    # Rounded horizontal sections with independent rake, width and depth.
    def cushion(rows, seam=(), mat=cloth):
        last = None
        for j, (h, center, width, back, front, r) in enumerate(rows):
            ring = []
            for i, (a,b) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
                for k in range(4):
                    t = i*pi/2 + k*pi/6
                    ring.append(p(center + a*(width-r) + r*cos(t),
                                  (front-r if b==1 else back+r) + r*sin(t), h))
            if last:
                g.loft(last, ring, piping if j in seam else mat, False)
            else:
                g.face(ring[::-1], mat)
            last = ring
        g.face(last, mat)

    part('Walnut legs and stretchers')
    for u in [-.302,.302]:
        for v, rake in [(-.325,-.061),(.316,.008)]:
            leg = None
            for h,r,k in [(-.008,.018,1),(.024,.021,.92),(.18,.023,.21),(.31,.029,0)]:
                ring = [p(u+r*a,v+r*b+rake*k,h) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
                if leg: g.loft(leg,ring,wood,False)
                else: g.face(ring[::-1],wood)
                leg = ring
        g.box(*p(u,-.02,.109),.68,.029,.034,wood)
    for v in [-.352,.321]:
        g.box(*p(0,v,.109),.033,.604,.034,wood)
    g.box(*p(0,-.01,.26),.713,.65,.053,wood)

    part('Boxed seat and cushion')
    cushion([(.268,0,.325,-.376,.349,.042),(.284,0,.341,-.397,.370,.044),
             (.350,0,.341,-.397,.370,.044),(.361,0,.335,-.381,.356,.044)])
    cushion([(.351,0,.261,-.184,.377,.041),(.363,0,.273,-.194,.390,.045),
             (.368,0,.274,-.197,.391,.045),(.421,0,.274,-.197,.391,.045),
             (.426,0,.273,-.196,.39,.045),(.445,0,.261,-.18,.379,.039),
             (.458,0,.224,-.148,.346,.03)], (2,4), '52382c')
    part('Crowned back')
    cushion([(.276,0,.312,-.389,-.226,.042),(.393,0,.323,-.414,-.181,.042),
             (.496,0,.32,-.422,-.158,.05),(.57,0,.315,-.426,-.167,.048),
             (.992,0,.326,-.457,-.246,.05),(1.075,0,.317,-.468,-.262,.045),
             (1.116,0,.292,-.467,-.272,.043),(1.14,0,.221,-.461,-.282,.041),
             (1.155,0,.14,-.452,-.30,.037),(1.16,0,.056,-.43,-.326,.03)])

    part('Swept wings and rolled arms')
    for s in (-1,1):
        wing = [(.552,.285,.049,-.32,.052,.037),(.679,.292,.051,-.324,-.028,.045),
                (.798,.303,.051,-.348,-.092,.045),(.901,.318,.05,-.371,-.095,.042),
                (1.006,.337,.046,-.389,-.075,.041),(1.06,.341,.043,-.39,-.082,.041),
                (1.096,.33,.041,-.387,-.115,.038),(1.107,.32,.036,-.377,-.189,.033)]
        cushion([(h,s*u,w,b,f,r) for h,u,w,b,f,r in wing])
        # Narrow welt follows the outer curve of the wing.
        prev = None
        for h,u,w,b,f,r in wing:
            pt = p(s*u,f,h)
            if prev: g.rod(prev,pt,.004,piping,5)
            prev = pt
        cushion([(.281,s*.299,.044,-.355,.347,.035),(.424,s*.306,.047,-.34,.365,.04),
                 (.542,s*.313,.052,-.292,.361,.046),(.603,s*.321,.054,-.26,.353,.042)])
        last = None
        for v,u,h,r in [(-.225,.313,.69,.071),(-.112,.323,.632,.072),
                        (.018,.335,.606,.07),(.252,.341,.603,.069),
                        (.353,.341,.61,.069),(.395,.341,.61,.059),(.412,.341,.61,.039)]:
            ring=[p(s*u+r*cos(i*pi/7),v,h-r*.88*sin(i*pi/7)) for i in range(14)]
            if last: g.loft(last,ring,cloth,False)
            else: g.face(ring[::-1],cloth)
            last=ring
        g.face(last,'674633')
        g.rod(p(s*.341,.41,.61),p(s*.341,.416,.61),.033,cloth,12,.031)

    # Staggered, fine ochre and olive sprigs. Keep each petal on the
    # upholstery surface and follow the rake of the back.
    part('Floral upholstery')
    def sprig(point, seed, scale):
        a = .67*seed
        for i in range(5):
            t = a + i*2*pi/5
            c, s = cos(t)*scale, sin(t)*scale
            tip = .023 if i<3 else .031
            colour = ('96694a','825137','a1754d','625636','80704a')[i]
            g.face([point(c*d-s*q,s*d+c*q) for d,q in
                    ((.001,0),(.012,-.009),(tip,0),(.013,.008))],colour)
    for j in range(8):
        h = .605 + j*.063
        for i in range(6):
            u = (i-2.5)*.075 + (-.016 if j%2 else .016)
            sprig(lambda a,b:p(u+a,-.165-(h+b-.57)*.1872,h+b),i+5*j,1)
    for j in range(6):
        for i in range(5):
            u = (i-2)*.091 + (-.011 if j%2 else .011)
            v = -.098 + j*.078
            sprig(lambda a,b:p(u+a,v+b,.46),i+4*j,.93)
    for i in range(8):
        sprig(lambda a,b:p((i-3.5)*.072+a,.372,.317+b),i,.87)
