"""Central Pattee connector. Geometry interpreted from PSU 548 and 550.

The ornamental vault, glazed panel doors and rail family follow buch3.jpg.
The 2022 Onward State study guide adds a view of the white half-landing
walls, black stone stairs, bronze nosings, sash and wired-glass entry.
The ground finishes, lighting, riser count and door details are provisional.
Only the reading level and Mall entrance level are connected here.
"""
from math import pi, sin, cos


def build(r):
    b, rod = r.box, r.rod
    low, turn = -4.68, -2.34
    ivory, stone, trim, base = 'ede7d6', 'd7ccba', 'f7f1dc', '78695d'
    rail, bronze, iron, tread = '946039', 'ae874e', '242123', '39383b'
    ink='16394e'

    def guide(x,z,y,w,rows,angle,size=.245):
        """In-game directions. These do not transcribe historical signs."""
        u,v=sin(angle),cos(angle)
        h=len(rows)*size+.086
        def plate(offset,w,h,color):
            b(x+offset*u,z+offset*v,y,w if abs(v)>.5 else .029,
              w if abs(u)>.5 else .029,h,color)
        plate(.012,w+.072,h+.072,base)
        plate(.028,w+.032,h+.032,bronze)
        plate(.043,w,h,ink)
        for i,label in enumerate(rows):
            r.sign(x+u*.061,z+v*.061,y+((len(rows)-1)/2-i)*size,
                   w-.072,size,label,'fdf4de',ink,angle)
    # Explicit walkable surfaces. No upper slab at the well openings.
    r.floor(0,0,low,11,18.2,'c7baab')
    b(0,0,-.211,11,18.2,.076,'f2e9d7')
    for y in (low,0):
        r.floor(8.75,0,y,6.5,4.5,'36363a')
        for x in (6.40,7.34,8.28,9.22,10.16,11.10):
            b(x,0,y+.001,.006,4.48,.002,'505053')
        for j in range(-2,3):
            b(8.75,j*.9,y+.001,6.48,.006,.002,'505053')
    # Dark border and a pair of inlaid stone diamonds across the threshold.
    b(6.71,0,.004,1.52,3.04,.004,'a58676')
    for s in (-1,1):
        rod(6.71,.76*s,.005,6.71,.76*s,.007,.754,'817d77',4)
    # Bronze bowl pendant with three chains above the upper passage.
    for y,h,radius,c in ((2.398,.034,.025,iron),(2.435,.04,.046,base),
                          (2.477,.046,.104,iron),(2.517,.045,.158,base),
                          (2.563,.058,.205,iron),(2.601,.033,.22,bronze),
                          (2.625,.022,.202,'!fff1c1'),(3.414,.056,.069,iron)):
        rod(5.95,0,y-h/2,5.95,0,y+h/2,radius,c,18)
    for angle in [0,2*pi/3,4*pi/3]:
        rod(5.95+sin(angle)*.192,cos(angle)*.192,2.61,5.95,0,3.43,.007,iron,6)
    for j in range(-5,6):
        b(j,0,low+.001,.012,18.18,.002,'a39889')
    for j in range(-9,10):
        b(0,j,low+.001,10.98,.012,.002,'a39889')
    for s in (-1,1):
        for u,w,c in [(2.42,.12,base),(2.29,.025,bronze),(4.96,.19,base)]:
            b(u*s,0,low+.003,w,18.18,.005,c)
        for u,w,c in [(2.42,.12,base),(2.29,.025,bronze)]:
            b(0,u*s,low+.004,10.98,w,.006,c)
        for x in (-3.89,3.89):
            z=8.62*s
            b(x,z,low+2.17,.78,.78,4.34,ivory,True)
            for v,w,h,c in ((.08,.96,.16,base),(.23,.9,.14,stone),(.35,.86,.10,trim),
                            (3.68,.83,.08,stone),(3.78,.89,.12,trim),(3.92,.96,.16,stone),
                            (4.03,1.13,.1,trim)):
                b(x,z,low+v,w,w,h,c)
            b(x,0,-.37,.82,18.2,.32,ivory)
            b(x,0,-.545,.91,18.2,.045,stone)
        b(0,8.62*s,-.38,10.99,.85,.38,ivory)
        for x in (-3.6,3.6):
            b(x,9.015*s,low+2.22,3.8,.17,4.44,stone,True)
            b(x,8.9*s,low+.11,3.8,.07,.22,base)
            b(x,8.90*s,low+1.06,3.8,.08,.095,ivory)
        b(0,9.015*s,-.86,3.4,.17,1.38,stone)
    for z in (-6,-3,0,3,6):
        rod(0,z,-.185,0,z,-.94,.022,bronze)
        for a,h,radius,c in ((-.30,.10,.14,rail),(-.94,.075,.285,bronze),
                              (-1.04,.14,.28,'!ffeac0'),(-1.14,.06,.225,bronze)):
            rod(0,z,a-h/2,0,z,a+h/2,radius,c,16)

    def panel(x,z,y,frame,glass,opened):
        # Leaf spans local u, t is its thickness. The open leaves hug the jambs.
        def q(u,t,v,w,d,h,c,hit=False):
            if opened:
                b(x+u,z+t,y+v,w,d,h,c,hit)
            else:
                b(x+t,z+u,y+v,d,w,h,c,hit)
        q(0,0,1.36,1.125,.052,2.68,glass,True)
        for u in (-.514,.514):
            q(u,0,1.36,.105,.098,2.68,frame)
        entry=opened and y==0 and x<8
        if entry:
            # The wired panels extend nearly to the bottom of each leaf.
            q(0,0,.155,.93,.083,.29,frame)
            q(0,0,1.465,.026,.08,2.35,frame)
            for j in (-1,1):
                for k in range(-14,43):
                    h0=.31+k*.079
                    a0=max(.0,.31-h0)
                    a1=min(.92,2.61-h0)
                    if a0>=a1:
                        continue
                    t=-.028 if z>0 else .028
                    rod(x+j*(a0-.46),z+t,h0+a0,x+j*(a1-.46),z+t,h0+a1,.0014,'736c5a',4)
            r.sign(x-.17,z+(-.031 if z>0 else .031),1.52,.219,.057,'FIRE DOOR',
                   '8d2c22','fff0c7',pi if z>0 else 0)
        else:
            q(0,0,.362,.93,.083,.69,frame)
            q(0,0,1.69,.031,.08,2.015,frame)
        for v in ((.30,1.05,1.83,2.65) if entry else (.7,1.34,1.98,2.65)):
            q(0,0,v,.93,.084,.049 if v<2.5 else .10,frame)
        for f in (-1,1):
            if entry:
                for u in (-.491,.491):
                    q(u,f*.066,1.136,.05,.04,.075,bronze)
                q(0,f*.088,1.136,1.018,.028,.054,bronze)
                continue
            for u in (-.397,.397):
                q(u,f*.060,.36,.031,.04,.50,frame)
                q(u,f*.077,1.04,.08,.095,.147,bronze)
            for v in (.117,.604):
                q(0,f*.060,v,.8,.04,.031,frame)
            q(0,f*.118,1.04,.86,.038,.057,bronze)

    def doorway(x,z,y,direction,frame,opened):
        for s in (-1,1):
            b(x,z+s*1.268,y+1.39,.225,.135,2.78,frame,True)
            panel(x+direction*.60 if opened else x,z+s*(1.177 if opened else .575),
                  y,frame,'84959b' if opened else '647987',opened)
        b(x,z,y+2.774,.227,2.67,.147,frame)
        b(x,z,y+3.104,.062,2.52,.51,'899899')
        count=2 if x<8 and y==0 else 3
        for n in range(-count,count+1):
            b(x,z+n*1.267/count,y+3.104,.139,.115 if n==0 else .043,.52,frame)
        b(x,z,y+3.41,.285,2.715,.125,frame)

    for z in (-4.45,0,4.45):
        doorway(-5.36,z,low,1,'59483a',z==0)
    b(-5.39,0,low+3.934,.22,18.20,1.044,stone)
    for s in (-1,1):
        for a,e in ((1.33,3.12),(5.78,9.10)):
            b(-5.39,s*(a+e)/2,low+1.71,.22,e-a,3.42,stone,True)
            b(-5.23,s*(a+e)/2,low+.10,.10,e-a,.20,base)
            b(-5.23,s*(a+e)/2,low+1.05,.10,e-a,.08,ivory)
        b(5.462,s*5.21,low+.11,.076,7.78,.22,base)
        b(5.462,s*5.21,low+1.07,.076,7.78,.076,stone)
    b(5.9,0,low+3.876,.8,2.65,1.312,ivory)
    # Exhibition gallery. Profiles echo the stonework at the four piers.
    # Set the side directories flush to keep both transverse aisles clear.
    guide(5.5,0,low+3.625,2.94,['PATTEE LIBRARY'],-pi/2,.363)
    guide(-5.28,0,low+3.823,2.58,['EXIT   /   Pattee Mall'],pi/2,.303)
    for s in (-1,1):
        for z in (1.51,5.32,8.08):
            b(5.435,z*s,low+2.04,.133,.32,4.08,stone)
            b(5.359,z*s,low+2.04,.024,.237,3.79,ivory)
            for v,h,d in ((.15,.29,.46),(.36,.13,.41),(3.78,.126,.41),
                          (3.90,.107,.46),(4.01,.093,.52)):
                b(5.39,z*s,low+v,.219,d,h,stone if v>.24 else base)
        b(5.421,s*4.55,low+4.095,.17,9.10,.13,trim)
        b(5.413,s*4.55,low+4.20,.19,9.10,.08,stone)
        for u in range(7):
            b(5.47,s*(1.78+u*1.07),low+.63,.077,.043,.74,stone)
        for v in (.28,.98):
            b(5.469,s*5.21,low+v,.077,7.78,.042,stone)
        # Both signs can be read together from just through the main doors.
        guide(5.5,3.28*s,low+2.04,2.59,
              (['←   West Pattee','↑   Reading room stairs'] if s<0 else
               ['Paterno café   →','↑   Ground floor stairs']),-pi/2,.302)
        for x in (-2.34,2.34):
            b(x,s*8.915,low+2.01,.36,.082,.64,bronze)
            rod(x,s*8.803,low+1.77,x,s*8.803,low+2.25,.113,'!ffeac0')
            for v in (1.77,2.25):
                rod(x,s*8.803,low+v-.039,x,s*8.803,low+v+.039,.128,base)
        guide(0,8.93*s,low+3.547,2.37,
              ['West Pattee' if s<0 else 'Paterno café'],0 if s<0 else pi,.297)
    doorway(5.67,0,0,1,ivory,True)
    b(5.9,0,3.813,.8,2.65,.674,ivory)
    for y in (low,0):
        doorway(11.85,0,y,-1,ivory,True)
        b(11.6,0,y+3.813,.8,2.65,.674,ivory)
    b(11.6,0,-.335,.8,2.65,.39,ivory)
    guide(11.2,0,low+3.782,3.12,['↑   Stacks   /   Ground stairs'],-pi/2,.284)
    guide(11.11,0,3.771,2.32,['Stacks'],-pi/2,.26)
    guide(6.39,0,3.771,2.69,['Reading room'],pi/2,.26)
    guide(6.3,0,low+3.771,2.38,['Pattee Mall'],pi/2,.26)
    def stair(x,z0,z1,y0,y1):
        # Same support and rise as the route-tested 14-step flights.
        dz=(z1-z0)/14
        for k in range(14):
            height=(k+1)*(y1-y0)/14
            u=z0+(k+.5)*dz
            v=y0+height
            b(x,u,y0+height/2,2.45,abs(dz),height,tread)
            r.support(x,u,v,2.45,abs(dz))
            b(x,u-.382*dz,v+.001,1.902,.079,.005,'b08b54')
            b(x,u-.504*dz,v-.012,1.904,.007,.025,'d2ac73')
            b(x,u-.505*dz,v-.053,2.45,.007,.006,'29282b')
    for s in (-1,1):
        # Paired dog-leg stairs with a full-width half landing.
        z=s*4.375
        stair(9.975,2.25*s,6.50*s,low,turn)
        stair(7.525,6.50*s,2.25*s,turn,0)
        r.floor(8.75,7.75*s,turn,4.9,2.5,tread)
        b(7.525,z,(turn+low)/2,2.45,4.25,turn-low,stone,True)
        b(8.75,7.75*s,(turn+low-.14)/2,4.9,2.5,turn-low-.14,stone,True)
        # A balustrade separates the two flights and guards the open lower run.
        r.block(8.75,z,-1.79,.095,4.25,5.78)
        r.block(9.975,s*2.25,.514,2.45,.09,1.028)
        def balustrade(x,a,u,X,A,U,n):
            for j in range(n+1):
                f=j/n
                xx,zz,yy=x+(X-x)*f,a+(A-a)*f,u+(U-u)*f
                big=j in (0,n)
                rod(xx,zz,yy-.035,xx,zz,yy+1.014,.049 if big else .038,iron,12)
                rod(xx,zz,yy+.920,xx,zz,yy+.998,.054 if big else .045,'433932',12)
                rod(xx,zz,yy+.969,xx,zz,yy+.987,.055 if big else .046,iron,12)
            for h,rad,c in ((.975,.048,'553324'),(.996,.051,'71452a'),(1.022,.052,rail)):
                rod(x,a,u+h,X,A,U+h,rad,c,12)
        # The high rail follows the open side. The lower handrail rests
        # on the stringer until it reaches the half landing.
        balustrade(8.695,s*2.25,0,11.19,s*2.25,0,8)
        balustrade(8.695,s*2.25,0,8.695,s*6.50,turn,14)
        balustrade(8.805,s*2.25,low,8.805,s*6.50,turn,14)
        rod(8.695,s*6.50,turn+1.028,8.805,s*6.50,turn+1.028,.052,rail,12)
        for x,u,v in ((6.39,0,turn),(11.11,low,turn)):
            rod(x,s*2.25,u+.96,x,s*6.5,v+.96,.039,rail)
            rod(x,s*6.50,turn+.96,x,s*8.46,turn+.96,.039,rail)
            for i in range(5):
                h=u+.958+(v-u)*i/4
                k=s*(2.25+4.25*i/4)
                rod(x,k,h,x+(.09 if x>9 else -.09),k,h-.13,.021,bronze)
        # End walls must reach the crown, not just the springing line.
        b(8.75,9.05*s,.21,4.9,.1,9.78,ivory,True)
        b(8.75,8.96*s,turn+.053,4.9,.08,.106,tread)
        # Two-column glazed panel rises between the turn-back signs.
        b(8.75,8.954*s,turn+2.71,1.15,.099,5.19,'3e352b')
        for row in range(6):
            for j in (-1,1):
                c=('bcb4a4' if row<2 else '57514a')
                b(8.75+.267*j,8.89*s,turn+.57+.85*row,.473,.037,.773,c)
        b(8.75,8.91*s,turn+.109,1.24,.19,.058,stone)
        for y,h,d,c in ((3.79,.10,.16,stone),
                         (3.89,.10,.16,trim),(4.02,.10,.16,trim)):
            b(8.75,8.988*s,y,4.9,d,h,c)
        face=pi if s>0 else 0
        guide(10.25,9*s,turn+1.672,1.49,
              ['Reading room   →' if s>0 else '←   Reading room'],face,.189)
        guide(7.25,9*s,turn+1.672,1.49,
              ['←   First floor' if s>0 else 'First floor   →'],face,.189)
        # Orient the arrows in the approacher's view on the first landing.
        guide(7.53,s*2.25,low+1.545,1.97,
              ['←   Reading room' if s>0 else 'Reading room   →'],face,.231)
        for x in (7.24,10.26):
            b(x,s*8.957,turn+2.536,.289,.094,.519,base)
            for v,h,c in ((2.301,.035,bronze),(2.536,.438,'!fff0c5'),(2.771,.035,bronze)):
                rod(x,8.911*s,turn+v-h/2,x,8.911*s,turn+v+h/2,.146,c,16)
        for x,w in ((5.9,.8),(11.6,.8)):
            for start,stop,h,H in ((1.325,9.1,low,0),(1.325,9.1,0,4.15)):
                b(x,s*(start+stop)/2,(h+H)/2,w,stop-start,H-h,ivory,True)
            X=6.31 if x<8 else 11.19
            for y in (3.79,3.89,4.02):
                b(X,s*4.55,y,.16,9.1,.10,stone if y<3.87 else trim)
            for y in (low,0):
                face=1 if x<8 else -1
                xx=X+face*.125
                b(X,s*1.76,y+2.23,.05,.24,.495,bronze)
                for v,h,radius,c in ((2.02,.087,.113,bronze),(2.26,.408,.101,'!ffe8b1'),(2.5,.081,.117,bronze)):
                    rod(xx,1.76*s,y+v-h/2,xx,1.76*s,y+v+h/2,radius,c)
    # Shallow painted barrel vault, octagonal coffers and interstitial diamonds.
    def height(x):
        return 4.92-.134*x*x
    for i in range(-16,17):
        u=i*.15
        b(8.75+u,0,height(u)+.081,.151,18.2,.162,'dbc48e')
    for i in range(-6,7):
        u=i*.35
        for j in range(-24,25):
            if (j+i)%2:
                continue
            h=height(u)-.115
            sides=4 if i%2 else 8
            radius=.132 if i%2 else .271
            for k,(size,c) in enumerate(((1,'816544'),(.9,'435e82'),(.62,'f0deaa'),(.46,'9e4b39'))):
                y=h-k*.009
                rod(8.75+u,j*.36,y,8.75+u,j*.36,y+(.244 if not k else .01),radius*size,c,sides)
    r.spawn('mallHall',-4.5,0,0,0,low)
    r.spawn('rrStairs',9.98,1,pi/2,.24,low)
    r.spawn('rrLanding',10.45,0,pi,.10,0)
    r.d['stairsTest']=[[-4.5,0,low],[9.975,0,low],[9.975,7.65,turn],[7.525,7.65,turn],[7.525,0,0],[4,0,0]]
