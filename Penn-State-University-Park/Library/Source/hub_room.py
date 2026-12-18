"""HUB-Robeson Center, selected public spaces around the monumental stair.

Local metres, +Z toward the entry. The atrium, older lobby and dining wing
are compressed into one study. This is not a surveyed floor plan. The two
stair lanes, bleachers, truss rhythm and storefront details follow the
photo set. Connections, distances, retail order and sightlines are estimates.

Onward State, 2015-03-03, The HUB Expansion In Photos and Power Ranking
The HUB's New Seating. The latter describes outlets on the wooden tiers.
Onward State, 2021-09-23, A Look Around The HUB's Newly Renovated Lounge.
Room 008 by the fish tank, opposite Sbarro and Panda Express.
Onward State, 2025-05-07, A Photographic Time Capsule Of Penn State.
Local photo index 423, 269, 425, 275, 268, 270-274 and 276-279.
"""
from math import pi, sin, cos, ceil

BOUNDS=(-21.75,21.75,-21.75,21.75)
UP=4.20
WHITE='f6f6f1'
BEAM='e3e7e3'
WALL='e7e2d8'
METAL='9da8ae'
DARK='303b43'
INK='1d3452'
BRICK='985d4b'
ASH='d9ae78'
OAK='b57b4d'
LIGHT='!fff1ce'
SKY='!d5edfa'


def build(r):
    _enclosure(r)
    _canopy(r)
    _stair(r)
    _entry(r)
    _aquarium(r)
    _lounge(r)
    _cafes(r)
    _bookstore(r)
    _commons(r)
    r.spawn('hub',0,18,-pi/2,.21)
    r.spawn('food',-.6,16.90,pi-.33,.018)
    r.spawn('gallery',0,-8.22,pi/2,-.226,UP)


def _post(r,x,z,h,rad,c,level=0):
    r.rod(x,z,level,x,z,h,rad,c,12)
    r.block(x,z,(h+level)/2,rad*1.72,rad*1.72,h-level)


def _pot(r,x,z,y,scale=1):
    # Plants cast in a few broad tapered families of leaves.
    top=y+.54*scale
    r.rod(x,z,y,x,z,top,.34*scale,'ddd6c3',9)
    r.block(x,z,(y+top)/2,.61*scale,.61*scale,top-y)
    for i in range(7):
        a=i*2.4
        length=(.45-.048*i)*scale
        r.rod(x,z,top-.03,x+cos(a)*length,z+sin(a)*length,
              top+(.29+i*.098)*scale,.118*scale,('37634b','699457','4c8150')[i%3],5)


def _rail(r,x,z,X,Z):
    """Open steel guard along a gallery edge. One collider under the cap."""
    n=ceil(max(abs(X-x),abs(Z-z))/1.4)
    r.block((x+X)/2,(z+Z)/2,UP+.55,abs(X-x)+.08,abs(Z-z)+.08,1.10)
    for i in range(n+1):
        u,v=x+(X-x)*i/n,z+(Z-z)*i/n
        r.box(u,v,UP+.54,.068,.068,1.08,METAL)
    for h,rad,c in [(1.08,.04,DARK),(.93,.025,METAL),(.58,.018,METAL),(.14,.024,METAL)]:
        r.rod(x,z,UP+h,X,Z,UP+h,rad,c,6)


