"""Sparks Building • metres in the campus frame, heights from Old Main.

OPP 1103, July 1952 plans 2287–90, 1986 inscription schedule 2300–01,
2025 OPP flight. See References/sparks for dates and remaining questions.
"""
from kit import Kit, pi, sin, cos

X,Z,A=-67.96099586,114.34275611,-.7745-pi/2
SOLIDS=[]
RAILS=[]
SHOTS=[
 ['sparks','Sparks',.01,78,25.83,0,7.5,13.93,60],
 ['spsteps','Steps',.43,32.3,0,.02,12.3,14.08,53],
 ['spurn','Urns',-5.8,24.79,20.18,.12,12.26,18.4,40],
 ['spdoors','Doors',.38,19.52,11.7,0,11.45,12.31,46],
 ['spso','South',-39.26,32.89,0,-39.34,20.51,12.68,62],
 ['spwing','North',39.92,34.27,0,39.5,20.55,14.14,56],
 ['spright','Court',12.2,27.23,16.85,23.7,7.33,13.77,64],
 ['spback','Rear',-11.2,-36.62,20.4,2,-13.45,13.44,65],
 ['sproof','Roof',29.2,48.3,103,0,0,11,53]]
TEXTS=[[0,11.866,14.425,2.82,.39,'LIBERAL ARTS'],
       [-10.42,20.297,9.493,3.91,.431,'SPARKS BUILDING']]
buff='e1d1b9 Brick';lime='e2d6bd Stone';shadow='a79782 Band';edge='ede4cf Trim'
foundation='bbaea0 Concrete';glaze='526678 Glass';black='21262a Iron';door='283036 Steel'
iron='313737 Iron';copper='557468 Bronze';gold='a68950 Brass';dark='161d22 Iron'
roof='c1c3bf Steel';slate='909994 Steel';pave='c1b5a3 Paving';tile='adb1a9 Paving'
wall='c7b9a6 Stone';glass2='667882 Glass'
parts={}

def start(n):
    global k
    k=Kit(n);parts[n]=k.groups

def b(m,x,y,h,w,d,t,r=0):
    k.group(m);k.box(x,y,h,w,d,t,r)

def rod(m,p,q,r,n=6):
    k.group(m);k.rod(p,q,r,n)

def tube(m,x,y,z,r,h,top=None,n=16):
    k.group(m);k.cyl(x,y,z,r,h,n,top)

def orient(angle):
    a,d=round(cos(angle)),round(sin(angle))
    for vs,fs in k.groups.values():
        for i,(x,y,h) in enumerate(vs):vs[i]=(a*x-d*y,d*x+a*y,h)

def box(m,x,y,low,high,w,d):
    b(m,x,y,(low+high)/2,w,d,high-low)

def mass(x,y,w,d,h,lo=2):
    SOLIDS.append([x,y,w,d,lo,h])
    # Inset volume closes the window reveals and joins the wall returns.
    box(buff,x,y,lo,h,w-.71,d-.71)

def lamp(x,y,h):
    b(iron,x,y,h+.49,.09,.46,.08)
    b(black,x,y+.188,h+.25,.057,.067,.5)
    tube(copper,x,y+.19,h+.328,.247,.145,.073,6)
    tube('f5d7a1 Globe',x,y+.19,h,.151,.509,.206,6)
    tube(black,x,y+.19,h-.284,.113,.077,.17,6)
    for sign in (-1,1):
        rod(black,(x+.14*sign,y+.224,h-.25),(x+.187*sign,y+.224,h+.25),.02,5)

