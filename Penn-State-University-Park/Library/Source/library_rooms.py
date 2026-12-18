"""Independent public interior studies, not measured floor plans.
See PublicSpaces.md for viewing positions and evidence. Mural uses an original
maritime motif. No photographic textures or branded artwork are embedded.
"""
from math import pi,sin,cos,sqrt
from random import Random
WOOD='66402b'
BRASS='ab8852'
CREAM='f0e6d3'
WHITE='fffdf7'
STEEL='677681'
GLASS='!c1dae3'
LIGHT='!fff3cf'

def chair(r,x,z,c='455975',s=1,wood=WOOD):
    r.box(x,z,.44,.54,.53,.10,c,True)
    for i in [-1,1]:
        for j in [-1,1]:
            r.box(x+i*.21,z+j*.21,.2,.043,.043,.4,wood)
        r.box(x+i*.21,z+s*.22,.7,.045,.05,.45,wood)
    r.box(x,z+s*.22,.806,.495,.078,.233,c)
def lounge(r,x,z,c):
    r.box(x,z,.24,.94,.83,.45,c,True)
    for i in [-1,1]:r.box(x+i*.411,z,.51,.148,.84,.29,c)
    r.box(x,z+.34,.615,.94,.175,.587,c)
    r.box(x,z-.069,.471,.643,.55,.1,c)
    r.box(x,z,.063,.84,.72,.126,'362f2d')
def table(r,x,z,w,d,c=WOOD):
    r.box(x,z,.749,w,d,.086,c)
    r.block(x,z,.395,w,d,.79)
    for i in [-1,1]:
        for j in [-1,1]:r.box(x+i*(w/2-.112),z+j*(d/2-.112),.35,.071,.07,.70,c)
def leafwall(r,x,z,Y,w,h):
    rng=Random(11)
    r.box(x,z,Y,w,.1,h,'2d5a32')
    for _ in range(188):
        u=rng.uniform(-.47,.47)*w
        r.box(x+u,z+rng.uniform(.07,.20),Y+rng.uniform(-.46,.46)*h,
              rng.uniform(.08,.27),.155,rng.uniform(.11,.39),
              rng.choice(['417641','386934','718a44','759649','577f38','9ba94f']))
def pot(r,x,z,h=0):
    r.rod(x,z,h,x,z,h+.52,.29,'9f8d7a',14)
    for i in range(12):
        t=i*2.4
        r.rod(x,z,h+.45,x+sin(t)*.34,z+cos(t)*.34,h+1.08+.28*sin(t*2),.087,['497643','668346','315f42'][i%3],5)
def panes(r,x,z,w,h,base=0):
    r.box(x,z,base+h/2,w,.1,h,GLASS)
    n=round(w/1.3)
    for j in range(n+1):r.box(x-w/2+w*j/n,z+.07,base+h/2,.053,.11,h,'47585e')
    for y in [.18,h*.74,h-.075]:r.box(x,z+.07,base+y,w,.11,.069,'47585e')
def star(r,x,z,y):
    r.rod(x,z,y,x,z,8.32,.014,'a89876',6)
    for j in range(36):
        a=2.39996*j
        t=(j+.5)/18-1
        dx,dz=cos(a)*sqrt(1-t*t),sin(a)*sqrt(1-t*t)
        u,v,h=x+dx*.71,z+dz*.71,y+t*.71
        r.rod(x,z,y,u,v,h,.013,'c7b598',5)
        r.rod(u,v,h,u+.21*dx,v+.21*dz,h+.21*t,.046,LIGHT,7)