def _enclosure(r):
    b=r.box
    r.floor(0,0,0,44,44,'d9d6ca')
    # Large light terrazzo fields and subtle control joints. Patterned tile
    # maps the transition from the original hall to the open atrium.
    for j in range(-10,11):
        b(2*j,0,.001,.016,44,.002,'bdb9ae')
        b(0,2*j,.002,44,.016,.002,'c2beb3')
    for x in (-2.8,2.8):
        b(x,16.3,.004,.14,11.4,.004,'938875')
    for z in (11.8,15.8,19.8):
        for x in (-2,0,2):
            b(x,z,.004,.58,.58,.006,'876154' if x==0 else 'b0937b')
    # First floor above the tech seating and along both sides. Preserve
    # continuous overhead clearance for all of the food court.
    r.floor(0,-14.45,UP,44,15.1,'e2ddd0')
    b(0,-14.45,3.925,44,15.1,.27,WHITE)
    for s in (-1,1):
        r.floor(s*18.5,7.55,UP,7,28.9,'e2ddd0')
        b(s*18.5,7.55,3.925,7,28.9,.27,WHITE)
        b(s*22.09,0,6.35,.20,44.2,12.70,WALL)
        b(s*15.08,7.55,3.84,.22,28.9,.7,WHITE)
        _rail(r,s*15.04,-6.9,s*15.04,21.96)
        _rail(r,s*7.20,-6.96,s*15.04,-6.96)
        b(s*11.1,-6.94,3.84,7.8,.19,.7,WHITE)
        for z in (-16,-6.9,2.5,11.7,20.7):
            _post(r,s*13,z,12.89,.25,WHITE)
        # White piers, charcoal vent grilles and framed office windows.
        for i in range(7):
            z=-5+i*4.08
            b(15.04*s,z,3.84,.15,1.52,.24,'697479')
            b(s*21.93,z,6.2,.12,3.92,3.9,'667982')
            for k in (-1,0,1):
                b(s*21.84,z+k*1.26,6.28,.075,1.20,3.46,('aec2c8','97afb9','a9bbbe')[(i+k)%3])
            b(s*21.74,z,7.20,.09,3.91,.074,WHITE)
        b(s*18.55,7.5,8.52,7.10,29,.30,BEAM)
        b(s*15.06,7.5,8.96,.23,29,1.04,WALL)
        for i in range(14):
            z=-5.91+i*2.07
            b(s*15.08,z,10.92,.11,2.07,2.87,'!c6e1ea')
            b(s*14.96,z,10.92,.105,.10,3.0,WHITE)
        b(s*14.95,7.5,11,.13,29,.08,WHITE)
        for z in (-4.5,0,4.5,9,13.5,18):
            b(s*18,z,8.35,2.1,.37,.035,LIGHT)
    # Backlit curtain wall behind the upper seating tier, as seen from the
    # entry. Slim vertical mullions and diagonal glazing braces.
    b(0,-22.08,2.08,44,.2,4.16,WALL)
    for i in range(22):
        x=-21+i*2
        b(x,-22.04,8.55,2,.10,8.7,SKY if i%3 else '!cce5f3')
        b(x,-21.96,5.36,1.98,.08,2.32,('b4cbd0','c1d5d6','bcd4de')[i%3])
        b(x-1,-21.86,8.50,.087,.22,8.61,METAL)
        if i%3==1:
            r.rod(x-1,-21.74,6.54,x+1,-21.74,10.15,.038,METAL,6)
    for h in (4.28,6.54,10.16,12.44):
        b(0,-21.80,h,44,.23,.105,BEAM)
    # Tech lounge ceiling. One warm linear luminaire in each bay.
    for z in (-9,-13,-17,-20.5):
        for x in range(-18,19,6):
            b(x,z,3.752,3.65,.22,.048,LIGHT)


def _canopy(r):
    """Parallel trusses, compression chords and sawtooth daylight strips."""
    b=r.box
    for s in (-1,1):
        b(11.4*s,-5.1,12.98,7.2,33.8,.24,'e7e5d9')
        b(18.5*s,-14.5,12.98,7.0,15,.24,'e7e5d9')
    # Staggered glazing, with diagonal bars under each bay. White faceted
    # webs are intentionally sparse to keep the silhouette readable.
    b(0,-5.1,13.07,15.6,33.8,.14,SKY)
    for k in range(-4,5):
        b(k*1.95,-5.1,12.91,.095,33.8,.25,WHITE)
    for i in range(7):
        z=11.75-i*5.6
        b(0,z,12.85,30,.145,.26,WHITE)
        b(0,z,11.23,26.18,.17,.18,BEAM)
        for j in range(10):
            x=-13+j*2.6
            r.rod(x,z,11.26,x+1.30,z,12.82,.068,WHITE,6)
            r.rod(x+1.30,z,12.82,x+2.6,z,11.26,.068,WHITE,6)
        if i<6:
            for j in range(4):
                x=-7.8+j*3.9
                b(x+1.95,z-2.8,12.90,3.9,.085,.14,WHITE)
                r.rod(x,z,12.84,x+3.9,z-5.6,12.84,.084,WHITE,6)
            for s in (-1,1):
                r.rod(s*13,z,11.28,s*13,z-5.6,12.79,.057,BEAM,6)
                b(s*11.5,z-2.8,12.74,1.10,.15,.095,LIGHT)
    for x in (-13,-5.2,0,5.2,13):
        b(x,-5.1,11.20,.108,33.8,.114,BEAM)
    for s in (-1,1):
        b(15.1*s,-5.1,12.60,.35,33.8,.65,BEAM)
        b(19*s,-14.5,12.41,.23,15,.75,WHITE)


