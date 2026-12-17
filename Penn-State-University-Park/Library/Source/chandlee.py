"""Chandlee Lab • OPP 555. Local +Y faces Pollock, +X faces McAllister.
The public surveys and photos in References/chandlee distinguish the 1964
entrance block from the 4-storey return. Units are metres above Old Main.
"""
from kit import Kit,cos,sin,pi
from math import hypot
X,Z,A=112.57792161,47.57633415,-.7745
SHOTS=[
 ['chandlee','Chandlee',38.9,48.5,6.11,16.73,19.72,9.859,47],
 ['chstairs','Pollock',13.57,37.5,0,16.54,26.2,5.71,54],
 ['chdoors','Doors',15.2,30.46,5.33,16.39,26.23,5.27,60],
 ['chcorner','Corner',44.81,39.5,0,21.69,16.425,9.793,51],
 ['chside','East stair',36.9,9.74,0,24.36,12.7,5.66,52],
 ['chwest','West end',-39.5,10.44,6.75,-24.55,13.7,7.2,60],
 ['chcourt','Service court',-19,-19.72,8.2,4.1,3.75,10.57,69],
 ['chplant','Ductwork',1,34,34.22,11.9,12.48,21.94,48],
 ['chroof','Roof',12,5,86.7,1,0,14,51]]
SOLIDS=[];RAILS=[]
TEXTS=[[22.846,26.355,7.83,2.126,.301,'CHANDLEE LABORATORY'],
        [24.213,9.934,6.64,2.103,.298,'CHANDLEE LABORATORY',False,-pi/2]]
ROUTES=[['Chandlee front',[[15.42,43.72],[15.42,26.88]],3.59],
        ['Chandlee east',[[33.45,12.17],[24.662,12.17]],3.59],
        ['Chandlee west',[[-32.67,12.19],[-26.28,12.19]],3.59],
        ['Chandlee north',[[10.32,-28.86],[10.32,-25.11]],3.59]]
LAMP=16.54,27.58,6.83
brick='c3ac89 Brick';plinth='a39882 Fieldstone'; cast='c1b6a1 Fieldstone'
stone='dbcfb6 Trim'; trim='a29f90 Iron';dark='414744 Iron';pane='435460 Glass'
pave='c5bbae Paving'; metal='a7aca9 Iron';silver='c6caca Iron'
seal='363c3c Iron'; gravel='87878a Fieldstone';line='7b7163 Joint'
con='9c927f Concrete'; hazy='7d8582 Glass';louver='636664 Iron'
parts={}
def start(key):
    global g
    g=Kit(key)
    parts[key]=g.groups
def orient(a=0):
    g.groups.pop('Structure',None)
    if a:
        for v,f in g.groups.values():
            v[:]=[(round(x*cos(a)-y*sin(a),5),round(x*sin(a)+y*cos(a),5),z)for x,y,z in v]
def B(m,x,y,z,w,d,h,b=0):
    g.group(m);g.box(x,y,z,w,d,h,b)
def R(m,p,q,r,n=8):
    g.group(m);g.rod(p,q,r,n)
def C(m,x,y,z,r,h,n=12,top=None):
    g.group(m);g.cyl(x,y,z,r,h,n,top)
def plate(m,x,y,w,d,lo,hi):
    B(m,x,y,(lo+hi)/2,w,d,hi-lo)
def sign(x,y,h,width):
    B('272b30 Iron',x,y+.032,h,width,.061,.448,.016)
