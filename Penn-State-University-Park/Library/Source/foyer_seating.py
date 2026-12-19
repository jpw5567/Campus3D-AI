"""South gallery furniture and drapery, in metres, with the carpet at 4.32 m.

Based on Sladen Feinstein's Old Main views 02 and 03. The two photographs
show two sofas back to back. Their precise distance from the stairwell and
the matching table beyond the far sofa are estimates. No photographic textures.
Run this module directly to regenerate the two repeatable textiles with Pillow.
"""
from math import pi,sin,cos,sqrt,hypot
from pathlib import Path

FLOOR=4.32
CENTRE=7.36
WALNUT='45281f'
COCOA='583426'
CREAM='damask'
NAVY='chintz'
TILES={NAVY:(.343,.341),CREAM:(.226,.226)}

def textiles():
    """Original repeating scroll-and-sprig print and fine lattice weave."""
    from PIL import Image, ImageDraw
    import random
    rng=random.Random(815)
    out=Path(__file__).with_name('Fresco')
    out.mkdir(exist_ok=True)
    def noisy(img,filename):
        a=img.load()
        for j in range(img.height):
            for i in range(img.width):
                jitter=rng.randint(-6,6)+(2 if (i+j)%2 else -2)
                a[i,j]=tuple(max(0,min(255,x+jitter)) for x in a[i,j])
        img.save(out/(filename+'.jpg'),quality=92,subsampling=0)
    im=Image.new('RGB',(768,768),'#f3e5c7')
    d=ImageDraw.Draw(im)
    for i in range(-2,3):
        for j in range(12):
            k=i*768+j*64
            d.line((k,0,k+384,768),'#dbcaa8',2)
            d.line((k,0,k-384,768),'#dbcaa8',2)
    for y in range(0,769,64):
        for x in range(((y//64)%2)*32,769,64):
            d.polygon([(x-5,y),(x,y-8),(x+5,y),(x,y+8)],'#797d82')
            d.ellipse((x-2,y-3,x+2,y+3),'#62676e')
    noisy(im.resize((256,256),Image.Resampling.LANCZOS),CREAM)
    im=Image.new('RGB',(1536,1536),'#1e3555')
    d=ImageDraw.Draw(im)
    gold='#c4ac7f'
    light='#eccea1'
    stone='#988971'
    def curve(points):
        sampled=[points[0]]
        for i in range(0,len(points)-1,3):
            a,b,c,e=points[i:i+4]
            for j in range(1,17):
                t=j/16
                sampled.append(tuple(a[k]*(1-t)**3+3*b[k]*(1-t)**2*t+
                   3*c[k]*t*t*(1-t)+e[k]*t**3 for k in (0,1)))
        return sampled
    for ix in [-1,0,1]:
        for iy in [-1,0,1]:
            def pixel(x,y):return (round(6*(x+ix*256)),round(6*(y+iy*256)))
            def brush(points,width=2,col=gold):
                d.line([pixel(*q) for q in curve(points)],col,round(width*6),joint='curve')
            def leaf(x,y,a,l,w):
                # Local leaf outline. Lay a folded vein over the two lobes.
                def lf(t,b):
                    return (x+t*l*cos(a)-b*w*sin(a),y+t*l*sin(a)+b*w*cos(a))
                pts=[(0,0),(.18,-.48),(.21,-.79),(.46,-.68),
                     (.55,-.63),(.67,-.25),(.81,-.27),(.98,-.39),(1,-.13),(.98,0),
                     (.82,.13),(.61,1),(.36,.75),(.22,.64),(.06,.34),(0,0)]
                d.polygon([pixel(*lf(*p)) for p in curve(pts)],stone)
                d.polygon([pixel(*lf(*p)) for p in curve(pts[:10])+[(.72,.01),(.33,-.043)]],gold)
                brush([lf(.04,.04),lf(.39,-.14),lf(.56,.15),lf(.9,-.02)],.94,light)
            # Interlocking opposite curls on either side of a climbing vine.
            brush([(179,256),(191,214),(155,193),(170,142),
                   (181,108),(217,94),(209,59),(199,23),(170,32),(179,0)],3.25,stone)
            brush([(164,211),(159,164),(120,154),(79,139),
                   (11,114),(22,20),(90,16),(151,11),(163,76),(114,89),
                   (86,94),(70,77),(75,60)],3.1)
            brush([(168,201),(136,132),(47,108),(30,168),
                   (11,229),(100,252),(110,205),(116,182),(94,170),(76,180)],2.85)
            brush([(173,175),(190,127),(230,146),(238,109),
                   (246,81),(216,72),(220,99)],2.4)
            brush([(127,151),(96,134),(98,103),(81,99)],1.8,light)
            brush([(144,175),(123,171),(103,151),(101,133)],1.6,light)
            for v in [(180,232,-.61,44,15),(181,213,-1.1,39,13),
                      (172,194,-.49,58,14),(177,181,-.17,35,14),
                      (166,163,-2.66,43,15),(170,135,-1.93,34,13),
                      (180,121,-.64,25,11),(191,104,-1.77,44,16),
                      (191,91,-2.3,31,12),(208,60,-2.76,36,17),
                      (206,51,-.77,34,12),(143,169,-2.26,32,9),
                      (134,154,-2.96,35,10),(76,181,-.1,32,13),
                      (99,223,2.96,40,15),(72,229,-2.32,32,14),
                      (118,88,-.82,29,11),(79,100,-2.53,24,11)]:
                leaf(*v)
            for x,y,r in [(78,59,1),(226,199,.65)]:
                for k in range(5):
                    a=k*2*pi/5-.46
                    leaf(x,y,a,(21+(k%2)*6)*r,10*r)
                d.ellipse([pixel(x-4,y-4),pixel(x+4,y+4)],light)
            for x,y,r in [(43,126,3),(49,132,2),(70,188,3),(116,130,4),
                          (144,107,3),(122,140,2),(217,101,3),(196,234,4)]:
                d.ellipse([pixel(x-r,y-r),pixel(x+r,y+r)],gold)
    noisy(im.resize((512,512),Image.Resampling.LANCZOS),NAVY)

def _place(x,z,angle=0):
    # Seat facing +z at angle zero. Rotate both seat and seam UVs.
    c,s=cos(angle),sin(angle)
    return lambda u,v,h:(x+c*u+s*v,z-s*u+c*v,FLOOR+h)

def _pad(g,p,mat,profiles,piping=None,offset=0):
    """Rounded, upholstered loft. Levels are height, half width/depth,
    centre depth, corner radius. Side UV distances follow the rounded corners."""
    w,h=TILES[mat]
    def corners(hw,hd,r):
        for i,(a,b) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for k in range(4):
                t=i*pi/2+k*pi/6
                yield a*(hw-r)+r*cos(t),b*(hd-r)+r*sin(t)
    row=None
    # Use the widest ring for UV arc length on the fabric sides.
    full=max(profiles,key=lambda k:k[1]+k[2])
    points=list(corners(full[1],full[2],full[4]))
    u=[offset]
    for i,b in enumerate(points):
        a=points[i-1]
        u.append(u[-1]+hypot(a[0]-b[0],a[1]-b[1])/w)
    for j,(y,hw,hd,d,r) in enumerate(profiles):
        pts=list(corners(hw,hd,r))
        ring=[p(x,z+d,y) for x,z in pts]
        if j==0 or j==len(profiles)-1:
            order=1 if j else -1
            g.face(ring[::order],mat,[((x+1)/w,(z+1)/h) for x,z in pts[::order]])
        if row:
            for i in range(len(ring)):
                vs=[row[i-1],row[i],ring[i],ring[i-1]]
                if piping and j==piping[0]:
                    g.face(vs,piping[1])
                else:
                    g.face(vs,mat,[(u[i],py/h),(u[i+1],py/h),(u[i+1],y/h),(u[i],y/h)])
        row=ring
        py=y

def _legs(g,p,sx,sz,height,radius,bend):
    for a in (-1,1):
        for b in (-1,1):
            row=None
            for t,r,curve in [(0,.69,1),(.12,.67,.73),(.47,.84,.17),(.73,.94,.015),(1,1,0)]:
                x=a*(sx+bend*curve*.21)
                v=b*(sz+bend*curve*(1 if b<0 else .27))
                ring=[p(x+radius*r*i,v+radius*r*j,t*height) for i,j in
                      [(-1,-1),(1,-1),(1,1),(-1,1)]]
                if row:g.loft(row,ring,WALNUT,False)
                row=ring

def _arm(g,p,a,mat,hw):
    # Taper the outer panel towards the seat. The top lip rises to meet
    # the back cushion. On the blue sofa the front ends in a tight scroll.
    blue=mat==NAVY
    width,height=TILES[mat]
    w=.092 if blue else .095
    prev=None
    for z,top,weight in [(-.322,.774,1),(-.171,.723,1),(-.024,.649,1),(.122,.615,1),
                         (.333,.614,1),(.377,.609,.96),(.391,.59,.84)]:
        y=top if not blue else top-.018
        x=hw-.5*w
        section=[(-.46,.934),(-.48,.36),(-.42,.045),(-.33,0),
                 (.37,0),(.45,.035),(.52,.85),(.55,.94),(.44,.989),
                 (.22,1),(-.16,1),(-.36,.983)]
        pts=[(a*(x+q*w*weight),.148+(y-.148)*k) for q,k in section]
        row=[p(u,z,v) for u,v in pts]
        if z in (-.322,.391):g.face(row,mat,[(u/width,v/height) for u,v in pts])
        # Unwrap across the whole arm, including the horizontal underside.
        stitch=[0.]
        for i,(u,v) in enumerate(pts):
            l,k=pts[i-1]
            stitch.append(stitch[-1]+hypot(l-u,k-v)/height)
        if prev:
            for i in range(len(row)):
                g.face([prev[i-1],prev[i],row[i],row[i-1]],mat,
                 [(pz/width,pt[i]),(pz/width,pt[i+1]),(z/width,stitch[i+1]),(z/width,stitch[i])])
        if blue:
            if prev:
                g.rod(p(a*(x+.003),pz,py-.018),p(a*(x+.003),z,y-.018),
                      .045,'243955',8)
            if z==.391:
                g.rod(p(a*x,z,y-.018),p(a*x,z+.022,y-.018),.047,'192943',12,.042)
                g.rod(p(a*x,z+.022,y-.018),p(a*x,z+.024,y-.018),.031,'9b8862',10,.025)
                g.rod(p(a*x,z+.024,y-.018),p(a*x,z+.029,y-.018),.023,'25354b',10,.018)
        prev=row
        pz,py,pt=z,y,stitch

def _seat(g,x,z,angle,blue=False):
    p=_place(x,z,angle)
    m=NAVY if blue else CREAM
    hw=1.03 if blue else .395
    seam='9e916f' if blue else 'cbb893'
    _legs(g,p,hw-.063,.306,.18,.027,.074)
    _pad(g,p,m,[(.147,hw-.033,.347,0,.02),(.161,hw-.009,.361,.001,.027),
                (.27,hw-.006,.364,.002,.028),(.319,hw-.028,.347,.001,.024)])
    # Slight rake on backrest and eased shoulders with a stitched lip.
    _pad(g,p,m,[(.148,hw-.035,.057,-.312,.021),(.226,hw-.008,.081,-.317,.03),
                (.404,hw-.004,.125,-.298,.047),(.51,hw-.003,.129,-.312,.045),
                (.719,hw,.116,-.357,.051),(.879,hw,.098,-.387,.044),
                (.941,hw-.009,.079,-.4,.034),(.95,hw-.012,.073,-.401,.031),
                (.956,hw-.014,.069,-.402,.03),(.97,hw-.028,.055,-.402,.024)],(8,seam),.163)
    # One long seat cushion, edged in cord, as in photograph 02.
    b=hw-.096
    _pad(g,p,m,[(.309,b-.016,.26,.102,.029),(.325,b,.277,.103,.037),
                (.342,b,.285,.104,.041),(.416,b,.285,.104,.041),
                (.422,b+.001,.286,.104,.042),(.44,b-.012,.274,.104,.04),
                (.452,b-.038,.252,.104,.041)],(4,seam),.485)
    for side in [-1,1]:_arm(g,p,side,m,hw)

def _table(g,x,z,papers=False):
    p=_place(x,z)
    _legs(g,p,.298,.182,.538,.023,.023)
    for side in (-1,1):
        g.box(*p(0,.178*side,.491),.596,.026,.077,WALNUT)
        g.box(*p(.298*side,0,.491),.026,.363,.077,WALNUT)
    g.box(*p(0,0,.537),.658,.427,.026,WALNUT)
    g.box(*p(0,0,.552),.673,.439,.01,COCOA)
    if papers:
        for j,(u,v,angle,color) in enumerate([(.133,-.045,-.131,'317365'),(.16,.046,.264,'e0cdaa')]):
            g.box(*p(u,v,.559+j*.004),.147,.177,.003,color,angle)
            g.rod(p(u,v,.561+j*.004),p(u,v,.5617+j*.004),.034,'b85739',12)


def _plant(g,x,z,scale=1,white=False,seed=0):
    # Small folded leaf blades arching outwards from a common crown.
    col='c1bcaa' if white else '352728'
    def pt(u,v,h):return (x+u*scale,z+v*scale,FLOOR+h*scale)
    for a,b,r,t in [(0,.037,.117,.119),(.037,.287,.119,.173),(.287,.304,.18,.18)]:
        g.rod(pt(0,0,a),pt(0,0,b),r*scale,col,12,t*scale)
    g.rod(pt(0,0,.305),pt(0,0,.306),.155*scale,'34291b',12)
    for j in range(26 if not white else 36):
        rot=2.4*j+seed+.073*sin(4.55*j)
        c,s=cos(rot),sin(rot)
        t=(j*.41421356237+seed*.131)%1
        reach=.12+.241*t
        h=.767-.268*t
        width=(.023 if white else .055)*(.79+.52*t)
        m=('546b31','3b5127','556737','708341','445a27')[j%5]
        previous=None
        for u,v,f in [(0,.303,.06),(.37,h-.058,.49),(.69,h,1),(.91,h-.044,.66),(1,h-.106-.061*t,.016)]:
            q=.019+u*reach
            row=[pt(q*c-w*width*f*s,q*s+w*width*f*c,v-.026*abs(w)*f) for w in (-1,0,1)]
            if previous:
                for k in [0,1]:g.face([previous[k],previous[k+1],row[k+1],row[k]],m)
            previous=row

def _drape(g,x,side):
    # Tightly spaced pleats spread from the tie towards the crown and hem.
    # The actual sill projects to z=10.125, clear of the cloth folds.
    last=None
    for y,inner,outer,depth in [
            (4.368,.558,.921,.041),(4.64,.579,.91,.039),
            (5.15,.604,.883,.029),(5.46,.614,.861,.026),
            (5.534,.628,.843,.023),(5.605,.612,.851,.026),
            (5.735,.578,.869,.032),(6.22,.476,.872,.041),
            (6.89,.262,.87,.046),(7.41,.096,.875,.052),(7.8,.007,.879,.048)]:
        row=[]
        for i in range(31):
            u=i/30
            a=10*pi*u+.22*(y-5.45)*sin(pi*u)
            px=x+side*(inner+(outer-inner)*u)
            py=y+(.013*cos(a) if y<4.4 else 0)
            if y>7.6:py=7.72-.244*((px-x)/.92)**2
            pz=10.074+depth*(.85*cos(a)+.14*cos(a*2))+.003*sin(7*a)
            row.append((px,pz,py))
        if last:
            for j in range(30):
                m=('944f42','af6253','bf7059','b66955','9f584a','8f483a')[j%6]
                g.face([last[j],last[j+1],row[j+1],row[j]],m)
        last=row
    # Soft persimmon satin cuff with gold cord and a return to the wall.
    def cuff(t,f):
        return (x+side*(.585+.307*t),10.026+.052*((t-.5)*2)**4,
                5.552-.044*sin(pi*t)+.06*t+f)
    for i in range(10):
        a,b=i*.1,(i+1)*.1
        g.face([cuff(a,-.041),cuff(b,-.041),cuff(b,.041),cuff(a,.041)],'a76048')
        for off in (-.037,.037):
            g.face([cuff(a,off-.004),cuff(b,off-.004),cuff(b,off+.004),cuff(a,off+.004)],'d8ab65')
    for t in (0,1):
        a,b=cuff(t,-.04),cuff(t,.04)
        g.face([a,b,(b[0],10.12,b[2]),(a[0],10.12,a[2])],'995242')
    g.rod(cuff(1,.019),(x+.955*side,10.36,5.658),.011,'brass',6)

def _crown(g,x):
    """Arched pelmet with ivory foliage in relief over a recessed dark ground."""
    def point(u,v,z):
        return (x+u,z,7.62-.244*(u/.92)**2+v)
    def strip(t,b,depth,mat,rise=0):
        for i in range(24):
            a,bx=-.92+i*1.84/24,-.92+(i+1)*1.84/24
            g.face([point(a,t,depth),point(bx,t,depth),point(bx,b,depth+rise),
                    point(a,b,depth+rise)],mat)
    strip(.0,.184,9.994,'784839')
    strip(-.019,.011,9.971,'cream')
    strip(.165,.194,9.969,'cream')
    strip(.194,.207,9.969,'cream',.032)
    for s in (-1,1):
        u=.92*s
        g.face([point(u,-.018,9.968),point(u,.194,9.968),
                point(u,.194,10.36),point(u,-.018,10.36)],'cream')
        v=.857*s
        g.face([point(v,-.018,9.968),point(v,.194,9.968),
                point(u,.194,9.968),point(u,-.018,9.968)],'cream')
    for i in range(-4,5):
        centre=i*.189
        def leaf(u,v,dx,dy,w):
            length=hypot(dx,dy)
            a,b=-dy/length*w,dx/length*w
            def p(t,q,d):
                return point(centre+u+t*dx+a*q,v+t*dy+b*q,d)
            for side in (-1,1):
                seq=[p(0,0,9.972),p(.408,side,9.981),p(.76,side*.73,9.981),p(1,0,9.972)]
                g.face(seq,'cream' if side>0 else 'trim')
        leaf(0,.012,0,.159,.024)
        for s in (-1,1):
            leaf(0,.034,.094*s,.035,.023)
            leaf(0,.067,.083*s,.088,.024)
            leaf(.032*s,.04,.041*s,-.037,.013)
        g.rod(point(centre,.037,9.979),point(centre,.037,9.958),.024,'cream',8,.012)

def _curtains(g):
    g.group('South gallery | gathered curtains')
    for x in (-6.38,-3.19,0,3.19,6.38):
        for side in (-1,1):_drape(g,x,side)
    g.group('South gallery | carved pelmets')
    for x in (-6.38,-3.19,0,3.19,6.38):_crown(g,x)


def seating(g):
    from foyer_mesh import colors
    colors.update(chintz='1e3555',damask='f3e5c7')
    for side,name,x in [(-1,'West',1.36),(1,'East',2.41)]:
        g.group('South gallery | '+name+' sofa')
        _seat(g,x,CENTRE,side*pi/2,True)
        g.group('South gallery | '+name+' armchairs')
        for turn in [-1,1]:
            _seat(g,-.59 if side<0 else 4.52,CENTRE+.86*turn,-side*(pi/2+.308*turn))
        g.group('South gallery | '+name+' table')
        _table(g,-.69 if side<0 else 4.62, CENTRE,side<0)
    g.group('South gallery | planters')
    _plant(g,1.885,6.08)
    _plant(g,1.885,8.64,white=True,seed=2)
    _plant(g,6.97,9.40,1.03,seed=1)
    _curtains(g)

if __name__=='__main__':textiles()
