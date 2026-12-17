"""Davey Laboratory, OPP 456. Metres above Old Main, +Y faces Pollock.
The 1968 sheets identify openings, masses and the connector to Osmond.
2025 LiDAR profiles set roof and landing heights. See References/davey.
"""
from kit import Kit,pi,sin,cos
from math import sqrt,hypot
X,Z,A=181.87576651,-22.51671906,-.7745
LAMP=(6.2,29.46,6.72)
SHOTS=[
 ['davey','Davey',4.38,52.73,7.35,3.172,23.35,12.159,59],
 ['dvsteps','Pollock',1.71,41.7,4.08,6.11,30.32,5.529,51],
 ['dvdoors','Doors',5.827,34.024,5.588,6.153,26.374,5.32,49],
 ['dvgarden','Terrace',20.59,31.87,5.196,10.78,29.324,5.759,63],
 ['dvwest','West',-33.41,13.038,4.654,-22.86,13.27,6.011,58],
 ['dvbridge','Bridge',27.514,29.365,4.79,27.399,14.34,7.794,66],
 ['dvservice','Court',20.992,-24.03,11.15,9.525,-4.314,10.364,68],
 ['dvdome','Domes',-5.23,20.512,27.248,-6.86,8.013,27.655,76],
 ['dvroof','Roof',38.26,54.86,79.47,1.452,1.417,19.279,56]]
SOLIDS=[]
RAILS=[]
TEXTS=[]
parts={}
F=3.709
H=16.646
T=25.19
CX=6.198
ROUTES=[['Davey Pollock steps',[[6.17,38.66],[6.17,26.83]],F],
 ['Davey west entrance',[[-32.5,13.575],[-22.96,13.575]],F],
 # The road surface here is 0.143 m above the bare DEM, consistent with
 # the 2025 flight medians within 6 cm on both sides of the lane divider.
 ['Davey bridge',[[25.6,24.1],[25.6,14.2],[25.6,1.5]],2.862],
 ['Osmond half of bridge',[[29.54,20],[29.54,3]],3.044]]
brick='d9c49e Brick'; seam='a19178 Joint'
stone='c0b7a6 Fieldstone'; trim='dcd8cc Trim'; dark='272e36 Iron'
charcoal='333c47 Iron'; spandrel='39414c Steel'; shadow='232c38 Steel'
silver='c8ccca Steel'; steel='788282 Steel'; brass='a58e5c Brass'
glaze='536675 Glass'; light='738487 Glass'; gray='797879 Slate'
gravel='807767 Fieldstone'; joint='69665f Joint'; paving='beb7a7 Paving'
white='f5f2e5 Steel'; offwhite='d9dcd7 Steel'; rubber='535552 Iron'
def start(n):
    global k
    k=Kit(n)
    parts[n]=k.groups
def b(m,x,y,h,w,d,t,r=0):
    k.group(m);k.box(x,y,h,w,d,t,r)
def slab(m,x,y,h0,h1,w,d):
    b(m,x,y,(h0+h1)/2,w,d,h1-h0)
def rod(m,p,q,r,n=6):
    k.group(m);k.rod(p,q,r,n)
def tube(m,x,y,z,r,t,top=None,n=14):
    k.group(m);k.cyl(x,y,z,r,t,n,top)
def orient(angle):
    c,s=round(cos(angle)),round(sin(angle))
    for vs,_ in k.groups.values():
        vs[:]=[(c*x-s*y,s*x+c*y,h) for x,y,h in vs]
def solid(x,y,w,d,h,lo=-3):
    SOLIDS.append([x,y,w,d,lo,h])
def mass(x0,x1,y0,y1,hi,lo=-3,roof=gravel,mat=brick):
    w,d=x1-x0,y1-y0
    x,y=(x0+x1)/2,(y0+y1)/2
    solid(x,y,w,d,hi,lo)
    if hi<7.5:
        slab(mat,x,y,lo,hi,w-.025,d-.025)
        return
    slab(mat,x,y,lo,hi-.102,w-.024,d-.024)
    b(roof,x,y,hi-.067,w+.006,d+.006,.134)
    for s in [-1,1]:
        b(silver,x+s*(w/2-.021),y,hi+.029,.178,d+.084,.163)
        b(silver,x,y+s*(d/2-.021),hi+.031,w+.125,.178,.167)
