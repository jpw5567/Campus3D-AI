"""Burrowes, University Park. Local +X southeast, +Y southwest to the Mall.

Exterior reconstruction. See BotanyRefs/burrowes/notes.md for survey,
photographs, known simplifications and the distinction from Willard Hall.
The modelling origin is the centre of the whole OPP envelope, not the door.
"""
from kit import Kit, sin, cos, pi
X,Z,A=6.71646185,40.41629763,pi/2-.7745
SHOTS=[
    ['burrowes','Burrowes',.23,52.7,10.38,.2,9.4,15.49,52],
    ['buplaza','Plaza',-6.85,33.6,0,.21,10,14.43,59],
    ['buurn','Urns',7.71,16.04,19.7,.25,9.4,19.62,54],
    ['budoor','Door',-.74,14.86,0,.17,9.42,11.76,56],
    ['bunorth','North wing',-58.1,36.5,15.5,-36,7.2,13.2,57],
    ['busouth','South wing',17.25,26.65,13.81,33.4,4.53,12.3,63],
    ['bustairs','Glass stair',30.31,-21.65,11.7,30.27,-4.08,13.97,62],
    ['burear','Rear',.45,-31.75,14.83,.14,-5.97,14.74,68],
    ['buroof','Roof',53,73.7,79,.12,0,11.65,55]]
SOLIDS=[]
RAILS=[]
TEXTS=[]
parts={}
brick='e1ceb0 Brick'
wing='dbc7a5 Brick'
ivory='efe4d1 Stone'
stone='ddd1ba Stone'
warm='d3c1a6 Stone'
shadow='a3917b Band'
plinth='c4b8a6 Concrete'
slate='737c85 Slate'
zinc='838586 Zinc'
metal='403833 Bronze'
iron='252932 Iron'
glass='445563 Glass'
mirror='456375 Glass'
brass='ac8551 Brass'
pave='c7bcad Paving'
colx=(-5.135,-1.635,2.046,5.50)
core=[-19.06,-15.39,-11.80,-8.03,-3.35,.20,3.775,8.4,12.12,15.74,19.48]

def start(name):
    global g
    g=Kit(name)
    parts[name]=g.groups
def B(m,x,y,h,w,d,t,r=0):
    g.group(m)
    g.box(x,y,h,w,d,t,r)
def C(m,x,y,h,r,t,top=None,n=16):
    g.group(m)
    g.cyl(x,y,h,r,t,n,top)
def bar(m,p,q,r,n=6):
    g.group(m)
    g.rod(p,q,r,n)
def top(m,p):
    if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))<0:p=p[::-1]
    g.group(m);g.poly(p)
def solid(x,y,w,d,lo,hi):
    SOLIDS.append([x,y,w,d,lo,hi])
def spiral(x,y,h,sign):
    def point(i):
        a=i*pi*3.2/17
        r=.17-.139*i/17
        return x+sign*r*sin(a),y,h+r*cos(a)
    for i in range(17):bar(ivory,point(i),point(i+1),.022,6)

def sash(x,y,z,w,h,lights,transom=False):
    # The screen sits inside a 200 mm deep wall opening.
    B(metal,x,y-.194,z,w,.095,h)
    for j in range(lights):
        u=x+w*((j+.5)/lights-.5)
        B(glass,u,y-.136,z,w/lights-.07,.035,h-.085)
        if j:B(metal,u-w/(2*lights),y-.116,z,.049,.073,h)
    B(metal,x,y-.097,z+h*(.21 if transom else -.035),w,.078,.04)
    for s in (-1,1):B(metal,x+s*(w/2-.022),y-.093,z,.045,.148,h)
    B(ivory,x,y+.019,z-h/2-.039,w+.163,.361,.094,.009)