def door(x,y,w,h=3.59,n=2,main=False):
    # Inset glazing, integral transom, paired metal pulls and lower kick panels.
    z=h+2.264;high=7.025 if main else h+2.45
    B(seal,x,y-.124,(high+h)/2,w,.09,high-h)
    B(pane,x,y-.066,(high+h)/2,w-.095,.03,high-h-.089)
    step=min(.951,(w-.116)/n)
    for j in range(n):
        u=x+(j-(n-1)/2)*step
        B('2a4145 Glass',u,y+.001,h+1.13,step-.076,.05,2.106)
        for a in (-1,1):B(trim,u+a*(step/2-.032),y+.049,h+1.134,.062,.107,2.227)
        for delta,ht in [(.119,.188),(.94,.085),(2.18,.111)]:
            B(metal,u,y+.053,h+delta,step-.027,.094,ht)
        v=u+(1 if j%2==0 else -1)*step*.358
        B(dark,v,y+.105,h+1.106,.076,.026,.487)
        for dz in (.942,1.24):R(silver,(v,y+.11,h+dz),(v,y+.193,h+dz),.018)
        R(silver,(v,y+.194,h+.93),(v,y+.194,h+1.254),.021,10)
        if j%2==1:B('eee8d0 Trim',u,y+.049,h+1.51,.194,.013,.128)
    for s in (-1,1):
        B(trim,x+s*(w/2-.047),y+.012,(high+h)*.5,.093,.168,high-h)
        if main:
            B(trim,x+s*(n*step*.5+.021),y+.042,h+1.69,.095,.109,3.39)
            B(metal,x+s*2.445,y+.024,h+.114,1.02,.119,.156)
    B(metal,x,y+.048,z,w,.123,.101)
    if main:
        for k in (-1,0,1):B(trim,x+step*k,y+.044,6.48,.051,.098,1.09)
    B(metal,x,y+.016,high-.043,w,.148,.096)
    B(silver,x,y+.09,h+.018,w,.192,.034)
def bay(x,y,z,salt):
    # One opaque insulated panel and one narrow metal-framed sash per floor.
    shade=(x*7+salt*2)%11
    shadecol=hazy if shade<2 else ('5e6968 Glass' if shade<4 else pane)
    B(trim,x,y-.027,z+2.15,1.428,.147,4.263)
    B('d0c7b3 Fieldstone',x,y+.019,z+.654,1.254,.093,1.282)
    B(louver,x,y+.075,z+.98,1.162,.044,.26)
    if salt%3!=2:
        for k in range(4):B(trim,x,y+.098,z+.882+k*.066,1.135,.019,.016)
    B(seal,x,y+.04,z+2.755,1.264,.037,2.744)
    B(shadecol,x,y+.076,z+2.948,1.106,.02,2.209)
    for s in (-1,1):
        B(trim,x+.588*s,y+.101,z+2.74,.057,.068,2.631)
        B('344246 Glass',x+.291*s,y+.077,z+1.649,.507,.022,.275)
    B(trim,x,y+.106,z+1.652,.05,.071,.354)
    for ht in (1.457,1.823,4.091):B(metal,x,y+.111,z+ht,1.244,.066,.053)
    B(cast,x,y+.088,z+1.372,1.357,.217,.066)
    if shade<3.8:
        B('b1ac9b Trim',x,y+.095,z+3.842,1.109,.018,.387)
def face(l,r,y,top,xs,entry=(),lo=3.56,skip=False):
    w=r-l;mid=(r+l)/2
    # Leave real gaps at doors. No continuous base, belt or cornice through a leaf.
    a=l
    for x,d in [*entry,(r,0)]:
        width=x-d/2-a;u=a+width/2
        if width>.01:
            plate(plinth,u,y-.227,width,.464,.014,lo)
            B(cast,u,y-.098,lo+.067,width,.26,.137)
            plate(brick,u,y-.206,width,.411,lo+.132,top-.402)
        if d:
            plate(brick,x,y-.207,d,.408,7.026,top-.402)
            door(x,y,d,main=d>4,n=4 if d>4 else 2)
            if d<4:
                B(stone,x,y-.083,6.54,d,.23,1.02)
                B(silver,x,y+.53,6.244,d+.288,1.335,.113,.015)
                B(trim,x,y+.53,6.154,d+.204,1.285,.069)
        a=x+d/2
    for s in [-1,1]:B(cast,mid+s*(w/2-.135),y-.114,(lo+top)*.5,.27,.301,top-lo)
    for z,h,m in [(top-.434,.396,cast),(top-.235,.062,line),(top-.099,.214,stone),(top+.047,.095,metal)]:
        B(m,mid,y-.075,z,w+.055,.257,h)
    n=4 if top>20 else 3
    for i,x in enumerate(xs):
        for level in range(n):
            if not level and (skip or any(abs(x-u)<w0/2+.49 for u,w0 in entry)):continue
            bay(x,y,3.586+4.266*level,i+level)
        end=3.586+4.266*n
        for s in (-1,1):
            bottom=7.852 if (skip or any(abs(x-u)<w0/2+.49 for u,w0 in entry)) else 3.58
            plate(cast,x+s*.714,y+.022,.115,.226,bottom,end)