def structure():
    # Recessed vestibule at grade, main wing is three floors.
    mass(-23.566,23.105,16.286,27.607,H,7.146)
    mass(-23.556,4.159,16.288,27.592,7.18)
    mass(8.245,23.104,16.289,27.592,7.178)
    mass(4.152,8.248,16.274,25.989,7.235)
    mass(10.367,23.05,4.711,16.41,H)
    # Long lab wing, stepped fifth-floor frontage and projecting stair.
    mass(-22.167,9.644,-32.567,16.997,T)
    mass(-16.649,4.054,-32.832,-32.48,T)
    mass(-16.342,3.198,16.93,21.533,T,16.61)
    mass(9.458,10.421,-7.412,16.836,T)
    # Short mechanical enclosure on the roof and the taller lift overrun.
    mass(-16.46,-8.337,-32.812,-19.121,29.028,T-.15,gray)
    mass(-16.48,3.812,-19.29,.855,29.041,T-.147,gray)
    mass(1.833,10.397,-7.363,6.355,29.105,T-.114,gravel)
    mass(5.459,10.402,6.088,10.622,33.556,T-.154,gravel)
    # Front observatory deck, closed to ground-level traffic by the lab.
    for x0,x1,y0,y1 in [(-16.315,1.821,.843,6.363),(-16.31,5.441,6.363,10.658),(-16.303,10.333,10.658,16.906),(-16.331,3.184,16.903,21.499)]:
        b('d7d5cb Paving',(x0+x1)/2,(y0+y1)/2,T+.006,x1-x0,y1-y0,.086)

def axiswall(x0,x1,y,n,lo=0):
    # Small horizontal mortar recesses, visible on the contemporary photos.
    x=(x0+x1)/2
    for j in range(lo,n):
        b(seam,x,y-.006,3.433+j*4.256,x1-x0,.046,.026)
    if not lo:
        slab(stone,x,y-.05,-2,3.368,x1-x0,.158)
def band(x,y,n=3,first=0,w=1.547,stair=False,blinds=False):
    z0=4.429+first*4.252
    z1=6.566+(n-1)*4.252
    slab(shadow,x,y+.006,z0-.058,z1+.058,w+.102,.124)
    slab(spandrel,x,y+.059,z0,z1,w,.052)
    for s in [-1,1]:
        b(stone,x+s*(w/2+.035),y+.09,(z0+z1)/2,.075,.258,z1-z0+.191)
        b(steel,x+s*(w/2-.036),y+.103,(z0+z1)/2,.075,.097,z1-z0+.03)
    b(trim,x,y+.104,z0-.055,w+.15,.276,.114)
    b(stone,x,y+.087,z1+.062,w+.147,.264,.128)
    levels=2*(n-first)-1 if stair else n-first
    for j in range(levels):
        h=z0+j*(2.126 if stair else 4.252)+1.065
        tone=light if ((int(abs(x)*1.3)+j)%5 in [0,4]) else glaze
        b(tone,x,y+.099,h,w-.118,.033,2.072)
        b('596263 Steel',x,y+.158,h,.071,.09,2.104)
        for s in [-1,1]:
            b(steel,x,y+.156,h+s*1.03,w-.117,.079,.083)
        if blinds and j==0:
            for a in [-1,1]:
                for v in range(16 if a>0 else 24):
                    b('a2a99f Steel',x+a*(w*.25-.017),y+.121,h+.921-v*.077,w/2-.124,.009,.024)
        elif j%2==1 and not stair:
            b('a7aaa3 Steel',x,y+.119,h+.722,w-.145,.007,.507)
def sign(x,y,h,w,west=False):
    b(dark,x,y+.089,h,w,.148,w*.459,.02)
    for line,z,tw in [('DAVEY',.094,.454),('LABORATORY',-.083,.889)]:
        a,b_,angle=(-y-.169,x,pi/2) if west else (x,y+.169,0)
        TEXTS.append([a,b_,h+z*w,tw*w,w*.137,line,False,angle])