def _stair(r):
    b=r.box
    # Nine wide timber seating tiers, with metal outlets and black reveals.
    r.stair(0,1.2,-6.9,0,UP,9.60,9,ASH)
    for i in range(9):
        y=(i+1)*UP/9
        z=1.2-.9*i
        # A deep seat requires a hop. Block entry below its front face.
        r.block(0,z-.45,y/2,9.6,.90,y)
        b(0,z+.008,y-.245,9.6,.016,.419,'bc8f63')
        b(0,z+.019,y-.061,9.58,.03,.026,'805532')
        for x in (-3.1,0,3.1):
            b(x,z+.021,y-.29,.164,.022,.11,'63534a')
            b(x-.032,z+.036,y-.29,.034,.009,.053,'26262b')
            b(x+.032,z+.036,y-.29,.034,.009,.053,'26262b')
        for x in (-3.55,-1.18,1.18,3.55):
            b(x,z-.48,y+.002,.008,.79,.003,'ab764b')
    for s in (-1,1):
        r.stair(6*s,1.2,-6.9,0,UP,2.4,27,'c4c3b9')
        for u in (4.80,7.19):
            x=u*s
            for h,rad in ((1.01,.046),(.86,.022),(.40,.02)):
                r.rod(x,1.30,h+.12,x,-6.90,UP+h,rad,METAL)
            for j in range(10):
                z=1.2-j*.9
                y=j*UP/9
                r.rod(x,z,y,x,z,1.08+y-.007*j,.036,METAL)
                if j<9:
                    r.block(x,z-.45,y+.68,.069,.90,1.30)
            if u>7:
                # Close the solid cheek of each flight to the dining aisle.
                for j in range(27):
                    y=(j+1)*UP/27
                    b(s*7.23,1.05-.3*j,y/2,.07,.3,y,'dfded7',solid=True)
    # No underneath access to the seating tiers. Keep the rear aisle open.
    b(0,-6.91,1.89,14.41,.12,3.78,'ded8cc',solid=True)
    # Inlaid blue and brass medallion on the approach. The campus seal's
    # tiny lettering is omitted rather than reproduced inaccurately.
    for i,(rad,c) in enumerate(((1.71,'b8a17c'),(1.64,INK),(1.29,'b8a17c'),(1.25,'dcd3bd'))):
        r.rod(0,4.7,.006+i*.006,0,4.7,.011+i*.006,rad,c,40)
    for x in (-.52,-.26,0,.26,.52):
        b(x,4.76,.032,.125,.65,.005,INK)
    for z in (4.38,5.14):
        b(0,z,.032,1.51,.112,.005,INK)
    for j in range(5):
        b(0,4.27-j*.085,.032,1.34-.25*j,.085,.005,INK)