def low_end(x,y):
    B(cast,x,y+.011,5.759,1.721,.16,2.918)
    B(pane,x,y+.098,5.758,1.468,.045,2.642)
    for s in (-1,1):B(dark,x+s*.38,y+.121,4.714,.666,.044,.421)
    for h in (4.427,4.954,7.043):B(metal,x,y+.147,h,1.56,.051,.067)
    B(trim,x,y+.133,5.747,.065,.04,2.645)
def exterior():
    start('120  Pollock Road')
    xs=[-23.349]+[-24.36+6.299*i+s*1.032 for i in range(1,8) for s in (-1,1)]+[24.932]
    face(-24.36,26.01,26.27,16.878,xs,[(16.535,6.16)])
    B(brick,25.051,13.289,10.074,1.917,.346,13.206)
    B(cast,25.051,13.247,16.717,1.928,.356,.33)
    B(plinth,25.051,13.286,1.771,1.926,.364,3.569)
    sign(22.846,26.27,7.83,2.285)
    B('a6a89f Iron',16.54,27.47,7.168,6.583,2.533,.186,.024)
    B(cast,16.54,27.47,7.029,6.49,2.483,.112)
    B(metal,16.54,28.739,7.214,6.588,.036,.112)
    for u in (14.58,16.54,18.5):
        C(seal,u,27.659,6.96,.215,.059)
        C('fcf1ce Globe',u,27.659,6.92,.175,.029)
    B(IRON,19.799,26.398,4.74,.164,.142,.284)
    C(silver,19.799,26.482,4.74,.045,.081)
    orient()
    start('121  East stairs and McAllister side')
    face(-26.26,-13.114,26,16.878,[])
    for y in [14.67,17.838,21.005,24.173]:low_end(-y,26.001)
    face(-13.119,24.617,24.108,21.218,[-11.992]+[-13.101+6.287*i+s*1.029 for i in range(1,6) for s in (-1,1)]+[23.514],[(-12.144,1.933)])
    sign(-9.934,24.128,6.64,2.217)
    for u in (-.518,.518):
        B('40544c Iron',-23.144+u,26.241,2.806,.993,.438,1.127,.032)
        B('263934 Iron',-23.143+u,26.487,2.898,.182,.037,.047)
    B('345248 Iron',3.375,25.317,3.135,2.458,1.119,1.606,.054)
    for i in range(16):B('263c38 Iron',2.25+i*.15,25.884,3.183,.052,.045,1.43)
    orient(-pi/2)
    start('122  West end and court')
    face(5.914,26.26,24.36,16.878,[],[(12.262,1.954)])
    face(-24.606,2.927,-5.229,21.218,[-23.488]+[-24.61+6.287*i+s*1.019 for i in range(1,5) for s in (-1,1)])
    orient(pi/2)
    start('123  North and service elevations')
    face(-24.11,-5.23,24.605,21.218,[],[(-10.274,1.624)])
    face(2.485,24.36,-5.918,16.878,[3.75,5.803,9.94,11.973,16.237,18.323,23.22])
    face(-5.245,2.508,-2.926,16.878,[],[(-.396,2.191)])
    B(brick,2.344,-4.416,10.081,.326,3.041,13.15)
    B(brick,-14.679,-13.065,18.881,18.855,.453,4.634)
    for i in range(2):B(cast,-23.881+i*18.319,-13.344,18.898,.52,.197,4.669)
    orient(pi)
    start('124  Roof decks and mechanical penthouses')
    for l,r,y0,y1,roof in [(-24.355,26,5.926,26.257,16.648),(-2.508,5.3,2.923,6,16.646),(5.217,24.089,-24.603,13.115,21.007)]:
        w=r-l; d=y1-y0
        if y0==5.926:
            B(gravel,25.044,19.696,roof-.077,1.941,13.121,.154)
            w=24.091-l;r=24.091
        B(gravel,(l+r)/2,(y0+y1)/2,roof-.077,w,d,.154)
        for j in range(1,int(d/1.98)):
            B('686968 Joint',(l+r)/2,y0+1.987*j,roof+.003,w,.02,.007)
        for j in range(1,int(w/4.1)):
            B('717274 Joint',l+j*4.092,(y0+y1)/2,roof+.0045,.018,d,.008)
    for l,r,y0,y1,z,h in [(-20.43,20.89,9.96,17.44,16.628,19.446),(6.86,20.215,-21.293,11.62,20.99,24.353)]:
        x=(l+r)/2;y=(y0+y1)/2;w=r-l;d=y1-y0
        B('b4a083 Brick',x,y,(z+h)/2,w,d,h-z)
        B('979694 Fieldstone',x,y,h,w+.167,d+.167,.124,.038)
        for u in (-1,1):
            B(metal,x,y+u*d/2,h-.14,w+.046,.107,.114)
            B(metal,x+u*w/2,y,h-.14,.114,d,.114)
        SOLIDS.append([x,y,w,d,z,h])
    # Large exterior air handling plant visible in the 2025 image.
    B(louver,13.31,13.692,21.337,11.324,4.494,4.081)
    for j in range(29):
        B(metal,13.31,15.984,19.532+j*.135,11.493,.181,.053)
        for s in (-1,1):B(metal,13.31+s*5.712,13.692,19.532+j*.135,.112,4.483,.053)
    for j in range(5):
        x=8.88+2.247*j
        C('65696a Iron',x,13.697,23.507,.832,.447)
        C(metal,x,13.697,24.112,.685,.784,16,.767)
        C(silver,x,13.697,24.517,.789,.093,16)
        C(dark,x,13.697,24.583,.673,.058,16)
        for y in (12.012,15.302):B(silver,x,y,23.545,.12,.127,.452)
        R(metal,(x,12.032,23.73),(x,15.32,23.73),.067)
    for x0,y0,z0 in [(11,-17.689,24.431),(-15.887,13.225,19.511)]:
        B(metal,x0,y0,z0+.442,2.843,1.634,.91)
        B(silver,x0,y0,z0+.928,2.896,1.737,.076)
        for i in range(7):B(louver,x0-1.21+.362*i,y0+.829,z0+.427,.167,.083,.652)
    for path in [[(12.4,-4.92,24.604),(12.4,-4.92,25.358),(14.24,-4.92,25.358),(14.24,7.86,25.358),(12.29,9.85,25.358),(12.29,13.51,24.07)],
        [(11.673,-1.39,24.57),(11.673,-1.39,25.358),(14.24,-1.39,25.358)],
        [(-5.7,12.85,19.556),(-5.7,12.85,20.614),(3.16,12.85,20.614),(8.04,13.56,23.292)]]:
        for a,b in zip(path,path[1:]):
            R('d6d9d8 Iron',a,b,.409,12)
            for i in range(1,round(hypot(a[0]-b[0],a[1]-b[1]))):
                n=hypot(a[0]-b[0],a[1]-b[1])
                p,q=([a[j]+(b[j]-a[j])*f/n for j in range(3)] for f in (i,i+.053))
                R(metal,p,q,.439,12)
    orient()