def entry(x,y,count=4,h=F):
    pitch=.932
    w=pitch*count
    b(dark,x,y+.035,h+1.55,w+.225,.104,3.08)
    for a in range(count):
        u=x+(a-(count-1)/2)*pitch
        b(glaze,u,y+.104,h+1.191,pitch-.09,.081,2.066)
        b(light,u,y+.107,h+2.672,pitch-.1,.08,.702)
        for s in [-1,1]:
            b(silver,u+s*(pitch*.5-.057),y+.181,h+1.149,.099,.102,2.292)
        for z,t in [(.124,.23),(1.022,.061),(2.228,.118)]:
            b(trim,u,y+.173,h+z,pitch-.04,.094,t)
        v=u+(.326 if a%2==0 else -.326)
        b(dark,v,y+.242,h+1.092,.076,.039,.39)
        rod(silver,(v,y+.338,h+.939),(v,y+.338,h+1.259),.023)
        for z in [.941,1.255]:rod(silver,(v,y+.223,h+z),(v,y+.346,h+z),.021)
    for j in range(count+1):
        b(steel,x+(j-count*.5)*pitch,y+.176,h+2.659,.069,.137,.802)
    for s in [-1,1]:
        b(trim,x+s*(w/2+.038),y+.146,h+1.513,.083,.193,3.06)
    for z in [.02,2.32,3.052]:
        b(trim,x,y+.179,h+z,w+.2,.201,.07)
def face():
    axiswall(-23.542,23.103,27.607,3,1)
    for j in range(14):
        band(CX+(j-8.5)*3.182,27.607,3,1 if j in (8,9) else 0,blinds=j in [7,10,11,12])
    for x in [2.88,9.51]:
        b(seam,x,27.616,11.812,.031,.066,9.406)
    entry(CX,25.993)
    for s in [-1,1]:
        x=CX+s*2.039
        slab(stone,x,26.866,F,7.13,.123,1.506)
    sign(12.568,27.612,6.985,1.576)
    # Short fifth-floor row, six windows, with roof parapet.
    for j in range(6):band(-14.689+j*3.09,21.536,5,3,.851)
    axiswall(-16.319,3.164,21.534,6,4)
    for a in [3.574,6.719,9.744]:band(a,16.981 if a<9.64 else 16.834,5,3,.994)
    # Bridge shares the adjacent Osmond footprint. The service lane remains open.
    points=[(23.01,5.622),(31.38,5.619),(32.094,16.338),(23.011,16.373)]
    for mat,lo,top in [(stone,7.051,7.127),(brick,7.125,16.337),(gravel,16.337,16.457)]:
        k.group(mat)
        k.loft([(a,c,lo) for a,c in points],[(a,c,top) for a,c in points])
    solid(27.534,10.99,9.05,10.75,16.457,7.051)
    b(silver,27.551,16.345,16.47,9.073,.15,.145)
    b(silver,27.212,5.631,16.47,8.386,.15,.145)
    for x in [25.129,27.721,30.293]:
        band(x,16.376,3,1,1.286,True)
    for y in [6.114,11.053,15.866]:
        b(stone,27.522,y,7.053,8.848,.239,.158)
    for x in [24.138,30.805]:
        b(shadow,x,10.911,7.019,.327,1.176,.161)
        b('ffeccb Globe',x,10.911,6.933,.243,.981,.031)


def eastwall():
    # Coordinates along a +X elevation run from the front towards the rear.
    axiswall(-27.578,-16.287,23.109,3)
    for y0 in [18.632,21.842,25.062]:
        band(-y0,23.117,3)
    axiswall(7.431,32.539,9.638,5)
    for y0 in [-27.57,-24.325,-21.08,-17.835,-14.59,-11.345,-8.1]:
        band(-y0,9.664,5,w=.977)
    band(3.812,10.422,5,1,1.444,True)
    band(.658,10.423,5,1,1.057)
    band(-1.673,10.424,5,1,1.05)
    entry(2.388,10.431,1)
    b(shadow,-2.497,10.426,5.115,2.634,.133,2.978)
    for j in range(23):
        b(steel,-2.497,10.508,3.857+.115*j,2.441,.089,.107)
    for j in [-1,1]:
        b(stone,-2.497+j*1.345,10.577,5.067,.163,.436,3.172)
        tube('f6c255 Steel',10*j*.138-2.5,11.144,F+.476,.067,1.009)
    b(shadow,-2.52,10.822,6.754,3.414,.909,.216)
    band(-19.229,3.211,5,3,.852)
    # Painted stair rail behind the fifth-storey stair glazing.
    for j in range(7):
        z=9.176+2.124*j
        b(steel,3.812,10.579,z,.99,.02,.027)
    for j in [-1,1]:
        b(silver,-5.38,10.685,19.707+j*6,.108,.097,.43)
    orient(-pi/2)

