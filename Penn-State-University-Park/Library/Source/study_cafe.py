"""First-floor Paterno café, based on 2018–19 photographs. Local units are metres.

The plan uses the published area and mural length as constraints. It is a
visual reconstruction, not a measured floor plan. See Sources.md.
"""
from math import pi, sin, cos, atan2
from interiors import Room

BLACK='222322'
STEEL='^a6a49d'
OAK='@c99760'
WARM='!ffdfa0'
WHITE='!fffbee'


def drum(r,x,z,bottom,h,rad,c,n=12):
    r.rod(x,z,bottom,x,z,bottom+h,rad,c,n)


def shell(r):
    b=r.box
    # Approx. 2,800 sq ft. Porcelain strips, alternating half-course joints.
    r.floor(0,-1.51,0,12.84,20.26,'baa998')
    planks=('e0d4c5','e6ddcf','e3d8c9','ded4c6','e6dccd')
    for i in range(60):
        x=-6.42+(i+.5)*.214
        for j in range(18):
            z0=-11.64+1.23*(j-.5*(i%2))
            a=max(-11.64,z0)
            c=min(8.62,z0+1.23)
            if c-a>.01:b(x,(c+a)/2,.001,.210,c-a-.004,.002,planks[(i*3+j*j+2*i*j)%5])
    for s in (-1,1):
        b(s*6.5,-1.51,1.58,.16,20.26,3.16,'e2ded7')
        b(s*6.395,-1.51,.067,.05,20.26,.134,STEEL)
        b(s*3.865,8.7,1.58,5.11,.16,3.16,'ece8de',True)
        b(s*1.30,8.57,1.45,.106,.28,2.9,BLACK,True)
        b(s*1.225,8.49,1.45,.045,.13,2.9,STEEL)
        for i in range(3):
            x=s*(2.19+1.585*i)
            b(x,8.55,1.52,1.57,.13,2.68,'464137')
            b(x,8.472,1.52,1.51,.035,2.59,'99aea9')
            b(x,8.431,1.52,1.52,.026,2.6,'%ecf4f0')
            for y in (.55,2.21):
                b(x,8.423,y,1.56,.07,.049,'48483f')
        # Hint of the connecting hall, outside the transition.
        b(s*1.88,9.62,1.57,.16,2,3.14,'d6c9b8')
    b(0,8.58,3.0,2.73,.31,.31,BLACK)
    b(0,10.64,1.56,4,.15,3.15,'d8c7ad')
    b(0,9.67,-.06,4,2.14,.12,'c8b49c')
    b(0,9.67,3.18,4,2.14,.12,'f1ebe0')
    b(0,10.54,1.42,2,.12,1.97,'@8f5e40')
    for x in (-.52,.52):
        b(x,10.468,1.42,.91,.04,1.85,'869794')
        b(x*.28,10.405,1.17,.04,.09,.53,STEEL)
    b(0,-11.72,1.56,12.84,.16,3.12,'e5e0d8')
    for i in range(6):
        x=-3.10+1.62*i
        b(x,-11.602,1.54,1.635,.095,2.88,'544c40')
        b(x,-11.54,1.54,1.55,.044,2.78,'!cae2f5')
        for y in (.42,2.33):b(x,-11.5,y,1.61,.085,.049,'625d52')
        b(x,-11.476,.132,1.63,.21,.06,STEEL)
    b(0,-1.51,3.2,12.84,20.26,.16,'f3efe8')
    for i in range(11):
        b(-6.16+i*.61,-1.51,3.117,.008,20.26,.006,'cac3b7')
    for i in range(34):
        b(-3.045,-11.55+i*.61,3.117,6.49,.008,.006,'cac3b7')
    b(-.054,-1.51,3.099,.073,20.26,.043,'@796043')
    for z in (-6.45,-.55,5.35):
        b(-1.48,z,1.56,.55,.61,3.12,BLACK,True)
        b(-1.48,z,.093,.565,.63,.186,'^564d43')
        b(-1.48,z+.315,2.55,.122,.039,.144,'963b32')
        b(-1.48,z+.339,2.58,.084,.018,.04,'fce6d2')
    for i,ch in enumerate('STARBUCKS'):
        r.sign(-1.48,-6.76,2.61-i*.262,.412,.318,ch,'ffffff',BLACK,pi)
    # Cashless notice on a separate framed stand next to the queue.
    b(-1.49,-7.15,.025,.71,.44,.05,BLACK,True)
    b(-1.49,-7.13,.54,.047,.052,1.03,BLACK)
    b(-1.49,-7.13,1.397,.756,.052,.848,BLACK)
    b(-1.49,-7.165,1.397,.72,.022,.817,'c7c980')
    r.sign(-1.49,-7.181,1.45,.695,.16,'CASHLESS','27352d','c7c980',pi)
    r.sign(-1.49,-7.181,1.323,.58,.054,'CARDS & MOBILE PAY','27352d','c7c980',pi)
    r.block(-1.49,-7.15,.88,.74,.27,1.76)
    # Black outside band, then the recessed timber edge of the canopy.
    for a,w,y,h,col in ((0,.065,3.073,.094,'302f2b'),(.14,.105,3.077,.086,'ece3d3'),
                        (.292,.127,3.045,.15,'@99623e'),(.39,.052,3.069,.101,OAK)):
        b(.90+a,-.99,y,w,11.48-2*a,h,col)
        for s in (-1,1):
            b(3.66+a*.5,-.99+s*(5.74-a),y,5.52-a,w,h,col)
    for x in (-5.89,-3.83,-1.05,.54,1.69,5.72):
        for i in range(17):
            z=-10.82+i*1.15
            if abs(x+1.05)<.1 and any(abs(z-k)<.4 for k in (-6.45,-.55,5.35)):continue
            if x>1 and -6.28<z<4.37:continue
            drum(r,x,z,3.09,.03,.065,'b9b2a3')
            drum(r,x,z,3.084,.014,.048,WHITE)
    for x in (1.76,5.69):
        for i in range(17):
            z=-5.81+i*.573
            drum(r,x,z,3.10,.02,.047,'bcac8c')
            drum(r,x,z,3.09,.014,.033,WHITE)
    for x,z in [(-2.8,-4.84),(-2.8,3.7),(3.7,2.36),(3.7,-3.39)]:
        b(x,z,3.097,.58,.58,.04,'c3b9a8')
        b(x,z,3.071,.48,.46,.018,'837e74')
        for i in range(9):b(x,z-.2+.05*i,3.056,.45,.024,.034,'ddd6ca')
    r.d['daylights']=[[x,-11.33,1.64,.88] for x in (-3.1,.1,3.36,5.)]+[[-3.8,8.15,1.72,.23]]


