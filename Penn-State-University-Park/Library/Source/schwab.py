"""Schwab Auditorium. Plan X runs to the Old Main side, Y to the Mall,
Z in metres above Old Main stair foot. Local coordinates reference the 2025
laser return centre. Kit sections stay independent in the Blender file.
Run python schwab.py, then the optional ambient bake, then python game.py.
"""
from kit import Kit, sin, cos, sqrt, pi
from pathlib import Path
import json,random,math
from gradecheck import ground, X, Z
here=Path(__file__).resolve().parent
parts={}
def start(section):
    global g
    g=Kit('Schwab');parts[section]=g.groups
def B(m,x,y,z,w,d,h,b=0):
    g.group(m);g.box(x,y,z,w,d,h,b)
def rod(m,a,b,r,n=6):
    g.group(m);g.rod(a,b,r,n)
def plate(m,pts,y,d):
    g.group(m);g.extrude(pts,y,y+d)
def P(m,*p):
    g.group(m);g.poly(list(p))
def rot(section,quarter=0,dx=0,dy=0,dz=0):
    c,s=cos(quarter*pi/2),sin(quarter*pi/2)
    for v,f in parts[section].values():
        v[:]=[(round(x*c-y*s+dx,5),round(x*s+y*c+dy,5),round(z+dz,5)) for x,y,z in v]
brick='ecd6b3 Brick'
cream='f4e9d1 Stone'
cap='fff6e1 Trim'
shade='c6b89e Band'
base='c3bcac Plinth'
metal='292c33 Iron'
wood='372920 Oak'
bronze='73503a Bronze'
gold='c69552 Brass'
glass='31434a Glass'
lead='53747d Lead'
steel='656569 Steel'
paver='d1c7b6 Paving'
lamp='ffefd1 Globe'
slate='536072 Slate'
dark='181e26 Inset'
fine='ad9c87 Joint'
roof='717575 Zinc'
rng=random.Random(1902)
def archband(x,y,h,r,w,d,mat,n=24,span=pi,start=0):
    for i in range(n):
        a=start+span*i/n;b=start+span*(i+1)/n
        pt=lambda R,A:(x+cos(A)*R,h+sin(A)*R)
        plate(mat,[pt(r,a),pt(r+w,a),pt(r+w,b),pt(r,b)],y,d)
def fan(x,y,h,r,mat):
    plate(mat,[(x+cos(i*pi/24)*r,h+sin(i*pi/24)*r) for i in range(25)],y,.04)
def bead(x,y,z,r,mat,n=12):
    g.group(mat)
    for k in range(-3,3):
        def ring(i):
            a=i*pi/6;return [(x+r*cos(a)*cos(j*pi*2/n),y+r*cos(a)*sin(j*pi*2/n),z+r*sin(a)) for j in range(n)]
        a,b=ring(k),ring(k+1)
        for j in range(n):g.poly([a[j-1],a[j],b[j],b[j-1]])
def frame(x,y,z,w,h,t,d,mat):
    for i in (-1,1):
        B(mat,x+i*(w-t)/2,y,z,t,d,h)
        B(mat,x,y,z+i*(h-t)/2,w-2*t,d,t)
def sash(x,y,z,w,h,pair=False):
    # Shallow stone returns around black metal muntins. Upper and lower sashes.
    B(dark,x,y+.008,z,w+.09,.05,h+.08)
    frame(x,y+.052,z,w+.06,h+.04,.073,.094,metal)
    B(glass,x,y+.045,z,w-.07,.022,h-.06)
    for j in (1,2,3):
        B(metal,x,y+.078,z+(j-2)*h/4,w-.06,.052,.063 if j==2 else .029)
    n=4 if pair else 3
    for i in range(1,n):
        B(metal,x+(i/n-.5)*w,y+.083,z,.123 if i==2 and pair else .032,.046,h-.054)
    for i in (-1,1):B(brick,x+i*(w/2+.095),y+.068,z,.12,.16,h+.09)
    for i in (-2,-1,0,1,2):
        a=i/5-.099;b=i/5+.099;u=z+h/2+.035
        plate(cream if i else cap,[(x+a*w,u),(x+b*w,u),(x+b*(w+.46),u+.34),(x+a*(w+.46),u+.34)],y+.009,.096 if i else .15)
    B(cream,x,y+.098,z-h/2-.08,w+.27,.275,.134,.015)
    if z>9:
        for s in (-1,1):
            B(shade,x+s*w*.4,y+.079,z-h/2-.186,.19,.145,.085)