def westwall():
    axiswall(-32.557,16.84,22.169,5)
    for i in range(11):
        band(-27.434+i*3.231,22.169,5,w=.923,blinds=i in [9,10])
    band(11.26,22.176,5,1,1.426,True)
    entry(13.642,22.185,2)
    axiswall(16.982,27.587,23.572,3)
    for i in range(3):band(18.604+i*3.21,23.577,3,0,1.433,False,i==1)
    sign(26.649,23.576,6.61,1.412,True)
    band(19.23,16.349,5,3,.868)
    # Independent west porch with chamfered capital profiles.
    b(trim,13.681,24.892,7.093,6.581,5.417,.265)
    b(silver,13.682,24.897,7.225,6.649,5.453,.088)
    for u in [11.535,15.847]:
        pillar(u,26.667,.336)
        solid(-26.667,u,.333,.333,7.02,F)
    for x in [12.615,14.668]:downlight(x,24.033)
    orient(pi/2)

def rearwall():
    axiswall(-9.611,22.169,32.575,5,1)
    for u in [-6.968,19.312]:
        band(u,32.577,5,1,.926)
    for u in [-1.962,12.967]:
        band(u,32.847,5,1,1.231,u>0)
    # Two terminal stair and vestibule doors on the early sheets sit
    # under porches. Their present hardware and lighting are provisional.
    for u in [-7.131,19.5]:
        entry(u,32.583,2)
        b(trim,u,33.168,7.108,4.431,1.352,.186)
        b(silver,u,33.168,7.221,4.502,1.386,.061)
        downlight(u,33.277)
    axiswall(-23.026,-10.445,-4.712,3)
    for u in [-21.176,-18.001,-14.826,-11.651]:
        band(u,-4.682,3,0,.958)
    for u in [-29.569,-26.857]:
        band(u,-5.607,3,1,1.578,True)
    band(13.063,32.846,6,5,1.084)
    orient(pi)

def pillar(x,y,w=.413):
    slab(stone,x,y,3.613,6.56,w,.413)
    b(trim,x,y,6.515,w+.061,.461,.078)
    b(steel,x,y,F+.02,w+.029,.43,.104)
    # Concave haunch, widened as it meets the canopy.
    v=[(x-w/2,6.515),(x+w/2,6.515),(x+w/2+.055,6.694),
        (x+w/2+.183,6.831),(x+w/2+.563,6.988),
        (x-w/2-.563,6.988),(x-w/2-.183,6.831),(x-w/2-.055,6.694)]
    k.group(stone)
    for j in range(3):
        i=j+1
        k.extrude([v[-j%8],v[i],v[i+1],v[-i]],y-.225,y+.225)
def downlight(x,y):
    b(dark,x,y,6.897,.363,.36,.112)
    b('fff3cc Globe',x,y,6.831,.294,.283,.036)
def porch():
    b(stone,CX,30.075,7.064,8.763,5.621,.257)
    b(silver,CX,30.091,7.219,8.817,5.663,.085)
    b(steel,CX,32.902,7.117,8.745,.044,.037)
    for x in [2.825,9.546]:
        pillar(x,32.131)
        solid(x,32.131,.407,.419,7.014,F)
    for x in [4.641,7.783]:
        pillar(x,27.851,.309)
        solid(x,27.851,.31,.39,6.998,F)
    for x in [4.886,7.498]:
        for y in [27.114,30.023]:downlight(x,y)
    # Downpipe on the canopy's east edge and two small entry fittings.
    tube(steel,10.487,27.825,5.321,.051,3.245)
    rod(steel,(10.487,27.825,6.894),(10.247,28.113,7.127),.059)
    for z in [4.385,6.37]:b(silver,10.487,27.752,z,.137,.189,.07)

