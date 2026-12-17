"""Old Main non-lawn thresholds. +Y faces lawn. Heights tied to OPP 2025.
Sashes and stonework use the same material classes as the south front.
"""
from math import pi,cos,sin
import sashes

def portal(w,u,left,right,lo,hi):
    g=w.g;b=w.box
    north=w.y==-21.6
    wing=w.nx!=0
    width=1.998 if north else 1.824
    r=width/2
    sill=2.318 if north else 2.304
    bar=5.045 if north else 4.976
    upper=5.667 if north else 5.679
    g.group('Halls • Masonry')
    w.panel(left,u-r,lo,hi);w.panel(u+r,right,lo,hi);w.panel(u-r,u+r,lo,sill)
    if north:
        w.panel(u-r,u+r,upper,hi)
        g.group('North • Fanlight glass')
        b(u,-.212,(upper+bar)/2,width,.04,upper-bar)
        g.group(sashes.PAINT)
        for j in range(-2,3):b(u+j*r*.48,-.116,(bar+upper)/2,.053,.167,upper-bar)
        for i in range(4):
            b(u,.062,upper+.046+i*.083,2.433+.107*i,.317+i*.095,.093,.009)
        for s in (-1,1):
            b(u+s*1.104,.036,4.003,.196,.304,3.368,.01)
            b(u+s*1.104,.08,5.617,.267,.38,.162,.01)
        # A shepherd's crook over the central north transom.
        g.group('North • Lanterns')
        p=lambda t:w.pt(u,.22+.434*(1-cos(t)),5.82+.225*sin(t))
        for j in range(14):g.rod(p(j*pi/14),p((j+1)*pi/14),.026,7)
        g.cyl(*w.pt(u,1.087,5.739),.191,.164,12,.072)
        g.group('North • Frosted')
        g.cyl(*w.pt(u,1.087,5.601),.089,.183,12,.161)
    else:
        g.group('North • Fanlight glass')
        w.shape([(u+r*cos(i*pi/20),bar+.702*sin(i*pi/20)) for i in range(21)],-.279,-.245)
        g.group(sashes.STONE);w.arch(u,bar,r,.702,.039,.168,hi,18,True)
        for i in (-1,1):b(u+(r+.083)*i,.033,3.673,.159,.177,2.782,.012)
    g.group('North • Rebated jambs')
    b(u,.017,bar,width+.15,.28,.118,.012)
    b(u,-.029,sill-.023,width+.2,.589,.083,.01)
    for sign in [-1,1]:
        # The previous leaf ends on the brass hinges. Reset both jambs.
        g.group('North • Rebated jambs')
        b(u+sign*(r-.042),-.086,(sill+bar)/2,.11,.285,bar-sill)
        mid=u+sign*(r-.088)/2
        g.group('North • Panelled leaves')
        b(mid,-.208,(bar+sill)/2,r-.094,.105,bar-sill-.046)
        for z,h in [(sill+.435,.571),(sill+1.008,.337),(sill+1.867,1.07)]:
            width0=r-.356
            b(mid,-.14,z,width0,.072,h,.016)
            b(mid,-.097,z,width0-.099,.032,h-.104,.012)
            for s in [-1,1]:
                b(mid+width0*.5*s,-.099,z,.035,.056,h+.028)
                b(mid,-.098,z+h*.5*s,width0,.054,.035)
        g.group('North • Bowed pulls')
        b(u+sign*.124,-.12,sill+1.14,.115,.056,.481,.012)
        for j in range(8):
            def bend(j):return w.pt(u+sign*.124,-.11+.117*sin(pi*j/8),sill+1.14+.143*cos(pi*j/8))
            g.rod(bend(j),bend(j+1),.018,7)
        for i in (.19,1.346,2.433):g.cyl(*w.pt(u+sign*(r-.111),-.139,sill+i),.019,.118,7)

