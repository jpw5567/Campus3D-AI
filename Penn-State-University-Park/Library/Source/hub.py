"""HUB–Robeson Center and Bookstore. Local +Y points out toward the lawn.

OPP 1113 and 1172. See References/hub/notes.md for the survey, sources,
the distinction between 1955 and later volumes, and areas of uncertainty.
"""
from kit import Kit
from math import sin,cos,pi,hypot,atan2,sqrt,ceil

X,Z,A=326.68248194,-26.23693974,-.7745
ENTRANCE=(-26.702,-35.404)
LAMP=(-26.91,-38.127,6.486)
SHOTS=[
 ['hub','HUB',-15.71,92,3.7,-18.61,21,6.61,53],
 ['hpollock','Pollock Rd',-19.37,-59.18,0,-27.13,-41,6.25,55],
 ['hdoors','Entrance',-15.73,-47.21,0,-26.95,-39.52,6.32,64],
 ['hterrace','Terrace',-27.7,38.08,0,-11.31,24.6,1.73,67],
 ['hheritage','Heritage',6.41,68.1,3.88,29.35,36.73,4.63,56],
 ['hsteps','Steps',57.6,50.9,0,45.57,40.89,-.21,67],
 ['hstore','Bookstore',94.44,-4.57,2.46,75.88,-7.5,4.06,56],
 ['hglass','Canopy',88.74,22.22,12.16,47.51,2.82,6.32,51],
 ['hsky','Roof',79,135,91,8,3,4,56]]
SOLIDS=[];TEXTS=[];RAILS=[];ROUTES=[];parts={}
brick='ffffff BotBrick'
br2='dac0a3 Brick'
iron='26313b Iron'
steel='858f99 Steel'
chrome='c5c8c5 Zinc'
white='e2e1dc Trim'
roof='393d48 Slate'
rubber='545862 Slate'
concrete='b3aa9e Concrete'
stone='d6c8b4 Stone'
terr='aa533b Trim'
groove='71372a Trim'
slate='525056 Fieldstone'
clear='99c6d1 DoorGlass'
blue='455f6e Glass'
glaze='618694 Glass'
light='eadcac Globe'
walk='ccc1b1 Paving'
tile='b88068 Paving'
dark='38404a Iron'
def section(name):
    global g
    g=Kit(name)
    parts[name]=g.groups
def B(m,x,y,h,w,d,t,b=0):
    g.group(m);g.box(x,y,h,w,d,t,b)
def C(m,x,y,h,r,t,top=None,n=12):
    g.group(m);g.cyl(x,y,h,r,t,n,top)
def rod(m,p,q,r=.025,n=6):
    g.group(m);g.rod(p,q,r,n)
def solid(x,y,w,d,a,b):SOLIDS.append([x,y,w,d,a,b])
def lerp(p,q,f):
    return tuple(a+(b-a)*f for a,b in zip(p,q))
def face(m,v):
    g.group(m);g.poly(v)
def cap(m,v):
    if sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(v,v[1:]+v[:1]))<0:v=v[::-1]
    face(m,v)
def prism(m,pts,l,h,top=None):
    """Convex wall footprint, level cap. Use the cap material for walking."""
    if sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(pts,pts[1:]+pts[:1]))<0:pts=pts[::-1]
    for p,q in zip(pts,pts[1:]+pts[:1]):
        face(m,[(*p,l),(*q,l),(*q,h),(*p,h)])
    face(top or m,[(*p,h) for p in pts])
    face(m,[(*p,l) for p in reversed(pts)])
def linebox(m,p,q,width,lo,hi):
    x,y=q[0]-p[0],q[1]-p[1]
    if hypot(x,y)<.00001:return
    a,b=-y*width/(2*hypot(x,y)),x*width/(2*hypot(x,y))
    prism(m,[(r[0]+s*a,r[1]+s*b) for r,s in [(p,-1),(q,-1),(q,1),(p,1)]],lo,hi)
def floorpoly(pts,base,m=walk):
    cap(m,pts)
    for p,q in zip(pts,pts[1:]+pts[:1]):
        face(concrete,[(*p[:2],base),(*q[:2],base),q,p])
        face(concrete,[(*q[:2],base),(*p[:2],base),p,q])
def strips(poly,hi,step=1.35,lo=-25):
    # A stack of tight horizontal slices follows oblique and curved walls
    # without filling adjacent paths with a single solid bounding box.
    a=min(p[1] for p in poly);b=max(p[1] for p in poly)
    n=max(1,ceil((b-a)/step));step=(b-a)/n
    for j in range(n):
        y=a+(j+.5)*step
        xs=sorted(p[0]+(y-p[1])*(q[0]-p[0])/(q[1]-p[1])
                  for p,q in zip(poly,poly[1:]+poly[:1]) if min(p[1],q[1])<=y<max(p[1],q[1]))
        for u,v in zip(xs[::2],xs[1::2]):
            if v>u:solid((u+v)/2,y,v-u,step+.002,lo,hi)
def block(poly,hi,mat=brick,rmat=roof,clip=True):
    prism(mat,poly,-10,hi,rmat)
    for p,q in zip(poly,poly[1:]+poly[:1]):
        linebox(chrome,p,q,.226,hi-.095,hi+.177)
    if clip:strips(poly,hi)
def rail(p,q,n=None,m=steel):
    RAILS.append([*p,*q])
    a,b=[(x,y,h-.024) for x,y,h in (p,q)]
    rod(m,a,b,.029,8)
    count=n or max(1,round(hypot(p[0]-q[0],p[1]-q[1])/1.65))
    for j in range(count+1):
        x,y,h=lerp(a,b,j/count)
        C(m,x,y,h-.512,.022,1.028,n=7)
    rod(m,(*a[:2],a[2]-.52),(*b[:2],b[2]-.52),.018)

