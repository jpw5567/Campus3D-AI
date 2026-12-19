"""Old Main, stair hall entablature, below the existing ceiling plane.

The north and chandelier photographs in OldMainInterior show the alternating
reeded slots and reliefs, the vase in the middle bay and the diamond soffit
between square brackets. Fraser's earlier panorama shows a plain central
ceiling. The side repeats, the missing top of the vase, the depth of the
relief and the profiles of the mouldings are interpretations. All coordinates
are in metres. Only the exposed relief faces are drawn at this viewing scale.
"""
from math import pi, cos, sin
import foyer_art as art

# Aged gilding in the recesses. Reuse the other plaster and brass finishes.
GROUND = 'a48a63'
CABLE = 'd8b57e'
LEAF = 'edd199'


def _bay(g, side, end, half, distance):
    """Work facing one beam. Coordinates are along beam, height, inward relief."""
    def pt(s, h, d=0):
        return ((side * (distance - d) + end * s),
                (end * (distance - d) - side * s), h)

    def face(points, mat):
        g.face([pt(*p) for p in points], mat)

    # Mitre all four corners, including the projections in front of the beam.
    # Bottom of the beam sits on the abaci. Top of the plaster is 9.543 m.
    section = [
        (9.546,-.920,'plaster'),(8.914,-.920,'cream'),(8.895,-.874,'rim'),
        (8.877,-.874,'trim'),(8.859,-.821,'cream'),(8.775,-.821,'cream'),
        (8.775, .018,'limestone'),(8.831,.018,'cream'),(8.846,.035,'trim'),
        (8.858, .035,'rim'),(8.878,.014,'cream'),(8.887,.024,'brass'),
        (8.896, .024,'trim'),(8.910,0,'cream'),(9.275,0,'plaster'),
        (9.287, .022,'trim'),(9.303,.022,'rim'),(9.321,.053,'cream'),
        (9.337, .053,'limestone'),(9.354,.078,'cream'),(9.408,.078,GROUND),
        (9.408, .385,GROUND),(9.354,.385,CABLE),(9.354,.425,'cream'),
        (9.413, .425,'trim'),(9.424,.405,'brass'),(9.434,.405,'rim'),
        (9.445, .416,'cream'),(9.459,.443,'trim'),(9.472,.443,'limestone'),
        (9.491, .465,'trim'),(9.516,.465,'cream'),(9.525,.480,'brass'),
        (9.542, .540,'glow'),(9.546,.628,'glow')
    ]
    for (h,d,_),(H,D,mat) in zip(section,section[1:]):
        face([(-half+d,h,d),(half-d,h,d),(half-D,H,D),(-half+D,H,D)],mat)

    # The voids under the modillions alternate with small square coffers.
    # A diamond sits within the sloping border of each recessed panel.
    pitch = (half-.425)*2/13
    for i in range(-6,7):
        c = pitch*i
        w = pitch*.251
        for j in [-1,1]:
            a = c+j*w
            face([(a,9.408,.075),(a,9.332,.075),(a,9.332,.378),(a,9.408,.378)][::-j],
                 'limestone')
        face([(c-w,9.332,.075),(c+w,9.332,.075),(c+w,9.332,.378),(c-w,9.332,.378)],'cream')
        face([(c-w,9.332,.378),(c+w,9.332,.378),(c+w,9.408,.378),(c-w,9.408,.378)],'trim')
        if i==6:
            continue
        c+=pitch/2
        def soffit(h,rx,rz):
            return [(c+rx*u,h,.230+rz*v) for u,v in ((-1,-1),(1,-1),(1,1),(-1,1))]
        a=soffit(9.360,pitch*.25,.154)
        b=soffit(9.399,pitch*.218,.122)
        for j in range(4):
            face([a[j-1],a[j],b[j],b[j-1]],'limestone')
        for j in range(4):
            def diamond(k,r):
                return (c+r*cos(k*pi/2),9.402,.230+r*sin(k*pi/2))
            face([diamond(j-1,.102),diamond(j,.102),diamond(j,.081),diamond(j-1,.081)],LEAF)

    # A fluted band with rounded heads. The lower half of each groove has a
    # raised reed. Use a dark inset and a warm tapered face instead of solid rods.
    cy=9.092
    for sign in [-1,1]:
        for start,stop,n in ((.420,1.404,17),(2.067,half-.056,35)):
            step=(stop-start)/n
            for i in range(n):
                c=sign*(start+step*(i+.5))
                r=step*.365
                face([(c-r,8.935,.004),(c+r,8.935,.004),(c+r,9.227,.004),
                      (c+.48*r,9.246,.004),(c-.48*r,9.246,.004),(c-r,9.227,.004)],'rim')
                face([(c-r*.79,8.934,.013),(c+r*.74,8.934,.013),
                      (c+r*.74,9.066,.013),(c,9.084,.020),(c-r*.79,9.066,.013)],LEAF)

    def plaque(c,w):
        face([(c-w,cy-.165,.004),(c+w,cy-.165,.004),
              (c+w,cy+.165,.004),(c-w,cy+.165,.004)],GROUND)

    def disk(x,y,r,d,col,k=10):
        face([(x+r*cos(t*2*pi/k),y+r*sin(t*2*pi/k),d) for t in range(k)],col)

    def leaf(x,y,u,v,d,col,raised=False):
        a=(x,y,d)
        b=(x+u,y+v,d)
        l=(x+.42*u+.228*v,y+.42*v-.228*u,d+.003)
        r=(x+.42*u-.228*v,y+.42*v+.228*u,d+.003)
        if raised:
            mid=(x+.42*u,y+.42*v,d+.015)
            face([a,l,mid],CABLE)
            face([mid,l,b],CABLE)
            face([a,mid,r],col)
            face([mid,b,r],col)
        else:
            face([a,l,b,r],col)

    # Round reliefs centered on the two columns. Each has twelve petals,
    # with small pendent leaves to the sides of its moulded rim.
    for c in [-1.735,1.735]:
        plaque(c,.302)
        def radial(t,r,d):
            return (c+r*cos(t),cy+r*sin(t),d)
        for i in range(12):
            a=i*pi/6
            for j in [-1,1]:
                b=a+j*pi/12
                face([radial(a,.153,.007),radial(b,.153,.007),
                      radial(b,.14,.030),radial(a,.14,.030)][::j],'trim' if i<6 else CABLE)
                # Round out the shoulder and lift the centre rib of each petal.
                face([radial(a,.025,.041),radial(a,.120,.046),
                      radial(a+j*.172,.115,.040),radial(a+j*.227,.096,.034),
                      radial(a+j*.224,.026,.034)][::j],LEAF if j==1 else CABLE)
                # A fine running bead separates the petals from the raised lip.
                mid=a+j*pi/24
                face([radial(mid-.066,.130,.031),radial(mid,.136,.035),
                      radial(mid+.066,.130,.031),radial(mid,.124,.032)],'trim')
        disk(c,cy,.141,.024,GROUND,24)
        disk(c,cy,.031,.045,'brass',12)
        disk(c,cy,.017,.050,'trim',10)
        for sign in [-1,1]:
            x=c+sign*.242
            for row in range(4):
                y=cy+.116-.061*row
                for j in [-1,1]:
                    leaf(x,y, .040*j,-.069,.013,LEAF)
            leaf(x,cy-.055,0,-.088,.021,'trim',True)
            for j in [-1,1]:
                leaf(x,cy+j*.093,-sign*.114,j*.037,.016,LEAF,True)
            disk(x,cy+.111,.035,.020,LEAF,8)
            disk(x,cy+.111,.016,.023,'brass',8)

    # Paired scrolling vines grow out from a fluted central vessel.
    plaque(0,.393)
    for sign in [-1,1]:
        def spiral(t,w):
            r=.059*(1.-t)**2+.071*(1.-t)+.024+w
            u=-pi+.66+2.40*pi*t
            return (sign*(.235+cos(u)*r),cy+.018+sin(u)*r,.018)
        for i in range(24):
            t=i/24
            u=(i+1)/24
            face([spiral(t,.006),spiral(u,.006),spiral(u,-.006),spiral(t,-.006)][::sign],LEAF)
        for i in range(8):
            a=i*pi/4
            leaf(sign*.235,cy+.018,.055*cos(a),.055*sin(a),.022,LEAF)
        disk(sign*.235,cy+.018,.016,.029,'trim',8)
        for x,y,u,v in [(.025,-.067,.039,-.069),(.039,-.094,.085,.009),
                        (.146,-.080,-.004,.069),(.157,-.086,.075,.055),
                        (.236,-.086,.064,.038),(.345,.047,-.068,.018),
                        (.242,.097,-.023,-.027),(.208,.091,-.041,.042),
                        (.081,.008,.047,.033),(.085,.008,.033,-.021)]:
            leaf(x*sign,cy+y,u*sign,v,.023,LEAF,True)
        handle=[(.049,.077),(.085,.084),(.108,.067),(.104,.044),(.056,-.009)]
        for (x,y),(u,v) in zip(handle,handle[1:]):
            face([(sign*x,cy+y,.019),(sign*u,cy+v,.019),
                  (sign*(u-.009),cy+v-.01,.019),(sign*(x-.009),cy+y-.01,.019)][::-sign],LEAF)
    profile=[(-.132,.045),(-.111,.036),(-.087,.012),(-.062,.015),
             (-.046,.045),(.012,.068),(.057,.054),(.084,.033),
             (.099,.036),(.118,.076),(.136,.074)]
    for (y,r),(Y,R) in zip(profile,profile[1:]):
        for j in range(4):
            def rib(i,h,radius):
                return (radius*cos(pi-i*pi/4),cy+h,.018+radius*.46*sin(i*pi/4))
            face([rib(j,y,r),rib(j+1,y,r),rib(j+1,Y,R),rib(j,Y,R)],
                 ('brass',CABLE,LEAF,'trim')[j])