def relief(r):
    # An original ship and opening book over the viewer's abstract wave panel.
    # The actual installation is a layered laser-cut illustration.
    b=r.box
    b(-6.313,-.43,1.901,.20,12.46,2.194,'9b917c')
    for s in (-1,1):b(-6.05,-.43+s*6.174,1.55,.72,.132,3.1,BLACK)
    b(-6.126,-.43,2.939,.29,12.22,.126,BLACK)
    b(-6.17,-.43,3.012,.14,12.19,.024,WHITE)
    b(-6.087,-.43,2.11,.141,12.235,1.556,BLACK)
    b(-6.12,-.43,1.305,.11,12.20,.035,WARM)
    r.sign(-6.011,-.43,2.11,12.192,1.5,'~waves~','fff7eb','bb8851',pi/2)
    def line(z,y,Z,Y,c='45372f',a=.011,layer=0):
        x=-5.995+.017*layer
        r.rod(x,z,y,x,Z,Y,a,c,7)
    for i in range(4):
        b(-5.971,.7,1.63+i*.046,.038,1.12+.16*i,.05,('503e33','624330','8b633d','432d24')[i])
    for z,h in [(1.20,2.47),(.72,2.76),(.24,2.55)]:
        line(z,1.79,z,h,'4a3028',.019,1)
        for sign in (1,-1):line(z,h-.10,z+sign*.37,1.81,'5f4834',.009,1)
        for j in range(2):
            y=h-.119-j*.254
            line(z-.2,y,z+.2,y,'392e25',.018,2)
            for i in range(5):
                b(-5.948+.026*sin(i*pi/5),z,y-.04*i-.032,.026,.27+.024*i,.045,'d0a768' if j else 'efe0a5')
    for j in range(6):
        for s in (-1,1):
            for i in range(10):
                def page(t):
                    return (-3.05+s*t*1.22,1.71+.068*j+.30*sin(t*pi)-.065*t)
                line(*page(i*.1),*page(i*.1+.10),('463c34','ccac7b','fff0bd')[j%3],.029,2)
    for j in range(3):
        def wave(t):return 1.58+j*.056+.09*sin(2.75*t+.2*j)+.06*cos(4*t)
        for i in range(80):
            z=-6.43+.15*i
            line(z,wave(z),z+.15,wave(z+.15),('23444c','49736d','67492b')[j],.024,4)


