"""Berkey Creamery sales floor. All lengths in metres, +z entering from Curtin.
Original procedural geometry. See ../SOURCES.md and ../plan_check.py.
Scale assumption 2.25 m inner doors, camera ~1.29 m above terrazzo.
The 2016 views give reverse angles. Window seating perimeter is approximate.
"""
from math import pi, cos, sin, atan2, hypot, ceil, sqrt
from random import Random
from interiors import Room

OUTER=[[-2.8,0],[2.8,0],[2.8,2.28],[25.29,2.28],[25.29,10.5],[9.8,10.5],
       [9.8,15.6],[4.65,15.6],[4.65,15.3],[.1,15.3],[-2.9,12.3],[-2.9,5.95],
       [-4.62,5.95],[-4.62,2.28],[-2.8,2.28]]
H=3.35
STEEL='^a19f9d'
SATIN='^c3c4c2'
RIM='^555963'
BLUE='202a6a'
NAVY='192b52'
COBALT='28429b'
INK='212332'
MILK='f9f6e9'
WALL='f2f0eb'
WHITE='ffffff'
PALE='cceeff'
LIGHT='!fff9e9'
GLASS='%96b6c8'
TILE='ede5cc'
FLOOR='e3dbd0'

def cylinder(r,x,z,y,rad,h,c,n=16):
    r.rod(x,z,y-h/2,x,z,y+h/2,rad,c,n)
def link(r,a,b,y,h,depth,color):
    r.box((a[0]+b[0])*.5,(a[1]+b[1])*.5,y,hypot(b[0]-a[0],b[1]-a[1]),depth,h,color)
    r.d['boxes'][-1].append(atan2(a[1]-b[1],b[0]-a[0]))
class Frame:
    """A shelf, post or sign has a local front, pointing towards its reader."""
    def __init__(self,r,x,z,t=0):
        self.r=r;self.x=x;self.z=z;self.t=t
        self.u=cos(t);self.v=sin(t)
    def pt(self,a,b):
        return (self.x+self.u*a+self.v*b,self.z-self.v*a+self.u*b)
    def box(self,a,b,y,w,d,h,c):
        self.r.box(*self.pt(a,b),y,w,d,h,c)
        if self.t:self.r.d['boxes'][-1].append(self.t)
    def tube(self,a,b,y,rad,h,c,n=10):
        cylinder(self.r,*self.pt(a,b),y,rad,h,c,n)
    def sign(self,a,b,y,w,h,s,fg=WHITE,bg=BLUE):
        self.r.sign(*self.pt(a,b),y,w,h,s,fg,bg,self.t)
    def dot(self,a,b,y,radius,c,n=16):
        self.r.rod(*self.pt(a,b-.005),y,*self.pt(a,b+.005),y,radius,c,n)
    def guard(self,w,h=H,b=0):
        self.r.d['guards'].append([*self.pt(-w/2,b),*self.pt(w/2,b),0,h])

def surround(r):
    d=r.d
    d.update(shell={'outer':OUTER,'height':H},faces=[],guards=[],labels={},lenses={},
        daylights=[[-3.32,2.47,1.78,1.14],[0,1,1.7,1.56],[4.05,2.49,1.73,1.3],
          [8.1,2.59,1.75,1.44],[12.36,2.58,2.75,2.09],[24.94,7.9,2.3,1.46],[19.6,2.59,2.8,2.02]],
        ceilings=[[-4.62,9.79,0,15.6,3.08],[9.8,25.29,2.28,10.5,6.13],[-2.8,2.8,0,2.28,2.24]])
    # The retail footprint has two re-entrant corners. A triangle closes the diagonal.
    spans=[(-2.8,2.8,0,2.28),(-4.62,9.8,2.28,5.95),(-2.9,9.8,5.95,12.3),
           (.1,9.8,12.3,15.3),(4.65,9.8,15.3,15.6),(9.8,25.29,2.28,10.5)]
    for i,(a,b,c,e) in enumerate(spans):
        pos=((a+b)/2,(c+e)/2)
        r.box(*pos,-.085,b-a,e-c,.17,FLOOR)
        r.box(*pos,(6.16 if i==5 else H)+.05,b-a,e-c,.1,'f6f5ef')
    for y,c in ((0,FLOOR),(H,'f6f5ef')):
        d['faces'].append([[[-2.9,12.3,y],[.1,12.3,y],[.1,15.3,y],[-2.9,12.3,y]],c])
    # Solid returns, cooling plant excluded from the walkable area.
    for i in (4,5,6,7,8,9,10,11):
        a=OUTER[i];b=OUTER[(i+1)%len(OUTER)]
        height=6.16 if i==4 else H
        link(r,a,b,height/2,height,.122,TILE if i==11 else WALL)
        link(r,a,b,.072,.144,.152,'b6ac99')
    # The overlook opens into a shallow modeled interior.
    from ceiling import build as ceiling
    ceiling(r)
    # The white ceiling band opens out around the service area.
    r.box(2.48,5.86,H-.10,7.66,2.42,.193,WALL)
    for i in range(6):
        x=-.84+i*1.24
        cylinder(r,x,5.94,3.145,.065,.015,LIGHT)
    for x,z in [(-1.2,4.98),(1.41,6.61),(4.69,5.22)]:
        cylinder(r,x,z,3.128,.086,.056,WHITE)
        cylinder(r,x,z,3.091,.044,.046,RIM)
    # Smooth light-block wall and gray office door in the recess.
    r.box(-4.62,4.115,H/2,.11,3.67,H,TILE)
    for j in range(10):
        r.box(-4.554,4.116,.258*j,.006,3.67,.008,'c1b89e')
        for i in range(7):
            r.box(-4.553,2.51+.524*i+.252*(j%2),.129+.258*j,.007,.006,.254,'c7b89f')
    f=Frame(r,-4.536,5.27,pi/2)
    f.box(0,0,1.14,1.064,.083,2.28,'4a4d50')
    f.box(0,.05,1.096,.948,.043,2.19,'757b7f')
    f.box(-.245,.079,1.31,.16,.016,.88,'354047')
    f.box(-.245,.093,1.32,.112,.012,.813,'93a6ab')
    f.box(.01,.097,2.051,.289,.068,.081,SATIN)
    f.box(-.327,.112,1.034,.147,.044,.028,SATIN)
    f.box(0,.094,.072,.935,.018,.137,STEEL)
    f.sign(.112,.092,1.734,.419,.152,'CREAMERY OFFICE',WHITE,'747c81')
    f.sign(.122,.092,1.412,.245,.287,'NOTICE','252329','efd474')

def glazing(r,x,z,t,w,height,sill=.211):
    f=Frame(r,x,z,t)
    n=max(1,round(w/1.38))
    if sill:f.box(0,0,sill/2,w,.17,sill,TILE)
    f.box(0,0,(height+sill)/2,w,.018,height-sill,GLASS)
    for i in range(n+1):f.box(-w/2+i*w/n,0,height*.5,.082,.148,height,SATIN)
    for h in [sill,.974,2.37,height-.051]+([3.66,4.97] if height>4 else []):
        f.box(0,0,h,w,.109,.074,SATIN)