def deck(x0,x1,y0,y1,z):
    slab(paving,(x0+x1)/2,(y0+y1)/2,-.681,z,x1-x0,y1-y0)
def slope(x0,x1,y0,y1,h0,h1,m=paving,axis='x'):
    k.group(m)
    a=(x0,y0,h0);d=(x1,y1,h1)
    b_=(x1,y0,h1 if axis=='x' else h0)
    c=(x0,y1,h0 if axis=='x' else h1)
    k.poly([a,b_,d,c])
    for p,q in [(a,b_),(b_,d),(d,c),(c,a)]:
        k.poly([(p[0],p[1],0),(q[0],q[1],0),q,p])
def wall(x,y,w,d,top,barrier=True):
    slab(brick,x,y,0,top-.104,w,d)
    b(paving,x,y,top-.055,w+.039,d+.041,.11)
    if barrier:solid(x,y,w,d,top)
def flight(x,y,h,width,n,run,bottom,rails,west=False):
    d=run/n;rise=(h-bottom)/n
    for i in range(n):
        z=h-i*rise
        slab(paving,x,y+(i+.5)*d,0,z,width,d+.004)
        b(joint,x,y+(i+1)*d+.001,z-.043,width-.021,.015,.023)
        b('d2c9b7 Concrete',x,y+(i+1)*d-.018,z-.008,width-.01,.039,.012)
    for v in rails:
        u=x+v
        m=steel if west else silver
        for t in [.088,run-.093]:
            b(m,u,y+t,h+.426-rise*t/d,.043,.043,1.039)
        p=(u,y-.027,h+.981)
        q=(u,y+run+.036,bottom+.996)
        rod(m,p,q,.03,8)
        for j,(v2,z,t) in enumerate([(p[1],p[2],1),(q[1],q[2],-1)]):
            # Curved return at both ends.
            for l in range(4):
                def edge(k):
                    a=k*pi/8
                    return u,v2-t*.119*sin(a),z-.119+.119*cos(a)
                rod(m,edge(l),edge(l+1),.028,6)
            rod(m,edge(4),(u,edge(4)[1],z-.947),.023,8)
        if west:RAILS.append([-p[1],u,p[2]+.03,-q[1],u,q[2]+.03])
        else:RAILS.append([u,p[1],p[2]+.03,u,q[1],q[2]+.03])
def bench(x,y):
    # Black curved ends and individual slats, matching the Pollock benches.
    for j in range(8):
        b(dark,x,y+.204-.059*j,F+.46-.011*sin(j*pi/6),1.902,.046,.039)
    for j in range(9):
        b(dark,x,y-.207-.011*j,F+.495+.057*j,1.905,.039,.044)
    for v in [-.871,.871]:
        u=x+v
        for s in [-1,1]:
            rod(charcoal,(u,y+.282*s,F-.03),(u,y+.189*s,F+.442),.029)
        rod(dark,(u,y-.188,F+.377),(u,y-.31,F+.981),.026)
        b(dark,u,y,F+.39,.065,.529,.083)
        for i in range(9):
            def q(j):
                return u,y+.256*cos(j*pi/9),F+.43+.281*sin(j*pi/9)
            rod(charcoal,q(i),q(i+1),.022)
    solid(x,y,1.901,.536,F+.926,F)
def plant(x,y,h,r):
    # Leaf masses backed by the aerial bed. No image textures.
    for j in range(5):
        u=x+r*.34*cos(j*2.514)
        v=y+r*.29*sin(j*2.514)
        rr=r*(.571+.024*j)
        color=['465c33 Turf','596d3f Turf','435736 Turf','61703e Turf','4f6438 Turf'][j]
        tube(color,u,v,h+r*(.614+.062*j),rr,r*.71,rr*.706,7)
        tube(color,u,v,h+r*(1.099+.062*j),rr*.704,r*.299,rr*.221,7)
        tube(color,u,v,h+r*(.201+.063*j),rr*.51,r*.225,rr,7)