def table(r,x,z):
    drum(r,x,z,.002,.028,.286,'292722',20)
    drum(r,x,z,.026,.033,.1,'352f2a')
    drum(r,x,z,.056,.648,.051,BLACK)
    drum(r,x,z,.685,.028,.143,BLACK)
    drum(r,x,z,.713,.037,.398,'ccba9e',24)
    drum(r,x,z,.749,.013,.402,'f7eedf',24)
    r.block(x,z,.382,.72,.72,.764)


def chair(r,x,z):
    b=r.box
    b(x,z,.428,.42,.444,.043,'@d3a16b')
    b(x,z,.396,.315,.35,.032,'@825732')
    for s in (-1,1):
        for t in (-1,1):
            r.rod(x+.204*s,z+.192*t,.006,x+.151*s,z+.147*t,.421,.024,'@b48250',8)
        r.rod(x+.148,z+s*.142,.392,x+.246,z+s*.146,.799,.022,'@a67440',8)
    for j in range(7):
        u=(j-3)/3
        b(x+.251-.042*u*u,z+u*.189,.753,.027,.069,.144-.014*u*u,'@bf8e58')
        r.d['boxes'][-1].append(-.41*u)
    r.block(x+.02,z,.415,.48,.44,.83)


def cup(r,x,z,y):
    for i in range(5):
        drum(r,x,z,y+i*.026,.026,.034+i*.0028,'f5f0df',14)
    drum(r,x,z,y+.04,.058,.045,'b58350',14)
    drum(r,x,z,y+.129,.011,.049,'f1e7ce',14)
    drum(r,x,z,y+.14,.008,.042,'efebdc',14)
    drum(r,x+.028,z,y+.148,.002,.006,'34251f',6)


