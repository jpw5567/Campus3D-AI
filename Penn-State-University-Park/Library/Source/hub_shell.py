"""HUB monumental stair study, separate from the compressed campus sketch.
Metres. Origin midway across the bottom nosing, +x right, -z upstairs.
See HUBStudy.md for control distances, photo solution and limitations.
"""
from math import pi,cos,sin,hypot,atan2,ceil,sqrt
from interiors import Room
from random import Random
W=10.0
RISE=W/58.24667
RUN=RISE*1.69938
LAND=4.29924*RUN
DEPTH=22*RUN+LAND
UP=24*RISE
SOFFIT=UP-.63
LEFT,RIGHT=-15.85*RISE,20.45*RISE
MIDDLE=(LEFT+RIGHT)*.5
# The central void is traced from Z118 and the black edge of the open-to-below
# polygon on the first floor. Two end vertices snap to the top stair nosing.
VOID=[(-5,-DEPTH),(-16.16,-7.91),(-7.71,6.81),(5.95,20.36),
      (12.32,14.91),(12.29,-2.1),(7,-3.69),(5.96,-7.72),(5,-DEPTH)]
# Study cuts across adjacent spaces. The glazing frontage bends round the green roof.
CUT=[(-5,-14.53),(-14.29,-19.22),(-20.70,-12.55),(-11.7,9.78),(6.37,26.46),
     (17.2,17.48),(17.16,-5.6),(11.42,-7.2),(9.28,-10.44),(5.0,-10.91)]
WALL='f0f0eb'
WHITE='fcfcfa'
GRAY='b6b5ac'
STEEL='^a3a29e'
BRIGHT='^dbdcda'
EDGE='^626562'
GLASS='!d3e6f1'
AIR='!e4f2fb'

def plus(pt,x,z):return pt[0]+x,pt[1]+z
def lerp(a,b,t):return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def dist(a,b):return hypot(b[0]-a[0],b[1]-a[1])
def xyz(a,y):return [a[0],a[1],y]
def edges(pts):return zip(pts,pts[1:]+pts[:1])
def slat(r,a,b,y,h,w,c):
    # Box local X direction becomes (cos(phi),-sin(phi)) in the WebGL renderer.
    x,z=lerp(a,b,.5)
    r.box(x,z,y,dist(a,b),w,h,c)
    r.d['boxes'][-1].append(atan2(a[1]-b[1],b[0]-a[0]))
def post(r,p,y0,y1,diam,c,n=10):
    r.rod(*p,y0,*p,y1,diam/2,c,n)
def guard(r,a,b):
    L=dist(a,b)
    # A narrow collision rail follows the rendered edge, including along the diagonal.
    r.d['guards'].append([*a,*b,UP,UP+1.084])
    num=ceil(L/1.35)
    for i in range(num+1):
        p=lerp(a,b,i/num)
        r.box(*p,UP+.543,.046,.055,1.086,STEEL)
        r.box(*p,UP+.04,.099,.095,.08,BRIGHT)
    for h,w,c in [(.115,.041,STEEL),(.986,.035,STEEL),(1.075,.057,BRIGHT)]:
        slat(r,a,b,UP+h,w,.065,c)
    for i in range(num):
        A=lerp(a,b,(i+.022)/num);B=lerp(a,b,(i+.978)/num)
        slat(r,A,B,UP+.543,.819,.012,'%839298')
        if (a[0]+b[0])*.5<1:
            for j in range(1,15):
                t=lerp(A,B,j/15)
                r.box(*t,UP+.545,.011,.011,.855,'^b0b4b6')