def _entry(r):
    b=r.box
    # Original tiled hall. Brick-framed windows, clock, green ledges and the
    # blue and green values banners are distinct from the extension.
    b(0,16.9,12.95,30,10.2,.24,BEAM)
    for s in (-1,1):
        b(10*s,16.9,3.95,10,10.2,.30,WHITE)
        b(10*s,16.9,8.70,10,10.2,9.20,WALL)
        b(13.52*s,22.08,1.95,17,.20,3.90,'c49a7d')
        b(s*5.13,11.81,6.25,.52,.6,12.50,WHITE,solid=True)
        b(s*5.13,11.81,.54,.62,.70,1.08,'ad9a83',solid=True)
        b(s*5.13,11.44,2.51,.23,.13,.70,LIGHT)
        b(s*5.13,11.44,2.10,.28,.14,.10,METAL)
        b(s*5.13,11.44,2.91,.28,.14,.10,METAL)
        b(3.6*s,21.90,6.08,2.73,.20,12.16,'!cedfe8')
        b(2.27*s,21.77,5.45,.55,.56,10.9,BRICK)
        b(s*3.66,21.69,4.2,2.30,.71,.79,WHITE)
        for x in (3.00,4.28):
            _pot(r,s*x,21.35,4.59,1.19)
        b(s*4.87,17,4.14,.34,10,.42,BEAM)
        b(s*4.87,17,7.61,.38,10,.72,BEAM)
        b(s*4.90,17,5.95,.19,9.96,2.90,'7d888b')
        for i in range(7):
            b(s*4.78,12.55+1.50*i,5.95,.15,.11,2.94,WHITE)
        b(s*4.80,17.03,5.20,.16,10,.13,BEAM)
        b(s*4.97,17,9.38,.18,10,2.69,'!d1e7ee')
        for z in (14,17,20):
            b(s*4.76,z,9.38,.64,.22,2.69,WHITE)
        # Fabric hanging banners, Blue and Kelly green.
        color='2b7f67' if s<0 else '2e4b98'
        x=3.48*s
        b(x,11.91,8.34,1.68,.035,5.26,color)
        b(x,11.91,5.62,1.48,.035,.19,color)
        b(x,11.91,5.43,1.08,.035,.20,color)
        b(x,11.91,5.27,.57,.035,.13,color)
        for j in (-1,1):
            b(x+j*.73,11.94,8.34,.017,.035,5.11,'cedbee')
            b(x+j*.69,11.91,11.60,.024,.024,1.60,METAL)
        r.sign(x,11.956,9.48,1.43,.33,'PENN STATE',WHITE,color)
        r.sign(x,11.956,7.42,1.43,.36,'VALUES' if s<0 else 'INTEGRITY',WHITE,color)
        r.sign(x,11.866,8.56,1.47,.36,'PENN STATE',WHITE,color,pi)
        b(x,11.91,10.92,1.90,.072,.068,METAL)
        b(s*3.50,21.03,.23,1.73,.67,.46,'ad6a51',solid=True)
        b(s*3.50,21.03,.48,1.76,.72,.08,ASH)
    for h in (3.3,6.12,9.41,11.28,12.05):
        b(0,21.66,h,9.93,.18,.13,WHITE)
    for j in range(4):
        x=-1.44+j*.96
        b(x,21.84,1.52,.94,.19,3.04,'6a9db4')
        b(x,21.71,1.41,.83,.10,2.31,'a9c1c6')
        b(x,21.58,1.01,.85,.05,.065,METAL)
        b(x+.46,21.57,1.49,.07,.10,2.98,DARK)
    b(0,21.78,4.36,4.12,.34,2.60,WALL)
    b(0,21.95,9.1,4.01,.14,6.99,SKY)
    b(0,21.69,8.86,.114,.17,6.32,WHITE)
    b(0,20.86,.01,4.11,1.54,.016,'36414d')
    r.rod(0,21.55,4.33,0,21.41,4.33,.45,DARK,24)
    r.rod(0,21.40,4.33,0,21.405,4.33,.398,WHITE,24)
    for a in (.91,2.54):
        r.rod(0,21.37,4.33,.32*cos(a),21.37,4.33+.32*sin(a),.024,DARK,5)
    for h in (7.9,11.85):
        b(0,11.8,h,10.45,.66,.48,BEAM)
        b(0,11.8,h-.26,9.72,.7,.064,OAK)
    for x in (-3,0,3):
        b(x,16.87,12.82,2.65,9.8,.06,SKY)
    for z in (12.1,15.4,18.7,21.95):
        b(0,z,12.62,10,.155,.42,WHITE)


def _aquarium(r):
    """A short return on the lounge wall. Coral is low-poly proxy scenery."""
    b=r.box
    x=-4.88
    z=18.61
    width=4.52
    b(x-.64,z,1.90,.29,width,3.8,'dcc6a4',solid=True)
    b(x,z,.36,1.10,width,.72,'ba9b70',solid=True)
    b(x,z,2.92,1.10,width,1.76,'dbc7a5',solid=True)
    b(x-.43,z,1.39,.12,width,1.39,'!183471')
    b(x-.19,z,1.39,.03,width,1.39,'!0f2459')
    b(x,z,.81,1.1,width,.12,'!5550a2')
    b(x,z,2.017,1.1,width,.06,'!659cff')
    for side in (-1,1):
        b(x,z+side*width*.5,1.39,1.10,.053,1.42,'305b8e')
    # The prominent wavy trim frames the two tanks. Slim dividers keep the
    # aquarium open to sight without needing per-pixel transparent glass.
    for i in range(26):
        v=z+width*((i+.5)/26-.5)
        off=.047*sin(i*.455)
        for h,d in ((.758,.19),(2.13,.286)):
            b(x+.05,v,h+off,1.13,width/26+.0001,d,'172334')
    for k in (-1,0,1):
        b(x+.57,z+k*width/2,1.41,.069,.052,1.35,'233749')
    r.block(x,z,1.37,1.10,width,1.44)
    for j in range(21):
        v=z-2.1+.205*j
        u=x+.06+.09*sin(j*7)
        h=.96+.35*(.5+.5*cos(j*1.21))
        col=('7a558d','!8453b6','!5a87dd','!cc78a3','!7769c4','!8a6bd7')[j%6]
        r.rod(u,v,.846,u+.035,v,h,.16,col,7)
        for s in (-1,1):
            r.rod(u,v,h-.04,u+.08,v+s*.095,h+.23+.08*sin(3.5*j+s),.047,col,5)
    for j in range(8):
        v=z-1.82+j*.50
        h=1.68+.19*sin(4.77*j)
        c=('!f7b144','!9cc9ff','!ffe076')[j%3]
        r.rod(x+.37,v-.066,h,x+.37,v+.068,h,.052,c,7)
        b(x+.37,v+.077,h,.016,.024,.096,'e2eaf4')
        b(x+.37,v-.102,h,.039,.059,.103,c)
    r.sign(x+.56,z,2.81,3.34,.40,'THE AQUARIUMS','563822','dbc7a5',pi/2)
    r.sign(x+.56,z,2.49,2.42,.20,'Gift of the Class of 1999','705737','dbc7a5',pi/2)
    b(-4.92,21.47,1.88,1.02,1.21,3.76,WALL,solid=True)
    r.sign(-4.38,21.43,1.72,.87,1.33,'OCEANOGRAPHY',WHITE,'227083',pi/2)


