"""Grand stair hall, wall finish and gallery.
Use the frontal Penn State view together with the opposite entrance in the
Fraser panorama. Wall objects and individual canvas subjects are studies.
Ames/SF03 shows the window arcade, SF04 the inner trim on the arched doors.
No photo is used as a surface map.
"""
from math import pi,cos,sin,sqrt
import foyer_art as art
from foyer_mesh import colors
H=4.32
def framer(g,center,side=0):
    # Local u = right along a wall, t = relief into the room.
    x,z=center
    def pt(u,t,y):
        return (x+u,z-t,y) if not side else (x-side*t,z+u*side,y)
    def bar(u,t,y,width,depth,height,finish):
        g.box(*pt(u,t,y),width,depth,height,finish,pi/2 if side else 0)
    return pt,bar

def portrait(g,center,side,i):
    pt,B=framer(g,center,side)
    y=1.774;w=.892;h=w*4/3
    g.group('Portraits | gilded frames')
    B(0,.042,y,w+.219,.058,h+.219,'332315')
    for o,t,d,b,m in [(0,.085,.064,.016,'edc375'),(.014,.111,.021,.018,'966330'),(.047,.091,.064,.055,'ae7937'),(.083,.095,.05,.02,'805027'),(.092,.125,.052,.016,'e6ba71'),(.106,.101,.039,.008,'946631')]:
        for s in [-1,1]:
            B(s*(w/2+o),t,y,b,d,h+2*o+b,m)
            B(0,t,y+s*(h/2+o),w+2*o,d,b,m)
    # Gilt leaves and corner fans on the broad ogee.
    for ix,half in enumerate([w/2,h/2]):
        n=17 if ix==0 else 23
        for sign in [-1,1]:
            def pos(u,q,alt):
                v=sign*((h/2 if ix==0 else w/2)+.05+q)
                return pt(u if ix==0 else v,.124+alt,y+(v if ix==0 else u))
            for j in range(n):
                a=(j+.5)*2*half/n-half
                tip=pos(a+.014,.018,0)
                leaf=[pos(a-.023,-.021,0),pos(a-.018,.006,0),tip,pos(a+.009,-.011,0)]
                mid=pos(a,.002,.016)
                for k in range(4):g.face([leaf[k-1],mid,leaf[k]],'e2ad59' if k<2 else 'c69244')
    B(0,.138,y-h/2-.055,.214,.023,.058,'bb8a45')
    B(0,.151,y-h/2-.055,.185,.004,.039,'dfb975')
    j=i%4
    g.face([pt(u*w,.077,y+v*h) for u,v in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]],
            'portraits',[(j/4+.002,.001),((j+1)/4-.002,.001),((j+1)/4-.002,.999),(j/4+.002,.999)])

def arch(g,s):
    # Side passage. A deeply splayed painted frame and etched glass leaves.
    p,B=framer(g,(s*7.662,0),s)
    g.group(('West' if s<0 else 'East')+' | arched vestibule')
    spring=2.401
    def ring(rad,ang,t):return p(rad*cos(ang),t,spring+rad*sin(ang))
    for i in range(40):
        a=i*pi/40;b=(i+1)*pi/40
        g.face([ring(1.407,a,0),ring(1.407,b,0),p(1.407*cos(b),0,4.01),p(1.407*cos(a),0,4.01)],'plaster')
        g.face([ring(1.407,a,0),ring(1.407,a,-.2),ring(1.407,b,-.2),ring(1.407,b,0)],'cream')
        for r,t,m in [(1.244,.053,'cream'),(1.278,.081,'trim'),(1.309,.087,'limestone'),(1.403,.081,'cream'),(1.434,.106,'trim'),(1.473,.055,'limestone')]:
            g.face([ring(r,a,-.025),ring(r,b,-.025),ring(r,b,t),ring(r,a,t)],m)
            g.face([ring(r,a,t),ring(r,b,t),ring(r+.034,a+(b-a),t),ring(r+.034,a,t)],m)
        g.face([ring(1.3,a,.067),ring(1.444,a,.067),ring(1.444,b,.067),ring(1.3,b,.067)],'cream')
        if i%2==1:
            for j in range(3):
                t=a+j*.017;g.rod(ring(1.333,t,.07),ring(1.392,t,.07),.008,'limestone',5)
    for k in [-1,1]:
        for x,w,d,m in [(1.34,.23,.2,'cream'),(1.239,.031,.231,'trim'),(1.456,.029,.252,'trim')]:
            B(k*x,.01,1.19,w,d,2.38,m)
        B(k*1.35,.02,2.38,.303,.284,.082,'trim')
        for j in range(18):
            for h in [0,.026,.052]:B(k*1.352,.119,.141+j*.119+h,.126,.021,.008,'limestone')
        # Fixed hinge plates and kick plates, leaves pivot away down the hall.
        for y in [.18,2.195]:B(k*1.197,-.066,y,.115,.093,.105,'brass')
    B(0,.093,3.802,.186,.241,.232,'trim')
    B(0,.201,3.794,.095,.067,.207,'limestone')
    # Fixed glazed transom in the reveal. Only the lower pair swings.
    # The section, radial bars and fittings are an interpretation.
    B(0,-.048,2.432,2.47,.104,.052,'oak')
    B(0,-.048,2.415,2.47,.113,.012,'brass')
    for k in (-1,1):
        B(k*1.192,-.045,1.209,.074,.087,2.405,'oak')
        B(k*1.205,-.044,1.207,.012,.098,2.411,'rim')
    for j in range(40):
        a,b=j*pi/40,(j+1)*pi/40
        g.face([ring(0,0,-.048),ring(1.215,a,-.048),ring(1.215,b,-.048)],'crystal')
        for rad,t,m in [(1.218,.031,'oak'),(1.194,.008,'brass')]:
            g.rod(ring(rad,a,-.049),ring(rad,b,-.049),t,m,9)
        if j in (8,16,24,32):
            g.rod(ring(.091,a,-.048),ring(1.205,a,-.048),.014,'rim',8)
        g.rod(ring(.168,a,-.048),ring(.168,b,-.048),.012,'brass',7)
    for k in (-1,1):
        g.group(('West' if s<0 else 'East')+' | open glass doors')
        xx=s*8.279;zz=k*1.227
        g.box(xx,zz,.098,1.138,.038,.154,'brass')
        g.box(xx,zz,2.372,1.138,.041,.036,'brass')
        g.face([(xx+s*u,zz,y) for u,y in [(-.565,.174),(.565,.174),(.565,2.36),(-.565,2.36)]],'crystal')
        for edge in (-1,1):g.box(xx+s*edge*.563,zz,1.268,.014,.022,2.205,'rim')
        for y in [1.02,1.515]:
            g.rod((xx+s*.467,zz-.082*k,y),(xx+s*.467,zz+.082*k,y),.017,'brass',10)
            g.rod((xx+s*.467,zz-.017*k,y),(xx+s*.467,zz+.017*k,y),.035,'brass',12)
        for f in (-1,1):
            g.rod((xx+s*.467,zz+.082*f,.955),(xx+s*.467,zz+.082*f,1.58),.019,'brass',12)