def opening(x,y,h0,h1,w,level,mode=''):
    # The wall is broken into piers. Glass is recessed about 18 cm.
    h=h1-h0;z=(h0+h1)/2
    if mode:
        portal(x,y,h0,h1,w,mode)
        return
    b(black,x,y-.25,z,w+.036,.118,h+.03)
    count=3 if level==2 and w>2 else 2
    b(glass2 if x<0 and level==3 else glaze,x,y-.174,z,w-.115,.048,h-.127)
    for i in range(1,count):b(black,x+w*(i/count-.5),y-.121,z,.07,.12,h)
    if level not in (2,3):b(black,x,y-.113,h1-.693,w,.107,.08)
    b(lime,x,y-.024,h0-.05,w+.201,.372,.108)
    if level==1:
        b(shadow,x,y+.028,h1+.099,w+.274,.223,.206)
        b(edge,x,y+.098,h1+.22,w+.368,.291,.069)

def portal(x,y,h0,h1,w,mode):
    main=mode=='main';h=h1-h0
    b(dark,x,y-.25,h0+h/2,w,.18,h)
    for s in [-1,1]:
        for p,q,t in [(.08,.024,.185),(.162,.126,.076),(.23,.072,.089)]:
            b(edge if p==.162 else lime,x+s*(w/2+p),y+q-.1,h0+h/2,t,.302,h)
    for h2,l,d in [(.041,.092,.263),(.144,.122,.36),(.241,.076,.431)]:
        b(edge if l<.08 else lime,x,y+.011,h1+h2,w+.58,d,l)
    # Four round medallions on each front leaf, six rows on wing doors.
    head=h1-.62
    b(glaze,x,y-.124,head+.31,w-.12,.069,.484)
    for i in range(1,8):b(iron,x+w*(i/8-.5),y-.073,head+.31,.034,.071,.509)
    if main:
        for j in range(5):
            for i in range(14):
                xx=x+(i-6.5)*.109;zz=head+.103+j*.091
                rod(iron,(xx-.046,y-.067,zz-.026),(xx+.046,y-.067,zz+.026),.009,4)
                rod(iron,(xx-.046,y-.067,zz+.026),(xx+.046,y-.067,zz-.026),.009,4)
        lamp(x,y-.013,head+.142)
        for sign in [-1,1]:
            u=x+sign*w*.24
            b(door,u,y-.085,(h0+head)/2,w*.46,.128,head-h0)
            for j in range(4):
                z=h0+.233+(j+.5)*(head-h0-.401)/4
                b(dark,u,y-.015,z,w*.379,.038,.58)
                b(door,u,y+.012,z,w*.32,.027,.504)
                rod(gold,(u,y+.025,z),(u,y+.064,z),.108,10)
                rod('745d40 Bronze',(u,y+.064,z),(u,y+.084,z),.064,8)
            for i in (-1,1):
                for j in range(7):
                    z=h0+.154+j*.464
                    rod(gold,(u+i*.339,y-.025,z),(u+i*.339,y+.019,z),.023,6)
            rod(gold,(x+sign*.168,y+.07,h0+.834),(x+sign*.168,y+.07,h0+1.199),.031)
    else:
        b(door,x,y-.094,(h0+head)/2,w-.12,.113,head-h0)
        for i in [-1,0,1]:
            for j in range(6):
                z=h0+(j+.5)*(head-h0)/6
                b(glaze if j>=4 and mode!='south' else dark,x+i*w*.275,y-.027,z,w*.217,.051,(head-h0)/7.7)
        rod(gold,(x-w*.382,y+.041,h0+.92),(x-w*.382,y+.041,h0+1.24),.027)
        for s in [-1,1]:lamp(x+s*1.587,y+.042,h0+2.31)
        b('435368 Steel',x+1.525,y+.182,h0+1.619,.587,.1,.79)
        for j in range(4):b(edge,x+1.525,y+.239,h0+1.838-j*.077,.384,.021,.015)