def main_face(side):
    # Construct face outwards at positive Y, then turn rear face through pi.
    front=side>0
    y=9.36 if front else 5.99
    mid=.17*side
    start('70  Education Building' if front else '71  Back of centre')
    bays=core if front else [-a for a in core[::-1]]
    B(brick,mid,y-.82,13.31,51.60,.926,18.686)
    B(plinth,mid,y-.158,6.78,51.64,.43,5.6)
    levels=[(10.467,13.238,1.483,2),(14.618,16.723,2.362,3),(18.85,20.84,1.508,2)]
    for lo,hi,mo in [(9.49,10.48,stone),(13.227,14.632,brick),
                     (16.716,18.87,stone),(20.817,22.623,brick)]:
        B(mo,mid,y-.221,(hi+lo)/2,51.62,.443,hi-lo)
    for i,(lo,hi,w,n) in enumerate(levels):
        left=mid-25.81
        for index,x in enumerate(bays):
            door=front and i==0 and index==5
            width=1.711 if door else w
            startx=x-width/2
            B(brick,(startx+left)/2,y-.227,(hi+lo)/2,startx-left,.454,hi-lo)
            left=x+width/2
            if not door:
                sash(x,y,(lo+hi)/2,width,hi-lo,n,i==0)
                if i==0:
                    # Side reveals, pronounced limestone drip and head.
                    for s in [-1,1]:
                        B(stone,x+.902*s,y+.047,11.87,.30,.257,2.893)
                        B(ivory,x+.888*s,y+.094,13.193,.374,.301,.157)
                    for zz,ww,d,t in [(13.347,2.13,.187,.221),(13.492,2.376,.279,.075),(13.578,2.431,.325,.105)]:
                        B(stone,x,y+.086,zz,ww,d,t)
        B(brick,(left+mid+25.81)/2,y-.228,(hi+lo)/2,mid+25.81-left,.456,hi-lo)
    for i,(a,b) in enumerate(zip(bays,bays[1:])):
        x=(a+b)/2
        if not front or i not in (4,5):
            B(brick,x,y+.063,13.63,.665,.163,6.105)
        B(brick,x,y+.062,20.01,.654,.169,2.862)
        if front and i in (3,4,5,6):continue
        B(ivory,x,y+.087,17.832,.515,.247,.398)
        bar(warm,(x,y+.19,17.852),(x,y+.245,17.852),.158,10)
    for s in (-1,1):
        for offset,w in [(20.744,.612),(25.621,.251)]:
            B(brick,mid+s*offset,y+.062,15.959,w,.156,11.021)
    for z,t,d,m in [(9.63,.246,.22,warm),(9.81,.119,.286,stone),(10.139,.559,.18,stone),
                    (10.404,.086,.308,ivory),(10.488,.074,.208,warm),
                    (16.878,.214,.123,stone),(17.056,.134,.184,ivory),
                    (17.202,.151,.205,stone),(17.342,.064,.25,ivory),
                    (18.057,.108,.21,warm),(18.211,.192,.288,ivory),
                    (18.392,.132,.413,stone),(18.515,.095,.506,ivory),
                    (21.494,.123,.199,stone),(21.619,.135,.301,ivory),
                    (21.728,.073,.375,metal),(22.539,.181,.178,warm)]:
        if front and z<10.6:
            # The sill band stops against the jambs at the door.
            for l,r in ((mid-25.81-d/2,-.804),(1.203,mid+25.81+d/2)):
                B(m,(l+r)/2,y+.025,z,r-l,d+.206,t)
        else:B(m,mid,y+.025,z,51.62+d,d+.206,t)
    if not front:
        for x in bays:
            B(metal,x,y+.091,7.702,1.86,.117,2.147)
            for s in (-1,1):B(glass,x+.438*s,y+.157,7.702,.832,.042,2.026)
            B(stone,x,y+.105,6.604,2.04,.22,.127)
        for vs,fs in g.groups.values():
            vs[:]=[(-a,-b,h) for a,b,h in vs]

