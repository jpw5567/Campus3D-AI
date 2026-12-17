"""1966 terrace armillary. Spherical frame, high and low circles, Roman
numerals and stylised signs modelled in relief. Angles and sizes estimated.
"""
import math
from math import pi,cos,sin,sqrt
from kit import cross,sub,unit
import tortoise
tau=2*pi
CX,CY,GRADE=-.3758695,45.9687668,-.2195705
C,S=cos(.7745),sin(.7745)
Z=(0,0,1);E=(1,0,0);Y=(0,1,0)
phi=math.radians(40.7965)
P=(0,-cos(phi),sin(phi))
Q=(0,sin(phi),cos(phi))
def site(p):
    x,y,z=p
    return (CX+C*x-S*y,CY+S*x+C*y,GRADE+z)
def mix(x,u,y,v,z=0,w=Z):
    return tuple(x*a+y*b+z*c for a,b,c in zip(u,v,w))
def build(g):
    deck=1.365
    R=.838
    h=deck+.218+.046+R
    def coord(p):return site((p[0],p[1],h+p[2]))
    def revolve(name,u,v,profile,n=72,closed=False):
        g.group(name)
        norm=cross(u,v)
        bands=[[coord(mix(r*cos(t*tau/n),u,r*sin(t*tau/n),v,d,norm)) for t in range(n)] for d,r in profile]
        for a,b in zip(bands,bands[1:]+(bands[:1] if closed else [])):
            for i in range(n):g.poly([a[i-1],a[i],b[i],b[i-1]])
        if not closed:g.poly(bands[0][::-1]);g.poly(bands[-1])
    def hoop(name,u,v,d,r,w,t,n=80):
        # Contoured section of each flat bronze band. The edge chamfer keeps
        # the thin rings legible against the sky at oblique viewing angles.
        lo=d-w/2;hi=d+w/2;outer=r+t/2;inner=r-t/2
        b=min(.0035,.29*t,.27*w)
        revolve('Armillary • '+name,u,v,[(lo,inner+b),(lo,outer-b),(lo+b,outer),(hi-b,outer),(hi,outer-b),(hi,inner+b),(hi-b,inner),(lo+b,inner)],n,True)
    # Stepped stone foot, plain drum and low metal mounting plate.
    revolve('Pedestal • Stone drum',E,Y,[(z-h,r) for z,r in [(-.29,.547),(.045,.547),(.074,.53),(.076,.496),(.101,.485),(.103,.477),(.113,.477),(.136,.455),(.137,.415),(.151,.399),(.194,.399),(.205,.422),(.235,.422),(.256,.403),(.267,.395),(1.306,.395),(1.325,.384),(1.336,.372)]])
    revolve('Pedestal • Seat',E,Y,[(deck-h+z,r) for z,r in [(-.034,.315),(-.02,.326),(-.012,.325),(-.004,.315),(0,.298)]])
    class Mount:
        def mesh(self,v,f):g.mesh([site((x,y,z+deck)) for x,y,z in v],f)
        def group(self,n):g.group(n)
    tortoise.build(Mount())
    revolve('Pedestal • Cradle',E,Y,[(z+deck-h,r) for z,r in [(.197,.135),(.212,.15),(.227,.146),(.238,.129),(.249,.133),(.28,.129),(.292,.117)]],48)
    # Main north-south vertical and polar meridians, the wide numbered
    # band, two tilted braces and the two much smaller polar circles.
    hoop('01  Vertical meridian',Y,Z,0,R,.054,.048,112)
    hoop('02  Polar meridian',E,P,0,.782,.079,.018,96)
    hoop('03  Equatorial dial',E,Q,0,.815,.137,.023,128)
    slant=math.radians(23.44)
    hoop('04  Ecliptic',E,mix(cos(slant),Q,sin(slant),P),0,.855,.024,.015,104)
    hoop('05  Cross band',mix(cos(slant),E,sin(slant),P),Q,0,.795,.019,.014,96)
    for sign,title in [(-1,'06  Lower polar circle'),(1,'07  Upper polar circle')]:
        hoop(title,E,Q,sign*.711,.273,.019,.078,64)
    g.group('Armillary • Meridian beads')
    for i in range(168):
        a=tau*i/168
        r=.865
        p=coord((-.019,cos(a)*r,sin(a)*r));q=coord((.019,cos(a)*r,sin(a)*r))
        g.rod(p,q,.0122,6)
    revolve('Armillary • Polar axis',E,Q,[(-1.024,.012),(-.86,.012),(-.85,.022),(-.805,.022),(-.8,.011),(.797,.011),(.807,.022),(.861,.022),(.87,.015),(.892,.015),(.914,.002)],14)
    # The folded, leaf-like terminal seen from the east lawn.
    g.group('Armillary • Cast terminal')
    pts=[]
    for t,r,b in [(-1.265,.004,.003),(-1.236,.019,.008),(-1.18,.038,.017),(-1.12,.052,.021),(-1.053,.058,.024),(-1.016,.076,.021),(-.98,.09,.016)]:
        pts.append([coord(mix(x*r,E,y*b,Q,t,P)) for x,y in [(1,0),(.26,.6),(0,1),(-.26,.6),(-1,0),(-.26,-.6),(0,-1),(.26,-.6)]])
    for i,(a,b) in enumerate(zip(pts,pts[1:])):
        for j in range(8):g.poly([a[j-1],a[j],b[j],b[j-1]])
    g.poly(pts[0][::-1]);g.poly(pts[-1])
    revolve('Armillary • Shaft collars',E,Q,[(-1.052,.022),(-1.012,.025),(-.993,.035),(-.981,.024),(-.954,.022),(-.948,.015)],16)
    # Dial inscriptions on the curved band, laid out on the inside face.
    def stroke(a,points,out=False,width=.0032):
        # Raised lines formed by shallow ribbons with a rounded ridge.
        r=.826 if out else .804
        sig=1 if out else -1
        def p(x,y,d):
            q=a+x/r
            return coord(mix((r+sig*d)*cos(q),E,(r+sig*d)*sin(q),Q,y,P))
        for (x,y),(X,Y0) in zip(points,points[1:]):
            dx=X-x;dy=Y0-y
            scale=width/max(.00001,math.hypot(dx,dy))
            offx,offy=-dy*scale,dx*scale
            def section(u,v):
                return [p(u+offx,v+offy,-.002),p(u,v,.005 if not out else .009),p(u-offx,v-offy,-.002)]
            m,n=section(x-dx*scale*.44,y-dy*scale*.44),section(X+dx*scale*.44,Y0+dy*scale*.44)
            if not out:m.reverse();n.reverse()
            g.poly(m[::-1]);g.poly(n)
            for j in range(3):g.poly([m[j-1],m[j],n[j],n[j-1]])
    g.group('Dial • Roman hours')
    for index in range(24):
        a=-pi/2+index*pi/12
        roman=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'][index%12]
        spans=[.025 if c=='I' else .051 for c in roman]
        u=-sum(spans)/2
        for char,span in zip(roman,spans):
            c=u+span*.5
            if char=='I':
                stroke(a,[(c,-.043),(c,.043)])
                for b in [-.043,.043]:stroke(a,[(c-.008,b),(c+.008,b)],width=.0021)
            elif char=='V':stroke(a,[(c-.021,.043),(c,-.043),(c+.021,.043)])
            else:
                for s in (-1,1):stroke(a,[(c-.020,s*.043),(c+.020,-s*.043)])
            u+=span
        stroke(a+pi/24,[(0,-.012),(0,.012)])
    # Simplified zodiac emblems. These small cast motifs are interpretations.
    g.group('Dial • Twelve zodiac motifs')
    for j in range(12):
        a=j*pi/6
        def line(*v):stroke(a,[(x*.047,y*.047) for x,y in v],True,.005)
        def arc(x,y,r,t0=0,t1=2*pi,n=12):
            line(*[(x+cos(t0+(t1-t0)*i/n)*r,y+sin(t0+(t1-t0)*i/n)*r) for i in range(n+1)])
        if j==0:
            for s in (-1,1):
                arc(.42*s,.45,.42,0,pi,7)
                line((s*.84,.45),(s*.72,.23))
            line((0,.45),(0,-.9))
        if j==1:arc(0,-.27,.589);arc(0,1,.67,pi,2*pi,8)
        if j==2:
            for s in (-1,1):line((s*.42,-.74),(s*.42,.74));line((-.86,.89*s),(0,.73*s),(.86,.89*s))
        if j==3:
            for s in (-1,1):arc(s*.5,-s*.35,.34);line((-.94*s,-.38*s),(-.5*s,-.71*s),(.09*s,-.78*s),(.71*s,-.61*s))
        if j==4:arc(-.58,-.22,.35);arc(.07,.34,.58,-.45,pi+.32,9);line((.58,.15),(.31,-.49),(.54,-.78),(.93,-.58))
        if j in (5,7):
            line((-.99,.78),(-.78,.55),(-.78,-.63))
            for c in [-.78,-.3]:line((c,.44),(c+.14,.72),(c+.38,.72),(c+.48,.45),(c+.48,-.63))
            if j==5:line((.18,.38),(.48,.59),(.78,.15),(.07,-.97))
            else:line((.18,-.63),(.58,-.81),(.95,-.4),(.69,-.38))
        if j==6:line((-.99,-.74),(.99,-.74));line((-.99,-.29),(-.24,-.29));arc(0,.18,.537,-1.13,pi+1.13);line((.24,-.29),(.99,-.29))
        if j==8:line((-.8,-.88),(.81,.86),(.08,.76));line((.81,.86),(.73,.11));line((-.79,.12),(-.06,-.63))
        if j==9:line((-.87,.44),(-.65,.85),(-.39,.57),(-.28,-.88),(.17,.87),(.21,-.13));arc(.55,-.28,.37)
        if j==10:
            for y in (-.43,.24):line(*[(x*.33,y+.24*(-1)**x) for x in range(-3,4)])
        if j==11:
            for s in (-1,1):line((.68*s,-.84),(.33*s,-.44),(.28*s,0),(.33*s,.44),(.68*s,.84))
            line((-.69,0),(.69,0))
