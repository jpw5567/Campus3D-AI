"""Old Main wings, recessed masonry and roof. Local metres, +Y towards the lawn.
Bay centres follow the campus model. Depths and profiles are visual estimates.
"""
from math import sin,cos,pi
import sashes,entries
class Wall:
    def __init__(self,g,x,y,nx,ny,fine):
        self.g,self.x,self.y,self.nx,self.ny,self.fine=g,x,y,nx,ny,fine
    def pt(self,u,k,z):
        return self.x+u*self.ny+k*self.nx,self.y-u*self.nx+k*self.ny,z
    def box(self,u,k,z,w,d,h,b=0):
        self.g.box(*self.pt(u,k,z),*([d,w] if self.nx else [w,d]),h,b)
    def panel(self,x1,x2,z1,z2,k=0,back=-.68):
        if x2-x1>.0001 and z2-z1>.0001:self.box((x1+x2)/2,(k+back)/2,(z1+z2)/2,x2-x1,k-back,z2-z1)
        # Running bonds on the close approach. Leave a continuous backing in
        # each reveal. These are shallow stones, never lines on a bitmap.
        if not getattr(self,'dress',False) or z2<=2.44 or z1>14.93 or k!=0 or x2-x1<.1:return
        # The portico crosses the origin. Lay out full masonry courses
        # first so any block traversing that line retains one joint pattern.
        if self.x==0 and ((self.g.s<0 and x1>=0) or (self.g.s>0 and x2<=0)):return
        row=0;z=2.43
        while z<min(14.85,z2):
            dz=(.39,.29,.425,.26,.37,.32)[row%6]
            lo=max(z,z1);hi=min(z+dz,z2)
            if hi-lo>.084:
                i=0;left=x1
                while left<x2-.102:
                    run=(.74,1.05,.52,.84,.68,1.18,.94)[(i+row*3)%7]
                    right=min(x2,left+run)
                    if x2-right<.215:right=x2
                    depth=.015+.006*((row*13+i*5)%4)
                    self.box((left+right)/2,depth*.5-.009,(hi+lo)/2,right-left-.017,depth+.018,hi-lo-.017)
                    i+=1;left=right
            row+=1;z+=dz
    def shape(self,p,a,b):
        p=list(p)
        if sum(r[0]*s[1]-r[1]*s[0] for r,s in zip(p,p[1:]+p[:1]))>0:p.reverse()
        self.g.loft(*[[self.pt(u,j,z) for u,z in p] for j in sorted((a,b))])
    def arch(self,u,z,r,h,k,thick,head,n,door=False):
        # Curved soffit, spandrel and stepped moulding are solid. Negative k is into wall.
        def polar(i,dr=0):
            a=i*pi/n
            return (u+(r+dr)*cos(a),z+(h+dr)*sin(a))
        for i in range(n):
            a,b=polar(i),polar(i+1)
            self.shape([a,b,(b[0],head),(a[0],head)],-.65,k)
            # Keep the door soffit continuous. Small gaps between the
            # dress stones of an open arcade are not gaps in the casing.
            gap=.022 if self.fine and not door else 0
            self.shape([polar(i+gap),polar(i+1-gap),polar(i+1-gap,thick),polar(i+gap,thick)],k-.036,k+(.085 if self.fine else .124))
            if self.fine:
                self.shape([a,b,polar(i+1,.042),polar(i,.042)],k+.07,k+.112)
        if self.fine:
            self.shape([(u-.096,z+h-.036),(u+.096,z+h-.036),(u+.15,z+h+thick+.066),(u-.15,z+h+thick+.066)],k-.03,k+.15)
        if door:
            # Real ellipse cut to the opening, with a rebated, continuous
            # lining. No rectangular corner of the transom enters the wall.
            for i in range(n):
                band=[polar(i,-.039),polar(i+1,-.039),polar(i+1),polar(i)]
                self.shape(band,-.309,.056)
                lip=[polar(i,-.061),polar(i+1,-.061),polar(i+1,-.034),polar(i,-.034)]
                self.shape(lip,-.271,-.203)
            for i in range(1,8 if self.fine else 4):
                a=pi*i/(8 if self.fine else 4)
                self.g.rod(self.pt(u,-.24,z),self.pt(u+(r-.046)*cos(a),-.24,z+(h-.046)*sin(a)),.022 if self.fine else .042,8)
            if self.fine:
                for j in range(12):
                    self.g.rod(*[self.pt(u+.39*cos(pi*a/12),-.232,z+.31*sin(pi*a/12)) for a in (j,j+1)],.022,5)
    def frame(self,u,z,w,h,k=0,door=False,accent=True):
        f=self.fine; b=self.box
        width=.097 if f else .154
        # White back and front rails create light changes even without a glass material.
        b(u,k-.308,z,w+.022,.054,h+.022)
        for s in [-1,1]:
            b(u+s*(w/2-.042),k-.113,z,width,.29,h)
            if f and accent:b(u+s*(w/2+.032),k+.022,z,.057,.071,h+.154)
            b(u,k-.106,z+s*(h/2-.043),w-.165,.301,width)
        if not door:
            if f:
                for i in (-1,1):b(u+i*w*.15,k-.208,z,.039,.132,h-.164)
                for i in (-1,1):b(u,k-.199,z+i*h*.232,w-.16,.14,.039)
                b(u,k-.13,z,w-.126,.182,.075)
            else:
                b(u,k-.156,z,.079,.149,h-.145)
                b(u,k-.139,z,w-.13,.184,.122)
            b(u,k+.032,z-h*.5-.069,w+.29 if f else w+.372,.364,.137 if f else .19,.027 if accent else 0)
            if f and accent:b(u,k+.021,z-h*.5-.166,w+.167,.241,.073)
            return
        for s in (-1,1):
            q=u+s*.476
            b(q,-.242,3.87,.932,.082,2.89)
            for i in (-1,1):
                b(q+i*.398,-.162,3.864,.123,.123,2.85,.013)
            for h0,ht in ((2.57,.22),(3.802,.188),(5.14,.153)):
                b(q,-.15,h0,.754,.126,ht,.013)
            b(q,-.187,3.187,.634,.11,.949,.047)
            if f:
                b(q,-.137,3.187,.506,.082,.785,.026)
                for j in (-1,0,1):b(q,-.151,4.49+j*.292,.728,.094,.036)
                b(q,-.162,4.49,.038,.085,1.21)
                b(u+s*.129,-.094,3.61,.136,.024,.587,.012)
            b(u+s*.125,.003,3.605,.053 if f else .089,.087,.377,.015)
            for j in (-1,1):b(u+s*.125,-.047,3.605+j*.183,.064,.182,.062)
        b(u,-.023,5.309,w+.186,.308,.146,.018)
    def facade(self,length,centres,arches=(),doors=(),front=False,inner=False):
        g=self.g; b=self.box; f=self.fine; a=length/2
        g.group('Halls • Masonry')
        self.panel(-a,a,-3,15.43,-.625,-.87)
        self.dress=front and f
        for z,h,dd in ((2.345,.19,.139),(6.152,.152,.148),(14.903,.215,.158),(15.182,.326,.352)):
            if front and self.y==16 and z<6:continue
            # Door keystones crest at 6.289 m. Both belt courses need
            # clearance, including in a low eye-level view from the steps.
            if doors and 6<z<6.2:z=6.492
            b(0,dd/2-.051,z,length+dd*2,dd+.13,h,.014 if f else .038)
        b(0,.142,15.367,length+.78,.52,.133)
        if f:
            for z in (6.032,14.752,15.064):
                if doors and z<6.2:z=6.375
                b(0,.065,z,length+.208,.226,.067)
            if front or inner:
                for j in range(round(length/.64)): b(-a+.295+j*.64,.139,14.924,.146,.312,.227)
        if not f and front:
            # Broader shadow line on the simplified side.
            for z in (6.06,14.693):
                if doors and z<6.2:z=6.373
                b(0,.04,z,length+.12,.193,.132,.028)
        for j,u in enumerate(centres):
            l=(u+centres[j-1])*.5 if j else -a
            r=(u+centres[j+1])*.5 if j+1<len(centres) else a
            door=u in doors
            arch=u in arches
            for level,(z,h) in enumerate(((4.13,2.15),(8.99,2.34),(13.36,1.83))):
                g.group('Halls • Masonry')
                lo=(-3,6.15,12.25)[level];hi=(6.15,12.25,15.43)[level]
                w=1.453
                if level==0 and door:
                    if inner:
                        entries.portal(self,u,l,r,lo,hi)
                        continue
                    self.panel(l,u-1.03,lo,hi);self.panel(u+1.03,r,lo,hi)
                    self.panel(u-1.03,u+1.03,lo,2.399)
                    n=28 if f else 10
                    g.group('Entrance • Fanlight glass')
                    self.shape([(u+.985*cos(pi*i/n),5.31+.709*sin(pi*i/n))
                                for i in range(n+1)],-.304,-.272)
                    g.group('Entrance • Double doors and fanlights')
                    self.arch(u,5.31,1.03,.754,.042,.159,6.15,n,True)
                    if not front:self.frame(u,3.855,2.06,2.91,door=True)
                    for s in (-1,1):
                        b(u+1.11*s,.048,3.83,.16,.237,2.89,.023)
                        if f:b(u+1.105*s,.068,5.29,.29,.31,.148,.018)
                    continue
                k=0
                if (front or inner) and f:
                    z,h,w=sashes.SIZES[level]
                    if level==1 and arch:
                        l,r,k=sashes.round_recess(self,u,lo,hi,l,r)
                    g.group('Halls • Masonry')
                    self.panel(l,u-w/2,lo,hi,k);self.panel(u+w/2,r,lo,hi,k)
                    self.panel(u-w/2,u+w/2,lo,z-h/2,k)
                    sashes.opening(self,u,z,w,h,k,level,hi)
                    continue
                if arch and level==1:
                    g.group('Halls • Recessed arcades')
                    t=1.077
                    self.panel(l,u-t,lo,hi);self.panel(u+t,r,lo,hi)
                    self.arch(u,10.952,t,.985,0,.142,hi,16 if f else 6)
                    k=-.277 if f else -.21
                    l=u-t;r=u+t
                    for s in (-1,1):
                        b(u+(t+.073)*s,.02,8.56,.146,.126,4.803)
                        if f:b(u+(t+.034)*s,.027,10.929,.24,.172,.115)
                    for z0 in (6.636,7.309): b(u,-.013,z0,1.784,.334,.124,.025)
                    for s in (-1,1):b(u+.812*s,-.016,6.969,.175,.288,.66)
                    if f:
                        for j0 in range(-3,4):
                            q=u+j0*.198
                            g.cyl(*self.pt(q,-.014,6.97),.048,.575,7)
                            g.cyl(*self.pt(q,-.014,6.917),.082,.24,7,.049)
                            b(q,-.013,6.756,.137,.154,.134)
                    else:
                        for j0 in range(-2,3):b(u+j0*.27,-.012,6.978,.113,.176,.65)
                self.panel(l,u-w/2,lo,hi,k);self.panel(u+w/2,r,lo,hi,k)
                self.panel(u-w/2,u+w/2,lo,z-h/2,k)
                if level==0 and (front or inner):
                    self.arch(u,5.205,w/2,.195,0,.128,hi,10 if f else 4)
                    b(u,-.322,5.282,1.48,.043,.346)
                    if f:
                        for s in (-1,1):b(u+.217*s,-.19,5.281,.04,.095,.229)
                else:
                    self.panel(u-w/2,u+w/2,z+h/2,hi,k)
                g.group('Halls • ' + ('Lawn windows' if front else 'Return windows'))
                self.frame(u,z,w,h,k,accent=front or inner)
    def dormer(self):
        self.g.group('Roof • Gabled dormers')
        b=self.box;f=self.fine
        b(0,-1.744,16.712,1.674,2.91,1.907)
        for s in (-1,1):b(.684*s,-.125,16.74,.306,.351,1.897)
        self.frame(0,16.839,1.069,1.427)
        self.shape([(-.899,17.57),(.899,17.57),(0,18.397)],-3.7,.037)
        for s in (-1,1):
            self.shape([(0,18.51),(s*1.094,17.639),(s*1.094,17.494),(0,18.365)],-4.02,.22 if f else .297)
            if f:self.shape([(0,18.346),(.874*s,17.639),(.752*s,17.639),(0,18.251)],.03,.105)
        b(0,.034,17.598,1.97,.24,.105)
        if f:b(0,.077,17.672,1.76,.152,.06)