def shell(r):
    # Use a polygonal slab with the actual re-entrant corners. The SAME two
    # polygons drive walking, jump clearance and the sides of the floor cut.
    d=r.d
    d['shell']={'outer':CUT,'opening':VOID,'upper':UP,'underside':SOFFIT,
                'stairRun':DEPTH,'riser':RISE,'tread':RUN,'landing':LAND}
    d['ceilings']=[[-27,19,-27,28,14.36]]
    d['faces']=[]
    d['guards']=[]
    def ring(outer,inner,top,under):
        for (a,b),(c,e) in zip(edges(outer),edges(inner)):
            d['faces'].append([[xyz(a,top),xyz(b,top),xyz(e,top),xyz(c,top)],'dddcd6'])
            d['faces'].append([[xyz(a,under),xyz(c,under),xyz(e,under),xyz(b,under)],WALL])
    # Inner vertex repeated at the outer corner to fan the slab triangles.
    ring(CUT,[VOID[0]]+VOID,UP,SOFFIT)
    for i,(a,b) in enumerate(edges(VOID)):
        slat(r,a,b,UP-.315,.631,.113,WALL)
        slat(r,a,b,UP-.064,.043,.132,'d7d8d6')
        slat(r,a,b,SOFFIT+.067,.10,.128,'f4f5f3')
        if i!=len(VOID)-1:guard(r,a,b)
    for a,b in edges(CUT):d['faces'].append([[[0,0,0],xyz(a,0),xyz(b,0),[0,0,0]],'d9d6d1'])
    # Polygon walls at the extent of available evidence. The upper parts of the
    # circulation routes end here. No invented corridor destinations.
    for i,(a,b) in enumerate(edges(CUT)):
        n=ceil(dist(a,b)/1.53)
        screen=i in (0,1,8,9)
        if i==5:
            # Both storeys open onto the same diagonal concourse.
            A=lerp(a,b,.293);B=lerp(a,b,.778)
            for c,e in [(a,A),(B,b)]:
                slat(r,c,e,7.515,15.03,.17,WALL)
                slat(r,c,e,.118,.236,.205,'766f63')
            slat(r,A,B,(SOFFIT+UP)/2,UP-SOFFIT,.18,WALL)
            slat(r,A,B,11.4075,7.245,.171,WALL)
            continue
        if i!=1:slat(r,a,b,UP*.5,UP,.16,'dbdad2' if not screen else 'd6d1c7')
        if i==1:slat(r,a,b,(UP+3.27+UP-2.735-.488)/2,abs(UP-3.27-UP+2.735+.488)+.03,.14,WALL)
        if screen:
            for j in range(n):
                A=lerp(a,b,j/n);B=lerp(a,b,(j+1)/n)
                slat(r,A,B,UP+3.32,6.64,.09,GLASS if j%3!=1 else AIR)
                slat(r,A,B,UP+6.1,1.10,.08,AIR)
                r.box(*A,UP+3.35,.10,.15,6.71,'d4d6ce')
            for h in [.15,3.23,5.45,6.64]:
                slat(r,a,b,UP+h,.077,.18,'c8ccc9')
            slat(r,a,b,12.87,4.39,.17,WALL)
        else:
            slat(r,a,b,9.57,11.03,.18,'e4e2dc')
            for j in range(n):
                A=lerp(a,b,j/n);B=lerp(a,b,(j+1)/n)
                towards=(0,5)
                A=lerp(A,towards,.013);B=lerp(B,towards,.013)
                slat(r,A,B,UP+1.77,2.27,.13,'758589')
                r.box(*A,UP+1.78,.17,.16,2.39,'e2e1da')
    # Piers, the two flanking columns, air slots and recessed linear fittings.
    for i,(a,b) in enumerate(edges(VOID)):
        if i in (0,7,8):continue
        n=max(1,round(dist(a,b)/5.41))
        for j in range(n+1):
            u=lerp(a,b,j/n)
            v=lerp(CUT[i+1],CUT[(i+2)%len(CUT)],j/n)
            if j<n:
                pt=lerp(u,v,.184)
                r.box(*pt,SOFFIT*.5,.48,.53,SOFFIT,'eeeae2',True)
                r.box(*pt,UP+1.98,.48,.53,3.96,WHITE,True)
                r.box(*pt,.085,.487,.545,.17,'99978f')
                p=lerp(a,b,(j+.47)/n)
                q=lerp(a,b,(j+.64)/n)
                slat(r,p,q,SOFFIT+.347,.178,.119,'717574')
                for k in [-1,0,1]:
                    slat(r,p,q,SOFFIT+.347+.041*k,.015,.126,'aaafad')
            if j<n:
                for t in [.24,.75]:
                    pt=lerp(lerp(a,b,(j+t)/n),lerp(CUT[i+1],CUT[i+2],(j+t)/n),.63)
                    post(r,pt,SOFFIT-.022,SOFFIT,.154,'!fff2d2')
                    post(r,pt,7.879,7.92,.16,'!fffcec')
        # Continuous upper wall around the mezzanine except the light wall.
        if i in (1,2,3,4,5):
            slat(r,a,b,8.223,.641,.175,WHITE)
            slat(r,a,b,12.975,4.15,.17,WHITE)
            cells=ceil(dist(a,b)/1.43)
            for j in range(cells):
                A=lerp(a,b,j/cells);B=lerp(a,b,(j+1)/cells)
                if i==1 and j<cells*.6:
                    slat(r,A,B,10.269,4.608,.105,'b96e51')
                else:
                    slat(r,A,B,9.736,2.398,.091,'72858a' if j%3 else '5f7479')
                    r.box(*A,9.715,.095,.111,2.42,WHITE)
            if i==1:
                for j in range(27):
                    slat(r,a,lerp(a,b,.585),8.16+j*.158,.012,.134,'8e523a')
                for j in range(12):
                    slat(r,lerp(a,b,.298),lerp(a,b,.543),10.04+.062*j,.041,.16,'542e24')
            else:
                slat(r,a,b,10.925,.159,.22,WHITE)
            # Underside of the upper overhang, outside double-height void only.
            c,e=CUT[i+1],CUT[i+2]
            d['faces'].append([[xyz(a,7.91),xyz(c,7.91),xyz(e,7.91),xyz(b,7.91)],'ebe8df'])
            d.setdefault('upperCaps',[]).append([a,b,e,c])
    for x,z in [(3.45,1.212),(-10.86,-5.67),(6.18,19.71)]:
        top=10.81 if z<10 else 11.25
        post(r,(x,z),0,top,.305,WHITE,22)
        r.block(x,z,top/2,.29,.29,top)
        post(r,(x,z),top-.15,top+.115,.432,'e6e6e3',18)
    # A beam and fascia define the view from below the stairs.
    slat(r,(-5,-DEPTH),(5,-DEPTH),UP*.5,UP,.1,'d5d2ca')