class Wall:
    """Surface-local axes. Horizontal u runs left to right as seen from outdoors."""
    def __init__(self,a,b):
        self.a=a;self.b=b
        dx=b[0]-a[0];dy=b[1]-a[1];self.w=hypot(dx,dy)
        self.c=dx/self.w;self.s=dy/self.w
    def p(self,u,d=0):return self.a[0]+self.c*u-self.s*d,self.a[1]+self.s*u+self.c*d
    def box(self,m,u,v,l,h,d=0,t=.12):
        linebox(m,self.p(u,d),self.p(v,d),t,l,h)
    def label(self,u,h,w,t,s,d=.26,engraved=False):
        TEXTS.append([*self.p(u,d),h,w,t,s,engraved,atan2(self.s,self.c)])
    def panels(self,u,v,l,h,n,r=2,d=.083,m=blue,metal=steel):
        self.box(m,u,v,l,h,d,.066)
        for j in range(n+1):
            x=u+(v-u)*j/n
            self.box(metal,x-.042,x+.042,l,h,d+.077,.135)
        for j in range(r+1):
            z=l+(h-l)*j/r
            self.box(metal,u-.046,v+.046,z-.039,z+.039,d+.078,.124)
    def clay(self,u,v,l,h,d=.158):
        self.box(terr,u,v,l,h,d,.212)
        n=max(1,round((h-l)/.347))
        for j in range(1,n):
            z=l+(h-l)*j/n
            self.box(groove,u,v,z-.011,z+.011,d+.107,.012)
        for j in range(1,max(1,round((v-u)/1.52))):
            x=u+(v-u)*j/round((v-u)/1.52)
            self.box(groove,x-.011,x+.011,l,h,d+.109,.013)
    def doors(self,u,z,n=2,d=.13,m=chrome):
        a=u-.528*n
        self.box(iron,a-.117,a+n*1.056+.117,z,z+2.803,d,.175)
        for j in range(n):
            x=a+.528+1.056*j
            self.box(m,x-.513,x+.513,z+.045,z+2.286,d+.123,.101)
            self.box('3f5862 Glass',x-.427,x+.427,z+.228,z+2.194,d+.193,.063)
            self.box(blue,x-.481,x+.481,z+2.308,z+2.745,d+.089,.067)
            self.box(m,x-.518,x+.518,z+1.064,z+1.161,d+.23,.078)
            t=x+(.353 if j%2==0 else -.353)
            rod(m,(*self.p(t,d+.353),z+.846),(*self.p(t,d+.353),z+1.352),.024,8)
            for k in (.861,1.338):
                rod(m,(*self.p(t,d+.256),z+k),(*self.p(t,d+.353),z+k),.023,7)
            self.box(white,x-.187,x+.187,z+1.434,z+1.54,d+.236,.028)
        self.box(stone,a-.143,a+n*1.056+.143,z-.031,z+.031,d+.20,.464)