def doorway():
    start('72  Bronze door')
    x=.2
    B(iron,x,9.421,11.334,1.821,.172,3.281)
    for side in (-1,1):
        u=x+.412*side
        B(metal,u,9.542,10.989,.812,.118,2.532,.014)
        for i in range(4):
            z=10.036+.627*i
            B('504235 Bronze',u,9.612,z,.722,.035,.558,.012)
            B(metal,u,9.644,z,.667,.033,.511)
            bar('816446 Bronze',(u,9.662,z),(u,9.691,z),.126,16)
            bar(brass,(u,9.69,z),(u,9.707,z),.091,12)
            for j in range(6):
                t=pi*j/3
                bar(metal,(u,9.713,z),(u+.072*cos(t),9.712,z+.072*sin(t)),.012,5)
            for s in [-1,1]:
                bar(brass,(u+s*.35,9.627,z+.281),(u+s*.35,9.669,z+.281),.026,7)
        ux=x+.129*side
        B('87643b Bronze',ux,9.683,10.852,.078,.059,.26)
        bar(brass,(ux,9.687,10.886),(ux,9.769,10.886),.039,8)
        for i in range(14):
            t=i*pi/7
            a=(i+1)*pi/7
            bar(brass,(ux+.075*cos(t),9.773,10.811+.075*sin(t)),(ux+.075*cos(a),9.773,10.811+.075*sin(a)),.015,6)
        for offset,ww,v in [(.905,.12,9.577),(1.024,.133,9.60),(1.191,.19,9.489)]:
            B(ivory,x+side*offset,v,11.29,ww,.232,3.18,.01)
        B(stone,x+side*1.174,9.57,13.167,.268,.218,.303,.022)
        for k in range(4):B(warm,x+side*(1.088+.055*k),9.686,13.167,.018,.019,.238)
    B(glass,x,9.537,12.584,1.581,.086,.566)
    for i in range(-7,8):
        a=i*.098
        for j in range(3):
            z=12.315+j*.175
            bar(metal,(x+a-.049,9.596,z),(x+a+.049,9.596,z+.175),.008)
            bar(metal,(x+a+.049,9.593,z),(x+a-.049,9.593,z+.175),.008)
    for z,w,t,d in [(12.911,2.023,.103,.426),(13.108,2.559,.259,.322),(13.320,2.602,.184,.368),
                    (13.457,2.756,.093,.473),(13.561,2.896,.102,.522)]:
        B(ivory,x,9.493,z,w,d,t,.014)
    B(stone,x,9.42,14.02,3.103,.152,.817)
    B(iron,x,9.827,12.935,.052,.481,.058)
    B(iron,x,10.047,12.806,.05,.061,.254)
    C(iron,x,10.047,12.625,.172,.134,.059,6)
    C('e2cf9c Globe',x,10.047,12.402,.111,.314,.145,6)
    C(iron,x,10.047,12.222,.044,.077,.128,6)
    for j in range(6):
        a=j*pi/3
        bar(iron,(x+.115*cos(a),10.047+.115*sin(a),12.246),(x+.149*cos(a),10.047+.149*sin(a),12.56),.012)
    B('ded0be Paving',x,9.72,9.713,1.939,.58,.064,.008)
    solid(x,9.47,2.29,.306,-5,13.656)

def peristyle():
    start('73  Ionic portico')
    for x in colx:
        y=10.034
        solid(x,y,1.289,1.304,9.68,19.22)
        B(stone,x,y,10.188,1.392,1.375,.969,.018)
        B(ivory,x,y,10.702,1.409,1.414,.089,.014)
        if abs(x)<3:B(metal,x,y+.706,10.20,.64,.036,.478,.008)
        for z,r,t,r2 in [(10.819,.642,.146,.562),(10.931,.581,.078,.527),
                        (11.029,.573,.12,.552),(11.128,.526,.078,.498),
                        (16.897,.472,.139,.527),(17.001,.535,.078,.564),(17.134,.562,.19,.635)]:
            C(ivory,x,y,z,r,t,r2,24)
        C(stone,x,y,13.999,.499,5.677,.458,32)
        for sign in [-1,1]:
            u=x+.454*sign
            bar(ivory,(u,y-.47,17.164),(u,y+.49,17.164),.209,16)
            bar(warm,(u,y+.487,17.164),(u,y+.513,17.164),.179,16)
            spiral(u,y+.522,17.164,sign)
        B(ivory,x,y,17.388,1.358,1.313,.124,.016)
        B(stone,x,y,17.914,1.236,1.254,.937)
        for j in range(12):
            a=j*pi/6
            bar(warm,(x+.245*cos(a),y+.633,18.016+.235*sin(a)),
                (x+.245*cos(a+.525),y+.653,18.016+.235*sin(a+.525)),.051,6)
        for z,d,t in [(18.394,1.429,.107),(18.506,1.558,.116),(18.624,1.671,.118),
                      (18.762,1.814,.157),(18.944,1.506,.215),(19.126,1.346,.16)]:
            B(ivory,x,y,z,d,d,t,.019)
        # Tapered classical urns. Laser samples catch the rims near H 20.9.
        for z,r,t,rt in [(19.281,.326,.162,.36),(19.462,.348,.204,.211),
                         (19.812,.223,.50,.428),(20.237,.428,.353,.48),
                         (20.47,.49,.125,.473),(20.583,.494,.11,.504),
                         (20.75,.494,.219,.182),(20.893,.169,.11,.055)]:
            C(stone,x,y,z,r,t,rt,18)
        for j in range(14):
            a=pi*j/7
            bar(ivory,(x+.237*cos(a),y+.237*sin(a),19.602),(x+.428*cos(a),y+.428*sin(a),20.062),.022)
            bar(warm,(x+.465*cos(a),y+.465*sin(a),20.41),(x+.481*cos(a),y+.481*sin(a),20.536),.04)
    for j in range(-47,48):B(stone,.2+.122*j,9.569,17.362,.061,.111,.084)
    for x,t in [(-3.35,'THOMAS H BURROWES'),(.2,'JAMES P WICKERSHAM'),(3.775,'NATHAN C SCHAEFFER')]:
        TEXTS.append([x,9.604,17.149,2.29,.179,t,True])