def _stops(g):
    """Paired plaster brackets visible where the mural meets the upper wall."""
    for side in [-1,1]:
        x=5.17 * side
        g.box(x,-7.562,8.795,.802,.17,1.492,'plaster')
        g.box(x,-7.479,8.818,.553,.035,1.422,'cream')
        for y,w,d,h,mat in [(8.040,.876,.272,.090,'cream'),
                            (8.106,.910,.302,.042,'rim'),
                            (8.152,.870,.264,.058,'trim')]:
            g.box(x,-7.63+d/2,y,w,d,h,mat)
        g.box(x,-7.420,8.361,.224,.113,.233,'limestone')
        for radius,z,mat in [(.091,-7.347,LEAF),(.070,-7.332,GROUND),
                             (.049,-7.317,'trim'),(.017,-7.302,'rim')]:
            g.rod((x,z-.017,8.361),(x,z,8.361),radius,mat,10)
        def band(w,d,h):
            return [(x-w,-7.50,h),(x+w,-7.50,h),(x+w,-7.50+d,h),(x-w,-7.50+d,h)]
        g.loft(band(.112,.139,8.468),band(.268,.392,9.527),'cream')
        g.box(x,-7.429,8.477,.293,.205,.046,'trim')


def cornice(g):
    """Build one ceiling, its four internal elevations and the original lights."""
    g.group('Foyer | ceiling and entablature')
    g.box(0,1.28,9.653,15.54,18.18,.22,'plaster')
    for s in [-1,1]:
        _bay(g,s,0,4.12,4.08)
        _bay(g,0,s,4.08,4.12)
    _stops(g)
    g.group('Chandelier | central pendant')
    g.rod((0,.03,9.525),(0,.03,9.548),.154,'cream',20,.181)
    art.chandelier(g,0,.03,9.53)
    for s in [-1,1]:
        for y,h in [(3.968,.98),(9.52,1.61)]:
            g.group('Pendant lanterns | '+('upper' if y>5 else 'lower'))
            if y>5:
                g.rod((s*6.17,-.042,9.514),(s*6.17,-.042,9.548),.064,'cream',10,.089)
            art.pendant(g,s*6.17,-.042,y,h)
    g.group('Pendant lanterns | vestibule')
    for x in [-3.19,0,3.19]:
        art.pendant(g,x,9.30,3.948,.76)