def pollock():
    section('100  Pollock Road entrance')
    # Arched canopy on the 2000 entrance. The south part steps down before
    # meeting the long slab. Profiles read H 11.36 and H 9.56 respectively.
    w=Wall((-21.91,-44.19),(-32.76,-43.37))
    u=w.w/2
    # Pollock Road, Onward State DSC_8135 and Kyra Birmingham's winter
    # night photograph. The broad barrel roof floats over an open square.
    # In local wall coordinates, d=0 is the outside of the porch and the
    # doors are behind it. Aerial laser returns show pier faces at depths
    # close to 1, 3 and 10 m. The leaf and trim dimensions are estimates.
    rear=-9.46
    xoff=3.985
    sz=1.14
    def pier(x,d,top,lit=True):
        w.box(brick,x-sz/2,x+sz/2,2.64,top,d,sz)
        w.box(stone,x-.60,x+.60,2.56,3.392,d,1.20)
        for level,depth in [(7.941,1.29),(top,1.276)]:
            w.box(stone,x-depth/2,x+depth/2,level-.057,level+.055,d,depth)
        if lit:
            a=d+.625
            w.box(iron,x-.155,x+.155,4.991,5.762,a,.116)
            w.box(light,x-.113,x+.113,5.023,5.731,a+.083,.109)
            for z in [5.025,5.185,5.554,5.731]:
                w.box(chrome,x-.142,x+.142,z-.015,z+.015,a+.164,.054)
        solid(*w.p(x,d),1.243,1.243,-12,top)
    def silver(x,d,r,start,end,hit=True):
        p=w.p(x,d)
        C(chrome,*p,(start+end)/2,r,end-start,n=14)
        if hit:
            solid(*p,r*1.93,r*1.93,-10,end)
            for z in [3.4,5.0,7.09]:
                C(steel,*p,z,r+.006,.027,n=14)
    for t in (-1,1):
        x=u+t*xoff
        for d in (-.741,-2.772):
            pier(x,d,9.079,d> -1.)
            silver(x,d,.334,9.05,10.54,False)
        silver(x,-1.761,.204,2.688,10.521)
        silver(u+t*1.131,-1.761,.228,2.697,10.962)
        pier(x,rear+.14,8.53)
        silver(x,rear+.14,.304,8.51,10.517,False)
        # The side lintel spans from the inner front pier to the entrance.
        p,q=w.p(x,rear+.14),w.p(x,-2.77)
        side=Wall(p,q) if t<0 else Wall(q,p)
        for j in range(3):
            a,b=side.w*j/3,side.w*(j+1)/3
            side.box(stone,a+.012,b-.012,6.964,7.92,0,.543)
            side.box(chrome,a+.053,b-.053,7.942,8.051,.156,.142)
        side.box(concrete,.019,side.w-.019,6.883,6.973,0,.553)
        side.label(side.w/2,7.433,4.39,.415,'HUB–Robeson Center',.293,True)
        # Receptacle placements are shared through outdoor_placements.json.
    # Clad transom and six glazed door leaves behind the full-depth porch.
    w.box(brick,0,w.w,1.19,9.873,rear-1.578,2.926)
    w.panels(.10,w.w-.1,2.747,5.715,9,1,rear-.048,blue,chrome)
    w.doors(u,2.735,6,rear+.092)
    w.panels(u-3.42,u+3.42,5.55,9.997,6,4,rear+.078,'38707a Glass',chrome)
    for t in (-1,1):
        silver(u+t*1.058,rear+.422,.168,2.711,10.859,False)
        x=u+t*5.244
        p,q=w.p(x,-12.49),w.p(x,rear-.02)
        side=Wall(p,q) if t<0 else Wall(q,p)
        side.panels(0,side.w,3.15,9.98,2,3,.28,glaze,chrome)
        side.box(stone,0,side.w,6.437,6.798,.33,.36)
    strips([w.p(0,rear+.262),w.p(w.w,rear+.262),w.p(w.w,-12.114),w.p(0,-12.114)],10.291,.29)
    # Segmented stone arches and silver tie beams. No glass at the
    # outer arch. The roof-bearing posts are visible through the arch.
    for d in (-.741,rear+.184):
        for j in range(24):
            a=j/12-1;b=(j+1)/12-1
            def arch(f,q):return (*w.p(u+3.496*f,d+q),7.241-.65*f*f)
            base=[arch(a,-.296),arch(b,-.296),arch(b,.296),arch(a,.296)]
            top=[(*pt[:2],7.936) for pt in base]
            cap(stone,top)
            face(stone,base[::-1])
            for k in range(4):
                if k%2==0 and j not in (0,23):continue
                face(stone,[base[k-1],base[k],top[k],top[k-1]])
            if j in (8,16):
                p=arch(a,.304)
                rod(concrete,p,(*p[:2],7.94),.013)
        w.box(chrome,u-3.97,u+3.97,9.671,9.867,d,.211)
    for t in (-1,1):
        x=u+t*xoff
        w.box(chrome,x-.084,x+.084,9.493,9.684,-5.01,8.92)
    for d in (-2.772,-5.838):
        w.box(chrome,u-3.99,u+3.99,9.494,9.665,d,.181)
    solid(*w.p(u,-5.132),8.41,9.256,9.87,11.365)
    solid(*w.p(u,-.741),7.044,.591,6.77,7.93)
    for a,b,h0,d in [(0,-15.64,11.368,.52),(-15.64,-35.22,9.611,.36)]:
        for j in range(24):
            def pt(k,q):
                f=k/12-1
                return (*w.p(u+6.003*f,q),h0-1.067*f*f)
            p=[pt(j,a+.75),pt(j+1,a+.75),pt(j+1,b),pt(j,b)]
            cap(chrome,p)
            low=[(x,y,z-d) for x,y,z in p]
            face('b7a893 Trim' if a==0 else slate,low)
            for i in (0,1,2,3):
                if i%2==0 and j not in [0,23]:continue
                face(white,[low[i-1],low[i],p[i],p[i-1]])
                face(white,[low[i],low[i-1],p[i-1],p[i]])
            rod(steel,p[0],p[3],.032)
            if a==0 and 2<=j<22:
                top0,top1=pt(j,rear),pt(j+1,rear)
                v=[(*t[:2],t[2]-.49) for t in (top0,top1)]
                face(glaze,[(*v[0][:2],9.967),v[0],v[1],(*v[1][:2],9.967)])
                if j%2==0:rod(chrome,(*v[0][:2],9.976),v[0],.041)
    for t in (-1,1):
        for d in (-3.64,-7.32):
            p=w.p(u+t*2.155,d)
            C(steel,*p,10.68,.192,.081,n=12)
            C(light,*p,10.634,.147,.022,n=12)
    # Carry the existing accessible approach under the roof, and ease
    # both open sides down towards the plazas. Avoid a step at the arch.
    for a,b,h1,h2 in [(rear,-.21,2.735,2.735),(-.21,6.73,2.735,2.559)]:
        floorpoly([(*w.p(-1,a),h1),(*w.p(w.w+1,a),h1),
                   (*w.p(w.w+1,b),h2),(*w.p(-1,b),h2)],1.797,tile)
    for a,b in [(-1,-2.72),(w.w+1,w.w+2.72)]:
        floorpoly([(*w.p(a,-.21),2.735),(*w.p(a,6.73),2.559),
                   (*w.p(b,7.59),2.378),(*w.p(b,-.21),2.468)],1.783,tile)
        floorpoly([(*w.p(a,rear),2.735),(*w.p(a,-.21),2.735),
                   (*w.p(b,-.21),2.468),(*w.p(b,rear),2.586)],1.783,tile)
    floorpoly([(*w.p(-1,6.73),2.559),(*w.p(w.w+1,6.73),2.559),
               (*w.p(w.w+2.72,7.59),2.378),(*w.p(-2.72,7.59),2.378)],1.783,tile)
    ROUTES.append(['Pollock doors',[[-27.53,-49.61],[-27.53,-45.12],list(ENTRANCE)],2.735])
    ROUTES.append(['Pollock cross-porch',[list(w.p(-.68,-5.56)),list(w.p(w.w+.68,-5.56))],2.735])
    # Fine joints mark the paver courses without generating thousands
    # of solid bricks. Keep these overlays clear of the walkable mesh.
    for a,b,lo,hi in [(rear,-.21,2.735,2.735),(-.21,6.73,2.735,2.559)]:
        def ground(x,z):return (*w.p(x,z),lo+(hi-lo)*(z-a)/(b-a)+.0035)
        for i in range(1,round((b-a)/.235)):
            d=a+i*.235
            if d+.015>=b:break
            cap('996553 Trim',[ground(x,z) for x,z in [(-1,d),(w.w+1,d),(w.w+1,d+.014),(-1,d+.014)]])
        for i in range(1,29):
            x=-1+i*.444
            cap('a4715d Trim',[ground(x,a),ground(x+.01,a),ground(x+.01,b),ground(x,b)])