def brassDoor(x,y,z=4.05):
    # Three pairs of doors with the actual rectangular lower panels and X grilles.
    B(dark,x,y-.06,z+1.94,3.04,.18,3.91)
    frame(x,y+.091,z+1.64,2.91,3.34,.126,.22,wood)
    for s in (-1,1):
        u=x+s*.624
        B(wood,u,y+.105,z+1.61,1.225,.125,3.206,.024)
        for v,w,h in [(z+.84,.79,.81),(z+2.12,.772,1.584)]:
            frame(u,y+.174,v,w+.137,h+.112,.058,.084,bronze)
            frame(u,y+.211,v,w,h,.058,.062,wood)
            frame(u,y+.223,v,w-.125,h-.124,.028,.038,bronze)
        B(bronze,u,y+.196,z+.84,.491,.08,.506,.037)
        B(wood,u,y+.237,z+.84,.389,.085,.392,.031)
        B(glass,u,y+.214,z+2.12,.594,.027,1.395)
        for j in range(3):
            k=z+1.662+j*.458
            for a in (-1,1):rod(bronze,(u-.3*a,y+.243,k-.227),(u+.3*a,y+.243,k+.227),.019)
            B(bronze,u,y+.24,k-.23,.602,.038,.027)
        B(bronze,u,y+.244,z+2.12,.026,.041,1.38)
        B(bronze,u,y+.204,z+.154,1.198,.022,.25)
        for i in range(7):
            for t in (-1,1):bead(u+t*.55,y+.181,z+.68+.396*i,.034,bronze,5)
        for i in (-1,1):
            rod(gold,(x+s*.118,y+.186,z+1.296+i*.153),(x+s*.118,y+.323,z+1.296+i*.127),.03)
        rod(gold,(x+s*.118,y+.323,z+1.169),(x+s*.118,y+.323,z+1.423),.028,10)
    B(wood,x,y+.11,z+3.74,2.74,.18,.84)
    frame(x,y+.203,z+3.824,2.46,.365,.05,.058,bronze)
    for a in (3.28,3.48,4.095,4.19):B(bronze if a==3.48 else metal,x,y+.187,z+a,2.86,.258,.073,.013)
    for i in range(-11,12):B(bronze,x+i*.109,y+.236,z+4.006,.055,.065,.096)
def balcony(x,y):
    B(metal,x,y+.34,8.432,3.01,1.13,.233,.034)
    B(steel,x,y+.401,8.52,3.07,1.074,.055)
    for z in (8.59,8.88,9.182):B(metal,x,y+.9,z,3.012,.049,.044)
    B(metal,x,y+.9,9.22,3.05,.08,.059,.012)
    for j in range(11):
        a=x-1.476+j*.2952
        B(metal,a,y+.9,8.9,.027,.042,.644)
        if j<10:
            for e in (8.738,9.028):
                for l in (-1,1):
                    rod(metal,(a,y+.9,e+.145*l),(a+.295,y+.9,e-.145*l),.011,5)
    for s in (-1,1):
        for z in (8.59,8.88,9.2):B(metal,x+s*1.48,y+.54,z,.038,.74,.043)
        for t in (.3,.51,.72):B(metal,x+s*1.48,y+t,8.884,.034,.041,.623)
        u=x+s*1.3
        rod(metal,(u,y+.112,7.48),(u,y+.83,8.34),.074,8)
        for i in range(14):
            def cur(t):return (u,y+.47+.233*cos(t),8.08+.23*sin(t))
            rod(metal,cur(i*.41),cur((i+1)*.41),.032)
        rod(metal,(x+s*.85,y+.928,8.741),(x+s*.85,y+1.12,8.688),.021)
        g.group(metal);g.cyl(x+s*.85,y+1.12,8.65,.103,.177,9,.052)