def wallRun(x,y,w,xs,high=True,entry='',basement=True,skip=False):
    top=22.681 if high else 19.385
    bands=[(6.84,9.082,0),(10.417,13.589,1),(15.072,17.056,2)]
    if high:bands.append((19.56,21.619,3))
    last=2.1
    for lo,hi,j in bands:
        mat=foundation if j==0 else buff
        if j==0 and not basement:continue
        if j==1:
            box(foundation,x,y-.294,last,9.831,w,.588)
            last=9.831
        if j==1 and entry:lo=9.831
        if lo>last:box(mat,x,y-.292,last,lo,w,.584)
        a=x-w/2
        for u in xs:
            mode=entry if j==1 and (abs(u)<5 if entry=='main' else abs(x-u)<.42) else ''
            ww=(1.755 if mode=='main' else 1.375) if mode else [1.585,1.728,2.325,1.48][j]
            if skip and j==1:ww=1.36
            if u-ww/2>a:box(mat,(u-ww/2+a)/2,y-.292,lo,hi,u-ww/2-a,.584)
            sill=lo
            if not mode and lo<10 and j==1:
                sill=10.417;box(mat,u,y-.292,lo,sill,ww,.584)
            opening(u,y,sill,hi,ww,j,mode)
            a=u+ww/2
        if x+w/2>a:box(mat,(x+w/2+a)/2,y-.292,lo,hi,x+w/2-a,.584)
        last=hi
    box(buff,x,y-.294,last,top,w,.588)
    for z,t,d,m in [(9.521,.248,.092,shadow),(9.729,.117,.154,lime),
                    (17.374,.13,.124,edge),(17.883,.876,.106,lime),
                    (18.377,.129,.227,edge),(18.603,.264,.362,lime),
                    (18.775,.096,.426,shadow)]:
        if entry and z<10:d=.008
        b(m,x,y+d/2,z,w+.009,d,t)
    # Horizontal eaves include the raised copper ornaments visible on the Mall.
    for dz,d,t,m in [(-.541,.143,.102,lime),(-.369,.241,.251,edge),
                     (-.18,.473,.143,lime),(-.04,.489,.134,shadow),(.065,.507,.081,copper)]:
        b(m,x,y+.5*d-.086,top+dz,w+.96,d+.177,t)
    for i in range(int(w/.886)):
        u=x-w/2+(i+.5)*w/int(w/.886)
        b(lime,u,y+.256,top-.302,.254,.323,.241)
        if high or entry:
            k.group(copper)
            k.extrude([(u-.16,top+.076),(u,top+.317),(u+.16,top+.076)],y+.28,y+.409)
    for a,d in zip(xs,xs[1:]):
        if entry=='main' and abs((a+d)/2)<6.25:continue
        t=(a+d)/2
        b(buff,t,y+.051,13.544,.705,.171,7.357)
        b(lime,t,y+.086,9.962,.906,.269,.215)
        b(edge,t,y+.097,17.109,.888,.274,.177)

def ionic(x):
    y=12.386
    SOLIDS.append([x,y,1.36,1.513,9.13,19.464])
    box(shadow,x,y,9.408,10.222,1.365,1.472)
    b(lime,x,y,10.222,1.442,1.49,.171,.024)
    for z,r,t,r2 in [(10.386,.682,.177,.637),(10.535,.617,.127,.623),
                     (13.893,.53,6.59,.457),(17.21,.531,.123,.515),
                     (17.341,.551,.137,.634)]:
        tube(lime,x,y,z,r,t,r2,20)
    b(edge,x,y,17.557,1.269,1.319,.254,.035)
    for s in [-1,1]:
        u=x+s*.442
        rod(shadow,(u,y-.49,17.377),(u,y+.621,17.377),.216,12)
        # The scroll is a tapered spiral on the front of the capital.
        p=None
        for j in range(17):
            a=j*.58;r=.204-.009*j
            q=(u+s*r*sin(a),y+.632,17.377+r*cos(a))
            if p:rod(edge,p,q,.036,5)
            p=q
    for z,w,h,m in [(17.992,1.051,.635,lime),(18.356,1.179,.116,edge),
                    (18.728,1.304,.606,lime),(19.034,1.529,.123,edge),(19.169,1.594,.143,shadow)]:
        b(m,x,y,z,w,1.609,h)
    rod(shadow,(x,y+.79,18.751),(x,y+.866,18.751),.187,12)
    for j in range(12):
        a=2*pi*j/12
        u=x+.194*cos(a);h=18.755+.194*sin(a)
        rod(lime,(u,y+.814,h),(u,y+.883,h),.043,6)
    # Decorative urns have a stepped foot and a small knob on the lid.
    b(slate,x,y,19.304,.787,.809,.16)
    v=19.384
    for r,R,h in [(.334,.181,.166),(.178,.297,.184),(.296,.403,.382),
                  (.405,.385,.27),(.39,.435,.073),(.415,.214,.128),
                  (.219,.172,.087),(.093,.048,.139)]:
        tube('626c6a Bronze',x,y,v+h/2,r,h,R,12);v+=h