def steps(g):
    # This section is authored as C so it has no clipping seam.
    paths=[]
    def block(x,y,w,d,h,low=-2.41):
        g.group('Access • Treads')
        g.box(x,y,(h+low)/2,w,d,h-low)
    def rail(line,indices):
        paths.append(line)
        g.group('Access • Lanterns • guard')
        for u,v in zip(line,line[1:]):g.rod(u,v,.037,8)
        for i in indices:
            x,y,h=line[i];g.cyl(x,y,h-.511,.03,1.033,7)
    # West entrance and its straight run.
    block(-36.72,7.22,1.568,2.59,2.305)
    for j in range(8):
        x=-37.5-(j+.5)*.3125
        block(x,7.22,.313,2.535,2.305-(j+1)*.163)
    for s in (-1,1):
        y=7.22+1.196*s
        rail([(-36.44,y,3.233),(-37.536,y,3.233),(-40.12,y,1.96)],[0,1,2])
    # Two flaring quarter turns around the sunken east entrance.
    block(36.662,7.016,1.444,2.619,2.305,1.378)
    for s in (-1,1):
        def edge(i,r):
            t=.164+1.53*i/14
            return (39.85-r*cos(t),(7.88 if s==1 else 6.15)+s*r*sin(t))
        def slab(corners,h):
            g.group('Access • Treads')
            # sort polygon orientation for top surface
            if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(corners,corners[1:]+corners[:1]))<0:corners.reverse()
            g.loft(*[[(u,v,t) for u,v in corners] for t in [-1.46,h]])
        slab([(35.98,7.016+s*1.064),(37.35,7.016+s*1.064),edge(0,2.5),edge(0,3.916)],2.305)
        for j in range(14):slab([edge(j,2.5),edge(j+1,2.5),edge(j+1,3.916),edge(j,3.916)],2.305-(j+1)*.16)
        for r in [2.527,3.87]:
            line=[(*edge(j,r),3.22-j*.16) for j in range(15)]
            rail(line,[0,4,8,11,14])
    for j in range(6):block(40.297-(j+.5)*.285,7.031,.286,2.09,.061-(j+1)*.163)
    block(37.296,7.031,2.604,2.09,-.923)
    for s in (-1,1):
        block(38.116,7.031+s*1.104,4.403,.153,.116)
        rail([(37.394,7.031+s*1.076,1.067),(40.124,7.031+s*1.076,1.061)],[0,1])
    # Low rectangular door to the undercroft. Peripheral lower access details estimated.
    def basementDoor(x,y,z,dx,dy):
        from halls import Wall
        w=Wall(g,x,y,dx,dy,True)
        g.group('North • Panelled leaves')
        w.box(0,.049,z+.978,1.086,.102,1.956)
        g.group('Halls • Masonry')
        for i in (-1,1):w.box(i*.579,.106,z+1,.11,.241,2.059)
        w.box(0,.126,z+2.047,1.276,.225,.15)
        g.group('North • Bowed pulls');w.box(.408,.132,z+1,.071,.12,.209)
    basementDoor(36,7.04,-.923,1,0)
    # North landing in a shallow arc, graded out to the road with two brick walks.
    g.group('Access • Treads')
    loop=[(2.822*cos(pi*i/32),-21.498-2.711*sin(pi*i/32)) for i in range(33)]
    g.loft(*[[(x,y,z) for x,y in loop[::-1]] for z in [1.01,2.331]])
    for s in [-1,1]:
        # Return walls and exterior cellar flights in both rear courts.
        x=s*12.752
        block(x,-1.733,2.088,1.756,-1.652)
        basementDoor(x,-1.112,-1.652,0,-1)
        for j in range(21):
            block(x,-2.61-(j+.5)*.259,2.088,.26,-1.652+j*.1749)
        block(x,-8.515,2.109,1.,2.024)
        for m in (-1,1):
            # Keep both posts inside the masonry cheeks and clear of the cap.
            u=x+.752*m
            rail([(u,-2.27,-.641),(u,-2.684,-.641),(u,-8.054,2.962),(u,-8.49,2.962)],[0,1,2,3])
        # Wall caps beside the grass wells.
        for X,Y,W,D,H in [(11.606,-11.35,.364,20.512,3.14),(10.08,-21.445,3.168,.315,3.14),(17.725,-8.228,8.097,.34,3.14),(21.731,-4.753,.33,7.233,3.14)]:
            g.group('Access • Masonry');g.box(X*s,Y,(H-2.31)/2,W,D,H+2.31)
            g.group('Access • Treads');g.box(X*s,Y,H,W+.095,D+.095,.091,.01)
        block(23.012*s,-1.945,2.497,1.709,2.308)
        for i in range(5):block(23.012*s,-2.799-(i+.5)*.34,2.461,.341,2.308-(.174 if s>0 else .087)*i)
    # Return the dark snow guards down each end. No full rectangular black strip.
    g.group('Access • Lanterns • snow guard')
    for s in (-1,1):
        x=s*35.767
        g.rod((x,-7.91,15.899),(x,19.73,15.899),.026,6)
        for i in range(20):g.rod((x,-7.91+1.416*i,15.888),(x-.073*s,-7.91+1.416*i,15.47),.022,5)
    g.rod((-8.18,-21.287,15.789),(8.18,-21.287,15.789),.028,6)
    for i in range(14):g.rod((-7.98+1.227*i,-21.283,15.802),(-7.98+1.227*i,-21.224,15.519),.021,5)
    return paths