def south(g):
    p,B=framer(g,(0,7.794))
    g.group('Entrance | pilasters and transom')
    for k in [-1,1]:
        for u in [1.144,1.265]:
            B(u*k,.155,1.439,.071,.147,2.878,'cream')
            B(u*k,.233,1.44,.035,.02,2.872,'trim')
        for y,w,d,h,m in [(.122,.494,.291,.22,'shadow'),(.273,.48,.312,.082,'limestone'),(2.81,.39,.29,.125,'trim'),(2.926,.472,.3,.101,'limestone'),(3.012,.535,.32,.08,'cream')]:
            B(k*1.204,.115,y,w,d,h,m)
        for y,w,h in [(1.785,.503,.55),(1.223,.333,.11)]:
            B(k*1.712,.142,y,w,.045,h,'493222')
            B(k*1.712,.17,y,w-.05,.011,h-.051,'342821')
        B(k*1.748,.152,.932,.72,.095,.062,'limestone')
        B(k*1.748,.166,.982,.72,.109,.043,'trim')
        for a in [6.23]:
            B(k*a,.21,.361,1.60,.078,.400,'bdaf92')
            for i in range(26):
                B(k*a+(i-12.5)*.057,.258,.363,.029,.028,.349,'cream')
        for y,d,h,m in [(.077,.074,.154,'dark'),(.175,.081,.043,'oak'),(.222,.076,.047,'limestone'),(.931,.088,.049,'cream'),(.970,.096,.036,'trim')]:
            B(k*5.89,.144,y,3.464,d,h,m)
            B(k*1.76,.144,y,.695,d,h,m)
        for i in range(3):
            B(k*(4.371+i*.76),.149,.55,.052,.066,.658,'cream')
    for y,w,d,h,m in [(3.05,2.94,.3,.114,'cream'),(3.155,3.04,.327,.086,'limestone'),(3.237,3.17,.386,.078,'trim'),(3.298,3.21,.427,.044,'rim')]:
        B(0,.121,y,w,d,h,m)
    B(0,.034,2.788,1.952,.008,.29,'crystal')
    for i in range(7):B((i-3)*.32,.102,2.793,.04,.08,.302,'cream')
    for s in [-1,1]:
        # Paired divided-light leaves. Animated on the hinge axes.
        g.group('InnerL' if s<0 else 'InnerR')
        B(s*.477,0,1.437,.736,.021,2.162,'crystal')
        for x,w in [(.069,.112),(.477,.034),(.903,.115)]:B(s*x,0,1.323,w,.095,2.602,'cream')
        for y,h in [(.159,.281),(.335,.064),(.822,.039),(1.266,.069),(1.687,.043),(2.139,.043),(2.552,.144)]:
            B(s*.477,0,y,.853,.093,h,'cream')
        B(s*.471,.052,.111,.876,.016,.172,'brass')
        for t in [-1,1]:
            B(s*.091,t*.055,1.24,.099,.015,.41,'a07032')
            for y in [1.088,1.382]:B(s*.094,t*.094,y,.038,.092,.047,'brass')
            g.rod(p(s*.094,t*.13,1.06),p(s*.094,t*.13,1.42),.021,'brass',9)
        for d in [-1,1]:
            g.group('Entrance | side jambs')
            B(s*3.13+d*.833,.154,1.32,.115,.115,2.64,'cream')
        # Continue the plaster to the jambs. Leave the entire opening clear.
        B(s*2.218,0,1.316,.176,.222,2.646,'plaster')
        B(s*4.056,0,1.316,.191,.222,2.646,'plaster')
        B(s*3.13,.165,2.677,1.856,.16,.122,'cream')
        B(s*3.13,.172,2.779,1.948,.209,.082,'trim')
        portrait(g,(s*5.12,7.697),0,int(s>0))
    g.group('Entrance | center lantern')
    art.pendant(g,0,6.154,3.942,1.04)

