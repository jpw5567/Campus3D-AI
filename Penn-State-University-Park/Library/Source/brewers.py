"""BUNN twin station. Units are metres, +b is towards the customer.
The housing uses the Dual SH envelope. The 27850.9997 drawing sets server proportions. The observed colour order,
grip contours, labels and positions of the small hardware are estimates.
"""
from math import pi, cos, sin
def bank(f,beans):
    r=f.r
    steel='^a3a4a6'; nickel='^d9d7d1'; mid='^77797c'; trim='^38383b'
    black='17171b'; dark='0e1015'; navy='2b3b67'; white='f5f4ee'
    box,tube=f.box,f.tube
    ink=r.d['brewPrint']=[]
    seals=r.d['brewSeals']=[]
    def text(x,z,y,w,h,label,fg,bg,mode):
        ink.append([len(r.d['signs']),mode])
        f.sign(x,z,y,w,h,label,fg,bg)
    def pipe(x,z,y,X,Z,Y,rad,c=nickel,n=10):
        r.rod(*f.pt(x,z),y,*f.pt(X,Z),Y,rad,c,n)
    def stud(x,z,y,rad,c=nickel,d=.003,n=10):
        pipe(x,z-d,y,x,z,y,rad,c,n)
    def stamp(x,z,y,radius):
        seals.append([*f.pt(x,z),y,radius])
    def face(points,c):
        r.d['faces'].append([[[*f.pt(x,z),y] for x,z,y in points],c])
    def turn(x,z,profile,n=20):
        # A single lathe profile defines the taper, rolled lip and shoulders.
        for (h0,r0,_),(h1,r1,col) in zip(profile,profile[1:]):
            for j in range(n):
                a=2*pi*j/n;b=2*pi*(j+1)/n
                face([(x+r0*cos(a),z+r0*sin(a),h0),(x+r1*cos(a),z+r1*sin(a),h1),
                      (x+r1*cos(b),z+r1*sin(b),h1),(x+r0*cos(b),z+r0*sin(b),h0)],col)
    def grip(x):
        # Viewed from the side the handgrip curls under, with four finger recesses.
        # Each strip is bounded by its depth at the front and the back.
        rows=[(1.575,-.098,-.092),(1.578,-.106,-.087),(1.581,-.110,-.083),
              (1.585,-.111,-.081)]
        for k in range(4):
            y=1.585+.019*k
            rows.extend([(y+.005,-.106,-.081),(y+.010,-.1045,-.081),
                         (y+.015,-.106,-.081),(y+.019,-.111,-.081)])
        rows.extend([(1.67,-.113,-.081),(1.675,-.119,-.082),(1.679,-.136,-.083),
                     (1.683,-.19,-.084),(1.702,-.19,-.088),(1.707,-.187,-.093)])
        def rim(row):
            y,a,b=row; a=max(-.19,a-.043);b-=.043; w=.012;d=min(.003,(b-a)*.24)
            return [(x+u,z,y) for u,z in [(-w+d,a),(w-d,a),(w,a+d),(w,b-d),(w-d,b),(-w+d,b),(-w,b-d),(-w,a+d)]]
        for e,m in zip(rows,rows[1:]):
            p,q=rim(e),rim(m)
            for j in range(8):
                k=(j+1)%8;face([p[j],q[j],q[k],p[k]],'1a1b20' if j%2==0 else '373639')
        for row in (rows[0],rows[-1]):
            p=rim(row)
            for i in range(1,7):face([p[0],p[i],p[i+1],p[0]],black)
    def basket(v):
        z=-.269
        turn(v,z,[(1.555,.009,mid),(1.56,.044,mid),(1.566,.063,nickel),
            (1.575,.069,steel),(1.675,.101,'^b8b7b1'),(1.681,.105,nickel),
            (1.685,.105,mid),(1.688,.102,steel),(1.705,.107,nickel),(1.712,.109,steel)],40)
        tube(v,z,1.714,.109,.006,nickel,40)
        tube(v,z,1.548,.009,.016,mid,10)
        box(v,-.164,1.696,.057,.031,.032,black)
        stud(v,-.124,1.694,.005,nickel,.013,9)
        grip(v)
        # A small warning decal sits on the slope of the brew basket.
        for side in [-1,1]:
            a=side*.84
            rad=.069+.32*(1.636-1.575)+.001
            text(v+rad*sin(a),z+rad*cos(a),1.636,.073,.026,'HOT LIQUID',white,'171a22','warning')
            r.d['signs'][-1][-1]=a
        for a in (-1,1):
            box(v+a*.098,z,1.717,.018,.218,.009,trim)
        box(v,-.16,1.724,.061,.041,.021,black)
        for side in (-1,1):stud(v+side*.024,-.1375,1.724,.0036,trim)
    def strip(points,h,height,width,c):
        # Bent sheet, rounded corners sampled from above with a constant thickness.
        from math import hypot
        edges=[]
        for j,(x,z) in enumerate(points):
            a,b=points[max(0,j-1)],points[min(len(points)-1,j+1)]
            dx,dz=b[0]-a[0],b[1]-a[1]
            factor=.5*width/hypot(dx,dz)
            edges.append([(x-s*dz*factor,z+s*dx*factor,y) for s,y in
                     [(-1,h-height/2),(1,h-height/2),(1,h+height/2),(-1,h+height/2)]])
        for p,q in zip(edges,edges[1:]):
            for j in range(4):
                k=(j+1)%4
                face([p[j],q[j],q[k],p[k]],c if j!=2 else '38383c')
        face(edges[0],c);face(edges[-1],c)
    def casing(v,y0,y1,w,d,rd,col,cap=False):
        # One continuous skin. No overlap between the flats and corner fillets.
        contour=[]
        for i,(sx,sz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for j in range(5):
                a=pi*(i/2+j/8)
                contour.append((v+sx*(w/2-rd)+rd*cos(a),-.2905+sz*(d/2-rd)+rd*sin(a)))
        for i,(x,z) in enumerate(contour):
            X,Z=contour[i-1]
            face([(X,Z,y0),(X,Z,y1),(x,z,y1),(x,z,y0)],col)
            if cap:
                for y in [y0,y1]:face([(v,-.2905,y),(x,z,y),(X,Z,y),(v,-.2905,y)],col)
    def bail(x):
        # Fixed bridge handle. Feet flare in side elevation; strip on the crown.
        a=[(-.074,0),(-.072,.037),(-.070,.0415),(.070,.0415),(.072,.037),(.074,0),
           (.047,0),(.045,.031),(-.045,.031),(-.047,0)]
        def p(j,s):
            z,h=a[j];return (x+s*(.0134-.023*h),z-.269,1.5075+h)
        for j in range(len(a)):
            k=(j+1)%len(a)
            face([p(j,-1),p(j,1),p(k,1),p(k,-1)],'323235' if j in [1,2,3] else '141519')
        for s in [-1,1]:
            for ids in ((0,1,8,9),(1,2,7,8),(2,3,4,7),(4,5,6,7)):
                face([p(j,s) for j in ids],black)
        box(x,-.269,1.5495,.014,.133,.0014,'0d0f14')
    def outlet(v):
        # SH drawing 27850.9997, dimensions referred to front and bottom of server.
        # Screen wraps in towards the valve then doubles back around the actuator.
        from math import atan2
        for s in (-1,1):
            x=v+s*.073
            box(x,-.168,1.266,.019,.008,.026,black)
            for y in (1.261,1.271):
                stud(x,-.162,y,.0033,'^666269',.004,10)
                box(x,-.1617,y,.004,.0007,.0008,dark)
            a=atan2(s*.096,.0165)
            text(v+s*.0580,-.114,1.266,.073,.020,'BUNN',white,black,'tap')
            r.d['signs'][-1][-1]=a
        profile=[(.064,-.168),(.0634,-.164),(.0471,-.068),(.046,-.0655),(.044,-.064),
                 (.042,-.0639),(.035,-.0639),(.032,-.065),(.030,-.068),(.025,-.091),
                 (.024,-.094),(.021,-.097),(.018,-.097)]
        path=[(v-x,z)for x,z in profile]+[(v+x,z)for x,z in profile[::-1]]
        strip(path,1.266,.025,.003,black)
        # Shielded level glass. No assumed liquid level. The side is predominantly
        # a reflection off the steel sheath in the visitor photograph.
        pipe(v,-.171,1.458,v,-.147,1.458,.0048,steel)
        tube(v,-.147,1.335,.009,.248,'^d0d0ce',18)
        tube(v,-.140,1.336,.0041,.241,'b3c3c7',12)
        for s in (-1,1):tube(v+s*.0047,-.1394,1.335,.0014,.241,nickel,7)
        tube(v+.001,-.1363,1.335,.00065,.241,'edf2ed',6)
        for h,d,r0,c in [(1.458,.008,.0117,nickel),(1.466,.008,.0096,steel),
                           (1.471,.003,.011,nickel),(1.475,.005,.011,mid),
                           (1.479,.004,.010,nickel),(1.481,.002,.008,steel),
                           (1.218,.009,.011,nickel),(1.212,.005,.010,mid),(1.204,.012,.011,nickel)]:
            tube(v,-.147,h,r0,d,c,16)
        # Adapter, hex gland, wing nut, black valve cone and ribbed bonnet.
        stud(v,-.16,1.202,.017,nickel,.012,6)
        stud(v,-.118,1.202,.0108,steel,.044,14)
        stud(v,-.11,1.202,.014,nickel,.012,8)
        stud(v,-.101,1.202,.014,black,.011,14)
        for s in [-1,1]:
            pipe(v,-.117,1.202,v,-.117,1.202+s*.019,.0042,nickel)
            stud(v,-.111,1.202+s*.018,.0043,nickel,.011)
        stud(v,-.082,1.202,.011,black,.020,12)
        z=-.086
        turn(v,z,[(1.167,.009,black),(1.17,.010,black),(1.18,.010,'1f1d22'),
            (1.214,.017,black),(1.217,.018,'25242a'),(1.219,.020,black),
            (1.226,.020,'262428'),(1.228,.016,black),(1.229,.012,black)],16)
        tube(v,z,1.168,.008,.002,dark,14)
        tube(v,z,1.228,.011,.003,black,14)
        for i in range(10):
            a=i*pi/5
            tube(v+.017*cos(a),z+.017*sin(a),1.222,.0038,.008,'1b1c20',6)
        # Open, tapered pull handle. It sits between the two returns of the guard.
        tube(v,z,1.238,.0098,.018,black,14)
        for s in (-1,1):
            pipe(v,z,1.244,v+s*.010,z,1.253,.0045,black)
            pipe(v+s*.010,z,1.253,v+s*.0165,z,1.283,.0038,black)
            stud(v+s*.016,z+.006,1.285,.006,'232228',.012)
        box(v,z,1.285,.033,.012,.012,'212125')
        text(v,z+.0068,1.285,.033,.0064,'BUNN-O-MATIC',white,black,'small')
        stud(v+.074,-.163,1.177,.0056,nickel,.008)
        stud(v+.074,-.162,1.177,.0036,'602d25',.002)
    def server(v,shade,label):
        # 217 x 245 mm body and 350 mm overall depth. Top of grip 421 mm.
        casing(v,1.128,1.147,.217,.245,.016,black,True)
        casing(v,1.147,1.492,.211,.240,.016,'^d1cdc8')
        casing(v,1.492,1.508,.217,.245,.016,black,True)
        tube(v,-.269,1.509,.083,.004,'272728',28)
        tube(v,-.269,1.512,.08,.004,black,28)
        tube(v,-.269,1.515,.061,.004,'26262a',24)
        tube(v,-.269,1.518,.035,.005,nickel,24)
        tube(v,-.269,1.523,.026,.006,'eeebe1',20)
        tube(v,-.269,1.526,.018,.0018,'494d54',18)
        for s in [-1,1]:bail(v+s*.0895)
        # Label continues around both rolled corners. The badge is offset on the
        # wrap, estimated from the sight tube, steel rim and nearest logo.
        for low,high,col in [(1.204,1.393,navy),(1.393,1.425,shade),(1.425,1.458,navy)]:
            pts=[]
            for s in [-1,1]:
                for j in (range(5,-1,-1) if s<0 else range(6)):
                    a=j*pi/10
                    pts.append((v+s*(.0895+.017*sin(a)),-.1865+.017*cos(a)))
            for (a,b),(c,d) in zip(pts,pts[1:]):
                face([(a,b,low),(a,b,high),(c,d,high),(c,d,low)],col)
        stamp(v-.040,-.1686,1.409,.0355)
        text(v+.047,-.1687,1.409,.069,.0135,label,white,shade,'blend')
        text(v-.042,-.1687,1.297,.046,.0095,'Penn State',white,'3e4e74','small')
        outlet(v)


    for m in range(4):
        u=-1.044+.47*m
        for s in [-1,1]:
            for b in [-.609,-.22]:
                x=u+s*.194
                tube(x,b,.984,.018,.008,mid)
                turn(x,b,[(.987,.011,steel),(1.035,.018,steel),(1.044,.019,nickel)],10)
        box(u,-.406,1.084,.4572,.506,.080,steel)
        box(u,-.406,1.126,.456,.505,.004,trim)
        box(u,-.407,1.049,.4572,.508,.004,nickel)
        for s in (-1,1):
            x=u+s*.1125
            box(x,-.151,1.117,.068,.006,.032,'^b0b1ae')
            box(x,-.148,1.126,.066,.003,.012,nickel)
            for t in (-1,1):stud(x+t*.024,-.146,1.107,.0033,trim)
        stud(u,-.149,1.085,.008,nickel,.005)
        # Front-facing drain grating is across the short dimension of the gutter.
        box(u,-.078,.9825,.461,.124,.005,trim)
        for k in range(42):
            box(u+(k-20.5)*.0109,-.078,.986,.0074,.119,.0025,nickel)
        for z in (-.142,-.014):box(u,z,.985,.459,.005,.006,steel)
        box(u,-.55,1.418,.453,.222,.587,steel)
        for side in (-1,1):
            # Docking connector behind server and narrow rolled rim beside it.
            box(u+side*.1125,-.426,1.168,.105,.027,.06,black)
            box(u+side*.224,-.31,1.145,.004,.287,.034,nickel)
        box(u,-.318,1.138,.003,.254,.026,steel)
        # Cabinet lip and dark reveal above the two hanging baskets.
        box(u,-.424,1.804,.4572,.474,.1808,steel)
        box(u,-.182,1.812,.448,.010,.147,black)
        # Top-hinged graphics shield. BUNN parts 23-25, catalog 29878.0000.
        box(u,-.165,1.739,.453,.035,.003,mid)
        box(u,-.157,1.816,.457,.012,.155,steel)
        for side in (-1,1):
            box(u+.224*side,-.168,1.816,.004,.039,.153,nickel)
            x=u+.165*side
            box(x,-.175,1.895,.032,.051,.003,trim)
            pipe(x-.017,-.154,1.895,x+.017,-.154,1.895,.0058,black,12)
            pipe(x-.007,-.154,1.895,x+.007,-.154,1.895,.0062,mid,12)
            for t in (-1,1):tube(x+t*.009,-.189,1.897,.003,.002,steel,8)
        box(u,-.410,1.715,.456,.499,.01,trim)
        box(u,-.407,1.892,.457,.508,.005,nickel)
        box(u,-.15,1.816,.452,.007,.153,nickel)
        box(u,-.145,1.816,.434,.005,.135,'3e4e74')
        stamp(u,-.138,1.816,.0555)
        text(u-.165,-.141,1.858,.065,.011,'Penn State',white,'3e4e74','small')
        text(u+.165,-.141,1.858,.069,.011,'Berkey Creamery',white,'3e4e74','small')
        for side in [-1,1]:
            for j in range(2):box(u+.146*side,-.1416,1.765+j*.004,.105-j*.004,.001,.0013,'c5c7ca')
        for side in [-1,1]:
            v=u+side*.1125
            basket(v)
            label,color=beans[m*2+(side+1)//2]
            server(v,color,label)
    return ink