def terrace():
    deck(1.814,10.614,25.923,32.848,F)
    deck(10.61,24.223,29.111,32.414,F)
    slope(-24.445,1.839,29.509,32.482,2.39,F)
    slope(-24.42,1.819,32.507,33.071,2.478,F+.104,'c2b8a4 Paving')
    wall(16.951,32.679,15.594,.561,F+.036)
    # West retaining wall separates the level planting bed from the ramp.
    wall(-11.155,29.308,26.023,.368,F+.278)
    for x0,x1 in [(-23.982,1.799),(10.649,23.129)]:
        slab('708151 Turf',(x0+x1)/2,28.337,1.762,F-.044,x1-x0,1.575)
    for i,x in enumerate([-21.57,-18.24,-14.96,-11.85,-8.669,-5.482,-2.346,.485,10.995,14.213,15.778,18.635,21.967]):
        plant(x,28.452,F-.159,.622+.073*(i%3))
    for x in [12.466,15.432,18.507]:bench(x,29.653)
    # Nine approximate risers in two runs. Two rails per run leave a clear center.
    flight(CX,32.842,F,6.038,5,1.482,2.858,[-1.021,1.021])
    deck(3.175,9.223,34.317,35.705,2.858)
    flight(CX,35.701,2.858,6.025,4,1.205,2.265,[-1.021,1.021])
    for x in [2.916,9.481]:
        wall(x,34.771,.486,3.812,3.752)
    # Main lamp uses a shallow reflector rather than the traditional campus globe.
    u,v=7.929,38.574
    tube(dark,u,v,2.066,.205,.729,.097)
    tube(dark,u,v,4.775,.07,4.939,.045)
    tube(dark,u,v,7.139,.09,.311,.151)
    tube('f8e4ba Globe',u,v,7.354,.12,.215,.461)
    tube(dark,u,v,7.473,.473,.058,.462,20)
    # Hydrant beside the eastern edge of the planting strip.
    u,v=21.468,36.851
    yellow='cb9d3c Steel'
    tube(yellow,u,v,2.607,.116,.669)
    tube(yellow,u,v,2.883,.159,.208)
    tube('327664 Steel',u,v,3.038,.178,.136,.085)
    for s in [-1,1]:
        rod(yellow,(u,v,2.843),(u+s*.226,v,2.843),.069,9)
def sideground():
    deck(-27.378,-22.116,10.404,16.996,F)
    deck(-26.891,-23.511,16.98,27.598,F)
    wall(-27.073,22.261,.457,10.642,3.877)
    wall(-24.254,28.364,.44,1.571,3.978)
    wall(-28.193,11.564,1.707,.476,3.766)
    wall(-28.193,15.772,1.707,.476,3.766)
    flight(-25.68,27.59,F,2.318,7,1.904,2.408,[-.957,.958])
    slope(-26.831,-24.412,29.472,40.962,2.419,1.923,axis='y')
    wall(-27.093,31.294,.426,3.787,2.552)
    # Rise to the east terrace beside the Osmond passage.
    deck(23.093,24.247,27.081,29.163,F)
    wall(24.491,28.863,.491,7.164,F+.105)
    # The exit stair descends in -Y, so map its coordinates in rear().
    deck(10.359,13.371,-3.886,4.735,F-.014)
    deck(13.366,18.593,.756,4.731,F-.014)
    wall(14.427,4.512,8.115,.38,F-.061,False)
    for j in range(5):
        b('25282b Iron',18.543,1.109+.727*j,F-.335,.228,.287,.539)
def weststeps():
    flight(13.665,27.361,F,3.719,5,1.691,2.841,[-1.452,1.452],True)
    deck(11.807,15.511,29.033,29.755,2.843)
    orient(pi/2)
def rearsteps():
    flight(-23.649,-27.096,F,1.091,5,1.327,2.831,[])
    slope(-25.18,-23.079,-25.788,-17.043,2.831,2.596,axis='y')
    flight(-11.889,3.862,F-.014,3.032,4,1.181,2.984,[])
    orient(pi)