def commons(r):
    r.spawn('commons',-.25,10.3,-1.705,.174)
    r.spawn('upper',-3.01,-9.7,pi/2,-.28,4.16)
    r.spawn('study',-12.57,9.25,-1.98,-.052)
    b=r.box
    r.floor(-5,0,0,30,26,'ded7cb')
    for x in (-20,10):b(x,0,4.25,.16,26,8.5,CREAM)
    for z in (-13,13):b(-5,z,4.25,30,.14,8.5,'e9e1d0')
    b(-5,0,8.52,30,26,.18,WHITE)
    for j in range(-12,13):
        b(.5,j,8.315,19,.105,.285,'b39573')
        for x in [-6.55,2.1,7.67]:
            if j%3==0:b(x,j,8.165,.17,.14,.021,LIGHT)
    for z in (5,-3.3,-10):star(r,2.5,z,6.02)
    for z in range(-12,13,4):
        b(9.16,z,4.168,.66,.57,8.336,WHITE,True)
        b(8.805,z,3.98,.08,.113,2.58,LIGHT)
        b(9.894,z,3.85,.06,2.6,5.7,GLASS)
        for t in (1.2,4.27,6.25):b(9.834,z,t,.092,2.72,.07,'3d5357')
    for z in (-9,-5,0,5,9):
        b(8.4,z,.403,1.06,2.9,.77,'2d899a',True)
        b(8.83,z,.944,.19,2.89,.655,'36929d')
        table(r,7.1,z,1.21,2.63,'f5efe1')
        for dz in (-.64,.64):chair(r,5.98,z+dz,'d39550',1,'777368')
    # West Pattee stair, two flights with a full resting landing and a
    # central rail. One uninterrupted width remains clear either side.
    r.stair(-3.15,4.84,.74,0,2.08,4.62,13,'c1c1bc')
    r.floor(-3.15,-.17,2.08,4.62,1.82,'adafad')
    r.stair(-3.15,-1.08,-5.18,2.08,4.16,4.62,13,'c1c1bc')
    r.floor(-5,-9.09,4.16,30,7.82,'aaa7a2')
    b(-3.15,-.17,1.001,4.62,1.815,2,'aca79f',True)
    for x in (-5.45,-3.15,-.85):
        for a,c,lo,hi in [(4.84,.74,0,2.08),(.74,-1.08,2.08,2.08),(-1.08,-5.18,2.08,4.16)]:
            for h in [.57,.98]:r.rod(x,a,lo+h,x,c,hi+h,.032,STEEL)
            for j in range(4):
                t=j/4;z=a+(c-a)*t;y=lo+(hi-lo)*t
                r.rod(x,z,y,x,z,y+.98,.029,STEEL)
                r.block(x,z+(c-a)/8,y+.59,.074,abs(c-a)/4,1.07)
    for left,right in [(-20,-5.45),(-.85,9.37)]:
        x=(left+right)/2;w=right-left
        b(x,-5.22,4.07,w,.22,.29,'7b7e80')
        b(x,-5.22,5.21,w,.1,.073,STEEL)
        r.block(x,-5.22,4.68,w,.12,1.04)
        for i in range(int(w)+1):b(left+i,-5.22,4.68,.038,.045,1.04,'607782')
    for j in range(3):panes(r,-14+j*9,-12.85,5.24,2.69,4.73)
    leafwall(r,.92,-5.04,2.1,3.44,2.93)
    b(.9,-5.211,1.96,3.8,.2,3.92,'bb7644',True)
    for i in range(2):
        x=1.0+3.11*i
        r.rod(x,-2.1,0,x,-2.1,.75,.065,'625849')
        r.rod(x,-2.1,.743,x,-2.1,.804,.61,WHITE,20)
        r.block(x,-2.1,.4,1.15,1.15,.8)
        for dz in [-1,1]:chair(r,x,-2.1+dz,'86a678',dz)
    # Vista into the next public corridor, access to the lower commons.
    for x,w in [(-8.3,23.4),(8.5,3)]:b(x,-12.84,1.98,w,.13,3.96,'ede5d7')
    b(5.21,-12.83,1.39,3.58,.18,2.78,'654535')
    for x in (4.4,6):b(x,-12.728,1.78,1.16,.048,1.43,'627782')
    r.sign(5.22,-12.7,3,1.13,.24,'EXIT','ffffff','266246')
    b(-14,0,3.78,11.95,26,.25,WHITE)
    b(-14,0,4.11,11.95,25.97,.43,'ad7951')
    for z in range(-10,13,4):
        b(-8.24,z,4.15,.81,.67,8.3,WHITE,True)
        for x in (-17,-13,-10):b(x,z,3.61,.18,2.6,.045,'!f4fcff')
    for z in (-1,3,7,11):
        table(r,-15.74,z,2.43,1.14,WHITE)
        for j in (-1,1):
            for k in (-1,1):chair(r,-15.74+.77*j,z+1.1*k,'80aba7' if j==1 else 'cd8444',k,'8e877d')
        b(-19.835,z,1.82,.18,3.8,3.27,GLASS)
        b(-19.71,z,1.82,.11,.062,3.27,'6e8182')
    r.sign(-14.65,-4.89,3.12,5.3,.45,'Collaboration Commons','ffffff','59456f')
    b(-14.5,-5.11,1.79,10.6,.2,3.59,'c7beb1',True)
    panes(r,-14.62,-4.89,8,2.55)
    b(-5.3,8.45,.52,3.49,1,1.04,'b57941',True)
    b(-5.3,8.45,1.064,3.58,1.09,.064,WHITE)
    r.sign(-5.3,8.966,.71,2.6,.29,'WELCOME','ffffff','574275')
    b(-5.48,8.49,1.4,.51,.095,.4,'20303b')
    b(4.25,8.41,1.3,3.48,.41,2.6,'42474d',True)
    for j in range(4):
        for k in range(2):b(3.01+.827*j,8.632,.86+.77*k,.809,.05,.747,['427d9d','30607a','386978','315173'][(j+k)%4])
    r.sign(4.24,8.674,1.41,2.78,.35,'Penn State Libraries','ffffff','315373')
    for x,z in [(-7.23,9.58),(4.27,-11.8),(-6.8,-3.07)]:pot(r,x,z)