def roof(r):
    # The plan shows a diagonal glass ribbon above the stair, with folded
    # framing. Heights and the ridge intervals await a measured section.
    def height(x,z):
        return max(8.62,13.17-.101*abs(x+.17*z)-.232*max(0,-z-1.7)-.115*max(0,z-5.1))
    def pt(x,z):
        return [x,z,height(x,z)]
    def beam(a,b,rad,col=WHITE):r.rod(*a,*b,rad,col,7)
    xs=[-21.6,-15.4,-11.2,-8.4,-5.6,-2.8,0,2.8,5.6,8.4,11.2,15.4,19]
    zs=[-19.4+j*3.86 for j in range(13)]
    for iz,z in enumerate(zs[:-1]):
        for ix,x in enumerate(xs[:-1]):
            v=zs[iz+1];u=xs[ix+1]
            a,b,c,e=pt(x,z),pt(u,z),pt(u,v),pt(x,v)
            middle=abs((x+u)*.5+.184*z)<6.95 and -16<z<19.7
            r.d['faces'].append([[a,b,c,e],('!e1eff5' if (ix+iz)%3 else '!f5f9fb') if middle else 'e8e6da'])
            beam(a,b,.059);beam(a,e,.062)
            if middle:beam(a if (ix+iz)%2 else b,c if (ix+iz)%2 else e,.081)
            else:
                for j in range(1,8):
                    t=x+(u-x)*j/8
                    beam(pt(t,z),pt(t,v),.019,'d7d3c8')
            # Fine chords, offset webs and paired hangers.
            if 1<=ix<=10 and 1<=iz<=10 and iz%2==1:
                bot=lambda P:[P[0],P[1],P[2]-1.24]
                beam(bot(a),bot(b),.115)
                beam(bot(a) if ix%2 else bot(b),b if ix%2 else a,.073)
                if ix in (4,6,8):
                    post(r,(x,z),a[2]-1.64,a[2]-1.22,.035,'a5a7a2')
                    post(r,(x,z),a[2]-1.70,a[2]-1.61,.255,'!fffbdd',16)
    for x,z in [(3.45,1.212),(-10.86,-5.67),(6.18,19.71)]:
        for k in (-1,1):
            for m in (-1,1):
                beam([x,z,10.76 if z<10 else 11.18],pt(x+2.49*k,z+3.12*m),.11)
    r.d['ceilingShape']=[13.17,.101,.17,.232,1.7]