def seating(r):
    b=r.box
    b(-5.994,-.43,.089,.663,12.15,.178,'362f2b')
    b(-5.961,-.43,.252,.836,12.15,.15,OAK)
    b(-6.257,-.43,.628,.137,12.15,.878,'@95653f')
    for i in range(54):
        z=-6.505+(i+.5)*.225
        b(-6.126,z,.72,.153,.222,.613,'~523d34')
        b(-6.054,z,.703,.07,.203,.594,'~60483b')
        r.rod(-6.082,z-.108,1.014,-6.082,z+.108,1.014,.054,'~5f483e',8)
    for i in range(9):
        z=-5.83+1.35*i
        b(-5.788,z,.388,.535,1.34,.133,'~513d30')
        b(-5.79,z,.443,.489,1.323,.065,'~685143')
        r.rod(-5.542,z-.667,.432,-5.542,z+.667,.432,.04,'~674f3f',9)
        table(r,-5.04,z)
        chair(r,-4.29+(.14 if i in (2,6) else .02),z+.064*sin(i*4.6))
        if i in (1,4,6,8):
            cup(r,-5.18,z+.171,.763)
        if i in (1,6,8):
            b(-5.04,z-.061,.777,.242,.333,.027,'24374f' if i==6 else '8a4f33')
            b(-5.04,z-.065,.777,.241,.332,.019,'ded7ba')
            b(-5.03,z-.05,.793,.211,.287,.005,'e3ddc2')
            r.rod(-4.918,z-.13,.8,-4.993,z+.074,.801,.005,'415456')
    r.block(-5.945,-.43,.525,.885,12.159,1.05)
    # A second cluster at the glazed end, shown only in the distance.
    for z in (-8.35,-10.24):
        table(r,-4.64,z)
        chair(r,-3.825,z+.04)