def vaults(g):
    # Cross vaults over the public gallery. Intrados follows the shallower
    # opening where the transverse and longitudinal arches meet.
    g.group('Gallery | groin vaults')
    def patch(axis,ctr,start,end,half,rise,base,across):
        def pos(f,j):
            u=2*f-1
            a=ctr+half*u; b=start+(end-start)*j
            h=base+rise*sqrt(max(0,1-u*u))
            if across:
                h=max(h,base+rise*.855*sqrt(max(0,1-(2*j-1)**2)))
            return (a,b,h) if axis else (b,a,h)
        n=16
        for j in range(n):
            for k in range(n):
                g.face([pos(u/n,v/n) for u,v in [(j,k),(j+1,k),(j+1,k+1),(j,k+1)]],'plaster')
    for s in [-1,1]:
        for lo,hi in [(-7.67,-4.52),(-4.52,-1.735),(-1.735,1.735),(1.735,4.52)]:
            patch(True,6.105*s,lo,hi,1.65,1.271,8.188,True)
    for a,b in [(-7.742,-4.52),(-4.52,-1.735),(-1.735,1.735),(1.735,4.52),(4.52,7.742)]:
        patch(False,7.46,a,b,2.986,1.224,8.187,True)
        g.group('Gallery | wall brackets')
        for k in [-1,1]:
            x=(a+b)*.5+k*(b-a)*.397
            for j in range(6):
                g.box(x+.045*(j-2.5),10.161,8.058,.032,.189,.291,'limestone')
            for y,d,h in [(7.866,.171,.105),(8.259,.346,.069),(8.325,.38,.05)]:
                g.box(x,10.169,y,d,.235,h,'cream')
        g.group('Gallery | groin vaults')
    for a in [-4.48,0,4.48]:
        g.group('Gallery | lanterns')
        art.pendant(g,a,7.495,9.442,1.165)
    for s in [-1,1]:
        for a in [4.38]:
            art.pendant(g,6.025*s,a,9.47,1.237)
        if s<0:continue  # The horse panel uses the actual vault profile.
        # Shallow engaged cove against the terminal mural bays.
        for k in range(12):
            a=pi*k/12;b=pi*(k+1)/12
            g.rod((7.543*s,5.506+2.147*cos(a),7.791+sin(a)*.871),(7.543*s,5.506+2.147*cos(b),7.791+sin(b)*.871),.044,'cream',8)

def finish(g):
    colors.update(crystal='b0cfdb',portraits='ffffff',rug='9c855e',border='726454')
    for s in [-1,1]:
        arch(g,s)
        # Seat the frame backs in plaster. The hidden bay behind the
        # north return is an enclosed stair support, not a display wall.
        for j,z in enumerate([-2.36,2.427,6.254],1):
            portrait(g,(s*7.675,z),s,(j+int(s>0)*2)%4)
        # Display edging, room panels and dark plinths in the lower arcade.
        g.group('Stair hall | side trim')
        p,B=framer(g,(s*7.646,0),s)
        for a in [-1,1]:
            from foyer_cross import CENTRES
            if (s,s*a) not in CENTRES:
                B(4.552*a,.034,.082,6.297,.154,.164,'332921')
            B(4.552*a,.036,3.796,6.297,.172,.13,'cream')
            B(4.552*a,.046,3.697,6.297,.116,.045,'trim')
        # The return doors and their wall openings are built by foyer_rear.fit.
    south(g)
    vaults(g)
    # Bordered carpet on the upper floor only.
    g.group('Gallery | two-tone carpet')
    g.box(0,7.439,4.325,15.355,5.912,.014,'border')
    g.box(0,7.4,4.334,13.934,3.228,.009,'rug')
    for s in [-1,1]:
        # One continuous carpet cut around the stair, kept clear of
        # the transverse rug's identical top surface at the corners.
        g.box(6.044*s,-.02425,4.325,3.152,9.0145,.014,'border')
        g.box(7.6645*s,0,4.322,.089,2.794,.008,'border')
        g.box(6.235*s,-6.08,4.325,2.77,3.097,.014,'border')
        g.box(6.116*s,.8795,4.334,1.702,9.813,.009,'rug')