def north():
    section('101  North wings')
    p=[(-65.1,-3.9),(-66.36,-23.05),(-49,-23.72),(-48.63,-31.48),(-40,-31.4),(-32.05,-31.72),
       (-21.02,-32.71),(-13.45,-33.53),(-5.08,-34.97),(-2.36,-9.15)]
    # The north edge curves slightly toward the glazed portal.
    block(p,6.763,brick)
    block([(-69.54,-35.12),(-48.6,-35.16),(-48.59,-22.91),(-69.5,-23.03)],8.751,brick)
    block([(-5.43,-38.31),(2.93,-39.64),(2.6,-41.96),(42.26,-48.453),(45.02,-31.99),(4,-24.37),(-3.83,-21.15)],10.755,brick,'9a8c81 Slate')
    for a,b in [(p[4],p[3]),(p[5],p[4]),(p[7],p[6]),(p[8],p[7])]:
        w=Wall(a,b)
        w.panels(.17,w.w-.17,2.981,6.152,5,2,.062)
        for j in range(2):
            x=.111+j*(w.w-.222)
            w.box(brick,x-.321,x+.321,2.531,6.68,.077,.314)
        w.box(stone,0,w.w,6.131,6.68,.114,.352)
    w=Wall((-48.61,-35.144),(-69.49,-35.129))
    w.panels(1.2,18.9,3.319,7.956,8,2,.16,blue,chrome)
    for i in range(5):w.box(brick,1+i*4.43,1.472+i*4.43,2.179,8.563,.161,.579)
    w.box(stone,-.349,21.26,8.104,8.643,.216,.919)
    w=Wall((42.24,-48.47),(2.59,-41.96))
    for i in range(8):
        w.box(br2,4.974*i,4.974*i+.324,1.763,9.983,.087,.316)
    w.box(stone,.03,w.w-.04,9.862,10.226,.07,.344)
    w.box(slate,0,w.w,1.468,2.237,.099,.343)
    q=[(-2.09,-36.17),(4.69,-37.08),(6.223,-26.772),(-.902,-26.031)]
    prism(steel,q,10.67,14.451,rubber)
    for j in range(3):B(iron,1.117+j*1.624,-31.218,14.527,1.087,1.478,.172)
    for x in [-43.36,-40.27,-36.74,-17.3,-13.206,-6.251]:
        y=-48.78+cos(x)*1.83
        B(concrete,x,y,2.753,.584,.603,.546,.031)

