"""Old Main lawn elevation, window study in metres.

Reference: Mikey DeAngelis, Onward State, 6 May 2025, DSC_8281-2,
and the Onward State 360 photo story, September 2022. Relative widths,
row counts, shallow ground-floor arcs and blind arches are visible.
Depths and profile thicknesses are estimates, not a joinery survey.
"""
from math import sin,cos,sqrt,pi
# Glass, sashes, muntins, spindles and stone are explicit groups.
# Their appearance no longer depends on the dimensions of a triangle.
GLASS='South • Glazing'
PAINT='South • Painted sash'
FINE='South • Glazing bars'
STONE='South • Cut stone'
SILL='South • Pale sill'
ROWS=((3,2),(3,2),(2,2))
# centre, outside height, opening width
SIZES=((4.18,2.32,1.307),(8.864,2.395,1.315),(13.116,1.946,1.32))

def round_recess(w,u,lo,hi,l,r):
    g=w.g;b=w.box
    g.group('Halls • Masonry')
    a=1.095
    w.panel(l,u-a,lo,hi);w.panel(u+a,r,lo,hi)
    # Outer arc is a shallow stone relief. Masonry continues behind it.
    spring=10.076
    g.group(STONE)
    def arc(i,dr=0):
        t=i*pi/18
        return (u+(a+dr)*cos(t),spring+(1.06+dr)*sin(t))
    for j in range(18):
        p,q=arc(j),arc(j+1)
        w.shape([p,q,(q[0],hi),(p[0],hi)],-.46,.004)
        w.shape([arc(j+.015),arc(j+.985),arc(j+.985,.227),arc(j+.015,.227)],-.088,.046+(j%3)*.003)
    # Low and thin stone ledge, painted turned rails with returns.
    g.group(SILL)
    b(u,.045,6.604,1.854,.415,.109,.02)
    g.group(PAINT)
    for z,width,depth,ht in [(6.71,1.663,.248,.115),(7.203,1.49,.185,.081),(7.603,1.648,.22,.087)]:
        b(u,.061,z,width,depth,ht,.009)
    for s in [-1,1]:
        b(u+.746*s,.058,7.15,.098,.221,.901)
        b(u+.813*s,-.055,7.603,.077,.346,.087)
    for i in range(-4,5):
        x=u+.148*i
        g.cyl(*w.pt(x,.061,7.16),.029,.826,6)
        for z in [6.87,7.333]:
            g.cyl(*w.pt(x,.061,z),.052,.198,6,.031)
    return u-a,u+a,-.136

def opening(w,u,z,width,height,k,level,hi):
    b=w.box;g=w.g
    low=z-height/2;high=z+height/2
    a=width/2;rise=.155 if level==0 else 0.
    top=high-rise
    def chord(x,shrink=0):
        if not rise:return high-shrink
        R=(a*a+rise*rise)/(2*rise)
        return high-R+sqrt(max(0,(R-shrink)**2-x*x))
    jamb=.166
    clear=a-jamb
    def crown(t,s=0):
        x=t*(a-s)
        return (u+x,chord(x,s))
    g.group(STONE)
    if rise:
        # Fill only the region above the curved casing. A continuous
        # arched glass panel below replaces the former stone rectangle.
        p=-1.
        for j in range(12):
            q=(j+1)/6-1
            w.shape([crown(p),crown(q),(u+q*a,hi),(u+p*a,hi)],-.56,.008)
            p=q
        for j in range(9):
            t=(j+.02)*2/9-1;v=(j+.98)*2/9-1
            w.shape([crown(t),crown(v),crown(v,-.182),crown(t,-.182)],-.034,.042)
    else:
        g.group('Halls • Masonry')
        w.panel(u-a,u+a,high,hi,k)
        g.group(STONE)
        for i in range(-3,4):
            q=(i-.48)/3.5;t=(i+.48)/3.5
            w.shape([(u+a*q,high),(u+a*t,high),(u+(a+.117)*t,high+.201),
                     (u+(a+.117)*q,high+.201)],k-.014,k+.04)
    g.group(GLASS)
    # A single backing per opening keeps occupancy and reflections stable.
    if rise:
        edge=[crown(t/6,.12) for t in range(6,-7,-1)]
        w.shape([(u-a+.12,low+.116),(u+a-.12,low+.116)]+edge,k-.195,k-.171)
    else:b(u,k-.182,z,width-.23,.022,height-.22)
    g.group(PAINT)
    for s in (-1,1):
        # Thin outer bead and recessed second step on the painted jamb.
        b(u+s*(a-.056),k-.031,(low+top)/2,.119,.188,top-low+.008)
        b(u+s*(a-.136),k-.101,(low+top)/2,.066,.122,top-low)
        b(u+s*(a-.018),k+.061,(low+top)/2,.04,.028,top-low)
    if rise:
        for i in range(-6,6):
            t=i/6;v=(i+1)/6
            for r1,r2,face in [(0,.113,.062),(.108,.17,-.045)]:
                w.shape([crown(t,r1),crown(v,r1),crown(v,r2),crown(t,r2)],k-.158,k+face)
    else:
        b(u,k-.033,high-.052,width,.19,.111)
        b(u,k-.1,high-.131,width-.205,.12,.067)
    b(u,k-.048,low+.075,width,.195,.151)
    # The taller windows have six-over-nine lights, the top six-over-six.
    n,m=ROWS[level]
    bottom=low+.148
    split=bottom+(high-.16-bottom)*n/(n+m)
    b(u,k-.073,split,2*clear+.046,.158,.067)
    g.group(FINE)
    for sign in [-1,1]:
        x=sign*clear/3
        end=chord(x,.16)
        b(u+x,k-.123,(end+bottom)*.5,.019,.089,end-bottom+.02)
    for start,end,count in [(bottom,split,n),(split,high-.161,m)]:
        for i in range(1,count):
            b(u,k-.124,start+i*(end-start)/count,clear*2+.018,.088,.019)
    g.group(SILL)
    b(u,k+.038,low-.043,width+.118,.28,.104,.014)