def _lounge(r):
    b=r.box
    b(-13.44,11.78,1.9,17.03,.175,3.8,WALL,solid=True)
    b(-4.98,12.64,1.9,.17,1.83,3.8,WALL,solid=True)
    b(-4.98,14.99,3.3,.17,3,.98,'294865')
    r.sign(-4.86,14.99,3.27,2.68,.47,'008   •   LOUNGE',WHITE,INK,pi/2)
    b(-13.36,16.91,.006,16.57,9.95,.008,'778893')
    for x in (-8,-12,-16,-20):
        for z in (13.74,17,20.21):
            b(x,z,3.78,2.1,.34,.035,LIGHT)
    # Twin pool tables. Blue cloth, ivory sights and six pockets.
    for x in (-9.1,-13.8):
        z=16.7
        b(x,z,.58,1.49,2.76,.49,INK,solid=True)
        b(x,z,.833,1.28,2.54,.04,'365889')
        for s in (-1,1):
            b(x+s*.707,z,.863,.102,2.84,.111,WHITE)
            b(x,z+s*1.36,.863,1.42,.107,.111,WHITE)
            for d in (-1,0,1):
                u,v=x+s*.613,z+d*1.25
                if d:b(u,v,.18,.14,.14,.36,DARK)
                r.rod(u,v,.847,u,v,.927,.081,DARK,8)
        for j in range(7):
            b(x+sin(j*2.8)*.36,z+cos(j*4)*.84,.892,.072,.072,.072,
              ('c63935','ffd361','fffbe6','4474d0','26272b','4cbc80','a75532')[j])
        r.sign(x+.751,z,.62,1.18,.21,'PENN STATE',WHITE,INK,pi/2)
    # Small stage and overhead rig in the former Break Zone.
    r.floor(-20.17,16.87,.30,3.6,7.66,'594338')
    b(-21.83,16.89,1.95,.17,7.65,3.7,'202832')
    for v in (-1,1):
        for i in range(6):
            b(-21.65+.10*(i%2),16.89+v*(2.25+i*.24),1.96,.27,.24,3.31,INK)
    b(-18.65,16.91,3.44,.14,7.59,.12,DARK)
    for j in range(5):
        b(-18.68,14.36+1.28*j,3.21,.31,.18,.32,DARK)
        b(-18.84,14.36+1.28*j,3.23,.038,.154,.215,LIGHT)
    for i,x in enumerate((-7.15,-10.56,-15.04)):
        b(x,21.06,.27,2.63,1.04,.54,'345570',solid=True)
        b(x,21.47,.69,2.63,.28,.57,'33516c',solid=True)
        b(x,21.86,2.15,2.64,.17,1.53,'452e28')
        b(x,21.75,2.15,2.46,.08,1.36,('385465','335372','214256')[i])
        for k in range(7):
            b(x-1+.333*k,21.68,2+.19*sin(k*2.1+i),.303,.08,.60+.30*cos(k*3.29),
              ('89c4bc','a2c2d6','459199','5478a3')[(k+i)%4])
    for x in (-7.15,-9.74,-12.33,-14.92,-17.51):
        b(x,11.94,1.79,2.53,.14,2.97,'b5c1c6')
        b(x,12.02,1.76,2.39,.049,2.83,'e7eff0')
        b(x,12.085,.36,2.43,.13,.09,'7a8285')
    _pot(r,-17.26,20.77,0,1.21)