def rear_pilasters(g,side,fine):
    """Six pilasters flank the three bays on the north pavilion.

    The centered north view and the oblique 2025 view establish spacing
    and silhouette. Projection depths and stepped profiles are estimated.
    https://commons.wikimedia.org/wiki/File:Penn_state_old_main_rear_nighttime.jpg
    https://images.onwardstate.com/uploads/2025/05/DSC_8248.jpg
    """
    g.group('Rear • Pilasters')
    for at,width in ((2.18,.81),(6.505,.738),(7.583,.738)):
        x=side*at
        def ledge(lo,hi,w,d,b=.012):
            g.box(x,-21.55-d/2,(lo+hi)/2,width*w,d,hi-lo,b if fine else 0)
        ledge(2.28,2.62,1.26,.465)
        ledge(2.61,3.03,1.11,.363)
        ledge(3.02,13.69,1,.315)
        ledge(13.68,13.845,1.13,.395)
        ledge(13.84,14.346,1.06,.36)
        ledge(14.34,14.513,1.23,.471)
        ledge(14.51,14.693,1.31,.506)
        if fine:
            ledge(3.024,3.117,1.17,.415)
            ledge(13.573,13.644,1.06,.346)
            ledge(14.45,14.537,1.28,.498)
            ledge(14.637,14.743,1.325,.562)
            for edge in (-1,1):
                g.box(x+edge*width*.388,-21.946,14.099,.084,.09,.46,.01)
            g.rod((x,-21.897,14.096),(x,-21.983,14.096),.126,14)
    # Wrap the corner on the two visible returns.
    g.box(side*8.742,-21.117,8.412,.265,.688,10.744,.012)
    g.box(side*8.765,-21.117,14.116,.34,.838,.672,.015)
    g.box(side*8.81,-21.117,14.562,.42,.994,.232,.016)