def dome(x,y,z,r,angle,clamshell=False):
    # Fitted hemisphere and drum. Slit shutter moves on two great-circle
    # ribs. The later low drum in the eastern bay has nested shell ribs.
    h0=T+.034
    tube(offwhite,x,y,(z+h0)/2,r-.094,z-h0,n=40)
    for a,t,w,m in [(h0+.064,.128,r-.027,steel),(h0+.171,.093,r+.011,white),
                    (z-.209,.127,r-.047,offwhite),(z-.078,.059,r+.025,shadow),
                    (z,.141,r+.039,white)]:
        tube(m,x,y,a,w,t,n=40)
    for i in range(8):
        u=pi*i/4
        rod(steel,(x+(r-.102)*cos(u),y+(r-.102)*sin(u),h0+.134),
             (x+(r-.102)*cos(u),y+(r-.102)*sin(u),z-.161),.014,5)
    def sph(a,t,r0):
        return (x+r0*cos(a)*cos(t),y+r0*sin(a)*cos(t),z+r0*sin(t))
    for i in range(40):
        a=2*pi*i/40;aa=2*pi*(i+1)/40
        for j in range(14):
            q=pi*j/28;qq=pi*(j+1)/28
            k.group(offwhite if i%9==0 else white)
            k.poly([sph(a,q,r),sph(aa,q,r),sph(aa,qq,r),sph(a,qq,r)])
        if i%5==0:
            for j in range(13):rod(silver,sph(a,j*pi/28,r+.002),sph(a,(j+1)*pi/28,r+.002),.012,5)
        if i%2==0:
            rod(rubber,sph(a,0,r+.039),sph(a,0,r+.064),.021,5)
    # Rim and tracks are actual strips over the dome, avoiding a painted slit.
    def pt(i,lateral,dr):
        a=i*pi/26
        q=sqrt((r+dr)**2-lateral**2)
        return x+q*cos(a)*cos(angle)-lateral*sin(angle),y+q*cos(a)*sin(angle)+lateral*cos(angle),z+q*sin(a)
    for i in range(20 if not clamshell else 26):
        w=.711 if not clamshell else 1.039
        for l in range(4):
            s=-w+.5*w*l;t=s+.5*w
            k.group('fbfaf4 Steel')
            k.poly([pt(i,s,.142),pt(i,t,.142),pt(i+1,t,.142),pt(i+1,s,.142)])
        for side in [-1,1]:
            u=w*side
            k.group(offwhite)
            k.poly([pt(i,u,-.029),pt(i+1,u,-.029),pt(i+1,u,.141),pt(i,u,.141)][::side])
            rod(silver,pt(i,u,.138),pt(i+1,u,.138),.026,5)
    if clamshell:
        for a in range(4):
            phi=angle+pi/2+a*.302
            for i in range(15):
                rod(steel,sph(phi,i*pi/30,r+.024),sph(phi,(i+1)*pi/30,r+.024),.024,6)
        for s in [-1,1]:
            a=sph(angle+pi/2*s,0,r-.062);q=sph(angle+pi/2*s,0,r+.105)
            rod(offwhite,a,q,.306,16)
            rod(silver,q,sph(angle+pi/2*s,0,r+.14),.143,14)
    # Small access hatch on the inward-facing side of the drums.
    s=-1 if y>12 else 1
    h=h0+min(1.846,z-h0-.269)/2+.114
    b(silver,x,y+s*(r-.112),h,1.103,.107,2*(h-h0)-.181)
    b(white,x,y+s*(r-.038),h,.979,.092,2*(h-h0)-.242)
    for dz in [-.538,.536]:
        b(steel,x+.483,y+s*(r+.016),h+dz,.111,.047,.086)
    b(steel,x-.387,y+s*(r+.038),h,.075,.072,.255)
    for j in range(5):
        a=(j-2)*.4*r
        width=2*sqrt(max(.1,(r-.081)**2-a*a))
        solid(x,y+a,width,.426*r,z+.422,h0-.014)
        solid(x,y+a,width*.724,.314*r,z+1.976,z+.293)