def bar(r):
    b=r.box
    # Millwork and stone return. Both outside edges are backlit.
    for x,z,w,d,side in [(1.83,-.85,1,8.78,True),(3.853,4.063,5.046,1.046,False)]:
        b(x,z,.501,w,d,1.002,'@c38e56',True)
        b(x,z,.092,w+.026,d+.024,.18,'^ae9d83')
        b(x,z,.943,w+.055,d+.032,.058,WARM)
        b(x,z,1.014,w+.16,d,.088,'eae4da')
        b(x,z,1.073,w+.16,d,.037,'f8f3eb')
        if side:
            b(1.251,z,.939,.09,d,.025,'!fff2bf')
        else:
            b(x,4.746,1.032,w+.16,.321,.12,'f3eee5')
            b(x,4.693,.956,w,.199,.025,'!fff2bf')
        length=d if side else w
        n=7 if side else 4
        def trim(u,y,l,h):
            if side:b(1.3,z+u,y,.061,l,h,'@e9b979')
            else:b(x+u,4.613,y,l,.061,h,'@eaba79')
        for j in range(n):
            u=length*((j+.5)/n-.5)
            for s in (-1,1):
                trim(u,.563+s*.23,length/n-.16,.029)
                trim(u+s*(.5*length/n-.08),.56,.029,.46)
            # Fine warm grey inclusions in the stone edge.
            q=.035*cos(32*j)
            if side:r.rod(1.247,z+u,1.091,1.247,z+u+.078+q,.972,.004,'b7b0a6',5)
            else:r.rod(x+u,4.91,1.091,x+u-.103+q,4.91,.972,.004,'c1bcb4',5)
    # IMG_4434, centre and right stools. The raised rail is on the back
    # only. Separate bronze tie rod beneath the seat, and a low footrest.
    # Crow Works S-Café for Starbucks Columbus is a lead, no PSU SKU known.
    for x,z in ((2.28,5.163),(3.33,5.06),(4.329,5.169),(5.436,5.079)):
        b(x,z-.018,.647,.49,.442,.034,'@cb9c67')
        b(x,z-.018,.623,.481,.432,.021,'@95693e')
        for s in (-1,1):
            for t in (-1,1):
                h=.761 if t>0 else .611
                b(x+s*.226,z+t*.219,.014+h/2,.038,.038,h,'@b6834c')
                drum(r,x+s*.226,z+t*.219,.002,.012,.016,'423024',8)
            b(x+.226*s,z,.192,.034,.406,.041,'@b58150')
            b(x,z+.219*s,.13 if s>0 else .242,.418,.035,.043,'@b8834c')
        b(x,z+.219,.746,.422,.037,.057,OAK)
        r.rod(x-.212,z+.219,.543,x+.212,z+.219,.543,.008,'^644120')
        r.block(x,z,.387,.49,.476,.774)
    # Vary the edge veins so a marble joint does not repeat every panel.
    for x,z in [(1.55,4.61),(3.39,4.01),(4.22,4.645),(5.83,4.03)]:
        for j in range(7):
            def p(i):return x+i*.051,z+i*.031+.013*sin(i*2.+x),1.0927
            r.rod(*p(j),*p(j+1),.0024,'c7beb0',5)
    b(4.91,4.503,1.095,.311,.386,.005,'e8dfc5')
    r.d['boxes'][-1].append(.15)
    for i in range(6):
        b(4.935-i*.007,4.622-.046*i,1.098,.212,.006,.002,'857863')
        r.d['boxes'][-1].append(.15)
    cup(r,2.292,4.568,1.092)
    for i in range(9):
        z=-5.60+i*.976
        b(.058,z,.016,.11,.106,.032,'^988567')
        b(.058,z,.493,.048,.054,.98,'^b3996a')
    b(.058,-1.696,.966,.073,7.88,.061,'^d2c7a7',True)
    b(.058,-1.696,.206,.039,7.85,.049,'^988160')
    r.block(.058,-1.696,.5,.075,7.88,1.)
    # POS station, cup caddies, pumps and espresso machines.
    for z in (-4.98,-4.16,2.98):
        b(1.676,z,1.122,.315,.307,.054,BLACK)
        b(1.67,z,1.246,.081,.111,.237,BLACK)
        b(1.688,z,1.396,.092,.434,.243,'303431')
        b(1.74,z,1.4,.014,.394,.21,'557885')
        b(1.633,z,1.399,.021,.09,.07,'8d908d')
    for z in (-2.96,-.86):
        b(1.884,z,1.18,.663,.888,.178,'363932')
        b(1.762,z,1.415,.391,.854,.409,'^7c7770')
        b(1.865,z,1.562,.514,.919,.178,'^a9a9a6')
        b(1.579,z,1.427,.124,.712,.234,'@a97847')
        b(1.59,z,1.611,.132,.926,.057,BLACK)
        for s in (-1,1):
            t=z+.217*s
            drum(r,1.85,t,1.653,.165,.146,'4d3830')
            drum(r,1.85,t,1.809,.039,.152,BLACK)
            drum(r,2.053,t,1.439,.053,.059,'292923')
            r.rod(2.076,t,1.478,2.255,t,1.444,.021,'161b1c')
            b(2.09,t,1.266,.22,.25,.011,STEEL)
    for z in (1.96,-1.929,-3.69):
        for i in range(3):
            t=z+i*.135
            drum(r,1.805,t,1.093,.271,.051,('783321','be6733','a06a34')[i])
            drum(r,1.805,t,1.132,.125,.052,'f6e1b6')
            drum(r,1.805,t,1.364,.061,.017,'fdf4dd')
            b(1.832,t,1.429,.076,.012,.015,'fdf1d7')
    for j in range(4):
        x=1.574+.119*j
        for i in range(8+j):
            drum(r,x,1.47,1.092+.017*i,.021,.047,'fdf6e7' if i%2 else 'e2dac6')
    for x in (4.92,5.162):
        drum(r,x,3.812,1.092,.32,.094,STEEL)
        drum(r,x,3.812,1.407,.03,.092,'292925')
        b(x-.024,3.812,1.449,.109,.039,.054,BLACK)
    # Marble back splash and a framed service door in a woven tile wall.
    b(6.327,-.936,1.553,.17,11.024,3.1,'c4b5a0',True)
    for i in range(52):
        z=-6.31+.209*i
        for j in range(16):
            y=.938+.134*j
            r.rod(6.237,z-.1045,y,6.237,z+.1045,y+.134*(-1)**i,.005,'ab9780',5)
    b(6.21,1.678,1.167,.066,1.16,2.334,STEEL)
    b(6.16,1.678,1.129,.05,1.062,2.258,'e9decd')
    b(6.12,1.52,1.541,.031,.192,.668,BLACK)
    b(6.101,1.52,1.541,.013,.142,.602,'769194')
    b(6.112,2.049,.96,.039,.129,.362,STEEL)
    b(5.87,-2.75,.47,.664,7.16,.94,'^847e76')
    b(5.844,-2.75,.965,.782,7.31,.058,'e7e2d8')
    for i in range(12):
        z=-6.03+i*.60
        b(5.52,z,.481,.043,.58,.788,'^96948f')
        b(5.484,z,.807,.041,.23,.029,'^4a4545')
        if i in (3,5,8,10):
            for j in range(3):
                for level in range(5):
                    drum(r,5.763,z-.15+j*.141,1.+level*.034,.035,.055,'f4efd9' if level%2 else 'e2d8ba',9)
        elif i%2==1 or i==4:
            b(5.842,z,1.143,.43,.535,.301,BLACK)
            b(5.832,z,1.29,.416,.496,.089,STEEL)
            drum(r,5.8,z,1.333,.285,.161,'^8e8982')
            drum(r,5.8,z,1.616,.037,.17,BLACK)
            b(5.615,z,1.461,.101,.052,.046,BLACK)
            b(5.609,z,1.422,.026,.04,.059,STEEL)
            b(5.67,z,1.308,.102,.229,.046,'43493d')
            b(5.745,z+.184,1.474,.037,.046,.21,BLACK)
            b(5.765,z+.15,1.572,.07,.072,.028,BLACK)
        else:
            b(5.805,z,1.115,.322,.432,.239,'^635f57')
            for s in (-1,1):
                drum(r,5.834,z+.101*s,1.233,.18,.08,'58362c',9)
                drum(r,5.834,z+.101*s,1.412,.023,.083,BLACK,10)
    for i,(title,names) in enumerate([
        ('BREWED',('Pike Place','Dark Roast','Cold Brew')),
        ('ESPRESSO',('Americano','Cappuccino','Caffè Latte')),
        ('TEA',('Chai','Matcha','Earl Grey')),
        ('ICED',('Iced Coffee','Iced Latte','Iced Tea')),
        ('SEASONAL',('Caramel','Vanilla','Mocha'))]):
        z=-5.738+i*1.03
        fg,bg=('34342d','ede6d5') if i<2 else ('f7ebd8','293029')
        b(6.115,z,2.347,.171,.99,.946,BLACK)
        b(6.015,z,2.347,.035,.943,.881,bg)
        r.sign(5.99,z,2.611,.863,.13,title,fg,bg,-pi/2)
        for j,name in enumerate(names):
            r.sign(5.99,z,2.412-j*.155,.81,.102,name,fg,bg,-pi/2)
            b(5.989,z,2.344-j*.155,.006,.791,.005,fg)
    b(6.132,3.41,1.182,.163,2.21,.229,'f8f3ed')