def _shop(r,x,z,width,title,fg,fascia,accent,face,style):
    """A recessed service bay. Positive face means the store faces right."""
    def b(u,v,y,w,d,h,color,solid=False):
        r.box(x-face*u,z+v,y,w,d,h,color,solid=solid)
    def label(u,v,y,w,h,text,tone,bg):
        r.sign(x-face*u,z+v,y,w,h,text,tone,bg,face*pi/2)
    # Projecting sign band and service counter. No kitchen behind it is
    # intended to be walkable. The two ends have solid returns.
    for s in (-1,1):
        b(3.07,s*(width/2-.075),1.895,6.15,.15,3.79,WALL,True)
        b(.16,s*(width/2-.121),1.49,.35,.28,2.98,BEAM,True)
        b(.13,s*(width/2-.121),.5,.43,.34,1.0,'ac9f8e')
    b(5.92,0,1.88,.17,width,3.76,accent,True)
    b(2.81,0,3.55,5.7,width,.36,'464549' if style=='grill' else WALL)
    b(.08,0,3.14,.40,width-.02,.86,fascia)
    b(-.147,0,2.71,.09,width-.12,.039,'8b6e51')
    label(-.142,0,3.14,width-.56,.58,title,fg,fascia)
    b(2.44,0,.51,1.18,width-.27,1.02,accent,True)
    b(2.39,0,1.055,1.35,width-.25,.082,DARK,True)
    b(1.838,0,.089,.056,width-.27,.13,'513a2a')
    b(1.833,0,.966,.056,width-.27,.035,LIGHT)
    # Register, white clamshells, drink machine and serving line.
    b(2.11,-width*.24,1.204,.24,.41,.22,DARK)
    b(1.974,-width*.24,1.27,.05,.41,.223,'31485b')
    b(1.94,-width*.24,1.27,.026,.344,.174,'!97bdce')
    for i in range(3):
        b(2.42,.05+i*.31,1.149,.43,.257,.092,'dbcfbf')
    b(2.51,width*.31,1.43,.54,.55,.67,'343644')
    b(2.22,width*.31,1.58,.05,.51,.28,'9e352a')
    b(4.91,0,.687,1.19,width-.33,1.37,'8c8982')
    b(4.79,0,1.4,1.44,width-.33,.077,'c5c7c3')
    b(5.35,0,2.44,.39,width-.60,.90,DARK)
    for j in (-1,0,1):
        m=(width-.68)/3
        b(5.131,j*m,2.443,.058,m-.07,.746,'!f7e7c7')
        b(5.09,j*m,2.66,.035,m-.18,.139,accent)
        for v in range(3):
            b(5.09,j*m,2.47-.123*v,.035,m*(.65-.115*v),.042,'765c4b')
    for j in (-1,0,1):
        v=z+width*.28*j
        if style=='grill':
            r.rod(x-face*1.49,v,3.35,x-face*1.49,v,2.65,.019,DARK,6)
            r.rod(x-face*1.49,v,2.57,x-face*1.49,v,2.79,.19,DARK)
            r.rod(x-face*1.49,v,2.545,x-face*1.49,v,2.58,.174,LIGHT)
        else:
            b(1.5,v-z,3.35,.25,.25,.044,LIGHT)
    if style=='wood':
        for j in range(12):
            b(1.829,(j-5.5)*(width-.43)/12,.538,.06,.036,.81,'765038')