def stairs(r):
    b=r.box
    # Front edge of each tread. There is a long landing between 18 and 19.
    ds=[i*RUN for i in range(18)]+[17*RUN+LAND+i*RUN for i in range(6)]
    assert abs(ds[-1]-DEPTH)<.001
    for side,(x0,x1) in enumerate([(-5,LEFT),(RIGHT,5)]):
        x=(x0+x1)/2
        w=x1-x0
        for i,(d,t) in enumerate(zip(ds,ds[1:]+[DEPTH+.04])):
            y=(i+1)*RISE
            b(x,-(d+t)/2,y/2,w,t-d,y,'c5c2bc',True)
            b(x,-d-.016,y-.002,w,.032,.006,'a9a69e')
            b(x,-d+.002,y-.025,w,.009,.023,'d8d6cc')
        X=(5 if side else -5)
        # Reinforced cheek only on outer side. Leave timber to stair junction open.
        for i in range(24):
            d=ds[i];t=ds[i+1] if i<23 else DEPTH+.1
            h=(i+1)*RISE+.083
            b(X*1.016,-(d+t)/2,h/2,.154,t-d,h,'d7d6d0',True)
        # The cap and the inner handgrip have distinct profiles. Perforated
        # screens use one translucent face per panel with vertical steel ribs.
        pts=[(-RUN,0)]+[(j*RUN,(j+1)*RISE)for j in (2,6,10,14,17)]
        pts+=[(17*RUN+LAND-RUN,18*RISE),(ds[20],21*RISE),(DEPTH,UP),(DEPTH+.29,UP)]
        X*=1.009
        for d,y in pts:
            b(X,-d,y+.57,.061,.062,1.059,STEEL)
            b(X,-d,y+.098,.098,.1,.136,EDGE)
            r.rod(X,-d,y+.79,X*.981,-d,y+.86,.017,BRIGHT)
        for (d,y),(e,h) in zip(pts,pts[1:]):
            for q,height,rad,c in [(X,1.083,.043,BRIGHT),(X*.981,.875,.027,BRIGHT),(X,.171,.02,STEEL),(X,1.005,.018,STEEL)]:
                r.rod(q,-d,y+height,q,-e,h+height,rad,c,10)
            r.d['faces'].append([[[X,-d,y+.175],[X,-e,h+.175],[X,-e,h+1],[X,-d,y+1]],'%777878'])
            for i in range(1,round((e-d)/.061)):
                f=i/round((e-d)/.061)
                b(X,-(d+(e-d)*f),y+(h-y)*f+.589,.009,.012,.84,STEEL)
            for i in range(ceil((e-d)/.18)):
                n=ceil((e-d)/.18);f=(i+.5)/n
                yy=y+(h-y)*f
                r.block(X,-(d+(e-d)*f),yy+.57,.092,(e-d)/n,1.056)
    # Center caps 1–9 align with alternate stair risers. On the landing
    # there is no 20th-level seat. The last two caps reach levels 22 and 24.
    levels=[2,4,6,8,10,12,14,16,18,22,24]
    caps=ds[0:18:2]+[ds[20],ds[22]]
    width=RIGHT-LEFT
    for j,(level,d,t) in enumerate(zip(levels,caps,caps[1:]+[DEPTH+.305])):
        y=level*RISE
        b(MIDDLE,-(d+t)/2,(y-.043)/2,width,t-d,y-.043,'aaa69e')
        r.block(MIDDLE,-(d+t)/2,y/2,width,t-d,y)
        b(MIDDLE,-(d+t)/2+.009,y-.019,width+.026,t-d+.018,.038,'@e9bf80')
        b(MIDDLE,-d+.016,y-.022,width+.026,.013,.034,'@d8a260')
        b(MIDDLE,-d+.001,y-.049,width,.009,.014,'726450')
        for i in range(1,5):
            b(LEFT+i*width/5,-(d+t)/2,y+.0008,.003,t-d,.002,'af8349')
        if j in (1,3,5,7,10):
            for s in (-1,1):
                x=MIDDLE+s*width/6
                b(x,-d+.003,y-.20,.146,.009,.089,'^615e57')
                b(x,-d+.011,y-.20,.133,.014,.079,'^bab4a6')
                for u in [-.025,.025]:
                    b(x+u,-d+.019,y-.2,.041,.005,.024,'3e3d39')
                    for i in (-1,1):
                        b(x+u+i*.007,-d+.022,y-.20,.004,.003,.012,'acac9d')
    for k in range(9):
        # Color sequence from the admissions panorama. Plant shapes vary.
        x=MIDDLE+(k-4)*.64
        z=-DEPTH-.055
        rng=Random(31+k)
        color=('e96020','97c638','29bdc3')[k%3]
        post(r,(x,z),UP,UP+.246,.254,color,20)
        post(r,(x,z),UP+.226,UP+.258,.277,color,20)
        post(r,(x,z),UP+.258,UP+.26,.237,'614938',14)
        r.block(x,z,UP+.13,.242,.23,.26)
        for i in range(4):
            dx=x+rng.uniform(-.18,.18);dz=z+rng.uniform(-.18,.18)
            h=UP+rng.uniform(.625,1.105)
            r.rod(x,z,UP+.24,dx,dz,h,.007,'585536',5)
            for n in range(5):
                a=n*2.4+i
                x1=dx+.112*sin(a);z1=dz+.10*cos(a);y1=h-.174+n*.046
                r.rod(dx,dz,y1,x1,z1,y1+.052,.014,'5b8447',5)
                r.rod(x1,z1,y1+.052,x1+.085*sin(a),z1+.072*cos(a),y1+.091,.036,('507242','3d6945','73934b')[n%3],6)