def hip(x,y,w,d,lo,hi,along=False):
    k.group(roof)
    if along:
        a,b1=(x,y-d/2+w/2,hi),(x,y+d/2-w/2,hi)
    else:
        a,b1=(x-w/2+d/2,y,hi),(x+w/2-d/2,y,hi)
    p=[(x+u*w/2,y+v*d/2,lo) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    seq=[a,a,b1,b1] if along else [a,b1,b1,a]
    for i in range(4):
        k.group(roof);k.poly([p[i-1],p[i],seq[i],seq[i-1]])
        rod(slate,p[i],seq[i],.046,5)
    rod(slate,a,b1,.081)

def roofs():
    hip(0,3.11,51.79,17.69,22.771,24.667)
    hip(0,-9.77,19.66,23.2,22.78,24.609,True)
    # Extend the transverse ridge to the crossing over the lecture hall.
    k.group(roof)
    for s in [-1,1]:
        k.poly([(0,-11.54,24.61),(0,3.15,24.66),(s*9.813,-5.967,22.772),(s*9.813,-11.54,22.778)])
    for s in [-1,1]:
        hip(s*39.48,3.17,18.024,35.448,19.484,21.203,True)
        b(roof,s*28.064,3.19,19.393,5.772,5.261,.097)
    for x,y,h in [(-39.47,6.82,21.09),(39.469,-9.15,20.963),
                  (-10.14,.03,24.1),(9.27,-.025,24.18),(0,-1.724,24.48),(0,-17.21,23.95)]:
        b(slate,x,y,h,.718,1.208,.53)
        b(roof,x,y,h+.277,.832,1.337,.157)

def landing(x,w,a,z,ha,hz=None,mat=pave):
    hz=ha if hz is None else hz
    v=[(x-w/2,a,ha),(x+w/2,a,ha),(x+w/2,z,hz),(x-w/2,z,hz)]
    if z<a:v.reverse()
    k.group(mat);k.poly(v)
    k.group(foundation)
    for i in range(4):
        p,q=v[i-1],v[i]
        k.poly([p[:2]+(4.4,),q[:2]+(4.4,),q,p])

def stair(x,w,a,z,high,low,n,railpos=()):
    """Top tread runs toward the door. Final riser meets the lower paving."""
    t=(z-a)/n;r=(high-low)/n
    for i in range(n):
        y=a+t*(i+.5);h=high-r*i
        # Adjacent treads meet at the riser only, with no shared vertical faces.
        lo=h-abs(r)
        b(pave,x,y,(lo+h)/2,w,abs(t),abs(r))
        for s in [-1,1]:
            b(wall,x+s*(w/2-.037),y,(lo+4.41)/2,.073,abs(t),lo-4.41)
    for dx in railpos:
        u=x+dx
        p=(u,a,high+.947);q=(u,z,low+.947)
        RAILS.append([*p,*q])
        rod(iron,p,q,.037,8)
        for i in range(0,5):
            v=a+(z-a)*i/4
            h=high+(low-high)*i/4
            rod(iron,(u,v,h-.021),(u,v,h+.928),.026)
        for v,h in [(a,high),(z,low)]:
            tube(black,u,v,h+.026,.072,.069,n=8)

def parapet(x,y,dx,dy,top):
    box(wall,x,y,4.81,top-.183,dx,dy)
    b(shadow,x,y,top-.167,dx+.049,dy+.049,.086)
    b(pave,x,y,top-.063,dx+.108,dy+.108,.126)
    SOLIDS.append([x,y,dx,dy,4.81,top-.026])

def approach():
    # OPP 7/221 and 7/2357. Upper landing sits above the sunken side gardens.
    landing(.025,9.647,11.492,12.828,9.821)
    stair(.025,9.647,12.828,14.109,9.821,9.135,4)
    landing(.025,9.647,14.109,20.42,9.135,8.961,tile)
    landing(.097,9.797,20.42,25.086,8.961,8.913,tile)
    stair(.097,9.797,25.086,27.544,8.913,8.084,7,[-4.76,-2.441,0,2.441,4.76])
    landing(.097,9.797,27.544,30.04,8.084,7.901,tile)
    for i in range(1,9):
        y=14.109+i*1.19
        z=9.135-(min(y,20.42)-14.109)*.02757-max(0,y-20.42)*.01029
        b(slate,.025,y,z+.002,9.598,.018,.006)
    for s in [-1,1]:
        parapet(5.367*s,16.806,.964,7.15,10.045)
        parapet(18.265*s,19.984 if s<0 else 19.821,24.946,.594,10.041)
        parapet(.087+s*5.36,26.372,.84,2.534,9.081)
    # Only the southeast wing has two stepped flights from the Mall.
    landing(-39.29,3.182,20.321,20.907,9.82)
    stair(-39.29,3.182,20.907,22.93,9.82,9.016,5,[-1.45,1.45])
    landing(-39.29,3.182,22.93,25.078,9.016,8.958)
    stair(-39.29,3.182,25.078,27.78,8.958,7.935,7,[-1.45,1.45])
    landing(-39.29,3.182,27.78,30.412,7.935,7.601)
    for i in [-1,1]:
        parapet(-39.29+i*1.806,21.885,.41,2.1,9.826)
        parapet(-39.29+i*1.806,26.412,.41,2.655,9.056)
    # The opposite door has a steadily rising paved approach.
    landing(39.687,3.194,20.31,20.879,9.826)
    landing(39.687,3.194,20.879,25.028,9.826,9.675)
    landing(39.687,3.194,25.028,38.31,9.675,9.223)
    landing(39.687,3.194,38.31,42.124,9.223,8.863)
    # Rear wing entries sit at different grades, also visible in the 2025 scan.
    landing(-39.495,3.195,-13.901,-15.04,9.823)
    stair(-39.495,3.195,-15.04,-16.585,9.823,9.137,4,[-1.439,1.439])
    landing(-39.495,3.195,-16.585,-18.65,9.137,9.112)
    stair(-39.495,3.195,-18.65,-21.19,9.112,7.951,7,[-1.439,1.439])
    landing(-39.495,3.195,-21.19,-23.618,7.951,7.882)
    stair(-39.495,3.195,-23.618,-27.698,7.882,6.545,9,[-1.439,1.439])
    landing(-39.495,3.195,-27.698,-29.32,6.545,6.203)
    landing(39.219,3.126,-13.91,-15.231,9.825,9.78)
    stair(39.219,3.126,-15.231,-18.061,9.78,8.749,7,[-1.392,1.392])
    landing(39.219,3.126,-18.061,-24.065,8.749,8.566)

def make():
    parts.clear();SOLIDS.clear();RAILS.clear()
    del TEXTS[2:]
    start('60  Liberal Arts')
    mass(0,3.171,50.82,17.038,22.672)
    mass(.029,-13.032,18.809,15.625,22.668)
    for s in [-1,1]:
        x=s*39.473
        mass(x,3.177,17.365,34.72,19.364)
        mass(s*28.102,3.177,5.565,5.14,19.368)
    # July 1952 second floor drawing. A central group of three and two runs of four.
    row=[-19.44,-15.834,-12.22,-8.599,-3.567,0,3.567,8.599,12.22,15.834,19.44]
    wallRun(0,11.683,50.826,row,entry='main')
    for u in [-5.351,-1.784,1.784,5.351]:ionic(u)
    b('506261 Bronze',-1.784,13.14,9.956,.694,.074,.437)
    b(lime,0,11.753,14.425,11.25,.199,1.046)
    TEXTS.append([1.784,13.145,9.985,.639,.225,'1938'])
    for u in [-5.351,-1.784,1.784,5.351]:
        b(lime,u,11.767,14.079,.905,.338,6.511)
    for z,h in [(14.091,.09),(14.744,.067)]:
        b(lime,0,11.743,z,11.32,.195,h)
    for i in range(-114,115):
        b(edge,.211*i,11.803,18.147,.102,.091,.089)
    for i in range(-5,6):
        x=3.59*i
        if abs(i)<2:continue
        b(buff,x,11.723,20.698,.64,.129,3.784)
        b(edge,x,11.787,22.067,.718,.181,.104)
    for i,name in enumerate('SHAKESPEARE HOMER CONFUCIUS WAGNER DANTE ARISTOTLE GOETHE MILTON VOLTAIRE PLATO MICHELANGELO'.split()):
        TEXTS.append([row[i],11.802,17.902,2.72,.266,name])
    start('61  South and north halls')
    for sign in [-1,1]:
        u=39.473*sign
        wallRun(u,20.537,17.365,[u-3.589,u,u+3.589],False,'south' if sign<0 else 'wing')
        wallRun(28.09*sign,5.771,5.44,[28.09*sign],False)
    # Side walk locations come from survey rings. The nominal wall plane is
    # slightly behind the envelope of the end piers and coping.
    for j,s in enumerate([-1,1]):
        start(str(62+j)+'  '+('Pollock end' if s<0 else 'Library end'))
        outer=[-3.178*s+i*3.651 for i in range(-3,4)]
        wallRun(-s*3.175,48.151,34.72,outer,False)
        # Inside the opposite wing's courts, three windows face each court.
        for side in [-1,1]:
            u=-s*3.177+side*9.944
            wallRun(u,-30.795,14.828,[u-3.609,u,u+3.609],False)
        # Main hall end has a narrow link in the lower levels.
        for side in [-1,1]:
            u=-s*3.171+side*5.537
            wallRun(u,25.41,5.963,[u],True)
        box(buff,-s*3.171,25.081,19.272,22.68,5.236,.672)
        b(lime,-s*3.171,25.487,22.446,5.227,.551,.29)
        wallRun(s*13.08,9.433,15.592,sorted([s*9.235,s*12.861,s*16.506]),True)
        orient(-s*pi/2)
    start('64  Fraser approaches')
    for s in [-1,1]:
        u=39.473*s
        wallRun(u,14.183,17.365,[u-3.58,u,u+3.58],False,'wing')
        wallRun(28.09*s,-.611,5.454,[28.09*s],False)
        u=17.371*s
        wallRun(u,5.348,16.067,[u-3.61,u,u+3.61])
    wallRun(-.029,20.845,18.809,[-3.61,0,3.61])
    orient(pi)
    start('65  Hipped roofs and vents');roofs()
    start('66  Stairways and terraces');approach()
    for a in parts.values():a.pop('Structure',None)
    return parts

if __name__=='__main__':
    counts={n:sum(len(f) for v,f in groups.values()) for n,groups in make().items()}
    print(counts,sum(counts.values()))