def entrance(r):
    for z in [0,2.28]:
        for x in [-1.81,0,1.81]:
            r.box(x,z,1.136,.083,.185,2.272,STEEL,True)
            r.box(x,z,2.8,.067,.11,1.095,STEEL)
        r.box(0,z,2.321,3.66,.167,.159,STEEL)
        r.box(0,z,2.875,3.56,.022,.947,GLASS)
        for s in [-1,1]:
            glazing(r,2.306*s,z,0,.988,H)
            r.block(2.31*s,z,1.11,.99,.14,2.22)
            for j in [0,1]:
                # Four open, parallel swing leaves per line. Bars sit inside the recess.
                fx=s*(1.717 if j else .113)
                f=Frame(r,fx,z+.425,pi/2*s*(1 if j else -1))
                r.block(fx,z+.425,1.12,.073,.85,2.24)
                f.box(0,0,1.12,.79,.019,2.122,GLASS)
                for p in [-.39,.39]:f.box(p,0,1.107,.078,.073,2.214,STEEL)
                for y,h in [(.096,.192),(1.004,.056),(2.155,.110)]:
                    f.box(0,0,y,.788,.083,h,STEEL)
                f.box(0,.076,1.009,.736,.071,.046,SATIN)
                f.box(.23,.051,2.071,.28,.076,.071,RIM)
                # Stainless pulls on the outside face. The push rail stays on the inside.
                q=-.28 if (j and s<0) or (not j and s>0) else .28
                f.tube(q,-.098,1.109,.015,1.90,SATIN)
                for Hinge in (.273,1.923):
                    r.rod(*f.pt(q,-.099),Hinge,*f.pt(q,-.019),Hinge,.013,STEEL,8)
                f.dot(.113,-.026,1.452,.062,'edd042')
                f.box(-.015,-.022,1.24,.106,.012,.129,WHITE)
                for n in range(3):f.box(-.015,-.031,1.272-.028*n,.078,.006,.008,BLUE)
        r.box(0,z,.007,3.66,.172,.014,SATIN)
        r.sign(-.63,z+.111,2.493,.39,.143,'EXIT','e24e35','fdf4e8')
    glazing(r,-2.8,1.14,pi/2,2.28,H)
    glazing(r,2.8,1.14,-pi/2,2.28,H)
    glazing(r,-3.71,2.28,0,1.82,H)
    glazing(r,4.07,2.28,0,2.54,H)
    glazing(r,7.57,2.28,0,4.46,H)
    glazing(r,14.905,2.28,0,10.21,6.16)
    # Side leaf, not a second walkable entrance.
    f=Frame(r,-4.476,3.798,pi/2)
    f.box(0,0,1.18,1.063,.089,2.36,RIM)
    f.box(0,.052,1.26,.915,.035,2.025,'afc2c6')
    f.box(0,.111,1.011,.919,.066,.042,SATIN)
    for x in (-4.27,5.02):
        r.box(x,2.52,1.69,.522,.456,3.38,'b9a398')
        r.block(x,2.52,1.69,.522,.456,3.38)
        r.box(x,2.52,.431,.542,.478,.862,TILE)
        for j in range(28):
            for i in range(3):
                width=.522/3
                r.box(x+(i-1)*width,2.752,.908+j*.088,width-.006,.027,.079,
                    ('a55842','ae6445','90503e','b46b52')[(i+j*3+j//3)%4])
        r.box(x,2.52,.906,.565,.495,.067,'e4dfca')
    for x in [-.906,.906]:
        r.box(x,3.61,.007,1.695,2.26,.014,'~666c76')
        r.box(x,1.097,.006,1.709,1.79,.012,'~818797')
        # Lettering is represented as woven bars on the floor, no upright floating signs.
        r.box(x-.497,3.69,.017,.316,.374,.006,NAVY)
        for j in range(2):
            r.box(x+.133,3.585+j*.195,.017,.816-.129*j,.114,.005,'~454e61')
    # Litter bin, perforated liner and lobby brochure holders.
    cylinder(r,-2.05,2.918,.44,.212,.84,COBALT,24)
    cylinder(r,-2.05,2.918,.80,.196,.144,INK,20)
    for y in [.077,.703,.885]:cylinder(r,-2.05,2.918,y,.227,.061,BLUE,20)
    r.block(-2.05,2.918,.45,.432,.432,.9)
    r.sign(-2.05,3.134,.445,.299,.118,'CREAMERY',WHITE,COBALT)
    for i,x in enumerate([-3.95,-3.27]):
        r.box(x,2.93,.02,.407,.284,.035,RIM)
        cylinder(r,x,2.93,.618,.018,1.19,RIM)
        r.box(x,2.93,1.099,.372,.026,.71,SATIN)
        for j in range(3):
            r.box(x,2.989,.891+.218*j,.362,.089,.182,[BLUE,'b5c7d3','f6f5ee'][(i+j)%3])
            r.box(x,3.024,.843+.218*j,.376,.075,.054,RIM)
        r.block(x,2.93,.719,.407,.284,1.438)
    r.box(4.953,2.856,1.16,.222,.189,.352,'ebebe3')
    r.box(4.953,2.957,1.11,.139,.024,.114,STEEL)

def make():
    from creamery_front import decorate
    from creamery_street import approach, facade
    from terrace import patio
    from stock import merchandise
    r=Room('Berkey Creamery',[-4.62,25.29,0,15.6])
    d=r.d
    for title,builder in (('Structure',surround),('Entrance',entrance),
            ('Cold cases',cold_cases),('Counter',checkout),('Shop',merchandise),('Cafe',seating),
            ('Storefront',decorate),('Approach',approach),('Arcade',facade),('Patio',patio)):
        builder(r)
        d.setdefault('parts',{})[title]=[len(d[k]) for k in ('boxes','rods','faces')]
    from route import route
    route(r)
    import im,dorm
    dorm.facade(r)
    d["parts"]["Bigler Hall"]=[len(d[k]) for k in ("boxes","rods","faces")]
    im.entry(r)
    d["parts"]["IM entrance"]=[len(d[k]) for k in ("boxes","rods","faces")]
    def eye(key,label,x,z,u,v,pitch,angle):
        d['labels'][key]=label
        r.spawn(key,x,z,atan2(v-z,u-x),pitch)
        d['lenses'][key]=angle
    eye('creamInside','Sales floor',-1.05,4.10,4.65,10.8,-.053,83)
    eye('creamBakery','Bakery',4.264,7.139,5.83,7.524,-.371,65)
    eye('creamCoffee','Coffee bar',6.04,6.72,6.39,5.07,-.145,71)
    eye('creamIsland','Chilled island',2.435,8.451,.48,6.64,-.184,59)
    eye('creamMilk','Cold drinks',-.79,8.544,-2.31,8.15,-.202,69)
    eye('creamDoor','Glass doors',.18,5.43,-.148,.61,-.112,78)
    eye('creamCases','Cold cases',1.89,8.56,-1.42,11.94,-.012,81)
    eye('creamCounter','Order counter',3.41,8.60,7.45,12.51,.022,70)
    eye('creamCafe','Window seating',12.67,6.56,20.6,5.86,.125,74)
    eye('creamQueue','From checkout',4.04,11.74,-.59,5.65,-.091,71)
    eye('creamBrewers','Brewers',2.7765,6.6563,4.5417,5.716,-.06635,16.8)
    eye('creamTaps','Taps',5.125,5.778,5.624,5.086,-.167,48)
    eye('creamShake','Shakes',7.237,9.287,7.677,12.917,.016,27.5)
    eye('creamScoop','Dipping well',7.29,9.36,7.39,10.33,-.56,62)
    eye('creamTill','Register',4.20,11.30,5.22,11.71,-.40,58)
    eye('creamSteps','Steps',-4.56,-7.82,.19,0,.113,58)
    eye('creamWalk','Along the glass',5.89,-1.71,19.43,1.39,.135,69)
    eye('creamArcade','Arcade',-9.33,-1.32,1.41,1.19,.047,70)
    eye('creamCorner','Corner',30.04,-2.182,26.84,1.461,.222,78)
    eye('creamSide','West arcade',29.75,8.545,26.203,5.081,.145,79)
    eye('creamPatio','Patio',38.244,1.39,38.21,16.56,.054,63)
    eye('creamStreet','Wide view',-12.93,-20.8,3.51,1,.223,59)
    eye('creamWindow','Looking out',22.14,6.23,25.6,4.97,.11,76)
    eye('creamErickson','West wall',32.12,7.515,26.176,5.08,.235,63)
    eye('creamCanopy','Under the canopy',29.251,6.498,26.46,5.615,.16,73)
    eye('creamBackDoor','Back door',22.029,9.79,25.83,9.81,.006,61)
    eye('creamBackOpen','Patio exit',24.015,9.78,26.651,9.87,-.155,78)
    eye('creamEntryWest','From patio',27.904,9.894,25.26,9.556,.019,65)
    eye('creamCeiling','Ceiling',17.52,6.315,25.02,5.326,.696,68)
    eye('creamUpper','Upper windows',17.53,6.682,10.699,6.034,.326,59)
    eye('creamFlagsOut','Patio flags ↑',30.02,5.48,25.064,5.304,.014,46)
    eye('creamFlagsFront','Curtin flags ↑',22.65,-2.10,22.644,2.62,.018,42)
    eye('creamFive','Seat frames',29.788,6.589,26.548,7.08,-.283,42)
    eye('creamPennants','Pennants',14.367,6.328,25.02,5.764,.312,60)
    eye('creamAisle','Window aisle',4.009,3.296,10.17,3.604,-.16,64)
    eye('creamBenches','Loop benches',38.688,-5.135,38.298,4.982,.023,72)
    eye('creamMerch','Display racks',13.486,6.133,9.91,4.602,-.16,68)
    eye('creamReturn','From the café',17.068,5.549,9.67,6.77,.11,62)
    eye('creamPickup','Pickup',9.109,8.788,8.681,10.444,.328,68)
    eye('creamLaneway','Along the patio',29.015,6.925,38.223,7.44,.012,63)
    eye('creamArc','Glass return',29.117,2.66,25.317,5.868,.173,70)
    eye('creamEast','Historic marker',-10.91,-8.864,-20.88,-6.79,.053,63)
    eye('creamAcademic','Food Science',-46.484,-11.26,-47.21,-3,.261,68)
    for i,(label,x,z,X,Z) in enumerate(d.get('routeStops',[])):
        eye('creamRoute'+str(i),label,x,z,X,Z,.245 if i in (9,10,42) else .128 if i in (11,12,13,15,17,43) else .03,67)
    eye('creamIM','IM entrance',-516.49,-11.4,-516.46,8.3,.26,67)
    d['testWalk']=[[-.92,.28,0],[-.92,4.85,0],[-.92,8.4,0],[2.52,8.4,0],
        [4.02,8.4,0],[5.28,9.21,0],[8.37,8.61,0]]
    return d

def cold_cases(r):
    # Chilled runs measured on the admissions tour, from far to near.
    # Positive local b points towards the aisle, receding merchandise uses negative b.
    rng=Random(462)
    banks=[(2.405,14.736,pi,5,3.995),(-1.036,12.794,3*pi/4,4,3.012),(-2.45,8.725,pi/2,7,5.27)]
    for k,(x,z,t,count,width) in enumerate(banks):
        f=Frame(r,x,z,t);bay=width/count
        cold=k==2
        f.guard(width+.3,b=.235)
        f.box(0,-.248,1.675,width+.16,.452,3.35,WALL)
        f.box(0,-.02,.111,width+.18,.209,.222,'b5b1ab')
        f.box(0,-.258,1.157,width,.347,1.886,'cd799d' if cold else 'cdbf8c')
        f.box(0,0,1.153,width+.048,.064,1.928,'4a4346')
        for j in range(count):
            u=(j+.5)*bay-width*.5
            f.box(u,.042,1.157,bay-.037,.018,1.832,'!ffd5e7' if cold else '!fff6c8')
            f.dot(u,.012,2.197,.068,NAVY)
            f.dot(u,.024,2.207,.032,WHITE,7)
            f.sign(u,.04,2.201,.091,.056,'I ♥ PSU',WHITE,NAVY)
            for side in (-1,1):
                f.box(u+side*(bay*.5-.013),.129,1.159,.026,.204,1.886,STEEL)
                f.box(u+side*(bay*.5-.051),.166,1.159,.021,.022,1.787,'!ffc9f2' if cold else LIGHT)
            # Distinct tiers inside each case. Narrow bottles with a screw cap
            # alternate with larger two-tone milk jugs. Other banks hold cartons.
            rows=6 if cold else (6 if k==1 else 5)
            for i in range(rows):
                h=.248+i*(1.76/rows)
                f.box(u,.125,h,bay-.051,.168,.023,'f5e2ee' if cold else 'f2eac8')
                f.box(u,.214,h-.005,.116,.009,.032,NAVY)
                n=(6 if (i>=3 or j<3) else 4) if cold else 4
                pitch=(bay-.125)/n
                tone=(('f5e6d9','eddcc9','e1abc6','eca95a','a46a51','f7dfcd')[(j+i//2)%6] if cold
                     else ['fff7dd','ffedc4','f8ddb6','fff9d8','f4efbc'][(j+i)%5])
                label=(('7d4f8a','935079','2e4f8a','b46737')[(j+i)%4] if cold else ['29487b','43628b','405384'][(j+i)%3])
                for q in range(n):
                    a=u+(q-(n-1)/2)*pitch
                    base=h+.013
                    if cold:
                        # Capped milk bottles. Keep a narrow neck, a molded
                        # shoulder and room between the bottles and glass.
                        rr=.041 if n==6 else .059
                        hh=.158 if n==6 else .186
                        f.tube(a,.127,base+hh*.5,rr,hh,tone,8)
                        f.tube(a,.127,base+hh+.013,rr*.707,.027,tone,8)
                        f.tube(a,.127,base+hh+.036,.019,.021,'faf2fa',7)
                        f.box(a,.128+rr,base+.087,.052,.005,.061,label)
                        if n==4:
                            f.box(a+.054,.111,base+.146,.012,.024,.072,tone)
                            f.box(a+.045,.111,base+.179,.029,.024,.014,tone)
                    else:
                        # Round blue-lidded ice cream tubs, as in the
                        # university's 160th anniversary freezer photograph.
                        rr=pitch*.431
                        f.tube(a,.13,base+.116,rr,.232,tone,9)
                        f.box(a,.132+rr,base+.171,.106,.005,.014,'c09f54')
                        f.dot(a,.136+rr,base+.103,.034,'143665',9)
                        f.tube(a,.13,base+.237,rr+.004,.016,label,9)
                        f.box(a,.14+rr,base+.087,.066,.008,.013,'e8ebe3')
            f.box(u,.209,1.151,bay-.034,.017,.018,SATIN)
            f.box(u,.226,1.158,bay-.024,.009,1.84,'%e69fd3' if cold else '%c3c9a3')
            handle=u-bay*.5+.052
            for cy in [.791,1.441]:
                f.box(handle,.252,cy,.023,.075,.028,RIM)
            f.tube(handle,.281,1.116,.014,.667,SATIN,8)
            if not cold and j%2==1:f.sign(u,.234,1.948,bay-.109,.117,'We ship!',WHITE,NAVY)
        for h in [.207,2.098]:
            f.box(0,.118,h,width+.056,.237,.047,SATIN)
        # Three separate digital menu arrays, name strips and menu linework.
        menu=[['WE SHIP','SHIP SHIP','HOOOORAY!'],['PINTS','HALF GALLONS'],['CREAMERY','FAVORITES','MAKE IT','YOUR WAY']][k]
        length=width-.307
        w=length/len(menu)
        for j,heading in enumerate(menu):
            u=(j-.5*(len(menu)-1))*w
            f.box(u,.036,2.715,w-.009,.132,.647,RIM)
            f.box(u,.115,2.715,w-.028,.034,.619,BLUE)
            f.sign(u,.136,2.89,w-.064,.177,heading,PALE,BLUE)
            for a in range(5):
                for side in [-1,1]:
                    f.box(u+.226*w*side,.141,2.739-.063*a,w*rng.uniform(.205,.362),.008,.017,'!adc6f1')
                f.box(u+.411*w,.142,2.739-.063*a,.058,.008,.017,'!fcdfbd')
    # Short white jambs close the two register changes and both end returns.
    # Collision uses the visible face of the glass, including on the diagonal.
    for a,b in [((4.385,14.501),(4.704,14.501)),((.428,14.501),(.176,13.692)),
                ((-1.944,11.565),(-2.215,11.339)),((-2.215,6.088),(-2.9,5.978))]:
        link(r,a,b,1.675,3.35,.089,WALL)
        link(r,a,b,.102,.201,.095,'b5b1ab')
        r.d['guards'].append([*a,*b,0,3.35])
    for x,z in [(.585,14.212),(-1.697,11.405)]:
        # Wire cradle, nested basket rims, open upper basket and folded handles.
        for s in (-1,1):
            r.box(x+s*.142,z,.019,.017,.405,.034,STEEL)
            r.box(x,z+s*.19,.047,.344,.015,.021,SATIN)
            for m in (-1,1):
                r.rod(x+s*.155,z+m*.19,.048,x+s*.192,z+m*.227,.194,.008,STEEL,7)
        r.box(x,z,.334,.373,.427,.558,BLUE)
        for j in range(15):
            r.box(x,z,.166+.032*j,.405,.465,.016,COBALT if j%3 else '3c4ca6')
        for s in (-1,1):
            r.box(x+s*.192,z,.699,.016,.448,.181,BLUE)
            r.box(x,z+s*.216,.699,.376,.015,.181,BLUE)
            for j in range(5):
                r.box(x+s*.196,z,.645+j*.035,.018,.469,.014,COBALT)
                r.box(x,z+s*.229,.645+j*.035,.386,.016,.014,COBALT)
            r.box(x+s*.175,z,.791,.016,.407,.015,RIM)
            r.box(x,z+s*.199,.794,.361,.017,.016,INK)
        r.block(x,z,.412,.432,.46,.826)


def checkout(r):
    # Admissions stop 9 for the signs and queues. The three dipping bays and
    # four lids per bay in Cacela photos 9 and 6. The middle bay is open.
    # Cacela 3 records the small displays on the register side of the curve.
    x,z=7.6,12.6
    def rad(a,rr,cx=x,cz=z):return cx+rr*sin(a),cz+rr*cos(a)
    def scene(t,rr):return Frame(r,*rad(t,rr),t)
    def quad(points,c):
        r.d['faces'].append([points,c])
    def pipe(f,a,b,rad,c,n=8):
        r.rod(*f.pt(*a[:2]),a[2],*f.pt(*b[:2]),b[2],rad,c,n)
    # The soffit has a shadow gap, a narrow white return and a recessed disk.
    for y,h,rr,c in [(3.144,.412,2.887,'e1e3e7'),(2.922,.032,2.887,'f9f8f4'),
                     (2.872,.068,2.724,WALL),(2.818,.040,2.713,'1b1a21'),
                     (2.741,.114,2.724,WHITE),(2.670,.028,2.522,'fbf5ed')]:
        cylinder(r,x,z,y,rr,h,c,76)
    for i in range(18):
        p=rad(i*pi/9,2.231)
        cylinder(r,*p,2.652,.082,.011,SATIN,16)
        cylinder(r,*p,2.644,.071,.006,LIGHT,16)
    for i in range(4):
        p=rad(i*pi/2+.64,1.69)
        cylinder(r,*p,2.643,.079,.032,WALL)
        cylinder(r,*p,2.613,.059,.037,'d6d2ca')
        cylinder(r,*p,2.588,.033,.016,'44444a' if i==2 else MILK)
    # Steel column at the point of sale, behind the terminals. The diverging
    # queue symbols on the column belong to the same two hanging notices.
    cx,cz=rad(4.54,1.81)
    cylinder(r,cx,cz,1.328,.307,2.656,'^bebec3',36)
    r.block(cx,cz,1.328,.55,.55,2.656)
    for s in (-1,1):
        f=Frame(r,cx,cz,3.90+s*.475)
        f.dot(0,.312,1.939,.092,NAVY,20)
        for a,b in [((-.04*s,2.0),(.042*s,1.902)),((.042*s,1.902),(-.023*s,1.902)),((.042*s,1.902),(.042*s,1.96))]:
            pipe(f,(a[0],.319,a[1]),(b[0],.319,b[1]),.008,WHITE)
        f.sign(0,.313,2.102,.239,.068,'CONES' if s<0 else 'ALL ITEMS',NAVY,'d4d5d6')
    start=2.399
    pitch=.558
    # Swept stainless face. The top, recessed blue strip and speckled plinth
    # share their edge vertices. The metal edge runs under the worktop.
    t0,t1=pi*.732,pi*1.618
    section=[(2.674,.01,'&d7d6d2'),(2.674,.172,'a9a8a8'),(2.715,.172,'^9da0ab'),
             (2.715,.805,'!839cff'),(2.784,.806,'595b8b'),(2.831,.824,'^99989d'),
             (2.831,.939,'ece9df'),(2.843,.94,'f9f5ed'),(2.843,.9765,'fff9eb'),
             (1.935,.9765,'^b6b4ac'),(1.935,.01,'acacac')]
    def ring(a):
        return [[*rad(a,rr),h] for rr,h,c in section]
    n=36
    for i in range(n):
        a=t0+i*(t1-t0)/n;b=t0+(i+1)*(t1-t0)/n
        p,q=ring(a),ring(b)
        for k,(_,_,c) in enumerate(section[:-1]):
            if k==8 and 8<=i<16:
                # Cut through the swept worktop for the open centre bay.
                # Front and rear edges share exact vertices with the stone.
                bay=scene(start+1.5*pitch,2.333)
                def rim(j,b):return [*bay.pt(-.488+(j-8)*.122,b),.9765]
                fl,fr=rim(i,.231),rim(i+1,.231)
                bl,br=rim(i,-.335),rim(i+1,-.335)
                quad([p[8],q[8],fr,fl],c)
                quad([bl,br,q[9],p[9]],c)
                if i==8:quad([p[8],fl,bl,p[9]],c)
                if i==15:quad([fr,q[8],q[9],br],c)
            else:
                quad([p[k],q[k],q[k+1],p[k+1]],c)
        r.d['guards'].append([*rad(a,2.747),*rad(b,2.747),0,.9765])
        if not i%2:
            f=scene(a+(b-a),2.39)
            r.block(*f.pt(0,0),.48825,.538,.547,.9765)
    for t in [t0,t1]:
        f=scene(t,2.388)
        f.box(0,0,.489,.017,.893,.974,'^a3a6aa')
    # Straight end returns to the five-door case. No collision cuts the aisle.
    r.box(4.858,14.498,.471,.515,1.747,.942,STEEL,True)
    r.box(4.858,14.498,.938,.589,1.814,.068,MILK)
    r.d['guards'].append([4.89,13.585,4.858,14.51,0,.977])
    # Steel stanchions, lit discs, cup nests and black napkin dispensers.
    for j in range(4):
        f=scene(start+j*pitch,2.667)
        f.tube(0,.072,.409,.157,.816,'^b7b7ba',18)
        f.tube(0,.072,.029,.161,.056,RIM,18)
        f.tube(0,-.011,1.22,.171,.487,'^aaaeb3',24)
        for h in (1.049,1.101,1.153,1.205):
            f.tube(0,-.011,h,.173,.010,'!fdf3df',24)
        f.dot(0,.157,1.329,.132,SATIN,24)
        f.dot(0,.169,1.329,.117,LIGHT,24)
        # Stylized mark, without transferring the original graphic.
        f.sign(0,.18,1.333,.157,.052,'BERKEY',NAVY,'fff4db')
        f.box(0,-.024,1.688,.236,.172,.458,STEEL)
        f.box(0,.106,1.702,.182,.136,.389,'272933')
        f.box(0,.178,1.744,.142,.014,.149,'1178a5')
        f.sign(0,.19,1.778,.139,.041,'Allergens',WHITE,'1178a5')
        for k in range(3):f.box(0,.19,1.741-.019*k,.113-.014*k,.004,.006,'bbdaef')
        f.box(0,.171,1.531,.164,.025,.055,'15191e')
        f.box(0,.152,1.478,.132,.066,.015,WALL)
        f.box(0,-.156,1.755,.157,.083,.251,'eead42')
        f.box(0,-.201,1.739,.092,.009,.106,'155b9e')
        # Back of each post holds stacks of tapered, nested paper serving bowls.
        for q,h in enumerate((.235,.173)):
            b=-.274-q*.128
            f.tube(0,b,.978+h/2,.051,h,'f7edd8',12)
            for m in range(6):
                f.tube(0,b,.975+h-.011*m,.058,.004,WHITE,12)
        for s in (-1,1):
            quad([[*f.pt(s*.14,b),h] for b,h in [(-.075,.977),(-.075,1.431),(-.521,1.121),(-.521,.977)]],STEEL)
    for j in range(3):
        f=scene(start+(j+.5)*pitch,2.333)
        # Two closed bays after Cacela 6, one open after B0_12, n10_0
        # and B0_39. Exposed tubs sit *below* the stainless collar.
        if j!=1:
            f.box(0,-.052,.984,1.018,.609,.014,RIM)
            for i in range(4):
                u=(i-1.5)*.252
                f.box(u,-.052,.998,.246,.592,.017,'^c7c5bf')
                f.box(u+(.078 if i in [0,2] else -.078),-.12,1.016,.034,.168,.025,INK)
        else:
            f.box(0,-.052,.756,.979,.572,.016,'a29e96')
            for b in (-.335,.231):
                f.box(0,b,.875,.977,.015,.225,'edf0ee')
                f.box(0,b,.988,1.016,.038,.025,SATIN)
                for i in range(8):f.dot((i-3.5)*.116,b+.008,.954,.005,STEEL,6)
            for u in (-.488,0,.488):
                f.box(u,-.052,.877,.019,.563,.222,'e2e4e6')
                f.box(u,-.052,.99,.036,.565,.026,SATIN)
            # Actual flavors and stock vary. Two rows fit inside each pair.
            for i,c in enumerate(('dfb678','fff2c2','865033','a3ccad','fff1bb','cd9d7a','b96f67','ede6d4')):
                u=(i%4-1.5)*.241
                b=-.183+(i//4)*.262
                f.tube(u,b,.852,.105,.175,'c9996c',14)
                f.tube(u,b,.94,.108,.011,'faf1e1',14)
                f.tube(u,b,.946,.098,.009,c,14)
                for m in range(3):
                    t=2.2*m+i*.49
                    f.tube(u+.056*sin(t),b+.056*cos(t),.952,.032,.005+.003*m,c,8)
                if i in (0,3,6,7):
                    for k in range(6):
                        f.tube(u+.065*cos(2.35*k),b+.063*sin(2.35*k),.958,.005,.005,'654734',5)
        for s in (-1,1):
            f.box(s*.496,-.036,1.013,.014,.563,.014,SATIN)
            # SmartStock-style spoon cassettes, separate from the high towers.
            # Recess the spoon heel beneath the smoked hinged front cover.
            a=s*.505
            f.box(a,.333,.989,.147,.126,.024,'202228')
            f.box(a,.306,1.191,.137,.068,.382,'^8b8c8f')
            f.box(a,.369,1.229,.133,.058,.306,'30343b')
            for dx in (-.063,.063):f.box(a+dx,.397,1.228,.006,.01,.301,'484d56')
            for h in (1.084,1.377):f.box(a,.367,h,.139,.065,.011,'545a63')
            f.box(a,.401,1.233,.007,.006,.182,'10131b')
            f.box(a,.403,1.344,.047,.007,.011,'d8dcde')
            f.box(a,.345,1.05,.072,.055,.02,RIM)
            f.box(a,.364,1.017,.104,.084,.027,'15171d')
            pipe(f,(a,.352,1.054),(a,.417,1.038),.008,'2b2d32')
            f.dot(a+.039,.403,1.166,.01,'98a1a9',8)
            f.box(a+.039,.405,1.134,.005,.006,.052,'98a1a9')
        # Clear curved counter guard. Two flat leaves, a slim glass shelf and
        # three chromed supports as seen from the staff side of the dip station.
        for s in (-1,1):
            f.box(s*.258,.254,1.166,.503,.008,.357,'%accdd0')
        f.box(0,.13,1.351,1.091,.281,.011,'%afced5')
        f.box(0,.272,1.351,1.098,.005,.010,'6f9e9c')
        for q in (-.522,0,.522):
            f.tube(q,.256,1.172,.009,.389,SATIN,8)
            f.tube(q,.256,.989,.018,.024,RIM,10)
            pipe(f,(q,-.03,1.362),(q,.282,1.362),.009,SATIN)
            for h in (1.06,1.274):f.dot(q,.272,h,.011,STEEL,8)
        f.sign(.092,.265,1.293,.056,.069,str(3-j),WHITE,'658694')
        f.sign(-.117,.267,1.25,.127,.117,'Allergens',WHITE,'167da4')
    # A short, sloped slab about the local horizontal axis. The clerks'
    # monitors face inward while each customer pin pad tilts toward the public.
    def sloped(f,u,b,h,w,d,thickness,pitch,c):
        cs,sn=cos(pitch),sin(pitch)
        pts=[]
        for x,y,v in [(-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1),(-1,1,-1),(1,1,-1),(1,1,1),(-1,1,1)]:
            q=v*d*.5;z=y*thickness*.5
            pts.append([*f.pt(u+x*w*.5,b+q*cs+z*sn),h+z*cs-q*sn])
        for ids in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)):
            quad([pts[i] for i in reversed(ids)],c)
    # The 2024 PA Discoveries register close-up shows two swivel terminals,
    # pole displays, separate card readers, wands, honey bottles and a pump.
    for j,t in enumerate([4.345,4.817]):
        f=scene(t,2.394)
        f.box(0,-.013,1.009,.287,.241,.065,'252a31')
        f.tube(0,-.003,1.128,.047,.188,'353842')
        pipe(f,(-.063,-.03,1.218),(.063,-.03,1.218),.028,RIM,10)
        sloped(f,0,-.054,1.25,.39,.237,.044,-1.089,'282b33')
        sloped(f,0,-.0766,1.2618,.357,.204,.006,-1.089,'536477')
        f.box(0,.03,1.228,.163,.065,.118,'393c41')
        f.box(0,.069,1.268,.204,.051,.094,'55595e')
        f.box(0,.097,1.268,.168,.008,.058,'1d2036')
        f.box(0,.103,1.27,.147,.005,.042,'!858bc0')
        f.sign(0,.108,1.269,.127,.028,'WELCOME','202248','aab5da')
        # A 180 × 83 mm Lane-like envelope and the five-row keypad of n2_9.
        f.box(.112,.285,.99,.116,.134,.025,INK)
        f.tube(.112,.284,1.041,.024,.082,'272728')
        sloped(f,.112,.281,1.098,.083,.18,.043,.62,'222731')
        def pin(u,v,w,h,c):
            y=1.098+.024*cos(.62)-v*sin(.62)
            z=.281+v*cos(.62)+.024*sin(.62)
            def corner(x,t):
                return [*f.pt(.112+u+x,z+t*cos(.62)),y-t*sin(.62)]
            quad([corner(-w,-h),corner(w,-h),corner(w,h),corner(-w,h)],c)
        pin(0,-.045,.032,.032,'!6698cb')
        for k in range(5):
            for m in range(3):
                pin((m-1)*.023,.001+.017*k,.009,.006,
                    '707883' if k<4 else ('b54749','e8bb44','409565')[m])
        sloped(f,.112,.356,1.045,.064,.006,.011,.62,'0b1016')
        # Compact receipt printer with paper slot next to the monitor.
        f.box(.279,.034,1.05,.129,.164,.144,'2f3339')
        f.box(.279,.024,1.124,.125,.125,.01,'464b52')
        f.box(.279,.067,1.132,.094,.018,.01,'10141c')
        sloped(f,.279,.051,1.151,.079,.055,.002,.93,'e9e8dc')
        f.dot(.31,.118,1.098,.006,'!78cc95',6)
        # Wired scanner on a cradle. A low merchandise sign faces the visitors.
        f.tube(-.301,.052,.99,.063,.026,INK)
        pipe(f,(-.301,.052,1),(-.301,.087,1.121),.024,'14181e')
        f.box(-.301,.086,1.136,.074,.087,.05,INK)
        f.box(-.301,.13,1.144,.048,.007,.011,'!58ba9a')
        for a,b in [((-.299,.053,1.004),(-.192,.118,.981)),((-.192,.118,.981),(-.108,.062,.99))]:
            pipe(f,a,b,.004,INK)
        if j==0:
            f.box(-.177,.308,.985,.159,.104,.016,SATIN)
            f.box(-.177,.308,1.116,.146,.016,.251,'fffbe6')
            f.sign(-.177,.319,1.191,.14,.041,'CREAMERY',NAVY,'fffbe6')
            for i in range(6):f.box(-.177,.318,1.149-.016*i,.10-.01*(i%3),.003,.005,'7c838c')
            f.tube(.29,.295,1.004,.093,.053,'^c3ad8a',16)
            for k in range(7):
                f.tube(.29+cos(k*.91)*.055,.295+sin(k*.91)*.055,1.041,.023,.052,['ebac4a','eadbaf','93572c'][k%3],6)
        else:
            for k in range(2):
                u=.247+.092*k
                f.tube(u,.211,1.048,.042,.143,'7d3a13',10)
                f.tube(u,.211,1.125,.032,.039,'aa6024',10)
                f.tube(u,.211,1.16,.024,.037,'f5c343',12)
                f.box(u,.253,1.056,.056,.008,.054,'f0c267')
            f.tube(-.278,.304,1.061,.055,.162,'%ccf3ef')
            f.tube(-.278,.304,1.157,.021,.041,WALL)
            f.tube(-.278,.304,1.195,.009,.042,SATIN)
            f.box(-.309,.304,1.218,.093,.022,.008,WALL)
            f.box(-.278,.361,1.06,.067,.006,.074,'59babf')
    # White tiled prep wall with staggered navy inserts and an illuminated cove.
    back=Frame(r,9.633,13.014,-pi/2)
    back.box(0,-.02,1.50,4.91,.055,3.0,'fff0cb')
    back.box(0,.101,2.306,4.812,.201,.088,MILK)
    back.box(0,.093,2.25,4.776,.149,.021,'!fff2c5')
    for row in range(3):
        for k in range(10):
            back.box(-2.218+.476*k+.22*(row%2),.013,1.397+row*.23,.111,.012,.111,NAVY)
    # Stop short of the first dip well. The floor cabinets begin behind it.
    back.box(.388,.417,.454,3.975,.795,.908,'^737c88')
    back.box(.388,.421,.933,4.014,.867,.052,'^cecfcc')
    back.box(.388,.174,1.319,3.846,.337,.039,SATIN)
    for k in range(7):
        u=-1.31+.566*k
        back.box(u,.822,.493,.552,.018,.706,STEEL if k<5 else BLUE)
        back.box(u,.841,.737,.249,.019,.028,RIM)
        if k%2:
            back.box(u,.086,1.23,.033,.094,.163,STEEL)
        else:
            for j in range(2):
                back.tube(u+.115*j,.217,1.428+.026*j,.048,.183+.052*j,MILK,10)
                for i in range(3):back.tube(u+.115*j,.217,1.52+.052*j-.016*i,.053,.006,WHITE,10)
    # The 2016 reverse view and the 2024 close-up place these machines on
    # the BLUE island, rather than on the tiled rear wall. See CounterNotes.md.
    back.box(-1.218,.073,1.659,.741,.071,.413,INK)
    back.box(-1.218,.114,1.659,.698,.013,.377,'151f28')
    back.box(-1.218,.105,1.394,.087,.044,.112,RIM)
    back.box(-1.218,.136,1.352,.286,.185,.025,STEEL)
    # The yellow tile return is visible behind the menu and cup shelf in
    # the 2024 image. Keep the blue accents staggered on both walls.
    rear=Frame(r,7.232,15.482,pi)
    rear.box(0,0,1.604,4.832,.087,3.225,'fff1d3')
    rear.box(0,.145,2.327,4.78,.228,.109,MILK)
    rear.box(0,.152,2.263,4.76,.162,.021,'!ffedbd')
    for row in range(3):
        for k in range(9):
            rear.box(-2.087+.471*k+.225*(row%2),.063,1.397+row*.23,.111,.017,.111,NAVY)
    rear.box(0,.365,.457,4.64,.708,.914,STEEL)
    rear.box(0,.395,.939,4.74,.817,.048,SATIN)
    rear.box(0,.233,1.318,4.68,.347,.039,STEEL)
    for j in range(8):
        u=-2.023+.579*j
        rear.box(u,.724,.475,.548,.022,.803,'^818585')
        rear.box(u,.743,.729,.291,.041,.033,RIM)
        rear.box(u,.249,1.266,.039,.206,.113,STEEL)
        if j in (0,4,6,7):
            for k in range(3):
                x=u-.139+.12*k
                h=.223+.036*((j+k)%3)
                rear.tube(x,.231,1.338+h/2,.051,h,MILK,12)
                for l in range(6):rear.tube(x,.231,1.338+h-.016*l,.055,.005,WHITE,12)
        else:
            for k in range(2):
                x=u+.123*k
                rear.tube(x,.223,1.435,.044,.193,['713524','a94c21','dfad59'][j%3],10)
                rear.tube(x,.223,1.461,.046,.067,MILK,10)
                rear.tube(x,.223,1.581,.017,.104,'e6e1c9',8)
    # Blue equipment island. Keep all the equipment on its existing footprint.
    bar=Frame(r,7.666,12.976,3.924)
    bar.box(0,-.131,.482,1.863,.572,.963,BLUE)
    bar.box(0,0,.989,1.921,.903,.06,STEEL)
    bar.box(0,.277,.118,1.862,.244,.063,'183873')
    bar.box(0,.277,.514,1.862,.244,.046,COBALT)
    for a in (-.91,-.45,0,.45,.91):
        bar.box(a,.278,.548,.037,.247,.828,BLUE)
    for k in range(4):
        a=-.679+.452*k
        bar.box(a,.266,.268,.354,.194,.237,('b18b63','d3cab3','c4473b','b18b63')[k])
        bar.box(a,.366,.277,.103,.004,.065,MILK)
    for j in range(8):
        bar.box(-.798+j*.228,.448,.947,.195,.008,.024,'^424b50')
    # Rinse sink and sprung sprayer. The arch belongs left of the milk unit.
    bar.box(-.829,.164,1.023,.211,.343,.009,SATIN)
    bar.box(-.829,.164,1.028,.182,.319,.004,'374554')
    bar.tube(-.829,-.041,1.038,.041,.038,STEEL)
    bar.tube(-.829,-.041,1.163,.014,.22,'^d4d9dd')
    pipe(bar,(-.832,-.043,1.112),(-.903,-.043,1.159),.009,SATIN)
    for j in range(12):
        def neck(i):
            t=i*pi/12
            return (-.829,.07-.111*cos(t),1.273+.124*sin(t))
        pipe(bar,neck(j),neck(j+1),.011,STEEL)
        pipe(bar,neck(j),neck(j+.19),.013,'^4e5662')
    bar.tube(-.829,.181,1.233,.021,.089,'^c5c6c8')
    bar.tube(-.829,.181,1.185,.026,.013,'303737')
    # Three quiet-blender profiles. Clear radiused hoods rotate around paired
    # dark pivots. Their hinges and lifting rails are visible even from the queue.
    for j,a in enumerate((-.583,-.358,-.133)):
        bar.box(a,.103,1.032,.187,.25,.025,'192026')
        bar.box(a,.103,1.112,.211,.268,.139,'343943')
        bar.box(a,.103,1.185,.215,.271,.012,'15191f')
        bar.box(a,.241,1.14,.193,.012,.063,'191d28')
        bar.box(a,.249,1.156,.074,.006,.018,'567980')
        for i in range(6):bar.dot(a+.029*(i-2.5),.249,1.127,.008,'b9c7cf' if i<5 else 'a74336',6)
        for i in range(3):bar.box(a,.238,1.071+i*.009,.133,.004,.004,'131822')
        # Jar, dark base collar, handle and lid inside the shield.
        bar.tube(a,.094,1.207,.058,.032,RIM,8)
        bar.tube(a,.094,1.308,.059,.17,'%a6c2cf',8)
        bar.tube(a,.094,1.396,.064,.018,'485464',10)
        pipe(bar,(a+.054,.089,1.262),(a+.08,.089,1.28),.008,STEEL)
        bar.tube(a+.08,.089,1.32,.008,.086,STEEL,6)
        pipe(bar,(a+.054,.089,1.37),(a+.08,.089,1.362),.008,STEEL)
        profile=[(-.024,1.19),(-.024,1.436),(.019,1.469),(.092,1.474),
                 (.153,1.46),(.196,1.431),(.223,1.38),(.231,1.322),(.23,1.19)]
        for i,((b,y),(B,Y)) in enumerate(zip(profile,profile[1:])):
            quad([[*bar.pt(a+u,v),h] for u,v,h in
                 [(-.101,b,y),(.101,b,y),(.101,B,Y),(-.101,B,Y)]],'%a6c2d4')
            for side in (-.101,.101):
                u=a+side
                if i>=2:pipe(bar,(u,b,y),(u,B,Y),.009,'23262d',6)
                if i!=0:
                    quad([[*bar.pt(u,v),h] for v,h in [(b,y),(B,Y),(B,1.19),(b,1.19)]],'%b0cdd8')
        for s in (-1,1):
            pipe(bar,(a+s*.094,.222,1.332),(a+s*.11,.222,1.332),.028,INK,10)
            pipe(bar,(a+s*.11,.222,1.332),(a+s*.111,.222,1.332),.012,STEEL,8)
        pipe(bar,(a-.098,.102,1.475),(a+.098,.102,1.475),.012,'181a1d')
    # Twin milk valve cabinet, dimensioned from the Majestic profile with
    # short feet. Moving the door back leaves room for both lift handles.
    milk=.326
    bar.box(milk,-.119,1.538,.626,.311,.928,'^77797d')
    bar.box(milk,-.051,1.709,.654,.388,.592,'^a9a8a6')
    bar.box(milk,.147,1.705,.644,.016,.584,'262628')
    bar.box(milk,.171,1.705,.641,.047,.577,'^c6c6c2')
    bar.box(milk,-.049,2.009,.654,.392,.011,'^dadbd9')
    bar.box(milk,.043,1.24,.584,.019,.302,'^656869')
    bar.box(milk,.056,1.157,.569,.009,.089,'222831')
    bar.box(milk,.127,1.077,.643,.341,.041,STEEL)
    bar.box(milk,.194,1.101,.602,.173,.013,RIM)
    for i in range(14):bar.box(milk+(i-6.5)*.042,.194,1.111,.017,.162,.007,SATIN)
    for s in (-1,1):
        for b in (-.159,.227):bar.tube(milk+s*.283,b,1.039,.022,.041,INK,8)
        bar.box(milk+s*.312,.092,1.238,.017,.161,.309,STEEL)
        a=milk+s*.154
        bar.box(a,.127,1.398,.155,.125,.036,RIM)
        bar.tube(a,.168,1.364,.024,.052,SATIN,10)
        bar.tube(a,.168,1.33,.011,.033,'dcdacf',8)
        pipe(bar,(a-.077,.135,1.371),(a+.077,.135,1.371),.012,STEEL)
        for sign in (-1,1):
            pipe(bar,(a+sign*.061,.135,1.371),(a+sign*.061,.285,1.345),.008,SATIN)
        pipe(bar,(a-.083,.285,1.345),(a+.083,.285,1.345),.012,'^d5dbda',10)
    bar.dot(.103,.20,1.902,.041,'^66686d',16)
    bar.dot(.103,.208,1.902,.032,MILK,16)
    pipe(bar,(.103,.215,1.902),(.087,.215,1.919),.0026,'262c3a')
    bar.box(.013,.202,1.628,.033,.031,.124,'^666a74')
    bar.box(.007,.228,1.62,.026,.026,.086,SATIN)
    for h in (1.483,1.924):bar.tube(.648,.185,h,.013,.093,STEEL,8)
    # One three-spindle counter mixer to the right. The older photos show
    # additional mixers on the left, where the later photos show clear hoods.
    a=.807
    bar.box(a,.132,1.039,.3,.223,.038,'^85898b')
    bar.box(a,.054,1.252,.282,.066,.394,'^9fa2a3')
    bar.box(a,.132,1.477,.285,.224,.102,'^b3b4b5')
    bar.box(a,.131,1.534,.271,.206,.015,RIM)
    for j in range(3):
        u=a+(j-1)*.092
        bar.dot(u,.249,1.491,.011,'ae4034',8)
        bar.tube(u,.192,1.412,.026,.044,STEEL,8)
        bar.tube(u,.192,1.283,.006,.222,SATIN,6)
        bar.tube(u,.192,1.17,.021,.013,'^b4b5bb',8)
        bar.box(u,.106,1.216,.062,.043,.159,'^606a71')
        bar.box(u,.139,1.127,.066,.087,.015,STEEL)
        if j!=1:
            bar.tube(u,.183,1.206,.036,.143,'^c4c6c6',10)
            bar.tube(u,.183,1.286,.04,.018,STEEL,10)
    bar.box(.797,.25,1.463,.142,.012,.033,'383b41')
    for j in range(4):bar.box(.75+j*.03,.259,1.463,.018,.005,.011,'a4aaa9')
    # Three blue screens above the back island replace the 2016 printed menu.
    # The names are examples of actual flavors. Availability and prices vary.
    menu=[['Bittersweet Mint','Chocolate Chip Cookie Dough','Peachy Paterno','Cherry Quist'],
          ['Cookies & Cream','Alumni Swirl','WPSU Coffee Break','Death by Chocolate'],
          ['Chocolate','Strawberry','Vanilla Bean','MILKSHAKES']]
    for i,rows in enumerate(menu):
        a=.771*(i-1)
        bar.box(a,.319,2.192,.765,.066,.476,'161829')
        bar.box(a,.355,2.192,.745,.012,.451,'!183d9e')
        if i!=1:
            bar.tube(a,.297,2.537,.022,.235,INK)
            bar.tube(a,.297,2.649,.073,.018,INK)
        bar.sign(a,.365,2.361,.688,.076,'CONES & BOWLS','eef9ff','194db1')
        bar.box(a,.364,2.311,.689,.006,.005,'728ad9')
        for k,s in enumerate(rows):
            y=2.269-k*.079
            bar.sign(a,.365,y,.665,.054,s,'ffffff','1a3994')
            if s!='MILKSHAKES':
                for j in range((k+i)%3+1):bar.dot(a-.294+j*.019,.37,y-.031,.006,'85b2dc',6)
    # Payment lettering read from the 360 and from the closer 2024 picture.
    for k,t in enumerate([3.501,4.473]):
        f=scene(t,2.41)
        for s in (-1,1):
            f.tube(s*.316,0,2.572,.005,.166,RIM)
            f.dot(s*.316,.015,2.458,.011,SATIN,8)
        f.box(0,0,2.242,.817,.021,.49,'26254b')
        f.sign(0,.013,2.383,.747,.078,['CONES, BOWLS, SHAKES','PACKAGED ICE CREAM'][k],WHITE,'26254b')
        if k:
            f.sign(0,.013,2.312,.689,.064,'& OTHER ITEMS',WHITE,'26254b')
            f.sign(0,.013,2.173,.72,.164,'PAY HERE','6ed6ff','26254b')
        else:
            f.sign(0,.013,2.284,.72,.121,'PAY HERE','6ed6ff','26254b')
            f.sign(0,.013,2.166,.569,.119,'FIRST','6ed6ff','26254b')
            f.sign(0,.013,2.055,.644,.056,'Select flavor at dipping area',WHITE,'26254b')
    f=scene(2.724,2.446)
    for s in [-1,1]:f.tube(s*.261,0,2.524,.005,.264,STEEL)
    f.box(0,0,2.212,.748,.018,.49,'21233c')
    f.sign(0,.015,2.389,.622,.06,'SHAKES,',WHITE,'21233c')
    f.sign(0,.015,2.32,.716,.061,'ALLERGEN CONES & BOWLS',WHITE,'21233c')
    f.sign(0,.015,2.216,.527,.127,'PICK UP','65c8ec','21233c')
    f.sign(0,.015,2.084,.391,.122,'HERE','65c8ec','21233c')

def seating(r):
    # The reverse views on the official store page and Cacela 4 show a thin
    # one-piece shell, a four-spoke base, and a continuous sill desk. Reference
    # positions G0_19 and G0_22 also show where the two glazed walls return.
    # The table positions and pennant spacing are approximate.
    def face(points,c):
        r.d['faces'].append([points,c])
    def desk(x,z,theta,length,chairs):
        f=Frame(r,x,z,theta)
        f.box(0,0,.748,length,.457,.047,'ecebe5')
        f.box(0,.226,.749,length,.018,.029,'^c8c9c4')
        for j in range(chairs+1):
            u=(j/chairs-.5)*(length-.274)
            f.tube(u,.063,.363,.029,.726,SATIN)
            f.tube(u,.063,.024,.066,.048,RIM)
            f.box(u,0,.698,.053,.37,.056,STEEL)
        for j in range(chairs):
            u=(j+.5-chairs/2)*length/chairs
            chair(*f.pt(u,.436),theta+.024*(j%3-1))
    def chair(x,z,a):
        # The form is swept continuously from the front lip under the sitter
        # into the waist of the chair and out to the curled tips of the back.
        # +b points away from the person and +a across the seat.
        f=Frame(r,x,z,a)
        rows=[ # height, depth, half width, crown at edges, return of sides
            (.419,-.224,.166,.012,-.032),(.451,-.211,.199,.011,-.027),
            (.461,-.172,.214,.012,-.011),(.448,-.075,.217,.019,.001),
            (.438,.037,.213,.026,.006),(.443,.124,.188,.027,.012),
            (.455,.174,.159,.021,.012),(.486,.207,.136,.009,.019),
            (.534,.218,.134,.009,.026),(.594,.214,.151,.004,.034),
            (.698,.225,.201,.008,.054),(.788,.249,.221,.008,.052),
            (.817,.255,.212,.020,.049),(.826,.258,.199,.019,.046)]
        def pt(row,u):
            h,b,w,rise,cup=row
            return [*f.pt(w*u,b-cup*u*u), h+rise*u*u]
        grid=[[pt(row,(j-4)/4) for j in range(9)] for row in rows]
        for i,(p,q) in enumerate(zip(grid,grid[1:])):
            for j in range(8):
                face([p[j],q[j],q[j+1],p[j+1]],'203955' if i<7 else '193650')
        # A rolled lip delineates the curved silhouette without a box back.
        for p,q in zip(grid,grid[1:]):
            for j in (0,-1):r.rod(*p[j],*q[j],.0065,'213a51',5)
        for row in (grid[0],grid[-1]):
            for p,q in zip(row,row[1:]):r.rod(*p,*q,.006,'304965',5)
        for j in range(-3,4):
            u=j*.154
            for k in (7,8,9):
                p,q=pt(rows[k],u),pt(rows[k+1],u)
                r.rod(*p,*q,.0041,'112942',5)
        # Chrome wire frame runs underneath the shell with outward rake.
        for side in (-1,1):
            r.rod(*f.pt(.179*side,-.149),.416,*f.pt(.179*side,.149),.416,.011,STEEL,7)
            r.rod(*f.pt(-.181,.114*side),.416,*f.pt(.181,.114*side),.416,.010,SATIN,7)
            for end in (-1,1):
                foot=f.pt(side*.211,end*.201)
                r.rod(*foot,.019,*f.pt(.179*side,.149*end),.416,.0118,SATIN,7)
                cylinder(r,*foot,.012,.019,.024,'484946',7)
                f.tube(.127*side,.114*end,.437,.015,.042,RIM,6)
        r.block(x,z,.412,.403,.437,.824)
    from overlook import build as overlook
    overlook(r)
    cylinder(r,9.866,9.486,1.665,.213,3.33,SATIN,26)
    cylinder(r,9.866,9.486,.054,.221,.108,STEEL,26)
    r.block(9.866,9.486,1.671,.434,.434,3.342)
    # Thin glazing channels, perimeter shadow joint, and privacy film
    # running below the worktop. Lighter desk band wraps the glass corner.
    for x,z,t,length in [(14.905,2.372,0,10.21)]:
        f=Frame(r,x,z,t)
        f.box(0,0,.549,length,.018,.691,'b3c2c2')
        for h,th,depth in [(1.007,.068,.056),(2.262,.05,.041),(3.275,.203,.175),
                            (3.633,.054,.06),(4.286,.042,.051),(5.593,.044,.053)]:
            f.box(0,0,h,length,depth,th,SATIN)
        # The recessed perimeter trim continues in ceiling.py.
    # The national flag hangs vertically, with the canton by the suspension.
    f=Frame(r,20.51,5.037,pi/2)
    f.box(0,0,5.964,.968,.022,.028,STEEL)
    for u in [-.43,.43]:f.tube(u,0,6.06,.008,.201,RIM)
    for i in range(13):
        u=(i-6)*.071
        b=.021*cos((i-2)*.83)
        f.box(u,b,5.223,.072,.016,1.472,'ae3542' if i%2==0 else MILK)
    for side in (-1,1):
        f.box(.211,side*.038,5.632,.484,.012,.642,NAVY)
        for row in range(9):
            for i in range(6-row%2):
                f.box(.014+i*.079+row%2*.0395,side*.046,5.913-row*.07,.022,.005,.021,MILK)
    desk(14.33,2.672,0,5.21,6)
    # Light speckled tops over aluminum four-spoke bases. Leave access at
    # the window and through the middle between each pair of table groups.
    for k,(x,z) in enumerate([(x,z) for x in (13.57,16.04,18.61,21.09,23.57) for z in ((4.81,8.09) if x<17 else (3.69,7.86))]):
        for n in range(4):
            f=Frame(r,x,z,n*pi/2+.194)
            f.box(0,.191,.089,.043,.382,.059,STEEL)
            f.tube(0,.368,.048,.018,.063,STEEL,8)
            f.tube(0,.368,.011,.03,.022,RIM,8)
        cylinder(r,x,z,.376,.054,.653,SATIN)
        cylinder(r,x,z,.706,.177,.039,STEEL)
        cylinder(r,x,z,.746,.488,.047,'b8b4ab',32)
        cylinder(r,x,z,.773,.487,.01,'d8d5d0',32)
        r.block(x,z,.389,.812,.812,.778)
        for j in range(4):
            a=pi/2*j+.60+.088*(k%4)
            rad=.667+.043*sin(7*j+3*k)
            chair(x+rad*sin(a),z+rad*cos(a),a+.092*cos(2*j-k))
        # Individual tubs with blue snap lids on the cafe tables.
        if k not in (3,6):
            f=Frame(r,x+.084,z+.04,.172*k)
            f.tube(0,0,.887,.069,.215,'faf9ee',16)
            f.tube(0,0,.992,.073,.029,'254da2',16)
            f.tube(0,0,1.007,.061,.006,'143a89',16)
            for turn in (0,pi):
                g=Frame(r,*f.pt(0,0),f.t+turn)
                g.box(0,.068,.913,.102,.007,.049,'b3454c')
                g.box(0,.069,.868,.083,.007,.018,'384b76')
    # A single child seat in the WTAJ window bay.
    f=Frame(r,24.692,5.997,-pi/2)
    for sign in (-1,1):
        for end in (-1,1):
            r.rod(*f.pt(.209*sign,.202*end),0,*f.pt(.144*sign,.117*end),.692,.022,'938472',8)
        f.box(.153*sign,0,.603,.046,.334,.05,'a2937d')
    f.box(0,-.13,.587,.365,.044,.262,'a2937d')
    f.box(0,0,.469,.352,.314,.051,'a4957f')
    f.box(0,.142,.635,.398,.227,.04,NAVY)
    r.block(24.692,5.997,.349,.418,.417,.698)