def observatory():
    for x,y,u,v in [(-16.341,.893,-16.34,21.521),(-16.35,21.509,3.211,21.51),
                      (3.206,21.509,3.206,16.93),(3.201,16.93,10.426,16.93),
                      (10.35,16.93,10.35,10.41)]:
        w=abs(u-x)+.268;d=abs(v-y)+.268
        a,c=(u+x)/2,(v+y)/2
        slab(brick,a,c,T-.05,T+1.228,w,d)
        b(silver,a,c,T+1.252,w+.066,d+.062,.094)
        solid(a,c,w,d,T+1.311,T-.036)
    for x in [-15.832,-15.663]:
        rod(silver,(x,1.681,T+.262),(x,20.473,T+.262),.068,8)
    for y in [1.15,20.423]:
        rod(silver,(-15.476,y,T+.256),(1.607,y,T+.256),.074)
    for y in [4,10.845,17.584]:
        b(steel,-15.748,y,T+.158,.402,.112,.265)
    for v in [4.089,8.583,13.084,17.587]:
        b('b2b5b5 Steel',-6.571,v,T+.054,19.039,.03,.013)
    dome(-11.863,16.985,27.855,2.682,-.135)
    dome(-1.465,16.949,27.147,2.848,1.464,True)
    dome(-6.436,7.389,27.796,2.703,2.558)
    # Small rooftop door from the elevator lobby.
    b(steel,3.756,6.427,T+1.255,1.725,.172,2.476)
    b(trim,3.756,6.553,T+1.224,1.592,.114,2.359)
    b(steel,3.079,6.654,T+1.149,.099,.099,.262)
    # Dark service roof with three raised exhaust banks and a lower open rack.
    for v in [-15.726,-9.073,-2.565]:
        b(rubber,-5.038,v,29.232,.987,4.386,.434)
        for s in [-1,1]:
            b(silver,-5.038+s*.482,v,29.443,.092,4.51,.107)
        for u in [-1.556,-.531,.508,1.543]:
            tube(steel,-5.021,v+u,29.567,.404,.28,n=10)
            tube(dark,-5.021,v+u,29.725,.339,.108,n=10)
    for i in range(18):
        b(seam,-15.914+1.116*i,-9.261,29.053,.026,19.896,.029)
    for y in [-30.706,-27.726,-24.746,-21.756]:
        b(rubber,-2.328,y,T+.243,10.535,.167,.447)
        for x in [-6.788,-2.844,2.035]:
            b(silver,x,y,T+1.32,.198,.209,2.643)
    for x in [-6.788,-2.844,2.035]:
        b(steel,x,-26.283,T+2.726,.166,9.525,.228)
    for x,y,h in [(6.287,-4.469,29.119),(7.673,8.164,33.579)]:
        tube(steel,x,y,h+.264,.416,.559)
        tube(silver,x,y,h+.614,.567,.177)
        tube(trim,x,y,h+.787,.574,.197,.131)
    # The aerial shows a slender mast and stays on the low roof.
    x,y=16.697,14.133
    tube(silver,x,y,20.164,.064,7.042,.036)
    for dx,dy in [(1.61,2.88),(-3.12,.21),(2.169,-3.144)]:
        rod(steel,(x,y,22.093),(x+dx,y+dy,H+.091),.016,5)
        b(stone,x+dx,y+dy,H+.097,.391,.334,.191)

def make():
    for p in [parts,SOLIDS,RAILS,TEXTS]:p.clear()
    start('150  Davey wings and rooflines');structure()
    start('151  Pollock entrance and Osmond bridge');face();porch()
    start('152  East service court');eastwall()
    start('153  West offices and stair');westwall()
    start('154  North laboratory elevation');rearwall()
    start('155  Front terraces and railings');terrace()
    start('156  Service landings');sideground()
    start('157  West steps');weststeps()
    start('158  Delivery stairs');rearsteps()
    start('159  Observatory and plant');observatory()
    for g in parts.values():g.pop('Structure',None)
    return parts
if __name__=='__main__':
    counts={n:sum(len(f) for v,f in gs.values()) for n,gs in make().items()}
    print(counts,sum(counts.values()),'triangles')
    print(len(SOLIDS),'solids',len(RAILS),'rails',len(SHOTS),'views')