def rear_brickwork(g,side,fine):
    """Two stacks support one spandrel. Leave the central void open.
    https://images.onwardstate.com/uploads/2022/09/IMG_7092.jpg
    """
    g.group('Rear • Brick arch')
    y=-14.25
    r=1.14
    half=2.29
    zspring=21.357
    head=23.275
    d=1.33
    x=side*(half+r)/2
    g.box(x,y,(head+15.3)/2,half-r,d,head-15.3)
    g.box(x,y,head+.074,half-r+.222,d+.245,.159,.022)
    g.box(x,y,head-.131,half-r+.135,d+.134,.117,.013)
    if fine:
        g.box(x,y,head-.301,half-r+.099,d+.085,.064)
        g.box(x,y,zspring-.038,half-r+.11,d+.096,.109,.009)
    # A single arc is cut at x=0 by Kit, just like the central doorway.
    bridge=Wall(g,0,y,0,-1,fine)
    n=18 if fine else 8
    def polar(i,dr=0):
        return ((r+dr)*cos(i*pi/n),zspring+(r+dr)*sin(i*pi/n))
    for i in range(n):
        a,b=polar(i),polar(i+1)
        bridge.shape([a,b,(b[0],head),(a[0],head)],-d/2,d/2)
        if fine:
            row=[polar(i+.014),polar(i+1-.014),polar(i+1-.014,.216),polar(i+.014,.216)]
            for s in (-1,1):bridge.shape(row,s*(d/2-.031),s*(d/2+.055))
    g.box(0,y,head-.093,2*r+.035,d+.068,.159,.01)