def _cafes(r):
    b=r.box
    # Two older storefronts across the entry aisle from Lounge 008.
    b(13.52,11.78,1.9,17.04,.175,3.8,WALL,solid=True)
    _shop(r,5.13,14.39,5.03,'SBARRO','fff6da','a81638','99472d',-1,'plain')
    _shop(r,5.13,19.43,5.04,'PANDA   EXPRESS','ff524a','392521','982016',-1,'grill')
    # Service counters along the court. The locations along each wall
    # represent the photo collection, not an exact tenant directory.
    for i,(name,fg,col,panel,style) in enumerate((
            ('HIBACHI–SAN','ffc449','4d211f','a66b3d','wood'),
            ('SLIM CHICKENS','fffaf2','9c392d','973527','grill'),
            ('GRATE CHEE','f7a937','713d1f','e79d27','grill'))):
        _shop(r,15.30,-3.78+6.16*i,6.16,name,fg,col,panel,-1,style)
    _shop(r,-15.30,5.00,5.74,'STARBUCKS','ffffff','07503c','b47b4d',1,'wood')
    _shop(r,-15.30,9.79,3.84,'COW & COOKIE','fff9ef','34495c','c8a780',1,'plain')
    # A thin wall below the rail wraps each entry, with glazing above.
    for s in (-1,1):
        b(10.06*s,11.68,3.32,9.59,.27,.97,'c7bca5')
        b(10.06*s,11.51,3.82,9.59,.39,.16,WHITE)
        b(10.06*s,11.43,4.88,9.59,.31,.44,'aba88e')
        b(10.06*s,11.67,6.39,9.49,.14,2.56,'516770')
        b(10.06*s,11.58,6.99,9.55,.53,1.04,INK)
        b(10.06*s,11.27,7.58,9.74,.64,.21,ASH)
        b(10.06*s,11.71,9.53,9.10,.31,2.98,'9ab2bd')
        for i in range(6):
            x=s*(6.14+1.56*i)
            b(x,11.45,9.53,.12,.31,3.01,BEAM)
        b(10.06*s,11.48,10.18,9.18,.21,.095,WHITE)
        b(10.06*s,11.49,8.05,9.52,.61,.16,WHITE)
        # Segmented colour fields stand in for the changing lounge displays.
        b(10.06*s,11.56,1.54,7.68,.19,2.27,'adb7b9')
        b(10.06*s,11.44,1.54,7.51,.046,2.08,'e7efed')
        for i in range(20):
            x=s*(6.53+i*.37)
            a=.88+.22*cos(1.46*i)
            c=('5981af','43778f','58a4ab','98c4ac','6b9399')[(i+int(s))%5]
            b(x,11.397,.63+a*.45,.37,.046,a,c)
        _pot(r,s*6.28,10.88,0,1.17)
        _pot(r,s*14.09,10.88,0,1.17)
        for j in range(7):
            b((5.83+j*1.45)*s,11.50,5.78,.10,.18,1.37,BEAM)
            for k in (-.25,.25):
                b((5.83+j*1.45+k)*s,11.31,5.17+.103*sin(j*1.58+k),.68,.37,.41,
                  '527346' if k>0 else '74944b')
        r.sign(s*10.06,11.29,6.99,5.55,.58,
               'HUB GALLERY' if s<0 else 'HUB–ROBESON CENTER',WHITE,INK,pi)
    r.sign(-10.06,11.51,3.30,4.46,.54,'008   •   LOUNGE',INK,'c7bca5',pi)
    r.sign(10.06,11.51,3.30,4.46,.54,'HUB DINING',INK,'c7bca5',pi)
    r.sign(-10.06,11.38,2.02,3.66,.66,'THRIVE','295d74','e7efed',pi)
    r.sign(10.06,11.38,2.02,4.40,.49,'PENN STATE',INK,'e7efed',pi)
    # Close the shallow service void at the far end of each counter.
    for s in (-1,1):
        b(s*21.65,-6.79,1.87,.70,.17,3.74,WALL,solid=True)


def _bookstore(r):
    b=r.box
    b(-18.55,-6.82,1.90,6.90,.20,3.80,WALL,solid=True)
    b(-15.31,-2.35,3.11,.39,8.92,.99,'d7dee4')
    r.sign(-15.08,-2.35,3.12,7.86,.58,'PENN STATE  BOOKSTORE',INK,'d7dee4',pi/2)
    for z in (-5.45,-3.60,-1.75,.1):
        b(-18.41,z,3.73,4,.20,.077,LIGHT)
    for z in (-5.3,-3.36,-1.42,.52):
        # Folded clothing shelves on the back wall.
        b(-21.74,z,1.405,.44,1.92,2.81,'745339',solid=True)
        for j in range(4):
            b(-21.58,z,.51+j*.56,.69,1.88,.074,OAK)
            for k in (-1,0,1):
                b(-21.46,z+.58*k,.70+j*.56,.45,.54,.31,(INK,'ece2cf','62798a')[(j+k)%3])
    for j,z in enumerate((-4.99,-2.31,.37)):
        x=-17.93
        b(x,z,.94,3.28,1.07,.09,'614431')
        r.block(x,z,.48,3.28,1.07,.96)
        for s in (-1,1):
            for d in (-1,1):
                b(x+1.45*s,z+d*.41,.45,.087,.087,.90,DARK)
            b(x+.86*s,z,1.12,.68,.77,.27,INK if s<0 else WHITE)
        c=(WHITE,'77808a',INK)[j]
        b(x,z,1.34,.28,.54,.69,c)
        b(x,z,1.55,.31,.85,.25,c)
        r.sign(x+.165,z,1.52,.44,.10,'PENN STATE',INK if j!=2 else WHITE,c,pi/2)