def make():
    r=Room('HUB · Pollock Road to the lawn and the east stairs',[-26,68,-34,85])
    def mark(part):
        r.d.setdefault('parts',{})[part]=[len(r.d[k]) for k in ('boxes','rods','faces')]
    shell(r);mark('Slabs');stairs(r);mark('Stair');roof(r);mark('Roof')
    d=r.d
    d['labels']={}
    def view(key,label,x,z,u,v,pitch,angle,level=0):
        d['labels'][key]=label
        r.spawn(key,x,z,atan2(v-z,u-x),pitch,level)
        d.setdefault('lenses',{})[key]=angle
    view('hubShell','Monumental stair',-.10,3.522,-.10,-6,.22,77)
    view('hubWide','Atrium',.02,9.95,0,-5,.265,69)
    view('hubOutlet','Outlet',.89,.95,1.39,-1.17,-.441,58)
    view('hubRail','Handrail',-5.92,2.05,-4.48,-2,.212,68)
    view('hubRoof','Skylight',-.81,2.86,-1,-4,1.113,79)
    view('hubTop','From above',-3.29,-8.363,1.58,10,-.231,76,UP)
    view('hubBridge','Balcony',13.36,5.87,-.49,-3,-.084,75,UP)
    view('hubShade','Underneath',13.87,4.21,4.98,1.98,.11,74)
    d['daylights']=[]
    d['testWalk']=[[-.10,3.522,0],[-3.66,3.522,0],[-3.66,-8.91,UP],[4.24,-8.91,UP],[4.24,1.9,0],[.1,1.9,0]]
    entry(r);mark('Entry')
    from hub_concourse import extend
    extend(r);mark('Concourse')
    return d


