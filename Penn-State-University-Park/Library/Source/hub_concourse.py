"""HUB south axis and gallery, in metres. Origin is at the terrace doors.
Plan sheets G/1 give the circulation graph. Door marks override the plan fit,
which isn't exact on the old addition. Heights, structural sections, cut
walls, tile pitch, chair count and service frontages are working estimates.
"""
from math import atan2,cos,sin,hypot,pi,ceil
from hub_shell import UP, SOFFIT, CUT, slat, post, guard, lerp, xyz, WHITE, WALL, STEEL, BRIGHT
# Survey anchors: terrace glass centre to rear plane under Pollock canopy.
DU,DV=-22.131,25.071
a=atan2(-4.497,59.51)
theta=a-2.18855637
C,S=cos(theta),sin(theta)
x0=cos(2.18855637)*(DU-38.6480827)+sin(2.18855637)*(DV+.3532675)
z0=-sin(2.18855637)*(DU-38.6480827)+cos(2.18855637)*(DV+.3532675)
def P(u,v):return x0+C*u-S*v,z0+S*u+C*v
def local(p):
    x,z=p[0]-x0,p[1]-z0
    return (x*C+z*S,z*C-x*S)
def rect(l,r,n,s):return [(l,n),(r,n),(r,s),(l,s)]
def extend(r):
    d=r.d
    # Lateral seam has the exact atrium vertices, shared to machine precision.
    A,B=[local(lerp(CUT[5],CUT[6],t)) for t in (.293,.778)]
    throat=[(14,-11.6),(21.1,-11.6),(25.4,-9.92),(36.5,-9.92),(41.12,A[1]),A,B,(46.26,-3.2),(14,-3.2)]
    hall=rect(-12,14,-24,0)
    north=rect(-3.67,3.67,-59.68,-24)
    level=UP-2.735-1.157
    g=d['concourse']={'basis':[x0,z0,C,S],'polys':[[P(*q) for q in o] for o in [hall,north,throat]],
        'rise':level,'n':-59.68,'balcony':[-6.2,6.2,-21.26],'rail':[],'stair':[2.14,-21.26,-13.84,24],
        'soffit':SOFFIT,'cap':7.78,'sky':11.95,'rails':[]}
    # Oriented geometry and movement boundaries always refer to one frame.
    def panel(l,h,y,w,D,H,col,angle=0):
        r.box(*P(l,h),y,w,D,H,col)
        r.d['boxes'][-1].append(-theta+angle)
    def tube(u,v,lo,hi,dia,col,n=10):post(r,P(u,v),lo,hi,dia,col,n)
    def line(i,j,y,h,w,col):slat(r,P(*i),P(*j),y,h,w,col)
    def face(q,y,col):
        pts=[xyz(P(*a),y(*a) if callable(y) else y) for a in q]
        d['faces'].append([pts+[pts[0]]*(4-len(pts)),col])
    def fence(i,j,lo,hi):
        g['rails'].append([*i,*j,lo,hi])
    def text(l,h,y,w,H,t,fg='f5f6fb',bg='163664',rot=0):
        r.sign(*P(l,h),y,w,H,t,fg,bg,-theta+rot)
    def wall(i,j,lo,hi,col='e0dcd3'):
        line(i,j,(lo+hi)/2,hi-lo,.14,col)
        line(i,j,lo+.097,.194,.172,'726e69')
    def vi(k,label,u,v,X,Z,y=0,pitch=.018,fov=78):
        pt=P(u,v);q=P(X,Z)
        r.spawn(k,*pt,atan2(q[1]-pt[1],q[0]-pt[0]),pitch,y)
        d['labels'][k]=label;d['lenses'][k]=fov
    # Old court, its elevated rim and the original centre stair.
    face(rect(-12,14,-24,-3.4),0,'dbd3c4')
    face(rect(-12,14,-3.4,0),lambda u,v:level*(v+3.4)/3.4,'dbd3c4')
    for l,h,n,s in [(-12,-6.2,-21.26,0),(6.2,14,-21.26,0),(-12,14,-24,-21.26),(-3.67,3.67,-59.68,-24)]:
        panel((l+h)/2,(n+s)/2,(UP+SOFFIT)/2,h-l,s-n,UP-SOFFIT,'e4dfd5')
    for l,h,n,s in [(-12,-6.2,-21.26,0),(6.2,14,-21.26,0),(-12,14,-24,-21.26),(-3.67,3.67,-59.68,-24)]:
        panel((l+h)/2,(n+s)/2,7.85,h-l,s-n,.14,'ebe6dc')
    for i,j in [((-6.2,-21.26),(-6.2,-.18)),((6.2,-.18),(6.2,-21.26)),((-6.2,-21.26),(-2.14,-21.26)),((2.14,-21.26),(6.2,-21.26))]:
        guard(r,P(*i),P(*j))
        line(i,j,UP-.31,.62,.16,'d4ccb8')
        line(i,j,UP-.12,.045,.212,'9b7653')
    for side in [-1,1]:
        wall((3.67*side,-59.68),(3.67*side,-24),UP,7.82)
        wall((3.67*side,-24),(-12 if side<0 else 14,-24),0,7.82)
        wall((3.67*side,-24),(0,-24),0,SOFFIT)
        wall((6.2*side,-21.26),(6.2*side,0),7.78,12)
        for v in [-18.75,-11.55,-4.37]:
            u=side*6.47
            panel(u,v,5.95,.74,.84,11.94,'eee9df')
            panel(u,v,.185,.84,.956,.37,'706a61')
            for h in [UP-.26,7.54]:panel(u,v,h,1,1.16,.34,'c5beb4')
        for j in range(8):
            v=-26.1-j*4.22
            # Framed insets only, internal rooms are outside this cut.
            panel(side*3.533,v,UP+1.53,.12,3.42,2.49,'a57b54' if j in (1,7) else '818f92')
            for k in [-1,0,1]:panel(side*3.46,v+k*1.62,UP+1.5,.1,.083,2.64,BRIGHT)
            panel(side*3.436,v,UP+.24,.109,3.45,.48,'b4a994')
            panel(side*3.44,v,UP+2.84,.13,3.5,.143,WHITE)
            panel(side*2.35,v,7.74,.24,2.48,.079,'!fff1d9')
        for u,v in [(side*2.13,-13.84),(side*2.13,-17.55),(side*2.13,-21.26)]:
            y=UP*(-v-13.84)/7.42
            tube(u,v,y,y+1.052,.077,STEEL)
        for k in range(3):
            x=side*(2.11-.055*k)
            r.rod(*P(x,-13.84),1.04-.201*k,*P(x,-21.26),UP+1.04-.201*k,.034,BRIGHT,12)
        for j in range(25):
            v=-13.84-7.42*j/24
            y=j*UP/24
            tube(side*2.11,v,y,y+1.024,.031,STEEL,6)
    for j in range(24):
        y=(j+1)*UP/24;v=-13.84-(j+.5)*7.42/24
        panel(0,v,y/2,4.27,7.42/24+.001,y,'c7bca9')
        panel(0,v+.129,y+.002,4.24,.052,.008,'575856')
    panel(0,-21.26,9.87,12.46,.19,4.21,'e5dfd2')
    wall((-12,-24),(-12,0),0,7.82)
    wall((14,-24),(14,-11.6),0,7.82)
    wall((14,-3.2),(14,0),0,7.82)
    # The south glazing spans the double-height opening. The outside frame
    # stays with the surveyed facade. Leave both center leaves open.
    for side in (-1,1):
        wall((side*2.22,0),(-12 if side<0 else 14,0),0,7.82,'acb7b3')
        for j in range(4):
            u=side*(3.6+j*2.54)
            for h in [1.754,UP+1.66]:
                panel(u,-.108,h,2.22,.073,2.64,'6c8890')
                panel(u,-.166,h,.06,.088,2.66,STEEL)
            panel(u,-.21,3.59,2.51,.29,.27,'dad3bb')
    panel(0,-.029,9.855,12.41,.12,4.21,'c1cacc')
    # Sky slot, paired crossbeams, banners and the shallow blue canopy.
    panel(0,-10.63,12.05,12.58,21.26,.2,'!d7e8ee')
    for j in range(9):
        v=-.15-j*2.61
        panel(0,v,11.78,12.54,.16,.37,'ebeae5')
        if j%3==0:panel(0,v,10.92,12.56,.52,.987,'e5e4dc')
    for i in [-1,0,1]:panel(i*3.24,-10.64,11.87,.144,21.21,.153,'eeeeee')
    for j in range(2):
        u=-2.73+j*4.97
        panel(u,-10.6,8.539,1.23,.035,4.51,['294f63','3a5682'][j])
        for i in [-.55,.55]:tube(u+i,-10.6,10.77,11.95,.019,STEEL,6)
        for k,ch in enumerate(['RESPECT','INTEGRITY'][j]):
            for o in [-1,1]:text(u,-10.6+.025*o,10.39-.433*k,.392,.399,ch,'fffcef',['294f63','3a5682'][j],0 if o>0 else pi)
    for j in range(4):
        v=-19.1+3.15*j
        for k in range(8):
            t=k/7
            panel(-8.84,v+(t-.5)*3.06,3.03+.238*sin(pi*t),5.84,.396,.088,'244775')
        for side in [-1,1]:panel(-8.84,v+side*1.521,3.052,5.94,.082,.15,WHITE)
    # Same walk on both storeys. Main route: framed southern dining
    # perimeter, service counters to the north, diagonal opening at east.
    for i,(l,h) in enumerate(zip(throat,throat[1:]+throat[:1])):
        if i not in (5,8):
            wall(l,h,0,7.78,'e2dfd5')
        for y,col in [(0,'dfd8ca'),(SOFFIT,'edeae5'),(UP,'d7d3c8'),(7.78,'eeebe4')]:
            face([(37,-7.13),l,h],y,col)
    for j in range(11):
        u=15.35+j*2.77
        for level0 in [0,UP]:
            panel(u,-3.34,level0+1.56,2.61,.087,2.63,'73888d')
            panel(u,-3.44,level0+1.54,.074,.123,2.7,STEEL)
            panel(u,-3.448,level0+1.04,2.61,.105,.063,STEEL)
            panel(u,-3.394,level0+.211,2.69,.18,.36,'b9a995')
        if j%3==0:
            panel(u,-4.07,3.94,.53,.57,7.79,'ece3d4')
            fence((u,-4.32),(u,-3.78),0,7.8)
    # Shopfront studies without invented shop interiors.
    for j,(u,v,w,name,bg) in enumerate([(17.46,-11.6,6.21,'HUB DINING','23354d'),(28.05,-9.92,5.12,'BURGER KING','844132'),(33.65,-9.92,5.35,'Jamba','437650')]):
        for h in [0,UP]:
            panel(u,v+.142,h+1.42,w,.139,2.717,'63737b' if h else '3b4044')
            for k in range(9):panel(u-w*.5+k*w/8,v+.224,h+2.981,.069,.132,.71,'a8835b')
        panel(u,v+.32,2.61,w,.29,.582,bg)
        text(u,v+.488,2.61,w*.67,.432,name,'fcf4db',bg)
        panel(u,v+.568,.54,w,.801,1.08,'a18163')
        panel(u,v+.586,1.112,w+.08,.93,.074,'545859')
        for k in [-1,0,1]:
            panel(u+k*w*.236,v+.24,1.926,w*.207,.128,.693,'143040')
            for t in range(4):panel(u+k*w*.236,v+.315,2.134-t*.122,w*.148,.014,.031,['c68b51','b4c1c9'][int(t!=0)])
        fence((u-w*.5,v+.56),(u+w*.5,v+.56),0,1.154)
    for u in [15,18.9,22.8,26.7,30.6,34.5,38.4,42.3,46.2]:
        for v in [-5.46,-8.41]:
            for y in [SOFFIT,7.78]:
                if v< -8 and u>43:continue
                tube(u,v,y-.069,y-.011,.223,'!fff3d7')
    # Lobby tables with wood-edged seats and metal legs.
    for u in [-8.38,8.52,11.96]:
        for v in [-6.22,-10.26,-14.4,-18.6]:
            if u>10 and v>-12:continue
            tube(u,v,.707,.766,.951,'e1d0b1',20);tube(u,v,.04,.707,.081,STEEL)
            tube(u,v,.007,.047,.561,'575e60')
            fence((u-.25,v),(u+.25,v),0,.771)
            for k in [-1,1]:
                panel(u,v+k*.767,.461,.484,.471,.074,'526b77')
                panel(u,v+k*.959,.755,.502,.065,.432,'a7815e')
                for i in [-.19,.19]:
                    for m in [-.196,.196]:tube(u+i,v+k*.767+m,.023,.456,.026,STEEL,6)
                fence((u-.12,v+k*.777),(u+.12,v+k*.777),0,.97)
    for side in [-1,1]:
        panel(side*4.5,-8.34,.427,.838,6.35,.286,'a46642')
        for j in [-1,0,1]:panel(side*4.5,-8.34+j*2.7,.147,.593,.211,.292,'52565b')
        fence((side*4.5,-11.4),(side*4.5,-5.23),0,.57)
    text(9.77,-23.895,UP+1.633,5.72,.625,'HUB GALLERY','193b55','ddd8ce')
    text(0,-23.892,2.374,4.945,.51,'HUB–Robeson Center','e7dbc4','193c56')
    # A continuous sill, glazed side lights and push bars outside the path.
    for v,y,k in [(0,level,1),(-59.68,UP,-1)]:
        panel(0,v,y+2.384,4.48,.282,.151,BRIGHT)
        panel(0,v,y+2.749,4.45,.127,.61,'7a8e8f')
        panel(0,v,(y+3.055+(SOFFIT if k==1 else 7.78))/2,4.48,.177,(SOFFIT if k==1 else 7.78)-y-3.055,'d2cbb9')
        if k==1:panel(0,v,5.675,4.475,.143,4.39,'708891')
        else:
            for s in [-1,1]:wall((s*2.22,v),(s*3.67,v),y,7.8)
        for s in [-1,1]:
            panel(s*1.655,v,y+1.17,1.128,.078,2.34,'%8ca7b6')
            for l in [1.069,2.224]:panel(s*l,v,y+1.181,.084,.195,2.362,STEEL)
            panel(s*1.053,v-k*.518,y+1.126,.048,.968,2.16,'%8ca7b6')
            for h in [.096,1.06,2.198]:panel(s*1.05,v-k*.534,y+h,.072,1.061,.082,BRIGHT)
            panel(s*1.05,v-k*.987,y+1.124,.084,.074,2.25,STEEL)
            tube(s*.964,v-k*.881,y+.799,y+1.387,.033,BRIGHT)
            fence((s*1.05,v),(s*1.05,v-k*1.012),y,y+2.32)
        panel(0,v,y-.003,2.08,.48,.02,STEEL)
        text(0,v-k*.131,y+2.645,.657,.237,'EXIT','edebe4','972e2c',pi if k==1 else 0)
    # Compare the elevated view of the lawn windows and the tiled passage
    # in photos 425, 275 and 410. Planters repeat, foliage is illustrative.
    def leaves(u,v,y,size,count):
        for j in range(count):
            ang=j*2.399
            dx,dz=size*sin(ang),size*cos(ang)
            h=y+size*(.55+.267*(j%4))
            root=xyz(P(u,v),y)
            tip=xyz(P(u+dx,v+dz),h-.37*size)
            left=xyz(P(u+.48*dx-.144*dz,v+.48*dz+.144*dx),h)
            right=xyz(P(u+.48*dx+.144*dz,v+.48*dz-.144*dx),h)
            d['faces'].append([[root,left,tip,right],['42703a','527140','294931','647935'][j%4]])
    for side in [-1,1]:
        for i in range(4):
            u=side*(2.73+i*2.547)
            panel(u,-.294,3.81,.597,.535,7.679,'a17256')
            for h in [1.043,3.81,6.14]:
                panel(u,-.31,h,.697,.593,.145,'d4cdbc')
        for v in [-5.96,-14.27,-19.65]:
            u=side*6.151
            panel(u,v,UP+.165,.533,2.661,.32,'cecbc1')
            for j in range(9):leaves(u,v-1.167+j*.294,UP+.29,.349,10)
        for v in [-32.6,-47.74,-54.1]:
            u=side*2.64
            tube(u,v,UP,UP+.71,.751,'5c4030',16)
            tube(u,v,UP+.633,UP+.749,.836,'73513b',16)
            fence((u-.192,v),(u+.192,v),UP,UP+1.681)
            for j in range(6):
                U,V=u+sin(j)*.235,v+cos(j)*.191
                h=UP+1.04+.168*(j%4)
                tube(U,V,UP+.685,h,.033,'4c5e39',5)
                leaves(U,V,h,.402,10)
    for j in range(2):
        v=-35.2-j*15.87
        panel(0,v,7.554,7.35,.21,.392,'d4cfc4')
        for k in range(6):
            u=(k-2.5)*.959
            tri=[xyz(P(u+.36,v),7.37),xyz(P(u-.36,v),7.37),xyz(P(u,v),6.114),xyz(P(u+.36,v),7.37)]
            d['faces'].append([tri,['8f243a','da9621','694078','983143','2d4569','ad2c3c'][(k+j)%6]])
            for o in [-1,1]:
                panel(u,v+o*.016,7.16,.462,.017,.037,'e9dcc6')
                panel(u,v+o*.017,7.083,.327,.017,.022,'e9dcc6')
    # Shallow planting ledges and the lower two side bays at the central stair.
    for side in [-1,1]:
        for v in [-18.95,-11.56,-4.379]:
            for u in [side*9.947]:
                tube(u,v,2.784,3.453,.023,STEEL)
                for j in range(5):tube(u,v,2.667+.031*j,2.701+.031*j,.29+.126*j,'!fff0c9',18)
                tube(u,v,2.823,2.872,.904,'574437',16)
    for j in range(6):
        v=-6.98-2.812*j
        panel(0,v,11.154,12.4,.183,.116,'e3e1dc')
    # Timber slats on the dining wall seen by the counter in photo 272.
    for j in range(14):
        t=(j+.5)/14
        line(lerp(throat[1],throat[2],t-.034),lerp(throat[1],throat[2],t+.034),1.744,3.488,.235,['885c39','68452c','755137'][j%3])
    for j in range(26):
        panel(25.871+.19*j,-9.584,3.009,.079,.082,.716,'885836')
    vi('hubLounge','Lawn lobby',0,-3.25,0,-17,.01,.174)
    vi('hubLanding','Old stairs',0,-22.82,0,-4,UP,-.219,80)
    vi('hubPollock','Pollock Road',0,-64.5,0,-49,UP,.039,76)
    vi('hubTerrace','Terrace',0,5.5,0,-4,level-.11,.032,75)
    vi('hubDining','Dining',20.44,-6.75,38,-9,0,.024,76)
    vi('hubJunction','To the atrium',39.1,-7.4,55,-16,0,.027,77)
    # World geometry used by renderer, collision tests and authoring tools.
    g['crossing']=[P(u,v) for u,v in [(0,5.5),(0,1.6),(0,-4),(0,-7.46),(3.45,-7.46),(3.45,-12.8),(7.16,-12.8),(9.69,-12.8),(9.69,-7.25),(16,-7.25),(36,-7.25),(41.31,-8.48),(46.59,-11.12),(51.3,-14.88)]]
    g['axis']=[P(0,v) for v in (5.5,1.6,-4,-11,-15,-22.46,-28,-55,-58,-62,-66)]