IRON='3c4142 Iron'
def grade(x,w,a,b,ha,hb,m=pave):
    # Front face and solid sides share edges, including the approach joins.
    g.group(m)
    p=[(x-w/2,a,ha),(x+w/2,a,ha),(x+w/2,b,hb),(x-w/2,b,hb)]
    g.poly(p)
    g.group(con)
    for i in range(4):g.poly([p[i],p[i][:2]+(1.34,),p[(i+1)%4][:2]+(1.34,),p[(i+1)%4]])
def steps(x,w,a,b,hi,lo,n):
    for i in range(n):grade(x,w,a+(b-a)*i/n,a+(b-a)*(i+1)/n,hi-(hi-lo)*(i+1)/n,hi-(hi-lo)*(i+1)/n)
def rail(x,a,b,z,h,turn=0):
    def vec(q):return [q[0]*cos(turn)-q[1]*sin(turn),q[1]*cos(turn)+q[0]*sin(turn),q[2]+.024]
    u=(x,a,z+.926);v=(x,b,h+.926)
    R(silver,u,v,.029,10)
    RAILS.append(vec(u)+vec(v))
    for j in range(3):
        y=a+(b-a)*j/2;hh=z+(h-z)*j/2
        R(metal,(x,y,hh-.167),(x,y,hh+.937),.027)
        C(trim,x,y,hh+.013,.067,.047)
    R(metal,(x,a,z+.43),(x,b,h+.43),.018)
