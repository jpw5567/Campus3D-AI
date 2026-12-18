"""Adjustable Berkey retail fixtures, in metres.

Entry, beverage and café references 24705506, 3ad3f4d0, 29955a79 and c5b9fa28.
Kevin Cacela's aisle view records the 2016 window-side shelves. G0_2 and
A0_7 show the paired radii and straight middle of the chilled display.
Stock varies over time and shelf dimensions are estimated.
"""
from math import pi, cos, sin, atan2, hypot, ceil, sqrt
from random import Random
from creamery_shell import (Frame, link, cylinder, STEEL, SATIN, RIM, BLUE,
    NAVY, COBALT, INK, MILK, WALL, WHITE, PALE, LIGHT, GLASS, TILE, FLOOR)


def merchandise(r):
    # Newer visitor views A0_6, G0_9, G0_17, G0_23 and reverse B0_0
    # resolve the two-sided coffee island and the wheeled bakery end.
    rng=Random(55)
    def grid(f,u,v,y,w,h,n,m):
        # Alternating gingham stripes and checks on the blue Bakery rack.
        f.box(u,v,y,w,.016,h,'49659c')
        for i in range(n):
            if i%2==0:
                f.box(u+((i+.5)/n-.5)*w,v+.01,y,w/n,.005,h,'819aca')
        for j in range(m):
            if j%2:continue
            cy=y+((j+.5)/m-.5)*h
            f.box(u,v+.015,cy,w,.005,h/m,'8fa9d0')
            for i in range(0,n,2):
                f.box(u+((i+.5)/n-.5)*w,v+.019,cy,w/n,.005,h/m,'d4dded')
    r.d.setdefault('faces',[])
    r.d.setdefault('guards',[])
    _island(r)
    _aisle(r)
    _cafe_racks(r)
    _counter_extension(r)
    _till_rack(r)
    # A0_6 gives the shopper-side arrangement. B0_0 resolves BUNN on the
    # tap guards. See CoffeeNotes.md for equipment candidates and uncertainty.
    f=Frame(r,6.427,5.25)
    chrome='^d5d6d4'; steel='^a2a7aa'; dark='17191d'; navy='192e5b'
    counter=.980
    def pipe(a,b,rr,c=chrome,sides=8):
        r.rod(*f.pt(*a[:2]),a[2],*f.pt(*b[:2]),b[2],rr,c,sides)
    def cone(u,b,h,R,S,height,c,n=10):
        # Shallow spun metal funnels and tapered legs.
        def pair(j):
            x=cos(2*pi*j/n);z=sin(2*pi*j/n)
            return ([*f.pt(u+R*x,b+R*z),h],[*f.pt(u+S*x,b+S*z),h+height])
        p,q=pair(0)
        for j in range(1,n+1):
            l,m=pair(j)
            r.d['faces'].append([[p,q,m,l],c])
            p,q=l,m
    def pull(x,y):
        f.box(x,.035,y,.083,.013,.082,chrome)
        f.box(x,.043,y,.068,.006,.068,'343941')
        f.box(x+.008,.045,y,.044,.005,.059,steel)
    # Eight blue fronts have paired, recessed square pulls. Two cabinets
    # have a shorter door below a band of cup and lid dispensers.
    f.box(0,-.378,.515,3.421,.745,.839,'122146')
    cabinet='^213d8b'
    for i in range(8):
        u=(i-3.5)*.427
        cut=2<=i<6
        upper=.643 if cut else .926
        f.box(u,.009,(upper+.111)/2,.423,.037,upper-.111,cabinet)
        f.box(u,.029,upper-.016,.413,.006,.008,'435ca0')
        pull(u+(.142 if i%2==0 else -.142),upper-.077)
    f.box(-.427,.015,.787,.843,.027,.251,'141928')
    for j in range(4):
        u=-.73+j*.202
        f.dot(u,.034,.791,.079,'454855')
        f.dot(u,.045,.791,.068,INK)
        nose=.146+.016*(j%3)
        for i in range(13):
            zz=.071+(nose-.071)*i/13
            pipe((u,zz,.791),(u,zz+(nose-.071)/13,.791),.052-.014*(i/12),MILK,18)
            if i<3:f.dot(u,zz+.001,.791,.055,WHITE,22)
        f.dot(u,nose,.791,.036,'c3b8a5',20)
        f.dot(u,nose+.001,.791,.034,'f6f2ea',20)
    # Flat napkin and stirrer pockets followed by two nested stacks of lids.
    f.box(.425,.013,.785,.848,.046,.249,'1a202c')
    for j,u in enumerate((.106,.311)):
        f.box(u,.051,.793,.185,.042,.184,RIM)
        f.box(u,.076,.793,.163,.026,.146,'262936')
        if not j:
            f.box(u,.097,.793,.115,.028,.098,'ddd0b6')
            for i in range(13):
                for t in range(10):
                    v=u+(i-6)*.0084;y=.793+(t-4.5)*.0093
                    pipe((v,.11,y),(v,.135+.015*sin(i*2.46+t*3.9),y),.0042,'e6d9ba' if (t+i)%2 else 'fbf2db',5)
        else:
            f.box(u,.099,.793,.147,.021,.033,dark)
            for k in range(4):
                pipe((u-.066,.11,.791),(u+.065,.11,.791+.001*k),.006,'d8ccbc')
                f.box(u,.118+.009*k,.795+.006*k,.111-.005*k,.017,.006,MILK)
    for u in [.543,.732]:
        f.dot(u,.05,.79,.085,STEEL)
        f.dot(u,.062,.79,.073,dark)
        for j in range(4):f.dot(u,.071+.011*j,.79,.062,WHITE if j%2 else 'a9aaa4')
        f.dot(u,.114,.79,.052,MILK)
    # Continuous brushed worktop and cut-in rinse sink to the left.
    for a,b in [(-1.742,-1.678),(-1.327,1.742)]:
        f.box((a+b)*.5,-.354,.954,b-a,.799,.052,chrome)
    for a,b in [(-.7535,-.464),(-.176,.0455)]:
        f.box(-1.5025,(a+b)/2,.954,.351,b-a,.052,chrome)
    f.box(-1.5025,-.32,.939,.35,.287,.011,'^737e82')
    f.dot(-1.501,-.182,.959,.012,steel)
    # Filter carton behind the independent rinse faucet. The front opening
    # feeds a basin. Its aerator is centred above the bowl, not the steel deck.
    f.tube(-1.471,-.493,1.111,.011,.258,chrome,16)
    f.tube(-1.471,-.493,1.004,.028,.048,steel,16)
    f.tube(-1.471,-.493,1.026,.03,.007,chrome,16)
    f.tube(-1.471,-.493,1.242,.021,.027,chrome,16)
    pipe((-1.471,-.493,1.229),(-1.471,-.359,1.229),.010,chrome,14)
    for i in range(6):
        def bend(a):return (-1.471,-.359+.029*sin(a),1.20+.029*cos(a))
        pipe(bend(pi*i/12),bend(pi*(i+1)/12),.01,chrome,14)
    f.tube(-1.471,-.330,1.186,.013,.031,chrome,14)
    f.tube(-1.471,-.330,1.173,.014,.009,steel,16)
    pipe((-1.549,-.493,1.018),(-1.393,-.493,1.018),.011)
    for s in [-1,1]:
        f.tube(-1.471+s*.075,-.493,1.031,.012,.032,chrome,12)
        pipe((-1.471+s*.073,-.493,1.046),(-1.471+s*.115,-.473,1.052),.0065)
    u,z=-1.514,-.636
    f.box(u,z,1.079,.253,.193,.198,'9d724d')
    f.box(u,z,1.179,.04,.195,.003,'b9986f')
    f.sign(u,z+.098,1.096,.165,.066,'Brew Rite','eee7cf','2e544c')
    f.sign(u,z+.098,1.027,.185,.029,'COFFEE FILTERS','493328','9d724d')
    f.tube(u,z,1.189,.061,.019,'dad1bd',28)
    for layer in range(2):
        for k in range(56):
            def fluting(i,top):
                a=2*pi*i/56
                rad=(.101+.007*(i%2) if top else .059+.002*(i%2))+.001*layer
                return [*f.pt(u+cos(a)*rad,z+sin(a)*rad),1.197+top*.066+.004*layer]
            r.d['faces'].append([[fluting(k,0),fluting(k,1),fluting(k+1,1),fluting(k+1,0)],'fffef5' if k%2 else 'd9d4c7'])


    f.box(0,.042,.955,3.491,.015,.043,SATIN)
    # Four twin machines. Each top case spans 18 inches. The depth from
    # backplate to lever is about 23.5 inches, top height 36 inches.
    beans=[('HAPPY VALLEY','345988'),('VANILLA BEAN','ede7ce'),('HOUSE BLEND','ae3732'),
           ('DECAF','32654d'),('BLUEBERRY SCONE','5b4666'),('HAZELNUT','e9c775'),
           ('DONUT SHOP','6caaab'),('BLACK JACK','804937')]
    from brewers import bank
    bank(f,beans)
    r.block(*f.pt(-.339,-.368),1.436,1.878,.567,.913)
    # A0_6 shows a four-plunger creamer dispenser on either side of a
    # narrower sweetener bank. Their enclosures are inferred from the photo.
    for j in range(3):
        u=.852+.339*j
        flavor=j==1
        height=.619 if flavor else .688
        h=counter+height
        w=.315 if flavor else .328
        if flavor:
            for side in (-1,1):
                for back in [-.258,-.556]:
                    f.tube(u+.128*side,back,1.042,.012,.124,chrome,14)
                    f.tube(u+.128*side,back,.984,.018,.008,steel,14)
            f.box(u,-.438,1.102,w,.38,.028,steel)
            f.box(u,-.234,1.214,w-.008,.056,.228,'^78849c')
        else:
            # The dairy units have full lower housings. Only the narrower
            # sweetener unit sits on four visible legs.
            f.box(u,-.438,1.061,w,.38,.162,'212329')
            f.box(u,-.236,1.067,w-.008,.044,.174,steel)
            f.box(u,-.423,1.003,w,.421,.046,chrome)
        f.box(u,-.438,h-.266,w,.38,.532,INK)
        f.box(u,-.263,h-.381,w-.016,.092,.265,STEEL)
        if not flavor:f.box(u,-.278,1.142,w-.01,.124,.317,'^69798c')
        f.box(u,-.232,h-.153,w,.168,.306,'2d353b')
        f.box(u,-.145,h-.139,w-.038,.012,.214,'345d76' if not flavor else NAVY)
        f.sign(u,-.135,h-.134,.244,.079,'SWEETENER' if flavor else 'CREAMER',MILK,NAVY if flavor else '345d76')
        if not flavor:
            f.box(u,-.141,h-.24,w-.052,.013,.024,'e0dcb9')
            for side in (-1,1):
                f.box(u+side*.157,-.139,h-.107,.014,.025,.071,chrome)
                f.box(u+side*.157,-.123,h-.092,.013,.011,.034,steel)
        if not flavor:
            f.sign(u,-.131,h-.24,.217,.022,'LOWFAT MILK' if j==0 else 'CREAM',INK,MILK)
            for v in (-.107,0,.107):
                f.box(u+v,-.324,h+.013,.008,.207,.025,SATIN)
            f.box(u,-.218,h+.022,.242,.008,.012,chrome)
        # Side dispensers. Chrome bezels, rolled wire rails, and the white button bank.
        if not flavor:
            for sign in [-1,1]:
                f.box(u+sign*.150,-.145,h-.146,.012,.015,.277,chrome)
                f.box(u+sign*.158,-.405,h-.145,.008,.392,.28,'^77777d')
            for zz in (-.219,-.53):
                for side in (-1,1):
                    f.tube(u+side*.132,zz,h+.026,.003,.052,chrome,8)
                for dy in (.026,.051):
                    pipe((u-.132,zz,h+dy),(u+.132,zz,h+dy),.003)
                for k in range(9):
                    f.tube(u+(k-4)*.026,zz,h+.035,.0015,.037,chrome,6)
            for y0 in (h+.026,h+.051):
                for side in (-1,1):
                    pipe((u+.132*side,-.53,y0),(u+.132*side,-.219,y0),.003)
            f.box(u,-.156,h-.017,w-.018,.038,.011,chrome)
            f.box(u,-.152,h-.26,w-.017,.047,.012,steel)
            f.box(u,-.215,1.191,w-.03,.006,.13,'213f81')
            f.dot(u-.102,-.209,1.231,.006,'!df7f38',12)
            f.box(u,-.213,1.108,w-.03,.005,.029,steel)
        f.box(u,-.106,.991,w,.198,.02,steel)
        for i in range(4):
            v=u+(i-1.5)*.067
            f.box(v,-.11,1.004,.016,.147,.009,RIM)
            if flavor:
                f.box(v,-.145,h-.285,.055,.049,.039,MILK)
                f.box(v,-.118,h-.285,.049,.005,.027,'e5dfd6')
                f.box(v,-.148,h-.249,.013,.013,.034,chrome)
            else:
                pipe((v,-.203,h-.295),(v,-.102,h-.295),.018,WHITE)
                f.dot(v,-.096,h-.295,.023,chrome,8)
                f.dot(v,-.089,h-.295,.019,MILK,8)
            f.tube(v,-.175,h-.329,.011,.06,dark,9)
            if flavor:pipe((v,-.158,h-.292),(v,-.181,h-.292),.015,steel,10)
            if not flavor:
                for t,rad,col in [(-.139,.024,'23252c'),(-.129,.022,'f0e8dc'),(-.08,.016,chrome),(-.078,.012,'ded7c7')]:
                    f.dot(v,t,h-.295,rad,col,14)
        for i in range(25):
            f.box(u+(i-12)*.0117,-.11,1.006,.007,.147,.004,steel)
    r.block(*f.pt(1.191,-.36),1.32,1.012,.54,.68)
    # Bakery endcap. A0_6 and B0_14 show the blue header and paper sleeves.
    # G0_23 shows the metal shelf lips, fluted packs and two sizes of tin.
    # This combines the two documented stock arrangements, with approximate quantities.
    f=Frame(r,6.055,7.52,-pi/2)
    f.guard(.833,1.739,.419)
    r.block(5.844,7.52,.87,.429,.829,1.74)
    wire='161a23'; ribbon='263966'; navy='142855'
    def pt(a,b,y):return [*f.pt(a,b),y]
    def line(p,q,rad,c=wire,n=6):r.rod(*pt(*p),*pt(*q),rad,c,n)
    def panel(c,*corners):r.d['faces'].append([[pt(*p) for p in corners],c])
    def trim(a,b,y,w,h,c):
        panel(c,(a-w/2,b,y-h/2),(a+w/2,b,y-h/2),(a+w/2,b,y+h/2),(a-w/2,b,y+h/2))
    # Thin shelf liners and narrowed shoulders. The sign has daylight under it.
    # Paired gray casters turn on metal forks inside the rack footprint.
    for s in [-1,1]:
        u=s*.395
        for b in (.043,.368):
            line((u-.017,b,.042),(u+.017,b,.042),.041,'^535660',12)
            line((u-.02,b,.042),(u+.02,b,.042),.017,SATIN,10)
            f.box(u,b-.012,.081,.029,.025,.056,STEEL)
        f.box(u,.033,.816,.024,.028,1.43,wire)
        f.box(u,.404,.692,.019,.022,1.18,wire)
        f.box(u,.218,.116,.019,.369,.028,wire)
        f.box(u,.214,.704,.016,.356,1.158,'86899b')
        edge=[(.406,1.266),(.399,1.303),(.38,1.327),(.353,1.337),
              (.304,1.341),(.27,1.353),(.249,1.384),(.223,1.492),
              (.209,1.516),(.186,1.527),(.03,1.527)]
        for (b,y),(v,h) in zip(edge,edge[1:]):
            line((u,b,y),(u,v,h),.011,wire,8)
            panel('828698',(u,b,1.257),(u,v,1.257),(u,v,h),(u,b,y))
        # Dark and light crossing stripes on the blue checked side panel.
        u=s*.404
        def plaid(a,b,lo,hi,c):
            panel(c,(u,a,lo),(u,b,lo),(u,b,hi),(u,a,hi))
        for j in range(24):
            lo=.129+j*.047
            for i in range(8):
                b=.027+i*.047
                plaid(b,b+.047,lo,lo+.047,('243d79','5979b7','b5cfec')[i%2+j%2])
        side=Frame(r,*f.pt(.407*s,.216),-pi/2+s*pi/2)
        side.sign(0,.003,.835,.242,.105,'Bakery',WHITE,navy)
    f.box(0,.025,.747,.781,.027,1.251,navy)
    f.box(0,.032,1.377,.793,.023,.029,wire)
    f.box(0,.11,1.528,.805,.174,.022,wire)
    f.box(0,.397,.123,.801,.022,.025,wire)
    f.box(0,.142,1.637,.782,.025,.206,wire)
    # A blue gingham masthead with a smaller central cartouche.
    grid(f,0,.16,1.637,.758,.181,25,6)
    f.box(0,.187,1.637,.208,.01,.105,navy)
    f.sign(0,.194,1.667,.137,.023,'PENN STATE',WHITE,navy)
    f.sign(0,.194,1.629,.183,.059,'Bakery',WHITE,navy)
    f.sign(0,.046,.586,.411,.134,'Bakery',MILK,navy)
    f.sign(0,.046,1.135,.314,.066,'Proudly Serving',PALE,navy)
    # Each shelf rises to the rear. Products use the same slope, including
    # the tilted top tray. Ground the front wire rail and side ties at both ends.
    levels=(.283,.682,.946,1.208)
    slopes=(.045,.074,.083,.164)
    def rise(j,b):return levels[j]+(.401-b)*slopes[j]
    for j,y in enumerate(levels):
        yy=rise(j,.047)
        panel('1d3873',(-.383,.401,y),(.383,.401,y),(.383,.047,yy),(-.383,.047,yy))
        f.box(0,.402,y-.009,.77,.013,.018,SATIN if j==3 else navy)
        elevated=y+(.039 if j!=3 else .034)
        line((-.386,.407,elevated),(.386,.407,elevated),.0035)
        for k in range(15):
            a=(k-7)*.053
            line((a,.407,y-.009),(a,.407,elevated),.0022)
        for a in [-.38,.38]:
            line((a,.405,y-.006),(a,.055,yy-.006),.007)
            line((a,.407,elevated),(a,.049,elevated+yy-y),.0038)
            line((a,.049,yy-.002),(a,.049,elevated+yy-y),.003)
        # Printed cookie motifs on the shelf liner, visible through stock gaps.
        if j in (0,1,2):
            for a,b in [(-.294,.138),(-.187,.297),(-.04,.143),(.144,.318),(.294,.134)]:
                angle=slopes[j]
                line((a,b-.002*angle,rise(j,b)-.002),(a,b+.0007*angle,rise(j,b)+.0007),.066,'b68456',12)
                for aa,bb in ((-.027,.016),(.007,-.028),(.021,.012)):
                    f.tube(a+aa,b+bb,rise(j,b+bb)+.0016,.007,.0018,'593722',5)
    # Two tin diameters. Spun rims, a landscape-blue wrapper and a recessed
    # round ivory lid label reproduce the contrast visible at grazing angles.
    def tin(a,b,j,rr,h,layer=0):
        base=rise(j,b)+.0015+h*layer
        def axis(x,z,y):
            return (a+x,b+z+slopes[j]*y,base+y-slopes[j]*z)
        def band(y0,y1,radius,col):
            line(axis(0,0,y0),axis(0,0,y1),radius,col,12 if j else 16)
        band(0,.007,rr,STEEL)
        band(.007,h-.017,rr-.0015,'9cb2ce' if j else '7894ba')
        band(h-.017,h-.012,rr,SATIN)
        band(h-.012,h,rr+.001,navy)
        band(h,h+.001,rr*.84,'5173a4')
        band(h+.001,h+.002,rr*.70,'fff6e4')
        for k in range(3):
            dv=(k-1)*.012
            w=rr*(.56 if k==1 else .27)
            panel(ribbon,*[axis(u,dv+v,h+.003)for u,v in [(-w,-.002),(w,-.002),(w,.002),(-w,.002)]])
        if b>.2:
            f.dot(a,b+rr+slopes[j]*h*.46,base+h*.46-rr*slopes[j],.022,navy,10)
            f.dot(a,b+rr+.005+slopes[j]*h*.46,base+h*.46-rr*slopes[j],.013,'eef2ea',10)
    for i,a in enumerate((-.24,-.004,.226)):
        tin(a,.262,0,.109,.082)
        if i!=0:tin(a,.262,0,.109,.082,1)
    for j in [1,2]:
        # A few intentional gaps reveal the printed navy liners.
        for row in [0,1]:
            for i in range(6):
                if (j,row,i) in [(1,0,5),(2,0,0),(2,0,1),(2,1,0),(2,1,2),(2,1,5)]:continue
                tin((i-2.5)*.123,.331-.14*row,j,.054,.108)
    for j in [0,2]:
        y=levels[j]-.022
        f.box(-.045,.414,y,.119,.009,.103,STEEL)
        f.box(-.045,.421,y,.111,.006,.096,'fff6e4')
        f.dot(-.045,.426,y+.019,.021,'bc894e',10)
        f.dot(-.032,.429,y+.019,.015,'e2b782',10)
        f.sign(-.045,.432,y-.019,.102,.021,'COOKIE TIN',INK,'fff6e4')
    # Four runs of upright clamshells, with a kraft cookie sleeve in the middle.
    # Broad transparent fronts and faceted rims give a different silhouette from tins.
    for lane in range(-2,3):
        u=.149*lane
        if lane==0:
            for k in range(5):
                b=.361-.053*k
                y=rise(3,b)
                f.box(u,b,y+.066,.137,.047,.133,'b59163')
                f.box(u,b-.006,y+.147,.132,.027,.032,'d6b584')
                f.box(u,b-.004,y+.161,.133,.033,.011,'af8655')
                f.box(u,b+.026,y+.091,.096,.006,.056,'f5ead4')
                f.box(u,b+.031,y+.108,.097,.004,.022,ribbon)
            f.sign(u,.391,rise(3,.361)+.085,.093,.025,'Chocolate Chip',navy,'f5ead4')
            continue
        for k in range(5):
            b=.356-.055*k
            y=rise(3,b)
            # Contents visible through the clear front and top.
            dough=('63382b' if lane<0 else 'af6941')
            f.box(u,b,y+.063,.119,.038,.116,dough)
            f.box(u,b,y+.118,.118,.037,.014,'844328' if lane<0 else 'c58b51')
            f.box(u,b,y+.068,.128,.046,.134,'%c9d5df')
            if k<2:
                for i in (-1,1):
                    f.box(u+i*.064,b+.024,y+.067,.003,.002,.101,'e1dacf')
                    line((u+i*.064,b+.024,y+.117),(u+i*.051,b+.024,y+.134),.0024,'d4d1c3',5)
            f.box(u,b+.024,y+.134,.106,.004,.004,'e3ded1')
            f.box(u,b-.023,y+.134,.098,.003,.003,'d9d6cc')
            if k==0:
                for a,dy in [(-.044,.117),(.018,.111),(.038,.035),(-.052,.042)]:
                    f.dot(u+a,b+.023,y+dy,.006,'38251e',6)
                f.box(u,b+.027,y+.066,.094,.003,.065,'f2eee3')
                f.box(u,b+.03,y+.083,.094,.002,.032,navy)
                f.sign(u,b+.032,y+.083,.069,.022,'Bakery',WHITE,navy)
                f.sign(u,b+.032,y+.051,.081,.021,'Brownie' if lane<0 else 'Brookie',INK,'f2eee3')
    for a,name in [(-.264,'Brownie'),(0,'Jumbo Cookie'),(.264,'Brookie')]:
        f.box(a,.415,1.216,.143,.006,.044,'f3efe5')
        f.sign(a,.42,1.218,.135,.029,name,INK,'f3efe5')
    # Display chillers face checkout. The café end connects to the prep station.
    r.block(7.363,7.517,.592,2.599,.867,1.184)
    r.box(7.363,7.517,.537,2.599,.826,1.058,BLUE)
    r.box(7.363,7.517,1.084,2.614,.886,.056,'edf0eb')
    for side in (-1,1):
        f=Frame(r,7.363,7.517,0 if side==1 else pi)
        f.box(0,.421,.564,2.542,.021,.891,'!f0f3dd' if side>0 else NAVY)
        for j in range(3):
            y=.151+j*.263
            f.box(0,.478,y,2.561,.119,.025,SATIN if side>0 else COBALT)
            for i in range(15):
                a=(i-7)*.164
                if side>0:
                    f.box(a,.48,y+.105,.136,.08,.179,('f3d26f','b65325','d4dfec','c3d0e2',MILK)[(j+i//4)%5])
                    f.box(a,.523,y+.129,.102,.007,.039,MILK)
            if side<0:
                # A0_6 shows cream mugs below taller navy travel cups, then
                # dark angled gift packs. G0_23 also shows narrow cartons.
                f.box(0,.524,y+.009,2.559,.027,.033,'2e4789')
                for i in range(17):
                    a=(i-8)*.146
                    if j==0:
                        for row in range(2):
                            h=y+.013+.101*row
                            f.tube(a,.485,h+.042,.048,.084,'e5d7bc',10)
                            f.tube(a,.485,h+.088,.049,.009,'f5ead6',10)
                            f.tube(a,.485,h+.093,.041,.002,'a0927d',10)
                            f.box(a+.057,.489,h+.05,.03,.015,.058,'eadcc2')
                            f.dot(a,.533,h+.047,.017,ribbon,8)
                    elif j==1:
                        f.tube(a,.489,y+.115,.045,.202,'^253875',10)
                        f.tube(a,.489,y+.217,.048,.019,INK,10)
                        f.tube(a,.489,y+.225,.048,.006,SATIN,10)
                        f.dot(a,.535,y+.145,.013,'d9e4ea',8)
                    else:
                        for q in [0,1]:
                            u=a+(q-.5)*.063
                            shade='efe6d6' if i<9 else '273559'
                            f.box(u,.478,y+.11,.056,.086,.19,shade)
                            f.box(u,.523,y+.183,.056,.006,.039,'172d58' if i<9 else '94a3c1')
                            f.box(u,.523,y+.057,.043,.006,.034,'ac794c')
                for i in range(4):
                    f.box((i-1.5)*.615,.54,y+.008,.081,.006,.031,'efe5d1')
        if side>0:
            for j in range(4):f.box((j-1.5)*.849,.558,.569,.035,.051,.923,BLUE)
            f.box(0,.557,.564,2.54,.014,.898,'%b7dcde')
        if side<0:
            # Narrow angled trays below the white cabinet top.
            f.box(0,.492,.916,2.554,.139,.025,COBALT)
            for k in range(15):
                a=(k-7)*.164
                panel('121d3b',(a-.068,.549,.929),(a+.068,.549,.929),
                      (a+.068,.443,1.037),(a-.068,.443,1.037))
                f.box(a,.482,.947,.138,.081,.034,'2c2334')
                f.box(a,.547,.948,.141,.011,.032,'e9ded4')
                f.box(a,.556,.952,.043,.008,.021,navy)
        f.guard(2.614,1.132,.525)
    for k,(x,z) in enumerate([(4.479,3.39),(5.828,6.222)]):
        f=Frame(r,x,z,-pi/2)
        for s in (-1,1):f.tube(.334*s,0,2.917,.008,.47,STEEL)
        f.box(0,0,2.411,.879,.047,.559,BLUE)
        f.sign(0,.028,2.575,.736,.133,'AISLE '+str(k+1),PALE,BLUE)
        for j,name in enumerate([['GRILLED STICKIES','HONEY','MERCHANDISE','SNACKS'],
                      ['BAGELS','BEVERAGES','BREAKFAST ITEMS','COFFEE']][k]):
            f.sign(0,.028,2.451-.083*j,.668,.08,name)
    queues=[[(2.641,5.576),(3.414,6.53),(4.239,7.533)],
            [(-.253,9.674),(.661,10.649),(1.746,11.685),(3.013,12.716)]]
    for lane,pts in enumerate(queues):
        for p in pts:
            cylinder(r,*p,.023,.172,.046,STEEL,16)
            cylinder(r,*p,.452,.031,.865,SATIN,12)
            cylinder(r,*p,.896,.059,.125,INK)
            r.block(*p,.463,.109,.109,.926)
        for a,b in zip(pts,pts[1:]):
            link(r,a,b,.899,.058,.018,'1c202b')
            r.d['guards'].append([*a,*b,0,.944])
        x,z=pts[0]
        cylinder(r,x,z,1.013,.018,.243,STEEL)
        f=Frame(r,x,z,-2.31)
        f.box(0,0,1.282,.342,.039,.392,'f4f5ea')
        f.box(0,.026,1.284,.317,.016,.361,NAVY)
        words=[('HAND-DIPPED','ICE CREAM','THIS LINE'),('PLEASE WAIT','HERE','FOR NEXT REGISTER')][lane]
        for i,text in enumerate(words):
            f.sign(0,.039,1.393-.095*i,.287,.076,text,WHITE if i!=1 else PALE,NAVY)


def _island(r):
    """Open refrigerated merchandiser. Compare 3914e64b and reverse 24705506."""
    x,z,t,L=.603,6.887,.396,.525
    g=Frame(r,x,z,t)
    body='^182457'
    def slab(h,height,radius,color):
        # Rounded ends lie under the bridge by 0.5 mm to avoid coincident faces.
        g.box(0,0,h,radius*2,2*L,height,color)
        for s in (-1,1):
            g.tube(0,s*L,h,radius,height-.001,color,28)
    def stations(radius,n,arc):
        # Walk each straight shelf and the semicircle after it.
        for s in (-1,1):
            for k in range(n):
                yield Frame(r,*g.pt(s*radius,s*L*(1-(2*k+1)/n)),t+s*pi/2),k,s,False
            for k in range(arc):
                a=(k+.5)*pi/arc
                yield Frame(r,*g.pt(s*radius*cos(a),-s*(L+radius*sin(a))),t+s*pi/2+a),k,s,True
    def shell(h,H,radius,color):
        # Acrylic and the stainless strip are open loops, not solid cylinders.
        for s in (-1,1):
            arc=[(s*radius,s*L)]
            for j in range(15):
                a=pi*j/14
                arc.append((s*radius*cos(a),-s*(L+radius*sin(a))))
            for a,b in zip(arc,arc[1:]):
                p,q=g.pt(*a),g.pt(*b)
                r.d['faces'].append([[[*p,h],[*p,H],[*q,H],[*q,h]],color])
    for h,H,R,c in [
        (.027,.054,.542,INK),(.323,.594,.578,body),(.604,.083,.607,'^17265b'),
        (.664,.111,.668,'^192a64'),(.725,.025,.67,STEEL),(.745,.016,.669,SATIN),
        (.756,.012,.614,'ddd7ce'),(.874,.224,.119,STEEL),
        (.976,.017,.446,LIGHT),(.995,.024,.464,'^b5ada6'),(1.011,.009,.453,MILK),
        (1.109,.188,.108,STEEL),(1.198,.014,.381,LIGHT),(1.217,.028,.398,SATIN),
        (1.235,.009,.388,'eee4cf'),(1.337,.197,.101,SATIN),
        (1.431,.017,.315,LIGHT),(1.477,.077,.334,body),(1.522,.013,.32,STEEL)]:
        slab(h,H,R,c)
    shell(.764,.904,.659,'%becfd4')
    shell(.902,.908,.661,SATIN)
    shell(.752,.783,.655,'^b9b6b2')
    for j in range(3):
        shell(.754,.759,.625+j*.012,'656872')
    for s in (-1,1):
        f=Frame(r,x,z,t+s*pi/2)
        # Recessed intake with a rolled dark bezel, horizontal blades and posts.
        f.box(0,.584,.323,.995,.021,.419,'0b1228')
        f.box(0,.597,.323,.96,.006,.379,'090c1b')
        for k in range(18):
            f.box(0,.602,.154+.0198*k,.951,.01,.005,'22273a')
        for u in (-.476,-.237,0,.237,.476):
            f.box(u,.604,.323,.009,.012,.376,'11162a')
            f.dot(u,.67,.661,.006,STEEL,6)
        for h,off in ((.863,.12),(1.11,.109),(1.336,.103)):
            for j in range(6):
                f.box(0,off,h-.068+j*.026,.966,.004,.006,'424040')
        for u in (-.443,0,.443):
            f.box(u,.134,1.1,.012,.021,.677,'^8f8985')
        for j in range(4):
            f.box(-.38+j*.248,.464,.995,.097,.004,.022,MILK)
        f.box(-.304,.34,1.48,.252,.014,.078,'%becbd8')
        f.sign(-.304,.35,1.48,.235,.054,'COOKING WITH THE CREAMERY',NAVY,MILK)
    # Bottom deck: bagged curds on the two rounded ends and clamshells of
    # sandwiches, cheese blocks and lidded salads along the straights.
    for f,k,s,end in stations(.529,7,11):
        if end:
            c='edbd62' if (k//3+s)%2 else 'eadfbd'
            f.box(0,0,.813,.123,.13,.1,c)
            f.box(0,-.014,.88,.124,.078,.046,c)
            f.box(0,-.023,.912,.127,.008,.039,'%e3e6dd')
            f.box(0,.066,.817,.121,.007,.077,'%e4eee7')
            f.dot(0,.077,.822,.033,'66503b' if k%4 else MILK,10)
            f.box(0,.085,.823,.046,.004,.009,'e5d9c2')
        elif (k+(s==1))%7 < 4:
            f.box(0,0,.781,.142,.187,.033,'343539')
            f.box(0,-.007,.807,.131,.16,.028,'829057' if k%2 else 'd8a95d')
            f.box(0,-.007,.837,.13,.159,.034,'edd0a1')
            f.box(0,0,.857,.143,.176,.011,'%e4eee7')
            f.box(0,.015,.865,.05,.105,.004,'f0e8cc')
            f.box(0,.047,.868,.05,.021,.004,BLUE)
        else:
            for j in range(2):
                f.box(0,-.005,.791+j*.061,.134,.155,.054,('ffcf6a','f1d696','be884c')[k%3])
                f.box(0,.075,.795+j*.061,.077,.006,.042,WHITE)
                f.box(0,.079,.805+j*.061,.078,.004,.011,NAVY)
        if end and not k%3:
            f.box(0,.128,.893,.006,.007,.15,'^9a9993')
    # The top two shelves show black pickle packs beside light round tubs.
    for index,(rad,h,n) in enumerate(((.377,1.016,8),(.318,1.24,7))):
        for f,k,s,end in stations(rad,8,n):
            if end and (k<4 or s<0 and k>4):
                f.box(0,-.006,h+.075,.106,.085,.15,'172a20')
                f.box(0,-.021,h+.159,.111,.027,.031,'263b24')
                f.box(0,.039,h+.076,.105,.006,.057,'577638')
                f.box(0,.038,h+.135,.108,.006,.031,'17221e')
                if not k%3:f.sign(0,.044,h+.136,.095,.019,'OH SNAP!',MILK,'17221e')
            elif index:
                f.dot(0,.042,h+.082,.064,MILK,12)
                r.rod(*f.pt(0,-.054),h+.082,*f.pt(0,.042),h+.082,.061,'eee3d5',12)
                f.dot(0,.05,h+.082,.048,NAVY,12)
                f.box(0,.059,h+.082,.076,.006,.021,WHITE)
                f.box(0,-.004,h+.009,.113,.092,.018,'d7caba')
            else:
                # Clear snap lids and visible layers of fruit or chopped cheese.
                f.tube(0,0,h+.065,.056,.128,('c27b32','b7572b','adbc5b','9c4728')[k%4],9)
                f.tube(0,0,h+.138,.061,.016,'%f1e9db',10)
                f.box(0,.055,h+.067,.068,.008,.049,'f5efe0')
                f.box(0,.06,h+.076,.064,.004,.018,BLUE)
    for f,k,s,end in stations(.208,8,4):
        if s>0 and not end:
            f.box(0,0,1.604,.119,.07,.15,'cbc9cd')
            f.box(0,-.016,1.691,.119,.02,.033,MILK)
            f.box(0,.037,1.62,.071,.006,.055,'45445e')
        else:
            c=('6a3320','733616','9c4c1f','80301a')[k%4]
            f.tube(0,0,1.598,.05,.14,c,9)
            f.tube(0,0,1.677,.04,.02,c,9)
            f.tube(0,0,1.702,.024,.032,'eec655',9)
            f.box(0,.05,1.59,.064,.005,.071,'eee1c6')
            f.box(0,.054,1.61,.063,.004,.019,'964923')
    # Small rectangles follow the rotated footprint without blocking the
    # normal path from the entry mats to the queue along the milk cases.
    for j in range(-5,6):
        u=.208*j
        w=2*sqrt(.658**2-max(0,abs(u)-.495)**2)
        for k in range(-2,3):
            px,pz=g.pt(w*.194*k,u)
            r.block(px,pz,.447,w*.194,.213,.894)
    for j in (-1,0,1):r.block(*g.pt(0,.49*j),1.209,.69,.557,.641)


def _bag(f,u,b,y,w,h,shade,k):
    """Foil bags taper to their crimped seam, with a curved light badge."""
    f.box(u,b,y+h*.37,w,.093,h*.74,shade)
    f.box(u,b-.017,y+h*.872,w*.968,.04,h*.266,shade)
    a=w*.5
    points=[(u-a,b+.0465,y+h*.735),(u+a,b+.0465,y+h*.735),
            (u+a*.968,b+.003,y+h*.994),(u-a*.968,b+.003,y+h*.994)]
    f.r.d['faces'].append([[[*f.pt(x,z),v] for x,z,v in points],shade])
    f.box(u,b+.003,y+h*.99,w*.977,.007,.012,'cdc5ab' if k%2 else shade)
    f.dot(u,b+.049,y+h*.516,w*.26,'edb548' if k%3 else 'f7e9c1',7)
    f.box(u,b+.056,y+h*.522,w*.686,.004,h*.127,'a83327' if k%3 else NAVY)
    f.box(u,b+.06,y+h*.521,w*.459,.003,.008,MILK)

_CHIPS=('b4261c','ca4031','d09a2c','3a6524','22558f','30353f','cf761f','196974','8c2443','d9c28a')


def _aisle(r):
    """A continuous customer aisle between the window run and coffee island."""
    # Cacela2. The low display against the glass is four trays of packages.
    # Leave the first .55 m of window clear beside the brick pier.
    f=Frame(r,7.51,2.676)
    f.box(0,.123,.479,4.21,.149,.924,'182950')
    f.box(0,.184,.056,4.2,.299,.112,'152038')
    r.block(7.51,2.852,.491,4.224,.371,.982)
    for j in range(4):
        b=.361-j*.022
        h=.128+j*.222
        f.box(0,b/2,h,4.22,b,.039,COBALT)
        f.box(0,b,h,4.225,.018,.041,'163378')
        for i in range(31):
            u=(i-15)*.134
            col=('da7b2f','ce5b36','406091','1e5875','72538d','d2a55d')[(j+i//7)%6]
            f.box(u,b-.082,h+.101,.125,.144,.161,col)
            f.box(u,b-.009,h+.103,.117,.005,.127,'f4e9ce')
            f.box(u,b-.004,h+.119,.075,.005,.024,col)
            # Alternating blue, violet and orange folded tops on the low row.
            f.box(u,b-.083,h+.192,.118,.055,.026,col)
        for i in range(6):f.box((i-2.5)*.687,b+.012,h,.085,.009,.027,MILK)
    # The tall display backs the paired boilers. Its narrow end is visible
    # from inside the vestibule, with a vertical flavor screen directly above.
    r.block(6.427,4.679,.756,3.426,1.17,1.512)
    r.box(6.427,4.679,.068,3.426,1.139,.136,'161d29')
    f=Frame(r,6.427,4.46,pi)
    f.box(0,0,.74,3.416,.074,1.44,NAVY)
    for j in range(5):
        y=.169+.26*j
        f.box(0,.196,y,3.412,.394,.034,COBALT)
        f.box(0,.394,y,3.427,.019,.04,BLUE)
        for h in (.043,.092):
            f.box(0,.407,y+h,3.416,.009,.009,'14204c')
        n=21
        for i in range(n):
            u=(i-10)*.16
            f.box(u-.079,.405,y+.056,.007,.009,.098,'182850')
            if j==4 and i<12:
                shade='c38221' if i<7 else '963d33'
                f.box(u,.257,y+.098,.153,.224,.162,shade)
                f.box(u,.331,y+.146,.139,.069,.153,'794834')
                f.dot(u,.365,y+.133,.042,'e6bf83',10)
                f.box(u,.374,y+.194,.134,.008,.031,'f5e8d1')
                if i%3==1:f.sign(u,.38,y+.194,.123,.026,'Cookies','553125','f5e8d1')
            else:
                _bag(f,u,.335,y+.017,.145,.212-.006*((i+j)%3),_CHIPS[(i//4+2*j)%10],i//4+j)
            if i%4==2:f.box(u,.409,y,.085,.009,.024,MILK)
    # Endcap from user 24705506: slim dark travel cups beneath branded
    # sachets and small cartons, with a narrow cream leaflet tower on the end.
    f=Frame(r,4.713,4.702,-pi/2)
    f.box(0,0,.676,1.202,.05,1.188,BLUE)
    r.block(4.565,4.712,.66,.321,1.202,1.32)
    for j in range(4):
        h=.126+.285*j
        f.box(0,.17,h,1.17,.332,.031,BLUE)
        f.box(0,.338,h,1.169,.024,.035,'16203a')
        for i in range(10):
            u=(i-4.5)*.111
            if j==0:
                if 3<i<8:continue
                f.tube(u,.258,h+.117,.047,.204,NAVY,9)
                f.tube(u,.258,h+.223,.046,.011,SATIN,9)
                f.dot(u,.305,h+.128,.024,WHITE,8)
            else:
                for m in range(2 if j==3 else 1):
                    v=h+.071+m*.114
                    col=('49343b','886545','202d50','996646','435472')[(i//3+j)%5]
                    f.box(u,.251,v,.103,.134,.108,col)
                    f.box(u,.322,v,.102,.006,.059,NAVY)
                    f.dot(u,.327,v,.021,MILK,8)
                if j==2:
                    f.box(u,.238,h+.184,.093,.076,.119,'d7c7af')
                    f.box(u,.238,h+.246,.085,.014,.019,INK)
        for u in (-.37,0,.37):f.box(u,.354,h,.058,.007,.023,'ede6d5')
    f.box(.661,.133,.526,.158,.233,.978,INK)
    for i in range(5):
        h=.124+.184*i
        f.box(.661,.252,h,.156,.16,.024,RIM)
        f.box(.661,.288,h+.039,.142,.076,.053,'f1eddc')
        f.box(.661,.32,h+.074,.14,.031,.02,MILK)
    r.block(4.55,5.372,.5075,.316,.156,1.015)
    # Existing Aisle sign remains over the open walk. This separate tall
    # monitor has menu rows, status dots and a dark lower legend.
    f=Frame(r,4.835,4.44,-pi/2)
    for s in (-1,1):f.tube(s*.164,0,3.082,.013,.487,STEEL)
    f.box(0,0,2.324,.659,.079,1.111,'11192b')
    for s in (-1,1):
        u=Frame(r,4.835,4.44,s*pi/2)
        u.box(0,.042,2.324,.628,.012,1.066,'171f65')
        u.sign(0,.051,2.795,.536,.057,'ICE CREAM FLAVORS',WHITE,'171f65')
        for i in range(20):
            h=2.724-i*.046
            w=.12+.034*((i*3)%7)
            u.box(-.28+w/2,.051,h,w,.003,.018,'cee7fb')
            u.dot(-.248+w,.054,h,.009,['72b4eb','e6578e','c88336'][i%3],6)
            if not i%4:u.box(.249,.055,h,.064,.004,.011,WHITE)
        u.box(0,.014,1.691,.471,.027,.147,'1a1e32')
        for j,swatch in enumerate(('9cc6bc','bd7c5d','e7d0ac','bd7097','d0b275')):
            u.dot((j-2)*.083,.032,1.689,.023,swatch,8)
    for u in (-.173,.173):f.tube(u,0,1.767,.008,.072,STEEL,6)


def _cafe_racks(r):
    """Flanking wings and bowed black wire baskets face back to the café."""
    def unit(x,z,t,width,cols,variant):
        f=Frame(r,x,z,t)
        pitch=width/cols
        f.box(0,-.045,.659,width,.052,1.257,'222636')
        f.box(0,.05,.072,width+.022,.431,.097,'191924')
        for s in (-1,1):
            f.tube(s*(width/2-.013),0,.694,.012,1.258,INK,6)
            f.tube(s*(width/2-.06),.197,.035,.027,.058,INK,6)
        for j in range(5):
            q=.098+j*.244
            depth=.29-j*.016
            f.box(0,depth/2,q,width,depth,.021,INK)
            f.box(0,depth,q+.07,width,.009,.011,INK)
            f.box(0,depth,q+.006,width,.014,.021,'090f21')
            for k in range(cols):
                a=(k+.5-cols/2)*pitch
                color=_CHIPS[(variant*2+j*3+(k//2 if j%2 else 0))%10]
                _bag(f,a,depth-.076,q+.013,pitch*.866,.217-.008*((k+j)%3),color,j+variant)
                f.box(a-pitch*.49,depth,q+.038,.007,.009,.068,'242338')
                if k%3==1:f.box(a,depth+.01,q+.025,.072,.008,.024,MILK)
    unit(11.12,4.91,pi/2,.89,5,0)
    for s in (-1,1):
        unit(10.887,4.913+s*.704,pi/2-s*.674,.595,3,1 if s==1 else 2)
    # The backs are stocked too, visible from the coffee aisle.
    unit(10.762,4.91,-pi/2,1.605,9,3)
    r.block(10.914,4.911,.665,.943,2.099,1.33)
    # A second narrow group at the far end of the coffee cabinets. The
    # intervening cross aisle allows passage between the two customer aisles.
    unit(8.309,4.723,pi/2,1.114,6,4)
    r.block(8.382,4.72,.667,.436,1.14,1.334)


def _counter_extension(r):
    """c5b9fa28 and G0_14. Microwaves at the dining end of the blue run."""
    X,Z=10.437,7.537
    r.block(X,Z,.485,3.524,1.018,.97)
    r.box(X,Z,.09,3.409,.911,.164,'172034')
    r.box(X,Z,.546,3.471,.927,.805,'111730')
    r.box(X,Z,.951,3.537,1.04,.05,'^afb0ae')
    r.box(X,Z,.955,3.549,1.046,.027,'^cacbce')
    r.box(X,Z,.974,3.539,1.04,.006,'^999e9f')
    r.box(12.177,Z,.541,.041,.974,.781,'^1b357b')
    for s in (-1,1):
        f=Frame(r,X,Z,0 if s==1 else pi)
        for j in range(8):
            u=(j-3.5)*.435
            sg=(-1 if j%2 else 1)
            y=.826
            if s==-1 and j in (2,3):
                # Recessed napkin pockets in the two doors facing the café.
                f.box(u,.473,.432,.431,.034,.564,'^1b377c')
                f.box(u,.475,.824,.431,.031,.205,'^1b377c')
                f.box(u,.495,.828,.23,.025,.153,RIM)
                f.box(u,.511,.828,.206,.022,.131,'171a28')
                f.box(u,.537,.82,.119,.068,.068,MILK)
                y=.64
            else:f.box(u,.473,.541,.43,.034,.783,'^1b377c')
            # Square recessed pulls exactly as in the view across the belt.
            u0=u+sg*.152
            f.box(u0,.494,y,.089,.013,.091,'^d4d5cc')
            f.box(u0,.502,y,.069,.007,.072,'262938')
            f.box(u0+.007*sg,.507,y,.046,.006,.059,'^7f8184')
            if j in (0,7):
                for h in (.214,.764):f.box(u-sg*.208,.501,h,.029,.025,.062,'141725')
    r.box(10.16,Z,1.151,2.825,.098,.35,BLUE)
    r.box(10.16,Z,1.335,2.844,.11,.024,SATIN)
    r.box(10.14,Z,1.422,2.77,.551,.041,'^858d93')
    for s in (-1,1):
        r.box(10.14+s*1.36,Z,1.355,.049,.54,.098,STEEL)
    # Angled clear lid over the long raised tray, silver sill and end panels.
    for s in (-1,1):
        def at(dx,dz,y):return [10.14+dx,Z+s*dz,y]
        r.d['faces'].append([[at(-1.33,.257,1.443),at(1.33,.257,1.443),
                at(1.33,.085,1.601),at(-1.33,.085,1.601)],'%98bac9'])
        r.box(10.14,Z+s*.085,1.601,2.68,.014,.015,SATIN)
        for d in (-1.334,1.334):
            r.rod(*at(d,.257,1.443),*at(d,.085,1.601),.009,STEEL,6)
            r.d['faces'].append([[at(d,.257,1.443),at(d,.085,1.601),
                    at(d,0,1.601),at(d,0,1.443)],'%8da9b8'])
    r.box(10.14,Z,1.599,2.67,.171,.005,'%98bac9')
    r.block(10.14,Z,1.284,2.774,.548,.636)
    # The microwave faces the café. Model its vent, latch, glass and frame
    # separately so it reads correctly from both customer aisles.
    m=Frame(r,11.83,7.70,pi/2)
    for a in (-.221,.221):
        for b in (-.161,.161):m.tube(a,b,.991,.025,.029,INK,6)
    m.box(0,0,1.162,.551,.453,.316,'^73797d')
    m.box(0,0,1.318,.558,.46,.014,SATIN)
    m.box(0,.22,1.162,.558,.034,.322,'^c5c7c6')
    m.box(0,.239,1.282,.523,.007,.063,'141824')
    m.box(-.184,.244,1.283,.093,.007,.031,'26473e')
    for i in range(10):
        m.dot(-.093+i*.035,.248,1.279,.012,'a1acaf',7)
    m.box(0,.242,1.129,.524,.015,.228,'^606768')
    m.box(-.031,.251,1.13,.412,.006,.174,'19232d')
    m.box(-.031,.256,1.13,.381,.004,.143,'31414b')
    for y in (1.023,1.236):m.box(0,.254,y,.524,.007,.009,'^daddd9')
    for y in (1.041,1.22):m.box(.207,.291,y,.021,.081,.015,STEEL)
    m.tube(.207,.332,1.131,.012,.191,SATIN,8)
    for s in (-1,1):
        m.box(s*.277,0,1.05,.006,.435,.01,SATIN)
        for i in range(7):m.box(s*.277,-.169+.013*i,1.225,.006,.006,.099,RIM)
    r.block(11.83,7.70,1.145,.478,.554,.349)
    # Napkin box, short prep bins and open metal caddy under the clear cover.
    for s in (-1,1):
        f=Frame(r,10.126,Z,0 if s>0 else pi)
        for j in range(3):
            u=-.831+j*.434
            f.box(u,.296,1.039,.38,.274,.12,'^7b8385')
            f.box(u,.296,1.096,.385,.284,.014,SATIN)
            f.box(u,.296,1.105,.357,.25,.008,'333940')
        f.box(.823,.321,1.067,.213,.169,.177,'18191e')
        f.box(.823,.315,1.162,.224,.184,.016,'353a3e')
        f.box(.823,.316,1.181,.146,.018,.031,'faf6e4')
        f.box(.841,.32,1.208,.078,.02,.033,'e7dfd5')
        for i in range(2):
            f.tube(1.14+.128*i,.351,1.052,.053,.15,SATIN,9)
            f.tube(1.14+.128*i,.351,1.131,.047,.012,'1a2229',9)


def _till_rack(r):
    """Freestanding wire rack of packets by the till in B0_14 and 24705506."""
    x,z=4.388,12.358
    r.block(x,z,.734,.42,.638,1.468)
    ink='161824'
    f=Frame(r,x,z,-pi/2)
    f.box(0,0,.056,.566,.411,.071,'11161c')
    for a in (-.275,.275):
        for b in (-.184,.184):
            f.tube(a,b,.764,.012,1.389,ink,6)
            f.tube(a,b,.033,.024,.064,ink,6)
            f.box(a,b*.96,1.464,.019,.058,.016,ink)
    for j in range(12):
        f.box(0,0,.154+.111*j,.543,.008,.007,ink)
    for j in range(10):
        f.tube((j-4.5)*.053,0,.758,.004,1.319,ink,5)
    for s in (-1,1):
        f=Frame(r,x,z,-s*pi/2)
        for j in range(6):
            y=1.382-j*.213
            f.box(0,.008,y,.524,.023,.017,'1d2023')
            for i in range(4):
                a=(i-1.5)*.126
                f.box(a,.094,y,.006,.192,.007,ink)
                f.box(a,.191,y+.009,.007,.009,.024,SATIN)
                col=('e2d5da','e7e1dd','dcd2da','bdc0ba','30344a','84953c')[j]
                f.box(a,.124,y-.084,.107,.097,.167,col)
                f.box(a,.171,y-.008,.102,.007,.027,WHITE if j<4 else col)
                f.box(a,.18,y-.063,.103,.006,.026,'765d78' if j<4 else NAVY)
                f.dot(a,.178,y-.119,.021,'9b7e69' if j%2 else 'aea0a9',7)
                f.dot(a,.183,y-.01,.006,'35303a',6)
    for s in (-1,1):
        f=Frame(r,x,z,0 if s>0 else pi)
        for j in range(5):
            h=.158+.242*j
            f.box(0,.267,h,.386,.105,.015,ink)
            f.box(0,.314,h+.049,.386,.006,.011,ink)
            for k in (-1,0,1):
                f.box(k*.111,.261,h+.112,.097,.078,.186,'f6ede7' if j>1 else '35496b')
                f.box(k*.111,.303,h+.129,.087,.007,.047,'603b4c')