def service(r):
    # Glass bakery cabinet perpendicular to the long bar, with chilled drinks below.
    b=r.box
    b(2.489,-5.713,.392,2.312,.929,.784,BLACK,True)
    b(2.47,-5.731,.811,2.33,.952,.064,'ece1d3')
    b(1.333,-5.753,.481,.044,.782,.474,'4d5553')
    b(2.49,-6.192,.466,2.19,.06,.504,'3f4846')
    b(2.49,-6.225,.719,2.18,.045,.024,WHITE)
    for j in range(2):
        y=.228+.246*j
        b(2.49,-6.273,y,2.205,.169,.028,'^908c81')
        b(2.49,-6.349,y+.018,2.205,.019,.041,BLACK)
        r.rod(1.4,-6.348,y+.081,3.58,-6.348,y+.081,.009,STEEL)
        for i in range(15):
            x=1.565+.131*i
            bottle(r,x,-6.286,y+.014,i//3+j)
    r.block(2.49,-6.281,.344,2.21,.165,.687)
    for y in (.854,1.074,1.299):
        b(2.49,-5.705,y,2.176,.732,.028,'e3dac8')
        b(2.49,-6.073,y,2.18,.016,.023,WARM)
        for j in range(4):
            x=1.696+.526*j
            b(x,-5.72,y+.025,.484,.512,.026,'faf3df')
            for k in range(4):
                t=x+.213*((k%2)-.5)
                z=-5.83+.211*(k//2)
                c=('c38146','b35e2b','a6653b','d99e59')[j]
                if j==0:
                    for u in range(5):
                        drum(r,t,z,y+.037+.011*u,.013,.081-.004*u,c if u<4 else 'd58b4e',10)
                    for u in range(4):
                        drum(r,t+.041*sin(1.57*u),z+.043*cos(1.57*u),y+.092,.007,.009,'683525',6)
                elif j==1:
                    for u in range(5):
                        drum(r,t+.029*(u-2),z+.006*(u-2)**2,y+.037,.085-.012*abs(u-2),.042,'c28844' if u%2 else 'eaae63',7)
                elif j==2:
                    b(t,z,y+.072,.151,.161,.07,'75432e')
                    b(t,z,y+.111,.152,.16,.012,'c69869')
                else:
                    drum(r,t,z,y+.037,.058,.058,'ac7447',10)
                    drum(r,t,z,y+.09,.028,.076,'623b23',10)
                    drum(r,t,z,y+.118,.016,.059,'8b4c28',10)
            b(x,-6.049,y+.058,.134,.029,.087,'47403a')
            b(x,-6.066,y+.064,.089,.006,.012,'f2e5cf')
    for s in (-1,1):
        b(2.49+1.13*s,-5.701,1.169,.019,.879,.74,'%b4e6ee')
        b(2.49+1.13*s,-6.134,1.169,.021,.021,.74,STEEL)
    b(2.49,-6.134,1.169,2.24,.014,.74,'%c5e8eb')
    b(2.49,-5.699,1.549,2.29,.89,.018,'%b2e3e5')
    b(2.49,-6.141,1.548,2.29,.016,.018,'628481')


def bottle(r,x,z,y,i):
    c=('a73823','e29837','723735','aecc8c','e5d2a8','314546')[i%6]
    drum(r,x,z,y,.183,.041,c,8)
    drum(r,x,z,y+.033,.086,.043,'eee9de',8)
    drum(r,x,z,y+.183,.033,.021,BLACK,8)


def retail(r):
    b=r.box
    b(5.81,-8.994,1.527,1.15,5.16,3.055,BLACK,True)
    for i in range(3):
        b(5.187,-11.532+2.557*i,1.519,.345,.155,3.038,'232220')
    # Multipane chiller with edge lights and packaged food.
    b(5.18,-7.729,1.294,.116,2.327,1.624,'637275')
    for j in range(5):
        y=.518+.308*j
        b(4.917,-7.729,y,.519,2.36,.045,STEEL)
        b(4.779,-7.729,y+.269,.044,2.295,.029,WHITE)
        for i in range(10):
            z=-8.75+.222*i
            if j in (0,3):bottle(r,4.899,z,y+.024,i+j)
            else:
                b(4.905,z,y+.105,.222,.194,.161,('ad8e60','79986e','bea97b')[i%3])
                b(4.786,z,y+.115,.021,.098,.124,'f3e8cd')
            b(4.641,z,y,.019,.108,.03,'f8ede3')
    for j in range(2):
        b(4.59,-8.313+j*1.173,1.282,.017,1.154,1.569,'%b7ccce')
    b(4.569,-7.73,1.294,.051,.058,1.624,'393834')
    b(4.915,-7.73,.244,.642,2.38,.488,BLACK)
    b(4.915,-7.73,2.471,.642,2.38,.79,BLACK)
    r.block(4.915,-7.73,1.33,.721,2.38,2.66)
    # Brass standards, oak cupboards and four courses of cups and bags.
    for i in range(4):
        z=-11.146+.594*i
        b(4.998,z,.395,.541,.584,.476,'@9d683d')
    for z in (-11.405,-10.215,-9.06):
        b(4.737,z,1.618,.029,.029,2.163,'^ac8956')
    for j in range(4):
        y=.664+.443*j
        b(5.002,-10.225,y,.574,2.325,.039,OAK)
        for i in range(11):
            z=-11.236+.2*i
            c=(('383432','ddd7c8','343133'),('ffae30','e45675','efdbb9'),
               ('dbcebc','efe5d4','f9eedf'),('523528','333832','aea195'))[j][i%3]
            if j==2:
                b(4.928,z,y+.148,.158,.155,.255,c)
                b(4.841,z,y+.139,.018,.105,.123,'b19266')
            else:
                drum(r,4.928,z,y+.021,.178+.035*j,.065,c,9)
                drum(r,4.928,z,y+.2+.035*j,.019,.069,BLACK,9)
    r.block(4.988,-10.225,1.14,.55,2.38,2.28)
    b(4.308,-10.233,3.061,.063,2.47,.104,'e4e0d8')
    for j in range(7):
        z=-11.268+.34*j
        r.rod(4.31,z,3.012,4.37,z,2.873,.065,'e6e3dc')
        r.rod(4.37,z,2.874,4.38,z,2.858,.049,WHITE)
    # Two wire-frame snack bins at the junction with the chiller.
    for z,h in ((-9.02,.71),(-8.55,.615)):
        x=4.178
        for s in (-1,1):
            for t in (-1,1):
                r.rod(x+s*.125,z+t*.125,.008,x+s*.125,z+t*.125,h-.093,.013,BLACK,8)
            b(x+s*.125,z,.022,.022,.275,.023,BLACK)
        drum(r,x,z,h-.247,.21,.173,'@a58158',14)
        for i in range(8):
            drum(r,x,z,h-.232+i*.027,.012,.177+i*.002,'@684d32',14)
        drum(r,x,z,h-.031,.029,.204,BLACK,16)
        for j in range(9):
            b(x+.111*cos(.698*j),z+.111*sin(.698*j),h,.066,.071,.091,'e0cfad' if j%2 else '446052')
            r.d['boxes'][-1].append(j*.698)
        r.block(x,z,h/2,.395,.395,h)


def make():
    r=Room('Paterno · Library café',(-6.22,6.22,-11.245,8.85))
    r.spawn('paterno',.792,8.191,-1.598,-.055)
    shell(r)
    relief(r)
    seating(r)
    bar(r)
    service(r)
    retail(r)
    r.spawn('cafeBar',3.248,7.928,-1.431,-.107)
    r.spawn('cafeMural',-2.95,6.61,-2.016,-.079)
    r.spawn('cafeShelves',-2.94,-10.326,.737,-.066)
    r.spawn('cafePastry',.94,-7.84,.96,-.167)
    r.spawn('cafeTables',-2.225,-2.4,2.86,-.061)
    r.d['labels']={'paterno':'Library café','cafeBar':'Coffee bar','cafeMural':'Mural',
                   'cafeShelves':'Retail','cafePastry':'Bakery','cafeTables':'Banquette'}
    r.d['lenses']={'paterno':72,'cafeBar':64,'cafeShelves':71,'cafeTables':69}
    r.d['testWalk']=[[x,z,0] for x,z in [(.792,8.191),(-.42,6.95),(-.42,-8.62),
        (.735,-8.62),(.735,2.99),(-.42,2.99),(-.42,6.89),(-2.83,6.89),
        (-2.83,-8.02),(-.42,-8.02),(-.42,6.72),(0,7.96)]]
    return r.d