def _table(r,x,z,y,high=False,wood=False):
    b=r.box
    h=1.08 if high else .74
    leg='838687'
    chair='e6a137' if high else ('c7986e' if wood else 'a8b3b7')
    if high:
        b(x,z,y+h,1.01,3.58,.10,'574d46')
        for s in (-1,1):
            b(x,z+s*1.47,y+.525,.94,.18,1.05,'685951')
        r.block(x,z,y+.56,1.01,3.58,1.12)
    else:
        r.rod(x,z,y+.69,x,z,y+.765,.66,'dedad2' if not wood else ASH,14)
        r.rod(x,z,y,x,z,y+.70,.071,leg,6)
        r.rod(x,z,y,x,z,y+.034,.37,leg,8)
        r.block(x,z,y+.38,1.16,1.16,.76)
    for s in (-1,1):
        for j in ((-1,0,1) if high else (0,)):
            u=x+s*(.87 if high else .94)
            v=z+j*1.08
            a=h-.29
            b(u,v,y+a,.439,.481,.059,chair)
            b(u+s*.196,v,y+a+.204,.048,.472,.364,chair)
            r.block(u,v,y+(a+.38)/2,.45,.482,a+.38)
            for t in (-1,1):
                b(u,v+t*.19,y+a/2,.043,.044,a,leg)
                b(u,v+t*.19,y+.023,.41,.05,.046,leg)


def _commons(r):
    b=r.box
    for s in (-1,1):
        # Keep the central passage and both stair approaches free.
        _table(r,s*9.68,5.62,0,True)
        for z in (-4.7,-1.76,1.1,9.54):
            _table(r,s*10.45,z,0,wood=True)
        for z in (-12.60,-16.48):
            _table(r,s*10,z,0,high=z==-16.48)
            _table(r,s*16.37,z,0,wood=True)
        # Group seating behind the stair, wall panels and media displays.
        for x in (3.95,11.45,18.80):
            b(s*x,-21.83,1.96,5.67,.20,3.44,INK,solid=True)
            b(s*x,-21.67,1.93,5.42,.19,3.08,'2c607f')
            for i in range(7):
                b(s*x+(i-3)*.73,-21.55,1.92+sin(i)*.35,.68,.079,1.6+.55*cos(3*i),
                  ('3989a1','458772','798cac','52b2a1','73688c')[i%5])
            b(s*x,-20.21,.46,4.71,1.28,.92,'917050',solid=True)
            b(s*x,-20.13,.95,4.93,1.59,.09,ASH)
            for i in (-1,1):
                b(s*x+i*1.24,-20.31,1.18,.10,.16,.44,METAL)
                b(s*x+i*1.24,-20.31,1.50,.96,.11,.59,DARK)
                b(s*x+i*1.24,-20.24,1.50,.90,.04,.53,'!4e829f')
        # First-floor planting and seating behind the glass curtain.
        for x in (1.4,3.05,4.70,9.45,17.39):
            _pot(r,s*x,-19.79,UP,1.33 if x>4 else 1.03)
        for x in (3.2,9.1,16.7):
            _table(r,s*x,-15.81,UP,wood=True)
        for z in (-9.48,-3.07,3.3,9.42,16.8):
            _table(r,18.44*s,z,UP,wood=z<4)
        _pot(r,s*16.85,12.97,UP,1.42)
        _pot(r,s*19.66,-6.28,UP,1.35)
        for z in (-15.1,-11.9):
            b(s*3.67,z,.241,3.65,1.01,.48,'325777',solid=True)
            b(s*3.67,z+(-.4 if z<-14 else .4),.68,3.65,.22,.52,'2e4862',solid=True)
        b(3.66*s,-13.5,.30,2.76,.77,.6,'ddd6ca',solid=True)
    r.sign(0,-7.001,2.78,4.01,.44,'TECH LOUNGE',INK,'ded8cc',pi)