def arch(x,y,r,rear=False,front=False):
    h=11.35
    back=y-(.78 if front else .36 if rear else .24)
    low=4.05 if front else 4.595
    if not rear:
        B(lead,x,back+.027,(h+low)/2,2*r,.061,h-low+.002)
        fan(x,back+.005,h,r,lead)
        for s in (-1,1):
            B(metal,x+s*(r-.081),back+.091,(h+low)/2,.154,.145,h-low)
            B(metal,x+s*r*.454,back+.102,(h+low)/2,.104,.17,h-low)
        for k in ([11.14] if front else [7.82,11.14]):
            B(metal,x,back+.114,k,2*r,.211,.305)
            B(steel,x,back+.19,k+.135,2*r,.112,.035)
        for rr,dd in [(r-.163,.159),(r*.413,.114),(r*.39,.022)]:
            archband(x,back+.058,h,rr,dd,.103,metal if dd>.04 else steel,18)
        for a in [pi/3,pi*2/3]:
            rod(metal,(x+cos(a)*r*.47,back+.124,h+sin(a)*r*.47),(x+cos(a)*r*.95,back+.124,h+sin(a)*r*.95),.067,7)
        for a in range(1,8):
            t=pi*a/8
            rod(steel,(x,back+.086,h),(x+cos(t)*r*.385,back+.086,h+sin(t)*r*.385),.013,4)
        if front:brassDoor(x,back+.042);balcony(x,back+.076)
    # Recess surface to deep projecting piers. These surfaces actually meet the opening.
    for s in (-1,1):
        B(brick,x+s*(r+.067),(y+back)/2,(h+low)/2,.134,y-back,h-low)
    for j in range(24):
        a,b=pi*j/24,pi*(j+1)/24
        pt=lambda a,Y:(x+r*cos(a),Y,h+r*sin(a))
        P(brick,pt(a,back),pt(b,back),pt(b,y),pt(a,y))
        P(brick,pt(a,y),pt(b,y),(x+r*cos(b),y,13.63),(x+r*cos(a),y,13.63))
    for ofs,w,proj,m in [(0,.127,.073,cream),(.127,.11,.127,cap),(.237,.095,.08,cream),(.332,.061,.168,cap)]:
        archband(x,y-.011,h,r+ofs,w,proj,m)
    plate(cream,[(x-.165,h+r-.114),(x+.165,h+r-.114),(x+.273,h+r+.535),(x-.273,h+r+.535)],y,.236)
    B(cap,x,y+.128,h+r+.508,.562,.266,.069)
def arches(front=False,rear=False):
    n=3 if front or rear else 5
    pitch,r,y,half=(4.81,1.57,21.285,8.49) if n==3 else (4.325,1.475,12.243,11.09)
    wall=y-(.78 if front else .36 if rear else .24)
    B(brick,0,wall-.12,8.6,2*half,.239,13.0)
    B(brick,0,y-.39,14.155,half*2,.78,1.05)
    bottom=4.05 if front else 4.59
    B(brick,0,y-.55,(bottom+1)/2,2*half,1.1,bottom-1)
    if not front:
        B(cream,0,y-.03,4.424,2*half,.37,.261)
        B(cream,0,y-.01,4.57,2*half,.27,.06)
    nextx=-half
    for idx in range(n+1):
        x=(idx-(n-1)/2)*pitch
        end=half if idx==n else x-r
        w=end-nextx;u=(end+nextx)/2;nextx=x+r
        B(brick,u,y-.394,(13.63+bottom)/2,w,.788,13.63-bottom)
        if n==3:
            for d in (-1,1):
                B(brick,u+d*(w*.5-.091),y+.04,8.364,.144,.088,8.0)
        for k,H,t,proj,m in [(bottom+.49,.98,0,.058,base),(bottom+1.017,.072,.035,.093,cream),(10.847,.081,.038,.124,cap),(10.998,.235,.087,.154,cream),(11.174,.113,.145,.19,cream),(11.295,.14,.21,.245,cap)]:
            B(m,u,y+proj*.47,k,w+t*2,proj*1.4,H,.006)
        if idx<n:arch(x,y,r,rear,front)
    if front:B(bronze,-pitch/2,y+.098,6.117,.716,.07,.493,.018)