def central():
    section('102  Hetzel Union')
    # Original long curtain wall is set 4.58 degrees off the campus frame.
    p=[(-77.59,-2.5),(11.823,-9.786),(14.57,8.09),(-76.16,14.728)]
    block(p,13.924,brick)
    # Stop the common core behind the two stepped terrace wings. This
    # leaves room for the returns and recesses in the OPP footprint.
    block([(-45.256,11.40),(11.63,7.22),(12.601,20.18),(-44.033,24.398)],13.881,brick)
    for a,b in [(p[0],p[3]),(p[3],(-53.95,12.95)),(p[1],p[0])]:
        w=Wall(a,b)
        n=round(w.w/4.865)
        for i in range(n):
            u=i*w.w/n;v=u+w.w/n
            for j in range(3 if n<7 else 2):
                z=2.87+3.698*j if n<7 else 7.2+3.133*j
                w.panels(u+.316,v-.301,z,z+2.254,3,1,.12,blue,chrome)
                w.box(stone,u+.21,v-.19,z-.131,z+.034,.173,.336)
            w.box(stone,u-.016,u+.228,6.93,13.209,.081,.244)
        w.box(white,0,w.w,13.264,13.911,.127,.83)
    # Long rooflight above the south dining elevation.
    a=(-35,13.74);b=(-1.02,11.047);w=Wall(a,b)
    for j in range(24):
        u=w.w*j/24;v=w.w*(j+1)/24
        for t in [-1,1]:
            cap(glaze,[(*w.p(u,0),15.105),(*w.p(v,0),15.105),
                       (*w.p(v,t*1.931),14.027),(*w.p(u,t*1.931),14.027)])
            rod(chrome,(*w.p(u,0),15.117),(*w.p(u,t*1.931),14.037),.054)
    rod(chrome,(*a,15.13),(*b,15.13),.073)
    for x,y in [(-70.4,9.88),(-65.21,9.236),(-51.137,1.78),(-33.949,4.8),(-14.72,2.79),(1.572,-4.332)]:
        B(steel,x,y,14.106,.89,.816,.41)
        B(chrome,x,y,14.332,.983,.961,.139)
    # South dining elevation. Onward State IMG_1043, March lawn photos
    # and Night-time-campus-2024-Kyra-Birmingham-07 agree on a glazed
    # vertical bay, brick-framed dining rooms and continuous upper band.
    w=Wall((-34.733,26.06),(10.115,22.411))
    tower=12.64
    glass='578593 Glass'
    darkglass='345565 Glass'
    def wing(a,b,back,top,front):
        poly=[w.p(a,back),w.p(b,back),w.p(b,front),w.p(a,front)]
        prism(brick,poly,-5.609,top,roof)
        strips(poly,top,.32)
    wing(-9.39,7.36,-2.831,13.996,-.319)
    wing(18.34,w.w,-2.785,13.998,-.285)
    wing(7.33,18.38,-2.911,13.979,-2.173)
    # The central front piers project beyond the upper windows. Panels
    # on both angled returns follow the notches in the footprint.
    wing(9.766,15.86,-2.411,8.354,-.217)
    for a,b in [(7.33,9.77),(15.86,18.34)]:
        # Reflect the angled return order to keep panels facing the lawn.
        back=a+.81 if a<10 else b-.81
        tip=a if a<10 else b
        j=w.p(back,-2.036)
        k=w.p(tip,-.29)
        side=Wall(k,j) if a<10 else Wall(j,k)
        for lo,hi in [(-1.08,2.047),(3.21,7.942),(9.312,10.941),(11.563,13.047)]:
            side.panels(.001,side.w-.001,lo,hi,2,2,.019,glass,chrome)
            side.box(white,0,side.w,hi,hi+(.385 if hi<12 else 1.308),.001,.194)
        w.panels(a,b,-1.066,13.317,2,7,-1.981,glass,chrome)
        for lo,hi in [(2.062,3.197),(7.938,9.312),(10.933,11.562),(13.064,14.308)]:
            w.box(white,a,b,lo,hi,-1.821,.181)
        if a<10:poly=[k,j,w.p(a,-2.283)]
        else:poly=[j,k,w.p(b,-2.283)]
        prism(brick,poly,-4,13.979,roof)
        strips(poly,13.98,.29)
    # One central aluminium door set. The adjacent openings in the
    # terrace photograph are dining windows, not another doorway.
    w.panels(10.597,15.081,-1.098,1.831,4,1,-.157,darkglass,chrome)
    w.doors(tower,-1.157,2,.042)
    w.box(white,tower-.112,tower+.112,1.924,2.087,.042,.132)
    w.panels(10.603,15.019,3.111,6.834,3,2,-.163,glass,chrome)
    for x in [10.212,15.364]:
        w.box(brick,x-.496,x+.496,-2.79,8.404,-.232,.618)
        w.box(stone,x-.547,x+.547,8.371,8.481,-.238,.682)
        w.box(steel,x-.115,x+.115,1.004,1.733,.142,.133)
        w.box(light,x-.068,x+.068,1.087,1.646,.214,.041)
    for a,b,n in [(-.041,7.364,4),(18.31,44.982,13)]:
        w.panels(a,b,11.556,13.105,n,2,-.224,glass,white)
        w.box(white,a,b,13.143,14.327,-.131,.602)
        w.box(steel,a-.021,b+.021,14.277,14.428,-.146,.676)
        for j in range(1,n):
            loc=a+(b-a)*j/n
            w.box(chrome,loc-.012,loc+.012,13.191,14.298,.183,.026)
    # Four main bays to the east. The broad end is unglazed below the
    # clerestory. Each glazed bay has a white spandrel and upper split sash.
    for left,right in [(2.14,7.35),(19.721,24.434),(24.434,29.309),
                       (29.309,34.187),(34.187,39.071)]:
        a,b=left+.524,right-.524
        w.panels(a,b,-.916,1.938,3,1,-.152,darkglass,chrome)
        w.panels(a,b,3.19,7.061,2,3,-.167,blue,chrome)
        w.box(white,a,b,7.074,8.688,-.041,.307)
        w.panels(a,b,8.712,10.444,4,2,-.163,glass,chrome)
        u=(a+b)/2
        w.box(chrome,u-.098,u+.098,8.696,10.452,-.036,.227)
        w.box(stone,a-.003,b+.003,3.061,3.175,-.029,.285)
        w.box(brick,a,b,10.487,11.589,-.14,.424)
        w.box(stone,a,b,11.562,11.641,-.155,.48)
        w.box(steel,a-.051,b+.051,1.887,2.033,.098,.527)
        for x in (left,right):
            if x==left and x>20:continue
            w.box(brick,x-.542,x+.542,-2.052,11.609,-.186,.567)
            w.box(stone,x-.562,x+.562,11.58,11.654,-.187,.623)
            w.box(stone,x-.579,x+.579,8.489,8.621,-.196,.639)
            w.box(steel,x-.097,x+.097,1.006,1.722,.142,.128)
            w.box(light,x-.061,x+.061,1.066,1.665,.217,.046)
    # The April 2025 LiDAR profile records the crown near H 17.45 m,
    # recessed 1.2 m behind the adjacent brick faces. A shallow barrel
    # vault runs back to station -9.7. Keep the clear glazed upper storey.
    w.box(dark,tower-2.792,tower+2.792,8.023,16.314,-5.678,7.82)
    w.panels(tower-2.231,tower+2.231,8.344,16.366,3,7,-1.658,'669ca4 Glass',white)
    w.box(white,tower-2.249,tower+2.249,9.956,11.268,-1.521,.291)
    for i in (-1,1):
        x=tower+i*2.492
        w.box(white,x-.199,x+.199,8.337,16.465,-1.612,.544)
        w.box(brick,x-.506,x+.506,8.373,13.349,-1.236,.568)
        w.box(stone,x-.533,x+.533,13.321,13.414,-1.244,.628)
        p,q=w.p(tower+i*2.782,-9.472),w.p(tower+i*2.782,-1.79)
        side=Wall(p,q) if i<0 else Wall(q,p)
        side.panels(0,side.w,14.046,16.303,5,2,.104,glass,chrome)
    for j in range(20):
        def cp(k,d):
            f=k/10-1
            return (*w.p(tower+3.404*f,d),17.426-.819*f*f)
        p=[cp(j,-1.196),cp(j+1,-1.196),cp(j+1,-9.624),cp(j,-9.624)]
        low=[(x,y,z-.367) for x,y,z in p]
        cap(chrome,p)
        face(steel,low)
        for i in (0,1,2,3):
            if i%2==0 and j not in (0,19):continue
            face(white,[low[i],low[i-1],p[i-1],p[i]])
        if 2<=j<18:
            for d in (-1.634,-9.538):
                a,b=cp(j,d),cp(j+1,d)
                pane=[(*a[:2],16.302),(*b[:2],16.302),(*b[:2],b[2]-.363),(*a[:2],a[2]-.363)]
                face(glass,pane[::-1] if d>-2 else pane)
        if j%2==0:rod(steel,p[0],p[3],.019)
    solid(*w.p(tower,-5.483),5.56,8.15,13.89,17.11)
    # Western annex with a round end and narrow exterior return.
    block([(-65.9,22.2),(-35.96,19.736),(-34.03,34.808),(-64.66,37.31)],10.615)
    block([(-53.98,12.515),(-43.97,11.39),(-43.101,21.229),(-53.312,21.99)],8.458)
    w=Wall((-59.5,39.14),(-38.69,37.57))
    w.box(brick,0,w.w,-5.4,9.462,-1.238,2.503)
    for i in range(5):
        u=i*w.w/5
        for j in range(3):w.panels(u+.325,u+3.837,-1.43+j*3.525,1.26+j*3.525,2,2,.11,blue,chrome)
        w.box(stone,u-.114,u+.148,-2.601,9.355,.09,.424)
    solid(-49.07,36.981,20.632,1.964,-12,9.544)
    C(brick,-61.361,29.645,1.956,6.354,14.34,n=32)
    C(chrome,-61.361,29.645,9.236,6.45,.264,n=32)
    solid(-66.16,29.361,2.365,7.743,-10,9.232)