def reading(r):
    r.spawn('reading',0,14.3,-pi/2,.062)
    r.spawn('lamps',1.12,7.4,-1.043,-.078)
    b=r.box
    r.floor(0,0,0,16,32,'897c64')
    b(0,0,6.23,16,32,.27,CREAM)
    for s in [-1,1]:
        b(8*s,0,3.1,.15,32,6.2,CREAM)
        b(7.843*s,0,1.37,.31,32,2.74,'49301e',True)
        for h in (.18,2.6,2.77,5.48,5.71,5.88):
            b(7.747*s,0,h,.51,32,.102,'5b3923' if h<3 else 'be9462')
        for z in range(-14,16,4):
            b(s*7.627,z,3.15,.22,1.61,4.78,'322a24')
            for j in range(3):
                for k in range(5):b(s*7.503,z+.48*(j-1),1.29+.879*k,.054,.42,.808,'!adb9ab')
            for y in [.32,1,1.68,2.36]:b(7.535*s,z+2,y,.32,2.24,.074,'402617')
            b(7.613*s,z+2,1.39,.294,2,2.18,'30281d')
            for j in [-1,1]:b(7.5*s,z+2+j,1.36,.34,.12,2.65,'6c4328')
        for x in [1.014,6.36]:b(s*x,0,.006,.11,31.97,.012,'b6a37d')
    for z in [-16,16]:b(0,z,3.1,16,.18,6.2,CREAM)
    b(0,-15.8,2.93,15.8,.32,5.84,'4c3525')
    panes(r,0,-15.58,4.29,5.05,.18)
    for x in [-6,-2.32,2.32,6]:b(x,-15.407,2.62,.147,.365,5.209,'392813')
    for z in [-13,-8,-3,2,7,12]:
        b(0,z,6.045,15.99,.38,.32,'e8d8bc')
        b(0,z,5.883,15.96,.26,.05,'b98b57')
        for x in [-3.69,3.69]:
            r.rod(x,z,4.66,x,z,5.94,.018,BRASS)
            for k in range(5):
                r.rod(x,z,4.462+k*.052,x,z,4.515+k*.052,.172+sqrt(k)*.132,LIGHT if k<4 else WOOD,16)
    for x in [-6.39,6.39]:
        for z in (9.53,15.1):
            b(x,z,2.99,.612,.67,5.98,CREAM,True)
            for h in [.196,5.487,5.74]:b(x,z,h,.69,.74,.21,'d1bb95')
    for s in [-1,1]:
        for j,z in enumerate([11.28,13.13]):
            for x in (2.52,3.52,4.52):lounge(r,x*s,z,'a05530' if (s==1)^bool(j) else '343e5a')
        pot(r,5.84*s,10.45)
        for z in [-11,-5,1,7]:
            x=s*3.85
            table(r,x,z,3.85,1.32,'5e3922')
            for i in [-1,0,1]:
                a=x+i*1.268
                for k in [-1,1]:chair(r,a,z+k*1.02,'56361f',k)
                r.rod(a,z,.787,a,z,.85,.142,BRASS)
                r.rod(a,z,.83,a,z,1.21,.026,BRASS)
                # Green glass reading lamps with curved shades and a warm lower edge.
                for j in range(4):
                    b(a,z,1.15+.037*j,.38,.239-.013*j*j,.043,'187248' if j<3 else '30895a')
                b(a,z,1.125,.343,.21,.018,LIGHT)
                if i!=0:b(a+.216,z+.42,.809,.24,.298,.032,'d4be96')