def central_roof():
    start('74  Hip roof and anthemion crest')
    solid(.15,1.685,51.636,15.374,-20,22.69)
    # 2025 profile, shallow pitched steel roof over the older cornice.
    B(brick,.15,1.686,13.4,51.584,13.659,18.561)
    for s in [-1,1]:
        u=.15+s*25.795
        for level,t,d in [(9.754,.395,.254),(10.378,.171,.395),(17.684,1.293,.305),
                          (18.47,.246,.548),(21.68,.113,.376),(22.509,.148,.271)]:
            B(stone,u,1.69,level,d,15.417,t)
        B(zinc,.15,1.687+s*7.6,22.725,51.71,.337,.174)
    B(zinc,.15,1.687,23.013,51.426,15.056,.723)
    def loop(mx,my,h):
        return [(.15+t*mx,1.6+u*my,h) for t,u in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    lower=loop(25.901,7.737,23.383)
    ridge=loop(18.103,.056,24.584)
    for i in range(4):
        top(slate,[lower[i-1],lower[i],ridge[i],ridge[i-1]])
        bar(zinc,lower[i],ridge[i],.073)
    bar(zinc,ridge[0],ridge[1],.115,8)
    for j in range(-27,28):
        x=.15+j*.658
        for s in [-1,1]:bar('90959b Slate',(x,1.60+s*7.737,23.383),(x,1.6+s*.056,24.592),.017,5)
    for s in [-1,1]:
        x=.15+s*22.91
        B(zinc,x,1.6,23.931,1.13,.88,.59)
        B('535861 Iron',x,1.6,24.191,1.18,.933,.167)
    # Distinct pale anthemia and darker recesses on both long faces.
    for s in [-1,1]:
        y=1.69+s*7.774
        B(shadow,.15,y,21.987,44.28,.092,.409)
        for i in range(-22,23):
            x=.15+i*.986
            for side in (-1,1):
                u=x+side*.239
                bar(stone,(u,y,22.049),(u,y+s*.14,22.049),.188,8)
                bar(warm,(u,y+s*.14,22.049),(u,y+s*.183,22.049),.107,7)
            g.group(ivory)
            g.extrude([(x-.128,21.763),(x+.128,21.763),(x+.151,22.245),
                       (x,22.531),(x-.151,22.245)],y-.161,y+.161)
            if s>0:bar(stone,(x,y+.171,21.884),(x,y+.171,22.484),.036)
    for i in range(4):
        halfy=7.737-1.932*i
        solid(.15,1.6,36.207+2*halfy,2*halfy,22.69,23.53+i*.298)

def modern_windows(edge,sense,cy,outer):
    # Office bays project slightly from the plain buff brick. The inner
    # elevations have a central connector and only three bays on each side.
    centers=[cy+(i-4.5)*3.88 for i in range(10)] if outer else [cy+t*q for t in (-1,1) for q in (5.74,9.61,13.46)]
    for y in centers:
        if not outer and abs(y)<6.2 and y>0 and edge<0:y-=.26
        B(wing,edge+sense*.038,y,13.78,.398,2.626,15.111)
        for j,(z,h) in enumerate([(7.045,1.951),(10.178,1.814),(13.463,1.836),
                                 (16.666,1.836),(19.756,1.867)]):
            # Raised cheeks shadow the jambs. A lintel shades each slot.
            v=edge+sense*.268
            B(metal,v,y,z,.083,2.28,h)
            for s in [-1,1]:
                B(glass,v+sense*.05,y+s*.546,z,.045,1.046,h-.109)
                B(wing,v+sense*.061,y+s*1.211,z,.258,.186,h+.046)
            B(metal,v+sense*.111,y,z,.072,.056,h)
            B(warm,v+sense*.102,y,z-h/2-.026,.399,2.534,.102)
            B(wing,v+sense*.087,y,z+h/2+.062,.347,2.536,.133)
            B(shadow,v+sense*.144,y,z+h/2+.011,.185,2.242,.066)
            B(ivory,v+sense*.26,y,z-h/2+.033,.177,2.501,.048)

def wings():
    for north in [True,False]:
        start('75  North wing' if north else '76  South wing')
        s=-1 if north else 1
        x,y=(-41.275,.176) if north else (41.38,-.161)
        solid(x,y,13.636,39.747,-20,21.726)
        B(wing,x,y,14.761,13.527,39.728,13.018)
        B(plinth,x,y,5.83,13.571,39.752,4.934)
        B(stone,x,y,8.338,13.643,39.794,.183)
        B(stone,x,y,21.411,13.799,39.916,.588)
        B('918b82 Concrete',x,y,21.593,13.216,39.34,.084)
        for sign in [-1,1]:
            B(whitecap,x+sign*6.769,y,21.718,.279,39.939,.109)
            B(whitecap,x,y+sign*19.846,21.719,13.821,.257,.107)
            modern_windows(x+sign*6.765,sign,y,sign==s)
        # Both OPP short ends include a shallow stoop extending beyond the wall.
        for t in [-1,1]:
            v=y+t*19.873
            h=(9.245 if t>0 else 9.228) if north else (5.895 if t>0 else 5.835)
            B(metal,x,v+t*.023,14.693,2.321,.143,12.855)
            B(mirror,x,v+t*.107,15.055,2.189,.074,12.038)
            for k in [9.2,11.772,12.229,14.975,15.383,18.132,18.624]:
                B(zinc,x,v+t*.18,k,2.30,.096,.064)
            B(stone,x,v+t*.135,h+2.842,2.82,.353,.475)
            B(ivory,x,v+t*.489,h+2.581,2.694,1.176,.127)
            B(metal,x,v+t*.132,h+1.248,1.689,.332,2.48)
            for r in [-1,1]:
                u=x+.386*r
                B(zinc,u,v+t*.309,h+1.193,.733,.083,2.367)
                B(glass,u,v+t*.358,h+1.357,.54,.036,1.716)
                B(iron,x+.129*r,v+t*.436,h+1.171,.047,.112,.338)
                B(ivory,x+.883*r,v+t*.245,h+1.26,.114,.219,2.571)
            end=v+t*(1.987 if t>0 else 2.3)
            B(pave,x,(v+end)/2,h-.49,3.076,abs(end-v),.98)
            if t<0:
                for i in range(6):
                    topz=h-(i+1)*(.14 if north else .133)
                    B(pave,x,end-(i+.5)*.318,topz-.412,3.06,.318,.824)
        for k in [-13.9,-4.93,1.65]:
            B(zinc,x-.47,y+k,21.971,.916,1.471,.602)
            B('d2d0c6 Zinc',x-.47,y+k,22.307,1.043,1.554,.108)
            B(metal,x-.476,y+k,22.378,.638,.872,.042)

whitecap='eeeae1 Concrete'

def towers():
    start('77  Glazed stair towers')
    for s in [-1,1]:
        x=30.168*s+.10
        a=4.921 if s<0 else 3.364
        v=-5.047 if s<0 else -3.61
        solid(x,(a+v)/2,8.832,a-v,0,23.081)
        B(plinth,x,(v+a)/2,4.667,8.84,a-v,2.836)
        B(mirror,x,a-.543,14.288,8.767,.684,16.428)
        B(mirror,x,a-.071,14.271,7.41,.117,16.309)
        B(stone,x,a-.371,22.633,8.93,.894,.362)
        for i in range(11):
            B(zinc,x+(i-5)*.733,a+.014,14.28,.044,.087,16.32)
        for i in range(11):B('6d8b97 Steel',x,a+.021,6.19+i*1.616,7.354,.091,.036)
        for t in [-1,1]:
            for d,y,h in [(3.807,a,22.85),(4.243,a-.921,22.285)]:
                B(stone,x+t*d,y-.278,(h+5.59)/2,.289,.723,h-5.59)
            B(wing,x+t*4.14,(a+v)/2,14.389,.541,a-v,16.748)
        # Tower observed in Perkins Eastman gallery. Deep interior planes
        # carry the switchback silhouette behind transparent rear glazing.
        mid=x
        B('935341 Wood',mid,v+5.383,14.249,7.836,.211,16.828)
        for i in range(8):
            z=5.944+i*1.989
            sign=1 if i%2==0 else -1
            y=v+(1.232 if sign==1 else 2.688)
            for j in range(11):
                u=mid+sign*(j-5)*.294
                B('735448 Wood',u,y,z+.18*(j+.5)-.074,.312,1.244,.201)
            for j in [-1,1]:
                for h,r,m in [(0,.098,ivory),(.811,.021,zinc),(.972,.028,metal)]:
                    bar(m,(mid-1.641*sign,y+.61*j,z+h-.126),(mid+1.641*sign,y+.61*j,z+h+1.862),r)
                for j0 in [-1,0,1]:
                    x0=mid+1.564*j0*sign
                    z0=z+.898+j0*.95
                    bar(zinc,(x0,y+.607*j,z0),(x0,y+.607*j,z0+.994),.026)
            B(whitecap,mid-2.156*sign,v+2.245,z-.19,1.129,3.581,.269)
            B('733b34 Wood',mid-2.156*sign,v+2.245,z-.027,1.136,3.623,.114)
        B('abcbd2 DoorGlass',mid,v,14.477,4.766,.038,17.233)
        for t in [-1,1]:
            B('92adbf DoorGlass',mid+3.209*t,v+.497,14.06,1.246,.031,16.261)
            for u in (2.582,3.921):
                B(stone,mid+u*t,v+.21,14.326,.395,1.016,17.116)
        for j in range(6):B(iron,mid+(j-2.5)*.949,v-.06,14.402,.046,.096,17.158)
        for j in range(11):
            B(iron,mid,v-.057,6.053+j*1.635,4.818,.095,.069)
            for t in [-1,1]:B(zinc,mid+3.203*t,v+.451,6.068+j*1.615,1.318,.081,.065)
        B(plinth,x,(a+v)/2,22.173,8.71,a-v,.889)
        B(stone,x,v+.198,22.963,5.558,.86,.311)
        B(zinc,x,(a+v)/2,22.678,8.365,a-v-.736,.14)

def grade(x1,x2,y1,y2,h1,h2,base,material=pave):
    points=[(x1,y1,h1),(x2,y1,h1),(x2,y2,h2),(x1,y2,h2)]
    top(material,points)
    g.group(plinth)
    for i,p in enumerate(points):
        q=points[i-1]
        g.poly([(*q[:2],base),(*p[:2],base),p,q])

def flight(x1,x2,y1,y2,h1,h2,num):
    # y1 is the highest nosing. Bottom riser at y2, paving starts there.
    for i in range(num):
        a=y1+(y2-y1)*i/num
        b=y1+(y2-y1)*(i+1)/num
        z=h1+(h2-h1)*(i+1)/num
        if i+1<num:grade(x1,x2,a,b,z,z,5.45,'d2c1aa Paving')
        B(ivory,(x2+x1)/2,a-.013,h1+(h2-h1)*i/num-.028,x2-x1+.014,.046,.056,.006)
        for u in (-2.27,.2,2.67):
            if i+1<num:B('928477 Joint',u,(a+b)/2,z+.001,.007,b-a-.008,.003)

def baluster(x,y,z,v,h):
    RAILS.append([x,y,z+.023,x,v,h+.023])
    for drop,r in [(0,.031),(.719,.016)]:
        bar(iron,(x,y,z-.03-drop),(x,v,h-.03-drop),r,8)
    count=int(round((v-y)/.119))
    for j in range(count+1):
        t=j/count
        u=y*(1-t)+v*t
        k=z*(1-t)+h*t
        major=j in (0,count,count//2)
        bar(iron,(x,u,k-(1.032 if major else .758)),(x,u,k-.032),.024 if major else .011,7 if major else 5)
        if major:
            C(iron,x,u,k-.126,.042,.071,n=8)
            C(metal,x,u,k-.751,.039,.042,n=8)

def cap(x,y,w,d,h):
    B(plinth,x,y,(5.62+h)/2,w,d,h-5.62)
    B(warm,x,y,h-.112,w+.045,d+.044,.148)
    B('e4d8c4 Paving',x,y,h-.01,w+.115,d+.117,.068,.01)
    solid(x,y,w,d,-10,h-.026)

def court():
    start('78  Mall steps and forecourt')
    # Upper steps are beneath the front columns. The second flight has five
    # rails. Its lowest landing rises up to 330 mm to clear the game mesh.
    grade(-4.666,5.02,9.239,10.336,9.702,9.691,5.43)
    flight(-4.666,5.02,10.336,12.028,9.691,9.15,4)
    # Paired walls on the outside of the entrance merge into the end bases.
    for x in [-5.126,5.60]:cap(x,14.262,.929,7.17,9.935)
    for x in [-4.482,4.887]:baluster(x,10.817,10.492,11.997,10.077)
    # Warm and cool paving bands in staggered rows, visible in the ortho.
    tiles=['c7bcac Paving','bcb7af Paving','ccbca9 Paving','cfc7b7 Paving','b4b3aa Paving']
    def paving(a,b,h,k,n,L,R):
        # One mesh top, shared seam heights and a recessed dark backing.
        grade(L,R,a,b,h-.012,k-.012,5.52,'928777 Paving')
        for j in range(n):
            y=a+(b-a)*j/n
            v=a+(b-a)*(j+1)/n
            p=h+(k-h)*j/n
            q=h+(k-h)*(j+1)/n
            for i in range(11):
                x=L+(R-L)*i/11
                u=L+(R-L)*(i+1)/11
                if i in (0,10):m=tiles[3]
                else:m=tiles[((j+7)*(i+1)+j*j+i)%len(tiles)]
                top(m,[(x+.004,y+.004,p),(u-.004,y+.004,p),
                       (u-.004,v-.004,q),(x+.004,v-.004,q)])
    paving(11.605,22.77,9.15,9.016,18,-4.653,5.026)
    flight(-4.656,5.087,22.77,25.387,9.016,8.363,6)
    paving(24.951,29.62,8.363,8.035,8,-4.656,5.087)
    paving(29.62,38.085,8.035,7.822,14,-4.656,5.087)
    # The game cross path is tilted across the width of this landing.
    # Meet both ends of it to avoid a vertical lip beside the lower lawn.
    top(pave,[(-4.656,38.085,7.822),(5.087,38.085,7.822),
              (5.087,39.935,7.487),(-4.656,39.935,7.785)])
    for x,h in [(-4.656,7.785),(5.087,7.487)]:
        g.group(plinth)
        points=[(x,38.085,6.93),(x,39.935,6.93),(x,39.935,h),(x,38.085,7.822)]
        g.poly(points if x>0 else points[::-1])
    for x in [-4.529,-2.164,.206,2.581,4.948]:baluster(x,22.59,9.947,25.192,9.249)
    for x in [-5.121,5.592]:cap(x,24.046,.913,2.817,9.08)
    for side in [-1,1]:
        a,b=(-25.34,-5.53) if side<0 else (6.01,26.04)
        u=(a+b)/2
        cap(u,17.474,b-a,.557,9.936)
        cap(-25.62 if side<0 else 26.407,17.857,.91,1.478,10.081)
        for j in range(1,11):
            x=a+(b-a)*j/11
            B(shadow,x,17.765,9.438,.009,.016,.719)
        # Grass on the Mall side of the retaining wall sits markedly higher
        # than the narrow grass strip under the lower-story windows.
        xs=[(-5.63,8.917,8.797,8.776),(-11.98,8.961,8.852,8.655),(-18.08,8.972,8.907,8.666),
            (-22.93,8.863,8.824,8.654),(-25.59,8.548,8.576,8.591),(-29.54,7.693,7.777,7.89)] if side<0 else [
            (6.042,8.91,8.862,8.372),(12.17,8.815,8.658,7.923),(18.39,8.656,8.427,7.612),
            (22.06,8.025,7.761,7.456),(26.01,7.129,7.116,7.117),(30.02,6.224,6.347,6.544)]
        for row,q in zip(xs,xs[1:]):
            for j,(y,v) in enumerate([(17.704,20.029),(20.029,24.8),(24.8,29.829)]):
                p=row+(row[3]-.917,)
                r=q+(q[3]-.917,)
                top('7f914b Turf',[(p[0],y,p[j+1]),(r[0],y,r[j+1]),(r[0],v,r[j+2]),(p[0],v,p[j+2])])
        # Pave the strip between the two flights and the raised bank.
        left,right=(-5.649,-4.648) if side<0 else (5.02,6.05)
        grade(left,right,17.79,22.73,9.041,8.906,6.18)
    # Raised north entry descends to the existing concrete path.
    grade(-42.816,-39.742,22.03,27.824,9.244,9.221,7.108)
    grade(-42.816,-39.742,27.824,30.621,9.221,9.155,7.108)

def details():
    start('79  Mall lights and site detail')
    for x,z in [(-11.714,8.202),(11.938,7.493)]:
        y=34.424
        solid(x,y,.274,.274,-9,z+4.233)
        for h,r,t,r2 in [(.131,.197,.773,.159),(.614,.13,.258,.096),
                         (2.167,.081,2.996,.063),(3.629,.117,.18,.118),
                         (3.814,.083,.211,.065),(3.989,.065,.146,.014)]:
            C(iron,x,y,z+h,r,t,r2,10)
        for i in range(13):
            def pt(t):return (x+.399+.399*cos(t),y,z+3.694+.533*sin(t))
            bar(iron,pt(i*pi/13),pt((i+1)*pi/13),.033)
        u=x+.798
        C(iron,u,y,z+3.633,.219,.134,.067,10)
        C('e7dfc8 Globe',u,y,z+3.399,.129,.329,.191,10)
        C(iron,u,y,z+3.211,.086,.063,.132,10)
    # Short chain guard either side of the crossing, following the exposed
    # edge of the lawn. Catenary represented by five short links per span.
    for s in [-1,1]:
        for i in range(8):
            x=.198+s*(6.74+i*2.467)
            y=39.68
            z=7.596-.0304*x
            C(iron,x,y,z+.331,.038,1.042,.031,8)
            C(iron,x,y,z+.813,.078,.083,.038,8)
            if i:
                for j in range(5):
                    def link(k):
                        xx=x+s*(k/5-1)*2.467
                        return (xx,y,7.596-.0304*xx+.725-.277*sin(pi*k/5))
                    bar(iron,link(j),link(j+1),.012,5)
    for x in [-4.034,4.444]:
        for i in range(4):
            y=30.7+i*.808
            z=8.01-i*.019
            for s in [-1,1]:
                C('626765 Steel',x+.353*s,y,z+.33,.025,.699,n=7)
            for j in range(6):
                def pt(k):
                    t=k*pi/6
                    return (x+.352*cos(t),y,z+.675+.153*sin(t))
                bar('626765 Steel',pt(j),pt(j+1),.025)
    # One bay of the old short end is visible beyond each glass connector.
    for s in [-1,1]:
        x=.15+s*25.835
        y=6.166
        for z,w,h in [(7.52,1.82,1.92),(11.84,1.49,2.715),(15.67,2.248,2.03),(19.84,1.49,1.917)]:
            B(metal,x+s*.015,y,z,.128,w,h)
            for t in [-1,1]:
                B(glass,x+s*.099,y+t*w*.245,z,.062,w*.47-.045,h-.076)
                B(stone,x+s*.176,y+t*(w/2+.109),z,.257,.205,h+.032)
            B(iron,x+s*.156,y,z,.061,w,.055)
            B(ivory,x+s*.132,y,z+h/2+.121,.376,w+.414,.214)
            B(ivory,x+s*.147,y,z-h/2-.048,.435,w+.416,.101)
        # The side walls continue inward around the glazed connector.
        B(brick,x-s*.076,1.682,13.284,.22,15.296,18.475)
        for i in range(14):
            y=1.674+(i-6.5)*1.022
            C(stone,x+s*.109,y,22.023,.166,.537,.09,7)

def make():
    parts.clear();TEXTS.clear();SOLIDS.clear();RAILS.clear()
    main_face(1);main_face(-1)
    doorway();peristyle();central_roof();wings();towers();court();details()
    return {k:{name:pair for name,pair in groups.items() if pair[1]} for k,groups in parts.items()}

if __name__=='__main__':
    model=make()
    print('Triangles',sum(len(f) for groups in model.values() for v,f in groups.values()))