def heritage():
    section('103  Heritage Hall')
    def pt(a,w=0):
        x=(19.3+w)*cos(a);y=(12.18+w)*sin(a)
        return (32.45+.802*x-.598*y,30.50+.598*x+.802*y)
    pts=[pt(i*pi/32) for i in range(64)]
    block(pts,11.75,brick,roof,False)
    strips(pts,11.75,.53)
    for i in range(64):
        a=i*pi/32;b=a+pi/32
        w=Wall(pt(b),pt(a))
        w.box(white,-.049,w.w+.049,10.61,11.751,.173,.72)
        w.box(chrome,-.082,w.w+.082,11.61,11.837,.192,.833)
        if 8<=i<28:
            w.panels(0,w.w,-1.03,2.39,1,2,.124,glaze,chrome)
            w.box(white,-.03,w.w+.03,2.38,3.069,.12,.617)
            w.panels(0,w.w,3.07,10.64,1,1,.104,blue,chrome)
            if i%4==0:
                w.box(white,w.w-.223,w.w+.223,2.71,10.897,.257,.567)
                w.box(brick,w.w-.197,w.w+.197,-4.789,2.436,.202,.514)
            if i%4 in [1,2]:
                for sign in [1,-1]:
                    rod(steel,(*w.p(0,.254),6.862+sign*1.986),(*w.p(w.w,.254),6.862-sign*1.986),.039)
        else:
            w.box(chrome,-.038,w.w+.038,2.336,10.635,.071,.222)
            for j in range(10):
                w.box(steel,0,w.w,2.467+j*.831,2.49+j*.831,.189,.022)
            if i<4 or i>59:
                w.panels(0,w.w,-4.166,-1.176,1,1,.16)
                w.panels(0,w.w,.48,2.29,1,1,.16,glaze)
                w.box(white,0,w.w,2.257,2.61,.286,.579)
            if i in [4,5,6,7,28,29,30,31,56,57,58,59]:
                w.box(brick,-.056,w.w+.056,-5.86,10.15,.216,.594)
    for poly in [[(39.01,45.83),(42.21,48.476),(44.76,45.109),(41.91,40.41),(37.937,41.739)],
                 [(13.06,27.247),(17.454,30.287),(19.95,26.77),(15.364,24.09)]]:
        block(poly,10.29)
    w=Wall(pt(.186),pt(-.186))
    w.doors(w.w/2,-4.17,2,.404)
    w.box(stone,-.189,w.w+.189,-1.523,-1.233,.564,1.287)
    # The curved stair follows the OPP 296 footprint against the southeast end.
    def stair(a,r):return (39.5+r*cos(a),35.76+r*sin(a))
    for j in range(24):
        a=.072+j*.0476;b=a+.0476
        r=10.05
        for t,h in [(12.91,-4.17),(13.22,-4.337),(13.52,-4.503),(13.81,-4.665)]:
            prism(concrete,[stair(a,r),stair(a,t),stair(b,t),stair(b,r)],-6.09,h,walk)
            r=t
        # The mapped path bends out around the stairs. Close the gap to
        # its paving and feather the higher end into the lawn.
        def toe(t,r):
            blend=max(0,min(1,(t-.75)/.46))
            h=(-4.831 if r<14 else -4.934+.081*t)+.41*blend**1.64
            return (*stair(t,r),h)
        floorpoly([toe(a,13.81),toe(a,17.47),toe(b,17.47),toe(b,13.81)],-6.16)
    for a in [.205,1.044]:
        rail((*stair(a,12.41),-3.15),(*stair(a,12.911),-3.15),1)
        rail((*stair(a,12.91),-3.15),(*stair(a,14.06),-3.793),1)
    ROUTES.append(['Heritage steps',[[51.29,44.58],[49.226,43.046]],-4.17])

def garden():
    section('104  Bookstore garden')
    p=[(59.60,27.74),(79.45,42.14),(83.28,36.84),(76.97,-2.79),(35.32,3.29),(32.53,7.09)]
    block(p,2.612,brick,'6e784b Turf')
    w=Wall(p[0],p[1])
    w.panels(0,w.w,-5.109,3.44,16,3,.058,glaze,chrome)
    for u,v in [(0,2.51),(4.419,8.664),(11.28,15.36),(17.7,w.w)]:
        w.box(brick,u,v,-5.607,4.038,.219,.37)
        w.clay(u+.012,v-.012,-5.223,3.971,.508)
        w.box(chrome,u-.021,v+.021,3.976,4.102,.25,.818)
    for u,v in [(2.51,4.419),(8.664,11.28),(15.36,17.7)]:
        for i in range(14):w.box(steel,u,v,-2.698+i*.326,-2.595+i*.326,.343,.471)
    w=Wall(p[2],p[3])
    for u,v in [(10.89,12.93),(25.37,29.11),(35.13,w.w)]:
        w.panels(u,v,-2.718,2.452,3,3,.078,glaze,chrome)
    for u,v in [(0,10.89),(12.93,25.37),(29.11,35.13)]:
        w.box(brick,u,v,-4.9,2.763,.165,.595)
        w.box(stone,u-.032,v+.032,2.73,2.841,.186,.632)
    rail((*w.p(.406,-.135),3.689),(*w.p(w.w-.257,-.135),3.689),25)
    for j in range(5):
        w.box(stone,9.72,34.76,2.562,2.683+j*.112,-1.28-j*.863,.842)
    # The connector beside Heritage Hall has its own south doors below the garden.
    q=[(39,13),(48,16),(59.52,27.68),(52.11,34.96),(39,26)]
    block(q,7.39)
    w=Wall(q[3],q[2])
    w.panels(0,w.w,-4.773,7.304,7,4,.057,glaze,chrome)
    w.doors(w.w/2,-4.765,4,.261)
    w.box(steel,-.376,w.w+.311,-1.747,-1.345,.873,2.475)
    w.box(white,-.401,w.w+.325,-1.379,-1.281,.917,2.424)
    w.box(white,-.18,w.w+.16,2.424,3.243,.084,.451)
    for u in [.19,w.w-.223]:
        w.box(brick,u-.34,u+.34,-5.32,7.397,.203,.993)
        w.clay(u-.345,u+.346,3.243,7.419,.689)
    w=Wall(q[2],q[1])
    w.panels(0,w.w,2.649,7.283,10,2,.074,glaze,chrome)
    for u,v in [(0,3.99),(7.385,13.43)]:w.clay(u,v,2.611,7.57,.293)