def stacks(r):
    r.spawn('stacks',0,7.5,-pi/2,0)
    b=r.box; rng=Random(72)
    r.floor(0,0,0,13,18,'817669')
    b(0,0,2.91,13,18,.18,'f1eee4')
    for z in (-9,9):b(0,z,1.4,13,.2,2.8,'dfd6c1')
    for s in (-1,1):
        b(s*6.49,0,1.4,.15,18,2.8,'dfd6c1')
        for x0 in (1.31,4.35):
            x=x0*s
            r.block(x,0,1.15,.77,11.91,2.3)
            b(x,0,1.15,.2,11.91,2.3,'494e50')
            for j in range(8):b(x,-5.963+1.705*j,1.15,.81,.047,2.3,'9d9e97')
            for i in range(7):
                b(x,0,.055+.37*i,.83,11.93,.041,'b9bdb5')
                if i==6:continue
                for j in range(7):
                    for k in range(13):
                        h=rng.uniform(.22,.354)
                        c=rng.choice(['6a3122','34486a','5d4534','345744','9c5941','bc994b','335b7a','c6bc98'])
                        z=-5.88+j*1.705+k*.128
                        b(x,z,.08+i*.37+h/2,.739,.117,h,c)
                        if k%4==0:b(x,z,.14+i*.37,.749,.11,.045,'e2d3ba')
            for s2 in [-1,1]:r.sign(x,s2*5.999,1.84,.537,.238,'STACKS','ffffff','3e5465',0 if s2==1 else pi)
        table(r,s*2.85,-8.19,2.32,.85,'c09260')
        b(s*2.85,-8.56,.93,2.35,.095,.47,'c09260')
        chair(r,s*2.85,-7.31,'454644')
    for x in (-3,0,3):
        for j in range(6):b(x,-7.4+2.85*j,2.77,.31,2.088,.072,'!f6fff8')

def cafe(r):
    r.spawn('paterno',-.24,8.01,-1.59,.015)
    b=r.box
    r.floor(0,0,0,12,20,'cbb89d')
    for s in (-1,1):
        b(6*s,0,1.86,.18,20,3.72,'e2d2b9')
        b(0,10*s,1.86,12,.18,3.72,CREAM)
    b(0,0,3.74,12,20,.18,'ebe2d3')
    panes(r,0,-9.79,11,3.28)
    for i in range(20):b(0,-9.5+i,.003,11.88,.009,.006,'a99478')
    for x in (-4.5,-1.4,1.4,4.5):
        for z in range(-8,9,2):
            r.rod(x,z,3.62,x,z,3.66,.094,LIGHT)
    for z in (-6.77,-.1,6.57):
        b(-1.82,z,1.83,.54,.58,3.66,'272e2c',True)
    b(-5.42,0,.34,.87,12,.52,'704333',True)
    b(-5.76,0,.878,.22,12,.75,'644331')
    r.sign(-5.842,0,2.161,12.192,1.7,'~waves~','fff7eb','bb8851',pi/2)
    for i in range(-3,4):
        z=1.68*i
        r.rod(-4.61,z,0,-4.61,z,.747,.052,STEEL)
        r.rod(-4.61,z,.741,-4.61,z,.802,.437,'ead5b7',20)
        r.block(-4.61,z,.4,.784,.784,.80)
        b(-3.54,z,.412,.445,.482,.11,'775338',True)
        b(-3.328,z,.74,.088,.462,.65,'8b6347')
        for i in (-1,1):
            for k in (-1,1):b(-3.54+i*.175,z+k*.18,.193,.047,.047,.386,'815738')
    for x,z,w,d in [(1.64,-.34,1.04,10.52),(3.45,5.15,4.46,1.07)]:
        b(x,z,.511,w,d,1.021,'a6724e',True)
        b(x,z,.99,w+.064,d+.077,.055,LIGHT)
        b(x,z,1.067,w+.14,d+.13,.118,'ffeddb')
    for x in (1.81,2.79,3.77,4.75):chair(r,x,6.322,'48342b')
    for z in (-4.2,-1.55,1.45):
        b(1.75,z,1.366,.538,.84,.47,'373835')
        b(1.71,z,1.55,.71,.966,.19,'757774')
        r.rod(2,z,1.63,2,z,2,.16,'604737',10)
        b(5.753,z,2.35,.179,2.44,.94,'3c453b')
        for j,h in enumerate(('COFFEE','ESPRESSO','TEA')):
            r.sign(5.651,z,2.6-.239*j,1.571,.196,h,'faeeda','394237',-pi/2)
    for z in (-4,-1,2,5):
        r.rod(1.7,z,2.59,1.7,z,3.58,.018,'382f29')
        r.rod(1.7,z,2.34,1.7,z,2.59,.163,LIGHT,14)
    pot(r,-5,-8.81)
    pot(r,4.74,-8.9)

studies=[('west','West Pattee · Collaboration Commons',(-19.59,9.57,-12.55,12.58),commons),
         ('reading','Pattee · Reading room',(-7.41,7.41,-15.1,15.5),reading),
         ('stacks','Pattee · Stacks',(-6.08,6.08,-8.56,8.56),stacks),
         ('paterno','Paterno · Library café',(-5.57,5.57,-9.47,9.46),cafe)]
