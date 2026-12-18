"""Erickson Food Science, public arcade and forecourt. Metres.
Survey wall 566/660, path 1484, bed 2254, facade 819. See Exterior.md.
The shop datum is 14 cm above the old smoothed sidewalk. The mesh under
the two risers and the foot solver both read the same height samples.
"""
from math import pi,cos,sin,atan2,hypot
from random import Random
from creamery_shell import Frame,link,cylinder,glazing
from creamery_front import post,checks,high_bay,pier,SILVER,DARK,STEEL,WHITE,IVORY,PANE
from creamery_furniture import basket,dining,recycle

LIME=':dcccb0'
BRICK='*9e513a'
PAVING=';c7bdad'
TRIM='^63757b'
GLASS='=476479'
RIM='^818c91'
AL='^b4b6b3'
TERRACE='?af6048'
WALL=':bcae95'
LAMP='!fff2cd'
FRAME='^87969c'
BLK='^262730'
def face(r,seq,col):r.d['faces'].append([seq,col])

def forecourt(r):
    # DEM sampled at the outside edges, using the height of the paved walk.
    edges=[-.44,-.452,-.444,-.389,-.317,-.245,-.248,-.263,-.278,-.259,-.222,-.186,-.154,-.130,-.106,-.056,-.083,-.102,-.121,-.086,-.046,-.003,.014,.020,.024,.044,.078]
    U=sorted(list(range(-12,41,2))+[-3.055,-2.8,2.8,3.055,5.94,25.29,27.5,29.88,30.23,34.87,37.54])
    V=[-9,-7.5,-6.43,-5.397,-5.393,-5.028,-5.024,-4.69,-2.69,-1.88,0,2.28,2.37,6.32,7,10.5,11.78,13.54,15]
    def f(u,v):
        i=min(25,int((u+12)//2))
        a=edges[i]+(edges[i+1]-edges[i])*((u+12)/2-i)
        left=max(0,(-u-6)/6)
        right=max(0,min(1,(u-24)/5.88))
        if v<-5.396:
            h=-.256-.048*left
            h=h*(1-right)+.008*right
            h+=(a-h)*max(0,(-v-6.43)/2.57)
        elif v<-5.027:h=-.128*(1-right)-.17*left
        else:h=-.17*left
        if v>=-5.396 and (u<-3.055 or u>3.055) and v<-4.69:
            h=-.17*left
        if v>11.78:h+=.11*(v-11.78)/3.22
        h+=max(0,(u-37.54)/2.46)*(.15-.04*max(0,v-10)/5)*min(1,(v+9)/4)*min(1,(15-v)/3)
        return round(h,4)
    from ground import grade_grid
    U,V,data=grade_grid(r,U,V,f)
    r.d['grade']=[U,V,data]
    for j,(c,e) in enumerate(zip(V,V[1:])):
        for i,(a,b) in enumerate(zip(U,U[1:])):
            x,z=(a+b)/2,(c+e)/2
            if z>0 and abs(x)<2.8 or z>2.28 and x<25.29:continue
            if z>11.78 and x<27.5:continue
            if z>=15 and x<29.2:continue
            if z<0 and x>=40:continue
            col=PAVING
            if x>=30.23 and x<47.21 and z>=-.36 and z<23.24:col=TERRACE
            if x>=30.23 and z>0 and (z>=6.32 and z<=6.61 or z>=14 and z<=14.31 or z>=17.25 and z<=17.6 or z>=22.8):col=PAVING
            if x<0 and z>2.18:continue
            if x<-12 and z>-6.43 and z<-2.69:col='64753e'
            face(r,[[a,c,data[j][i]],[a,e,data[j+1][i]],[b,e,data[j+1][i+1]],[b,c,data[j][i+1]]],col)
    for y,z in [(0,-5.026),(-.128,-5.395)]:
        r.box(0,z+.041,y-.061,6.114,.087,.128,'c5b5a2')
        r.box(0,z+.018,y-.005,6.114,.057,.021,'e4d9c7')
        r.box(0,z+.005,y-.027,6.114,.014,.009,'947f69')
    for x in (-.916,.916):
        r.box(x,-.665,.006,1.734,1.144,.012,'~343a44')
        for j in range(15):r.box(x,-.15-.073*j,.0128,1.689,.008,.002,'~474d52')
    for x in (-2.942,0,2.942):
        # One continuous rail with low, returned ends. Arms extend past each riser.
        for z,h in [(-5.67,-.256),(-4.75,0)]:
            post(r,x,z,h,h+.886,.021,AL,10)
            post(r,x,z,h,h+.024,.071,STEEL)
            post(r,x,z,h+.784,h+.831,.027,DARK)
        pts=[]
        for n in range(10):
            t=-pi/2+n*pi/9
            pts.append((x,-5.765-.213*cos(t),.674+.213*sin(t)-.256))
        pts.extend([(x,-5.598,.631),(x,-4.81,.887)])
        for n in range(10):
            t=pi/2-n*pi/9
            pts.append((x,-4.66+.213*cos(t),.674+.213*sin(t)))
        for a,b in zip(pts,pts[1:]):
            r.rod(*a,*b,.0215,AL,10)
        for k in range(11):
            v=-5.818+.124*k
            h=.653+.256*max(0,min(1,(v+5.598)/.788))
            r.block(x,v,h/2-.13,.063,.125,h+.26)
    # A folded newspaper box with a top slot and framed front panel.
    r.box(-3.525,1.549,.502,.481,.427,1.004,'1e3d71',True)
    r.box(-3.525,1.533,1.002,.506,.455,.062,'285a94')
    r.box(-3.525,1.32,.592,.405,.022,.49,'142638')
    r.box(-3.525,1.302,.605,.302,.018,.383,'e4d7bd')
    r.box(-3.525,1.289,.689,.257,.009,.126,'6f7e88')
    r.box(-3.525,1.29,.516,.257,.008,.051,'a6a094')
    r.box(-3.525,1.303,.206,.326,.019,.068,'bdc9c9')
    r.sign(-2.298,-.112,1.682,.426,.094,'STORE HOURS',WHITE,'243e4b',pi)

def bed(r,pts,top,soil=True):
    # Low blockwork with broad overhanging coping and visible joints.
    for i,(a,b) in enumerate(zip(pts,pts[1:]+pts[:1])):
        L=hypot(a[0]-b[0],a[1]-b[1])
        n=max(1,round(L/.91))
        link(r,a,b,(top-.54)/2,top+.465,.21,WALL)
        r.d['guards'].append([*a,*b,-.54,top])
        for j in range(n):
            def pt(t):return [p+(q-p)*t/n for p,q in zip(a,b)]
            u,v=pt(j+.009),pt(j+.991)
            link(r,u,v,top-.038,.076,.278,('ddcdb6','cfc2ad','d7cab3')[(i+j)%3])
            r.support(*pt(j+.5),top,abs(v[0]-u[0])+.22,abs(v[1]-u[1])+.22)
    # All interior strips are supplied below, leaving the sidewalk visible outside.

def grounds(r):
    bed(r,[(3.125,-4.82),(5.52,-4.80),(5.56,-3.91),(5.76,-3.41),(6.13,-3.01),(6.92,-2.79),(26.26,-2.83),(27.0,-3.21),(27.26,-3.67),(27.35,-4.17),(27.34,-6.26),(6.08,-6.3),(6.07,-5.32),(3.125,-5.30)],.257)
    bed(r,[(-3.135,-4.82),(-5.56,-4.83),(-5.65,-3.74),(-6.36,-2.95),(-9.76,-2.8),(-10.23,-5.86),(-6.08,-6.29),(-6.06,-5.35),(-3.135,-5.35)],.245)
    bed(r,[(30.32,2.47),(34.73,2.47),(34.73,6.19),(30.32,6.19)],.32)
    bed(r,[(30.02,-5.85),(37.92,-5.85),(37.92,-2.77),(31.27,-2.78),(30.52,-3.03),(30.02,-3.81)],.32)
    for a,b,c,d,h in ((3.15,6.10,-5.32,-4.81,.253),(-6.09,-3.145,-5.37,-4.81,.243),(6.23,27.105,-6.12,-3.39,.162),(6.9,26.24,-3.43,-2.79,.161),(-9.73,-6.29,-5.72,-3.34,.168),(30.35,34.68,2.48,6.18,.229),(30.36,37.71,-5.69,-3.37,.211)):
        r.box((a+b)/2,(c+d)/2,(h-.39)/2,b-a,d-c,h+.39,'d4c6b2' if b-a<3 else '65503c',True)
    rng=Random(819)
    for x,z,h,R in [(-8.01,-4.07,12,3.76),(8.23,-4,12.7,3.85),(16.67,-3.94,8.6,2.68),(25.24,-4.23,10,3.21),(32.9,4.29,11.4,3.69),(34.28,-4.37,11.3,3.65)]:
        tree(r,x,z,h,R,rng)
    for a,b,c,d,h,n in [(6.82,26.65,-5.67,-3.25,.16,82),(-9.32,-6.45,-5.13,-3.42,.16,14),(30.72,34.32,2.9,5.74,.23,23),(31.05,37.34,-5.35,-3.53,.21,29)]:
        for i in range(n):
            x,z=rng.uniform(a,b),rng.uniform(c,d)
            tall=rng.uniform(.18,.51)
            for j in range(4):
                t=j*pi/2+rng.random()*.6
                dx,dz=.18*cos(t),.18*sin(t)
                v=h+tall*rng.uniform(.59,1)
                face(r,[[x,z,h],[x+dx-dz*.78,z+dz+dx*.78,v],[x+dx*2.3,z+dz*2.3,v+.031],[x+dx+dz*.78,z+dz-dx*.78,v]],rng.choice(('435b23','69822d','718737','8c9a43')))
            if i%2:continue
            r.rod(x,z,h+.09,x+.04,z+.02,h+tall+.063,.009,'56692b',4)
            cylinder(r,x+.04,z+.02,h+tall+.06,.078 if a<30 else .123,.092,rng.choice(('e8d353','fcd249','fff4c1') if a<30 else ('eee3ca','e8edd0','f7f5e4')),6)

def tree(r,x,z,h,R,rng):
    # Replace only these six mapped trees. All main limbs converge on the trunk.
    wood='@695440'
    post(r,x,z,.048,h*.362,.154,wood,9)
    post(r,x,z,.1,.53,.188,wood,8)
    r.block(x,z,2.12,.325,.325,4.24)
    for i in range(9):
        t=i*2.399
        a=R*(.64 if i<6 else .29)
        dx,dz=cos(t)*a,sin(t)*a
        Y=h*(.564+.102*rng.random()+(.208 if i>=6 else 0))
        branch=[(x,z,h*(.23+i*.015)),(x+.285*dx,z+.285*dz,h*(.369+i*.017)),(x+.83*dx,z+.83*dz,Y-.83)]
        for j in range(2):r.rod(*branch[j],*branch[j+1],.089-.032*j,wood,6)
        for j in range(2):
            X=x+dx+rng.uniform(-.19,.19)*R
            Z=z+dz+rng.uniform(-.15,.15)*R
            if z<0:Z=min(-1.68,Z)
            H=Y+(.094 if j else -.071)*h
            radius=R*(.39+rng.random()*.16)
            a=(X,Z,H)
            r.rod(*branch[-1],*a,.034,wood,5)
            col=rng.choice(('$416c2a','$537b30','$5b7e31','$6d893a','$385d2b'))
            last=None
            for level,scale in [(-.942,.11),(-.56,.824),(.025,1.08),(.731,.811),(1.028,.057)]:
                row=[]
                for m in range(8):
                    ang=m*pi/4+t+.39*level
                    R1=radius*scale*rng.uniform(.814,1.135)
                    row.append((X+cos(ang)*R1,Z+sin(ang)*R1,H+radius*(level+rng.uniform(-.191,.176))))
                if last:
                    for m in range(8):face(r,[last[m-1],row[m-1],row[m],last[m]],col)
                last=row


def office(r,x,z,t,start,end,pairs):
    """Upper street elevations. a increases toward the viewer's left."""
    f=Frame(r,x,z,t)
    c=(start+end)/2
    w=end-start
    f.box(c,.227,11.26,w,.46,9.86,BRICK)
    f.box(c,.03,6.51,w,.35,.246,'*874534')
    for h in (6.842,7.142,15.368,15.631):
        f.box(c,-.032,h,w,.129,.052,'*864634')
    f.box(c,.01,16.086,w+.084,.665,.319,'c9b797')
    f.box(c,-.131,15.904,w+.081,.539,.066,'ad8e6f')
    f.box(c,-.11,16.24,w+.105,.779,.082,'e5d9c5')
    def window(u,y,W,H,tall):
        # Deep brick reveals, bronze edges, paired sash and sill drips.
        f.box(u,-.025,y,W+.162,.094,H+.223,'582e25')
        f.box(u,-.089,y,W+.045,.058,H+.077,'^50483d')
        f.box(u,-.124,y,W,.036,H,GLASS)
        for i in (-1,1):
            f.box(u+i*(W/2+.05),-.101,y,.083,.231,H+.127,'*894936')
            f.box(u+i*(W/2-.019),-.146,y,.041,.056,H,TRIM)
        if not tall:f.box(u,-.153,y,.046,.064,H,STEEL)
        if tall:
            f.box(u,-.15,y,W,.057,.789,'^a7b3b7')
            for s in (-1,1):
                f.box(u,-.149,y+1.445*s,W,.038,.047,STEEL)
        f.box(u,-.149,y+H/2-.41,W,.062,.057,FRAME)
        f.box(u,-.104,y-H/2-.067,W+.259,.283,.101,'d6bc97')
        f.box(u,-.061,y+H/2+.148,W+.195,.155,.186,'*874331')
    for u,tall in pairs:
        if tall:window(u,11.46,1.084,6.45,True)
        else:
            for y in (9.36,13.576):window(u,y,1.324,2.056,False)

def lamp(r,x,z):
    post(r,x,z,3.01,3.448,.017,STEEL)
    post(r,x,z,2.825,3.046,.078,'^85898a')
    post(r,x,z,2.815,2.827,.072,LAMP)
def facade(r):
    # Columns reach the pale blue soffit. The open final bay turns round
    # the glass corner, instead of carrying the wall across the seating.
    office(r,0,0,0,-37.45,27.565,[(v,v in (-33.2,-19.12,-16.92,-.87,1.34,16.72,18.96,25.65))for v in
        (-35.61,-33.2,-30.48,-27.64,-24.8,-21.96,-19.12,-16.92,-14.23,-11.53,-8.83,-6.13,-3.43,-.87,1.34,4.44,7.51,10.58,13.65,16.72,18.96,21.31,23.58,25.65)])
    office(r,27.565,0,-pi/2,0,11.92,[(1.568,True),(5.32,False),(8.34,False)])
    # The arcaded wing to the right, with a solid back at survey z=2.2.
    for a,b in [(-37.45,-29.165),(-29.165,-20.88),(-20.88,-12.56),(-12.56,-4.72)]:
        mid=(a+b)/2
        high_bay(r,a+.369,b-.369,5)
        r.box(mid,1.149,3.431,b-a,2.378,.698,'b5bcc1')
        r.box(mid,1.023,3.092,b-a,2.443,.085,'e4e0d6')
        r.box(a,.314,3.07,.746,.781,6.63,BRICK)
        r.box(a,.324,.349,.79,.799,1.081,LIME)
        r.box(a,.324,.922,.87,.865,.096,IVORY)
        r.block(a,.324,1.509,.79,.865,3.51)
        r.box(mid,2.094,1.331,b-a,.214,3.533,BRICK)
        r.box(mid,1.953,.258,b-a,.193,1.337,LIME)
        r.box(mid,1.941,.967,b-a,.253,.092,IVORY)
        for i in range(4):
            x=mid+(i-1.5)*(b-a-.58)/4
            r.box(x,1.953,2.027,1.475,.122,2.016,STEEL)
            r.box(x,1.856,1.674,1.379,.08,1.287,GLASS)
            r.box(x,1.821,2.391,1.42,.082,.058,DARK)
            cylinder(r,x,.896,3.041,.081,.024,LAMP)
        r.block(mid,2.015,1.367,b-a,.345,3.69)
    r.box(-37.53,1.099,8.089,.244,2.34,16.17,BRICK)
    from side import facade as west
    west(r)

def approach(r):
    forecourt(r)
    grounds(r)
    from ground import plaza
    plaza(r)


    from walk import approach as eastern_stairs
    eastern_stairs(r)

    pass