def wing(x,y,w):
    B(brick,x,y-.5,8.355,w,1,12.25)
    for z,d,h,m in [(2.334,.19,1.84,base),(3.208,.298,.101,cream),(3.32,.295,.163,cream),(3.448,.238,.095,cap),(4.442,.244,.177,cream),(4.559,.253,.066,cap)]:
        B(m,x,y+d*.24,z,w+.026,d,h)
    for j in range(17):
        z=4.881+j*.516
        B(brick,x+math.copysign(w/2-.598,x),y+.061,z,1.22,.134,.488,.008)
def end(front):
    name='01  Mall front' if front else '02  Rear blind arches';start(name)
    B(brick,0,19.27,7.15,27.86,1.38,13.9)
    arches(front,not front)
    for s in (-1,1):
        wing(11.08*s,20.088,5.734)
        B(brick,s*8.377,20.62,8.5,.23,1.295,12.13)
        for h in [5.993,10.863]:sash(s*10.788,20.09,h,1.479,2.718)
        if not front:B(metal,10.788*s,20.15,2.796,1.255,.103,.659)
    if front:
        B(metal,12.467,20.226,6.56,1.806,.124,1.025,.012)
    if not front:rot(name,2)
def side(pollock):
    name='03  Pollock Road' if pollock else '04  Old Main side';start(name)
    B(brick,0,11.244,8.111,39.88,1.335,12.08)
    arches()
    for sign in (-1,1):
        wing(15.576*sign,13.968,8.976)
        B(brick,11.111*sign,13.026,8.54,.21,1.961,12.08)
        middle=15.593*sign
        sash(middle,13.978,10.86,2.408,2.043,True)
        if (sign==1)==pollock:
            sash(middle,13.978,5.98,2.377,2.728,True)
            if pollock:B(metal,13.353,14.112,6.551,1.839,.119,.994,.01)
        else:
            sash(middle+(-1 if pollock else 1)*1.044,13.978,6.042,1.241,2.502)
            u=middle+(.921 if pollock else -.921)
            B(metal,u,14.11,5.537,1.592,.183,3.016)
            B(wood,u,14.209,5.416,1.305,.06,2.488)
            B(steel,u,14.223,6.738,1.315,.08,.182)
            B(gold,u-.47,14.255,5.443,.081,.069,.21)
    if pollock:
        for i in range(-2,3):
            B(dark,i*4.325,12.261,2.978,1.535,.105,.552)
    rot(name,1 if pollock else -1)

def assemble():
    import sys,crown,approach
    end(True);end(False);side(True);side(False)
    crown.make(sys.modules[__name__])
    approach.make(sys.modules[__name__])
    if (here/'atherton.py').is_file():
        import atherton
        start('12  Memorial');atherton.build(g)
        rot('12  Memorial',1,-13.57,-.12,2.83)
        (here/'bench.json').write_text(json.dumps(atherton.blocks()))
    start('13  Walk')
    P('b9aa95 Paving',(-13.36,1.85,2.837),(-19.39,3.04,2.836),(-19.39,-4.49,2.829),(-13.36,-3.35,2.837))
    for k,groups in parts.items():
        groups.pop('Structure',None)
        print(k,sum(len(f) for v,f in groups.values()))
    (here/'schwab.json').write_text(json.dumps(parts,ensure_ascii=False,separators=(',',':')),encoding='utf8')
if __name__=='__main__':assemble()