def east():
    section('105  East entrance')
    block([(4,-22),(51.94,-34.33),(53.31,-25.64),(62,-24.78),(61,-11),(4,-7.871)],12.198,brick,'938d84 Slate')
    block([(-3.89,-23.4),(6.79,-24.06),(9.851,-8.94),(-2.56,-7.768)],10.671)
    block([(11,-10.012),(33.05,-10.34),(40.57,11.285),(34.39,21.29),(12.51,24.91)],10.632)
    block([(52,-25.798),(77.59,-22.81),(75.84,-7.82),(54.621,-9.571)],8.942)
    block([(60.31,-23.688),(72.854,-22.215),(72.20,-17.60),(59.741,-19.313)],12.453,steel,'928986 Slate')
    w=Wall((75.84,-7.82),(77.59,-22.81))
    w.panels(0,w.w,-.61,2.846,10,1,.196,blue,chrome)
    w.clay(0,w.w,2.563,12.39,.334)
    w.box(chrome,0,w.w,12.316,12.437,.285,.712)
    w=Wall((77.59,-22.81),(52,-25.798))
    w.clay(0,7.3,2.56,12.39)
    w.panels(8.348,23.16,1.484,7.612,9,3)
    w=Wall((71.71,-1.87),(75.84,-7.82))
    w.box(brick,0,w.w,-4.089,8.604,-2.732,5.527)
    w.panels(0,w.w,-.47,9.203,6,2,.048,glaze,chrome)
    w.doors(2.472,-.488,4,.267)
    w.box(slate,4.875,w.w,-.804,2.782,.186,.728)
    w.label(6.011,1.187,2.06,.144,'HUB–Robeson Center',.558)
    w.box(steel,-.183,w.w+.76,2.453,2.667,1.219,3.135)
    w.box(chrome,-.184,w.w+.762,2.667,2.758,1.226,3.186)
    strips([w.p(0),w.p(w.w),w.p(w.w,-5.53),w.p(0,-5.53)],8.722)
    floorpoly([(*w.p(-.122,0),-.488),(*w.p(w.w,0),-.488),
               (*w.p(w.w,5),-.581),(*w.p(-.122,5),-.581)],-1.882)
    floorpoly([(*w.p(-.122,5),-.581),(*w.p(w.w,5),-.581),
               (*w.p(w.w,10.65),-.618),(*w.p(-.122,10.65),-.794)],-1.882)
    for a,b,d0,f0,f1 in [(-.122,-2.11,2.41,-1.292,-.966),(w.w,w.w+1.89,0,-.843,-.534)]:
        floorpoly([(*w.p(a,d0),-.488-.0186*d0),(*w.p(a,5),-.581),
                   (*w.p(b,5),-.93 if a<0 else -.707),(*w.p(b,d0),f0)],-1.91)
        floorpoly([(*w.p(a,5),-.581),(*w.p(a,10.65),-.794 if a<0 else -.618),
                   (*w.p(b,10.65),f1),(*w.p(b,5),-.93 if a<0 else -.707)],-1.91)
    ROUTES.append(['Bookstore walk',[list(w.p(4.32,11.69)),list(w.p(4.32,1.36))],-.514])


def canopy():
    section('106  Swept atrium')
    # Front edge picked from laser data at the outer, downhill edge of
    # the skylight. Heights in the intermediate columns are interpolated.
    stations=[(13.1,5.2,11.27,11.11,10.91),(22,8.2,13.05,12.42,10.82),
              (26,8.61,13.05,12.57,11.21),(30,11.84,13.01,12.27,10.74),
              (34,14.31,12.97,11.89,10.19),(38,16.99,12.97,11.3,9.51),
              (42,18.41,12.84,10.51,9.13),(46,13.67,12.74,10.33,8.89),
              (50,9.17,12.6,10.19,8.28),(54,6.37,12.08,9.89,7.73),
              (58,4.45,11.69,9.66,7.63),(62,2.83,10.87,9.5,8.09),
              (66,1.03,10.32,9.57,8.48),(70,-.816,10.16,9.46,9.04),
              (71.76,-1.82,10.14,9.59,9.169),(75.82,-7.84,10.19,9.93,9.765)]
    stations=[lerp(a,b,t) for a,b in zip(stations,stations[1:]) for t in (0,.5)]+[stations[-1]]
    def point(i,j):
        x,y,r,s,t=stations[i]
        f=j/9
        back=-9.32-2.598*min(1,max(0,(x-25)/35))
        return (x,back+(y-back)*f,r*(1-f)+t*f+4*f*(1-f)*(s-(t+r)*.5))
    def sag(v,k):return (*v[:2],v[2]-k)
    # Alternating triangular glass and matte standing seams like the
    # architecture team's roof diagram. A deep triangular frame overhangs the rim.
    for i in range(len(stations)-1):
        for j in range(9):
            a=point(i,j);b=point(i+1,j);c=point(i+1,j+1);d=point(i,j+1)
            for k,tri in enumerate([[a,b,c],[c,d,a]]):
                glass=(i>4 and i<28 and abs(j+(.333 if k==0 else .666)-(i*.181+1.68))<(2.216-.116*abs(i-16)))
                m='77999f Glass' if glass else white
                cap(m,tri)
                face(white,[sag(v,.229) for v in reversed(tri)])
                if glass:
                    for u,v in zip(tri,tri[1:]+tri[:1]):rod(chrome,u,v,.045)
            if i%2==0:
                rod(steel,sag(a,.258),sag(d,.258),.054)
                rod(white,sag(a,.256 if j%2 else .838),sag(d,.838 if j%2 else .256),.081)
            if j==0:
                face(chrome,[a,b,sag(b,2.02),sag(a,2.02)])
        a=point(i,9);b=point(i+1,9)
        w=Wall(a[:2],b[:2])
        # The reverse wall darkens the transparent glazing and makes it
        # possible to see the perimeter columns behind the curtain wall.
        w.box(dark,-.154,w.w+.17,2.413,min(a[2],b[2])-.446,-2.61,.293)
        w.box(slate,-.096,w.w+.132,-1.662,2.779,-.89,1.823)
        for j in range(3):
            def panel(f,h):
                p=lerp(a,b,f)
                return (p[0],p[1],2.727+(p[2]-.319-2.727)*h)
            q=panel(j/3,0);r=panel((j+1)/3,0);s=panel((j+1)/3,1);t=panel(j/3,1)
            face(clear,[q,t,s,r])
            rod(chrome,q,t,.047,7)
            rod(chrome,lerp(q,t,.463),lerp(r,s,.463),.039)
        w.box(chrome,-.03,w.w+.03,2.679,2.889,.048,.134)
        p=[a,b,sag(b,.387),sag(a,.387)]
        face(chrome,p);face(chrome,p[::-1])
        rod(steel,a,b,.076)
        if i%2==0:
            base=w.p(w.w/2,-.824)
            top=min(a[2],b[2])-2.018
            C(white,*base,(top+2.52)/2,.134,top-2.52,n=10)
            for pos in [-.198,w.w+.198]:
                rod(white,(*base,top-.41),(*w.p(pos,-.554),top+1.516),.089)
        if i in [8,16,24]:
            for j in range(1,9):
                rod(white,sag(point(i,j),.804),sag(point(i,j+1),.804),.057)
    # Garden and hall volumes fill the two ends, the middle is a sunken
    # atrium. A backstop closes the narrow slot beside the existing roof.
    q=[(24,-9.588),(57,-11.711),(70,-8.41),(71.71,-1.88),(64,1.947),
       (54,5.4),(46,13.57),(42,18.62),(30,11.69)]
    prism(dark,q,-9.21,2.642,concrete)
    strips(q,9.8)
    w=Wall((34.414,15.197),(43.47,21.879))
    w.panels(0,w.w,2.761,7.742,8,2,.31,glaze,chrome)
    for u in [.33,5.798,w.w-.3]:w.box(brick,u-.23,u+.23,2.715,7.922,.419,.667)