def paths():
    start('125  Pollock steps and terrace')
    x=16.547;w=6.245
    grade(x,w,26.011,28.641,3.59,3.586)
    steps(x,w,28.641,30.806,3.586,2.641,6)
    grade(x,w,30.806,33.796,2.641,2.636)
    steps(x,w,33.796,34.46,2.636,2.33,2)
    grade(x,w,34.46,36.12,2.331,2.31)
    grade(x,w,36.12,39.74,2.31,2.083)
    grade(x,w,39.74,42.16,2.083,1.916)
    for i in [-1,0,1]:
        rail(x+i*2.905,28.608,30.82,3.58,2.641)
        rail(x+i*2.905,33.744,34.53,2.641,2.329)
    for s in (-1,1):
        for a,b,ha,hb,d in [(30.806,33.796,2.641,2.636,2.91),(34.46,36.12,2.331,2.31,2.74),(36.12,39.74,2.31,2.083,2.78),(39.74,42.16,2.083,1.916,2.27)]:
            u=x+s*w/2
            g.group('768948 Turf')
            pts=[(u,a,ha-.067),(u+d*s,a,1.748),(u+d*s,b,1.702),(u,b,hb-.065)]
            g.poly(pts[::s])
    for y,z in [(27.52,3.592),(32.24,2.642),(35.96,2.316),(37.94,2.2),(39.713,2.087)]:
        B(line,x,y,z,6.221,.014,.007)
    # Rectangular plantings to either side of the inset door.
    for s in [-1,1]:
        for j in range(4):
            u=x+s*(3.913+.624*j)
            C('273332 Iron',u,29.129,2.487,.052,.942)
            if j:
                for k in range(8):
                    def seg(v):return (u-s*.624*v,29.129,2.902-v*(1-v)*.489)
                    R('242828 Iron',seg(k/8),seg((k+1)/8),.012,5)
    orient()
    start('126  McAllister side stair')
    grade(-12.138,2.481,24.002,25.864,3.59,3.582)
    steps(-12.138,2.481,25.864,28.507,3.582,2.44,7)
    grade(-12.138,2.481,28.507,30.98,2.44,2.364)
    grade(-12.138,2.481,30.98,33.107,2.364,2.208)
    for u in [-13.178,-11.061]:rail(u,25.77,28.418,3.586,2.44,-pi/2)
    orient(-pi/2)
    start('127  West vestibule')
    grade(12.262,2.028,24.291,26.134,3.589,3.585)
    grade(12.262,2.028,26.134,29.99,3.585,3.528)
    grade(12.262,2.028,29.99,32.13,3.528,3.522)
    orient(pi/2)
    start('128  North door and delivery court')
    grade(-10.29,1.717,24.485,25.173,3.59,3.584)
    steps(-10.29,1.717,25.173,26.32,3.584,3.172,3)
    grade(-10.29,1.717,26.32,28.631,3.172,3.074)
    for x in [-11.072,-9.513]:rail(x,25.153,26.327,3.59,3.176,pi)
    grade(-.269,4.467,-3.12,-.04,3.59,3.585)
    # Service apron runs along the wall, rising toward the dock.
    g.group(pave)
    g.poly([(2.484,-4.717,3.574),(14.52,-4.717,3.005),(14.52,-3.084,3.005),(2.484,-3.084,3.574)])
    for y in (-4.717,-3.084):
        B(con,8.504,y,2.445,12.03,.027,1.093)
    B(cast,-4.128,8.332,2.438,.294,16.898,1.602)
    for y in [.094,7.315,16.806]:B(cast,-4.669,y,2.651,1.229,.254,1.424)
    for j in range(5):C('bfa250 Iron',-2.08+j*.98,.106,2.928,.069,1.232)
    orient(pi)
def make():
    parts.clear();SOLIDS.clear();RAILS.clear()
    SOLIDS.extend([[-.133,16.087,48.447,20.34,-9,16.896],[25.05,19.677,1.91,13.134,-9,16.896],[14.665,-5.754,18.888,37.71,-9,21.239],[1.372,4.416,7.752,3.04,-9,16.81],[4.13,-8.324,.294,16.89,-6,3.23]])
    exterior();paths()
    return parts
