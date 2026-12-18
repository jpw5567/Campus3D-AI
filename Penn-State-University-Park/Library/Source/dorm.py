"""William Bigler Hall. Public exterior only, distances in metres.

campus.json b[158], OPP 445 transformed with geo.py, seven bays of 7.78 m.
https://liveon.psu.edu/university-park/housing/bigler-hall
https://liveon.psu.edu/sites/liveon/files/2024-07/east-bigler-ext-1120-hdr-edit.jpg
LiveOn lists ground through fourth, matching four window rows over limestone
in the photograph. Higher brick reads as parapet. Stair projection, roof,
window details and the less visible elevations are photo estimates.
"""
from math import pi
from creamery_shell import Frame

def facade(r):
    x,z=-139.098,31.825
    # Ground using the same DEM triangulation as route.py. Measured range
    # -3.53 to -3.28 at the wall. Extend the plinth below grade on all sides.
    y=-3.308
    brick='*984f3d'
    buff=':d4c2a8'
    trim=':e7d7be'
    pale=':cfb29b'
    shade='664838'
    frame='^ccc7bb'
    alloy='^4a565b'
    pitch=3.105
    base=3.56
    crown=base+4*pitch
    roof=crown+1.46
    r.box(x,z,y+(roof-.54)/2,17.925,54.64,roof+.54,brick)
    r.box(x,z,y+roof+.055,18.51,55.18,.12,'^716c66')
    r.box(x,z,y+roof+.139,18.685,55.32,.09,trim)
    r.box(x,z,y+roof+.182,18.23,54.97,.04,'666968')
    def elevation(X,Z,t,long,front):
        f=Frame(r,X,Z,t)
        def box(a,d,h,w,b,H,c):
            f.box(a,d,y+h,w,b,H,c)
        width=54.66 if long else 17.96
        box(0,.013,1.50,width,.105,4.1,buff)
        for h in (.173,.472,2.973):
            box(0,.071,h,width,.029,.031,'ab9a86')
        box(0,.081,.682,width,.137,.118,trim)
        for i in range(5):
            h=base+i*pitch
            box(0,.079,h-.075,width,.177,.218,trim)
            box(0,.115,h-.212,width,.112,.047,'806f61')
        box(0,.062,roof-.257,width,.151,.382,buff)
        box(0,.116,roof-.51,width,.16,.062,shade)
        positions=[-27.21+j*7.778 for j in range(8)] if long else [-8.856,-2.456,2.453,8.847]
        for u in positions:
            box(u,.133,roof/2-.192,.389,.366,roof+.45,trim)
            box(u-.201,.089,roof/2,.023,.12,roof,'a59780')
        def window(a,h,w,H,ground=False):
            box(a,.048,h,w+.147,.085,H+.118,shade)
            box(a,.096,h,w+.068,.054,H+.063,frame)
            col=('=455b68','=526877','=52616a','=405865','=657580')[int(abs(7*a+4*h))%5]
            box(a,.128,h,w-.06,.023,H-.048,col)
            box(a,.146,h,.058,.039,H,frame)
            box(a,.127,h-H/2-.027,w+.185,.147,.064,trim)
            if ground:
                box(a,.15,h+.481,w,.042,.066,frame)
            elif int(11*a+5*h)%4==0:
                box(a-w*.248,.142,h+.267,w*.431,.01,.46,'a9b1ae')
        def lobby(a,w):
            box(a,.093,1.995,w-.423,.114,2.531,'=364e57')
            box(a,.182,2.467,w-.423,.055,.071,alloy)
            for i in range(6):
                box(a+(w-.488)*(i/5-.5),.178,1.994,.061,.085,2.529,alloy)
            box(a,.175,.736,w-.401,.265,.105,trim)
        def tower(a,w):
            # Projecting curtain wall with narrow glazed returns, dark
            # spandrels, white side cheeks and a broad two-step roof cap.
            box(a,.497,10.647,w-.39,1.067,14.115,'=577183')
            for side in (-1,1):
                box(a+side*(w/2-.20),.436,10.644,.204,1.196,14.116,trim)
                box(a+side*(w/2-.072),.641,10.565,.056,.832,13.872,'=31495a')
                box(a+side*(w/2-.063),.599,10.565,.069,.042,13.887,alloy)
            for i in range(5):
                h=3.661+i*2.72
                box(a,1.056,h+.418,w-.579,.068,.839,'^638096')
                for j in (0,.837,1.91):
                    box(a,1.114,h+j,w-.382,.063,.06,alloy)
                    for s in (-1,1):box(a+s*(w/2-.055),.583,h+j,.061,.973,.061,alloy)
            for i in range(7):
                box(a+(i/6-.5)*(w-.491),1.136,10.593,.056,.076,13.926,alloy)
            for h,d,H,W,c in ((17.324,1.237,.328,.19,trim),(17.594,1.868,.252,.911,'^a59d8f'),
                               (17.804,2.005,.176,1.075,trim),(17.943,2.041,.083,1.127,'^74777b')):
                box(a,d/2,h,w+W,d,H,c)
            box(a,.81,3.393,w+.257,1.683,.332,trim)
            box(a,.85,3.216,w+.14,1.773,.074,'a59484')
        if long:
            for j in range(7):
                a=-23.321+j*7.778
                stair=j==(5 if front else 4)
                if not stair:
                    for i in range(4):
                        h=base+pitch*(i+1)-.922
                        box(a,.026,h,2.38,.065,1.325,pale)
                        for s in (-1,1):window(a+s*2.035,h,1.712,1.215)
                    box(a,.077,(base+roof)/2,.109,.098,roof-base,trim)
                if stair or (not front and j>4) or (front and j==4):lobby(a,7.778)
                else:
                    for s in (-1,1):window(a+s*1.956,1.873,1.75,2.116,True)
                if stair:
                    tower(a,7.778)
                    if not front:
                        # The mapped covered walk meets the courtyard face.
                        box(a,.245,1.537,2.512,.085,3.083,'=273c48')
                        for s in (-1,1):
                            box(a+s*1.189,.316,1.274,.097,.08,2.542,alloy)
                            box(a+s*.127,.365,1.113,.042,.054,.629,frame)
                        for h in (.078,2.497):box(a,.32,h,2.427,.09,.097,alloy)
                        box(a,.339,1.27,.061,.087,2.54,alloy)
        else:
            for i in range(4):
                h=base+pitch*(i+1)-.928
                for s in (-1,1):
                    box(s*2.347,.026,h-.712,3.54,.058,2.771,pale)
                    window(s*1.207,h,1.399,1.222)
                    box(s*3.373,.082,h,.985,.125,1.243,'=435a65')
                    box(s*3.373,.16,h-.633,1.119,.144,.069,trim)
            for u in (-7.017,-3.53,0,3.53,7.017):
                window(u,1.844,1.747,2.121,True)
    elevation(-130.136,z,pi/2,True,True)
    elevation(-148.06,z,-pi/2,True,False)
    elevation(x,4.502,pi,False,True)
    elevation(x,59.144,0,False,False)