def terrace():
    section('107  Lawn dining terrace')
    def at(x,y):
        return (x,y-.0812*x,-1.118-.0201*(y-23.31)-.0012*(x+20))
    for u,v in zip([-34.618,-24.19,-18.15,-5.49,5.126],[-24.19,-18.15,-5.49,5.126,8.375]):
        floorpoly([at(u,23.18),at(v,23.18),at(v,33.964),at(u,33.964)],-3.298,tile)
    floorpoly([at(8.375,23.18),at(14.73,23.18),at(14.73,26.262),at(8.375,33.964)],-3.762,tile)
    floorpoly([at(-24.19,33.96),at(-18.15,33.96),(-18.15,39.43,-1.713),(-24.19,39.43,-1.732)],-2.542)
    for a,b in [(-24.19,-26.21),(-18.15,-16.18)]:
        floorpoly([at(a,33.96),(a,39.43,-1.732 if a< -22 else -1.713),
                   (b,39.43,-1.798),(b,33.96-.0812*b,-1.663)],-2.553)
    for a,b in [((-34.618,33.96),(-24.19,33.96)),((-18.15,33.96),(8.375,33.96)),((8.375,33.96),(14.73,26.262))]:
        u=at(*a);v=at(*b)
        linebox(brick,u,v,.49,-3.754,-.884)
        linebox(stone,u,v,.599,-.886,-.737)
        strips([Wall(u,v).p(x,d) for x,d in [(0,-.246),(Wall(u,v).w,-.246),(Wall(u,v).w,.246),(0,.246)]],-.74)
    ROUTES.append(['Terrace doors',[[-22.05,39.28],[-22.05,26.25]],-1.141])
    # Round metal café furniture, four lighter chairs, open approach to doors.
    for x,y in [(-31.45,27.94),(-27.4,27.77),(-30.68,31.6),(-26.96,31.63),
                (-14.57,29.102),(-10.26,27.166),(-10.525,31.446),(-6.18,28.597),
                (-2.34,31.348),(-2.432,27.248),(1.695,29.44),(5.378,30.617),(6.21,26.983)]:
        x,y,h=at(x,y)
        C(steel,x,y,h+.739,.606,.058,n=16)
        C(dark,x,y,h+.366,.076,.722,n=8)
        C(dark,x,y,h+.031,.352,.064,n=8)
        solid(x,y,1.152,1.152,h,h+.768)
        # Navy parasols appear over the terrace in Mikey DeAngelis'
        # lawn photograph. Their exact spacing is seasonal. Keep the
        # central plaza opening and both sides of the door clear.
        if x not in (-31.45,-10.26,-2.432,6.21):
            rod(steel,(x,y,h+.75),(x,y,h+2.618),.028,8)
            C(dark,x,y,h+2.641,.064,.095,n=8)
            solid(x,y,.064,.064,h+.755,h+2.624)
            def rim(j,r,z):
                a=pi*j/4+.17
                return (x+r*cos(a),y+r*sin(a),h+z)
            for j in range(8):
                cloth='173773 Trim' if j%2 else '1b4688 Trim'
                p,q=rim(j,1.248,2.232),rim(j+1,1.248,2.232)
                cap(cloth,[(x,y,h+2.61),p,q])
                face(cloth,[p,rim(j,1.248,2.091),rim(j+1,1.248,2.091),q])
                rod(dark,(x,y,h+2.557),rim(j,1.222,2.21),.011,4)
        for j in range(4):
            a=j*pi/2+.27*sin(x)
            p=x+.913*cos(a);q=y+.913*sin(a)
            C(rubber,p,q,h+.422,.236,.059,n=10)
            def end(d,k,z):return (p+d*cos(a)-k*sin(a),q+d*sin(a)+k*cos(a),h+z)
            for t in [-1,1]:
                rod(steel,end(-.17,.154*t,-.017),end(-.139,.132*t,.446),.018)
                rod(steel,end(.194,.164*t,-.017),end(.221,.154*t,.861),.022)
            for z in [.673,.755,.827]:rod(dark,end(.215,-.169,z),end(.215,.169,z),.036)
    w=Wall((-62.538,13.641),(-59.52,13.423))
    for j in range(3):
        q=[w.p(u,t) for u,t in [(0,-.064+j*.36),(w.w,-.064+j*.36),(w.w,.296+j*.36),(0,.296+j*.36)]]
        prism(concrete,q,-2.231,-1.147-j*.154,walk)
    w.doors(w.w/2,-1.147,2,.011)
    for u in [.063,w.w-.063]:rail((*w.p(u,.147),-.14),(*w.p(u,1.146),-.636),1)

def make():
    parts.clear();TEXTS.clear();SOLIDS.clear();RAILS.clear();ROUTES.clear()
    pollock();north();central();heritage();garden();east();canopy();terrace()
    return {k:{name:d for name,d in v.items() if d[1]} for k,v in parts.items()}
if __name__=='__main__':
    result=make()
    print('HUB-Robeson Center',sum(len(f) for part in result.values() for v,f in part.values()),'triangles,',len(SOLIDS),'solids')
    print({k:sum(len(f) for v,f in part.values()) for k,part in result.items()})