def build(g,fine=True):
    f=fine;s=g.s
    def wall(x,y,nx,ny):return Wall(g,x,y,nx,ny,f)
    g.group('Halls • Continuous cores')
    for x,y,w,d in [(0,7.45,48.6,17.1),(0,-11.35,17.3,20.5),(30.15*s,5.7,11.7,28.6)]:
        g.box(x,y,6.181,w-1.46,d-1.46,18.47)
    # Stitch interior joins to avoid holes at re-entrant corners.
    for x,y,w,d in ((0,-1.106,16.1,2),(24.3*s,7.45,2,15.8)):
        g.box(x,y,6.181,w,d,18.47)
    mid=[0,3.19,6.38,9.57,12.32,15.92,19.41,22.93]
    wall(0,16,0,1).facade(48.6,[-i for i in mid[:0:-1]]+mid,[-i for i in mid[4:]]+mid[4:],[-3.19,0,3.19],True)
    wing=30.15*s
    outer=[-3.02,0,3.02]
    wall(wing,20,0,1).facade(11.7,outer,[0],(),True)
    wall(s*24.3,18,-s,0).facade(4,[0],(),(),True)
    wall(wing,-8.6,0,-1).facade(11.7,outer,inner=True)
    du=-(7.02-5.7) if s>0 else 7.22-5.7
    centres=sorted([-s*t for t in (-11.1,-7.94,-4.83,-1.657,4.588,7.738,10.936)]+[du])
    wall(36*s,5.7,s,0).facade(28.6,centres,doors=[du],inner=True)
    wall(8.65*s,-11.35,s,0).facade(20.5,[-7.39,-3.66,0,3.66,7.39],inner=True)
    arcade=[-6.425,-2.674,1.364,5.121]
    us=sorted([t*s for t in arcade])
    wall(16.475*s,-1.1,0,-1).facade(15.65,us,us,[-6.425*s],inner=True)
    wall(24.3*s,-4.85,-s,0).facade(7.5,[-1.69,1.69],inner=True)
    bays=[-4.36,0,4.36]
    wall(0,-21.6,0,-1).facade(17.3,bays,bays,[0],inner=True)
    rear_pilasters(g,s,f)
    rear_brickwork(g,s,f)
    g.group('Roof • Intersecting hips')
    def roof(x,y,w,d,r,h,turn=False):
        def pt(u,v,z):return (x+v,y-u,z) if turn else (x+u,y+v,z)
        a=w/2;b=d/2
        hips=[pt(-a,-b,15.43),pt(a,-b,15.43),pt(a,b,15.43),pt(-a,b,15.43),pt(-r,0,h),pt(r,0,h)]
        g.mesh(hips,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(3,2,1,0)])
        g.rod(hips[4],hips[5],.113,10 if f else 5)
        if f:
            for i,j in enumerate([4,5,5,4]):g.rod(hips[i],hips[j],.058,6)
    roof(0,7.45,61.3,17.8,22.63,19.89)
    roof(0,-8.5,26.9,17.92,5.1,19.89,True)
    roof(wing,5.7,29.3,12.44,7.2,19.85,True)
    for x in (13.76,17.26,20.76):wall(x*s,15,0,1).dormer()
    for x in (10.8,14.64,18.48,22.32):wall(x*s,-.18,0,-1).dormer()
    wall(wing,19.25,0,1).dormer()
    wall(wing,-7.9,0,-1).dormer()
    # Five gables on each end. See Onward State's winter view past the
    # freestanding bell and the 2017 Penn State east staircase photograph.
    # The pitch is estimated from the window bay spacing.
    for v in (-.62,2.54,5.70,8.86,12.02):wall(35.58*s,v,s,0).dormer()
    for v in (-16.59,-12.1,-7.62):wall(7.72*s,v,s,0).dormer()
    wall(2.065*s,-20.29,0,-1).dormer()
    g.group('Roof • Flues and downspouts')
    for x,y,w,d,z in [(23.84*s,9.25,1.19,1.69,22.13)]:
        g.box(x,y,(z+15)/2,w,d,z-15)
        g.box(x,y,z,w+.19,d+.19,.244,.024)
        g.box(x,y,z+.172,w-.088,d-.088,.117,.025)
        if f:
            for j in (.25,.47):g.box(x,y,z-j,w+.111,d+.111,.079)
    for x,y in [(14.12,16.159),(21.17,16.159),(35.47,20.156),(35.47,-8.753),(8.289,-21.76),(11.92,-1.257)]:
        g.cyl(x*s,y,8.77,.081 if f else .102,12.8,9 if f else 5)
        if f:
            for v in (3.2,6.7,10.5,14.2):g.cyl(x*s,y,v,.106,.099,9)
            g.cyl(x*s,y,14.375,.119,.412,10,.218)