def entry(r):
    # b.entry from archival model is at Pollock Rd. Here use the actual eastern
    # wall location from hub.py (71.71,-1.87) to (75.84,-7.82), station 2.472.
    d=r.d
    # Wall-aligned local distance along the front. Inside has increasing z.
    def pt(u,v=0):return (-22.85807-u*.99993957+v*.010993,-26.04566+u*.010993+v*.99993957)
    a,b=CUT[1:3];e=pt(3.0);f=pt(-2.9)
    # Survey elevation used for east sill is -0.488 m relative to Old Main.
    rise=UP-2.735-.488
    top=rise+3.27
    d['entry']={'cut':[a,b,e,f],'rise':rise,'center':pt(0),'head':rise+2.245,'roof':top,'width':1.86}
    d['faces'].extend([
        [[xyz(a,0),xyz(b,0),xyz(e,rise),xyz(f,rise)],'d5d3ca'],
        [[xyz(a,top),xyz(f,top),xyz(e,top),xyz(b,top)],WALL]])
    for j in range(7):
        t=(j+.5)/7
        lo=lerp(a,f,t);hi=lerp(b,e,t)
        for pos in [.28,.72]:
            post(r,lerp(lo,hi,pos),top-.02,top,.185,'!fff2da',12)
        slat(r,lo,hi,top-.003,.006,.014,'afaba0')
    for A,B in [(a,f),(b,e)]:
        slat(r,A,B,top/2,top,.126,'e8e4d8')
        for j in range(12):
            n=j/12;m=n+1/12
            slat(r,lerp(A,B,n),lerp(A,B,m),rise*n+.102,.195,.147,'898579')
            slat(r,lerp(A,B,n),lerp(A,B,m),top-.36,.091,.154,'a29b8c')
    # Transom, sidelight framing, open center pair with grips. The rest of
    # the east glazing remains modelled in the parent building.
    for u in [-2.9,-1.89,-.968,.968,1.89,3.0]:
        r.box(*pt(u,-.22),rise+1.18,.076,.53,2.36,STEEL)
    for i in (-1,1):
        slat(r,pt(i*.99,-.32),pt(i*2.985,-.32),rise+1.16,2.32,.06,'%7aa1ad')
        for h,w in [(.19,.26),(1.03,.051),(2.185,.094)]:
            slat(r,pt(i*.99,-.39),pt(i*2.96,-.39),rise+h,w,.085,STEEL)
        # Open leaf, perpendicular to the storefront.
        u=i*.985
        r.box(*pt(u,.49),rise+1.14,.029,.863,2.061,'%7599a7')
        for j in (.07,.938):r.box(*pt(u,j),rise+1.11,.079,.048,2.213,STEEL)
        for h,w in [(.15,.19),(1.05,.047),(2.19,.064)]:
            r.box(*pt(u,.49),rise+h,.083,.94,w,BRIGHT)
        post(r,pt(u*.91,.795),rise+.86,rise+1.33,.027,STEEL)
        r.block(*pt(u,.47),rise+1.11,.073,1.02,2.22)
    slat(r,pt(-3.02,-.15),pt(3.04,-.15),rise+2.335,.18,.815,STEEL)
    slat(r,pt(-3.02,0),pt(3.04,0),(top+rise+2.41)/2,top-rise-2.41,.11,'79949b')
    slat(r,pt(-3.02,.084),pt(3.04,.084),rise+2.49,.11,.17,EDGE)
    slat(r,pt(-.97,-.377),pt(.97,-.377),rise-.01,.018,.81,BRIGHT)
    r.spawn('hubDoor',*pt(0,4.25),-1.582,-.046,rise*.57)
    # Join the surveyed east landing to the existing path with a slight crossfall.
    # The low roof and this cut through the old massing share a straight joint.
    def apron(x,z,dy=0):return [x,z,rise+.0186*(z+26.045)+dy]
    for j in range(5):
        z0=-26.48-1.31*j;z1=z0-1.31
        for a,b in [(-25.335,-24.05),(-24.05,-21.68),(-21.68,-20.38)]:
            r.d['faces'].append([[apron(a,z0,.014),apron(a,z1,.014),apron(b,z1,.014),apron(b,z0,.014)],'c9c4b6' if a==-24.05 else 'aaa595'])
        slat(r,(-25.33,z1),(-20.39,z1),apron(0,z1,.014)[2],.005,.014,'817e76')
    r.box(-22.87,-27.785,3.893,5.24,2.675,.224,'525c60')
    r.box(-22.87,-29.112,4.052,5.24,.08,.103,BRIGHT)
    for x in (-24.4,-22.87,-21.32):post(r,(x,-28.35),3.769,3.794,.093,'!ffedc7',12)
    r.box(-20.387,-29.09,2.407,.098,5.38,3.656,'4e5356')
    for i in range(6):
        r.box(-20.443,-26.89-.883*i,2.412,.025,.86,3.579,'697071')
    r.spawn('hubOutside',*pt(0,-5.5),1.560,.007,rise-.086)
    d['labels'].update(hubDoor='Exit',hubOutside='East entrance')
    d['lenses'].update(hubDoor=73,hubOutside=68)
