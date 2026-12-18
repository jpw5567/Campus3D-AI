"""A furnished renovated East Halls double. Metres, floor at zero, window at -Z.

The six East Halls double panorama faces remain local study references only.
See Sources.md for the room-size anchor, directly observed props and limits.
"""
from math import pi, sin, cos
from interiors import Room

IN = .0254
W, L, H = 149*IN, 179*IN, 85*IN
X, Z = W/2, L/2
BED_D, BED_W = 83*IN,39*IN
DESK_W, DESK_D, DESK_H = 36*IN,24*IN,29*IN
CHEST_W,CHEST_D,CHEST_H = 36*IN,23*IN,16*IN
WL,WD,WH=40*IN,24*IN,78*IN
OAK='@cd975d'
END='@b67b46'
MAPLE='@d9a86f'
PANEL='@ba844d'
GROOVE='805535'
WALL='e1dacd'
TRIM='f5f2e5'
GRAY='938e8c'
CHROME='^b6b6b9'
BLACK='212027'
SLATE='393944'
NAVY='~252d50'
SNOW='~efede7'


def make():
    r=Room('East Halls · Renovated double',[-X+.16,X-.16,-Z+.16,Z-.16])
    b=r.box
    line=r.rod
    def rect(x,z,y,w,d,h,c,a=0):
        b(x,z,y,w,d,h,c)
        if a:r.d['boxes'][-1].append(a)
    def disk(x,z,y,radius,depth,m,n=16):
        line(x,z,y,x,z,y+depth,radius,m,n)
    def face(x,z,y,rad,d,m,n=16):
        line(x,z,y,x,z+d,y,rad,m,n)
    def plaque(x,z,y,w,h,text,fg,bg):
        r.sign(x,z,y,w,h,text,fg,bg)
    def body(x,z,y,w,d,h,c,rad):
        # Rounded front and rear, used for cloth cushions and appliance cases.
        b(x,z,y,w-2*rad,d,h,c); b(x,z,y,w,d-2*rad,h,c)
        for sx in (-1,1):
            for sz in (-1,1):
                disk(x+sx*(w/2-rad),z+sz*(d/2-rad),y-h/2,rad,h,c,12)
    def outlet(x,z,y,side=False):
        b(x,z,y,.075,.012,.111,'696360')
        for j in [-1,1]:
            face(x,z+.006,y+j*.024,.019,.003,'b6aba2')
            for k in [-1,1]:b(x+k*.006,z+.01,y+j*.024+.003,.002,.002,.011,'423f3f')
    def drawers(x,z,y,w,unit_h,m=OAK):
        for i in range(2):
            v=y+unit_h*(.25+.5*i)
            h=unit_h*.5
            b(x,z+.005,v,w,.015,h-.002,GROOVE)
            b(x,z-.009,v-.009,w-.004,.022,h-.023,m)
            for s in (-1,1):
                b(x+s*(w/4+.028),z-.009,v+.5*h-.011,w*.5-.06,.022,.019,m)
            for j in range(-3,4):
                hei=.002+.00165*j*j
                b(x+.016*j,z-.009,v+.5*h-.02+hei*.5,.016,.022,hei,m)

    def cushion(x,z,y,w,d,h,m):
        # Long rounded ends reduce the box silhouette at the head of each bed.
        for i in range(11):
            t=(i-5)/5.5
            chord=(1-t*t)**.5
            b(x,z-.025*t,y+t*h*.5,w-.068+.068*chord,d*chord,h/11+.0002,m)
        for i in range(-4,5):
            t=i/4
            line(x-w*.5+.045,z+t*.034,y+t*h*.225,
                 x+w*.5-.045,z+t*.034,y+t*h*.225,
                 min(h,d)*(.455-.12*t*t),m,16)

    # Sawn planks run parallel to the beds. Each staggered end joint is real.
    r.floor(0,0,-.009,W,L,'937553'); r.support(0,0,0,W,L)
    colors=['@d7af84','@e0bc95','@dcb38b','@d8b186','@cfa37b','@e1bf9a']
    for i in range(22):
        u=-X+(i+.5)*W/22
        v=-Z
        for j in range(6):
            if v>=Z-.001:break
            dz=min(Z-v,.28+((i*7)%11)*.09 if j==0 else 1.19)
            if dz>.001:b(u,v+dz*.5,-.0045,W/22-.001,dz-.001,.009,colors[(5*i+7*j)%len(colors)])
            v+=dz
    for s in (-1,1):
        b(s*(X+.04),0,H/2,.08,L,H,WALL)
        b(s*(X-.006),0,.056,.012,L,.112,GRAY)
        # Narrow mounting strips along the side walls.
        b(s*(X-.004),-1.13,1.94,.009,1.86,.017,'ded7cf')
        for j in range(1,10):
            b(s*(X-.0008),0,j*.21,.0017,L,.0012,'dad6cf')
    b(0,0,H+.04,W,L,.08,'f3f0eb')
    for j in [-.59,.59]:
        disk(0,j,H-.086,.103,.075,'!fff6e1',20)
        disk(0,j,H-.013,.106,.013,'c8c7bd',20)
    b(0,0,H-.048,.206,1.18,.075,'!fff6e1')
    b(0,0,H-.009,.213,1.18,.017,'d5d3cd')
    for h,rad in [(.013,.071),(.029,.063),(.047,.049),(.055,.039)]:
        disk(.035,1.44,H-h,rad,.013,'e6e0d3')
    for j in range(18):
        a=j*pi/9
        rect(.035+.063*sin(a),1.44+.063*cos(a),H-.02,.008,.003,.009,'756f67',a)
    # Door hinges appear at right when sighting toward +Z. The real opening
    # is represented by an opaque closed leaf, with its own frame and closer.
    b(0,Z+.04,H/2,W,.08,H,WALL)
    b(0,Z-.012,1.005,.922,.024,2.01,'73513b')
    b(0,Z-.025,1.005,.91,.024,2.002,'@be966c')
    b(0,Z-.02,2.035,1.003,.042,.05,TRIM)
    b(0,Z-.025,.008,.93,.05,.015,CHROME)
    for s in [-1,1]:
        b(s*.485,Z-.02,1.005,.05,.042,2.01,TRIM)
        b(s*(X+.51)/2,Z-.005,.056,X-.51,.011,.112,GRAY)
    for y in [.19,.98,1.8]: disk(-.451,Z-.045,y,.009,.103,'^807871')
    b(.381,Z-.047,1.036,.065,.022,.188,'^786e68')
    face(.381,Z-.102,1.005,.022,.052,CHROME)
    line(.38,Z-.102,1.005,.279,Z-.102,1.005,.011,'^a58855',12)
    face(0,Z-.039,1.52,.007,.003,'373334')
    b(-.156,Z-.075,1.95,.285,.076,.092,'^918c87')
    line(-.171,Z-.095,1.994,-.045,Z-.173,2.065,.012,'^686461')
    line(-.045,Z-.173,2.065,-.066,Z-.032,2.092,.009,CHROME)
    for s in [-1,1]:
        b(s*.676,Z-.025,.414,.121,.05,.083,'89827b')
        b(s*.676,Z-.055,.414,.085,.013,.052,TRIM)
        b(s*.676,Z-.018,(H+.454)/2,.022,.028,H-.454,'dbd6cd')

    # Recessed two-light window, separate roller shades and sill cabinet.
    win=70*IN; base=.771; top=base+52*IN
    for s in (-1,1):
        b(s*(X+win/2)/2,-Z-.125,H/2,X-win/2,.25,H,WALL)
        b(s*(X+win/2)/2,-Z+.007,.06,X-win/2,.016,.12,GRAY)
        b(s*win/2,-Z-.135,(base+top)/2,.025,.28,top-base,TRIM)
        b(s*(win/2+.012),-Z+.018,.37,.026,.04,.74,'d2cfc1')
        outlet(s*1.195,-Z+.009,.373)
    b(0,-Z-.12,(H+top)/2,win,.24,H-top,'e9e7de')
    b(0,-Z-.4,(top+base)/2,win,.023,top-base,'!c6e4fa')
    # Diffuse, distant green patches are visible through the two lower panes.
    # They give scale without introducing a specific outside building.
    for i in range(25):
        u=-.85+i*.069
        yy=.975+.07*cos(i*.75)+.045*sin(i*5)
        face(u,-Z-.352+.012*(i%4),yy,.108+.036*sin(i*3.4),.012,
             ['!99c2ca','!a7cede','!a0c9cd','!9ecbd4'][i%4],12)
    b(0,-Z-.263,(top+base)/2,win,.006,top-base,'%c9dde3')
    b(0,-Z-.227,base+.04,win,.06,.08,TRIM)
    for x in [-.858,-.222,.858]:
        b(x,-Z-.228,(top+base)/2,.045,.062,top-base,'f3f3ed')
    b(0,-Z-.232,1.377,win,.058,.045,'e8e9e5')
    b(0,-Z-.164,2.038,win,.089,.099,'e2dfd4')
    for x,w in [(-.54,.59),(.318,1.035)]:
        b(x,-Z-.155,1.69,w,.018,.60,'a6a7ac')
        b(x,-Z-.152,1.389,w,.024,.017,'d7d8d5')
    b(0,-Z-.115,.379,win,.265,.758,'dfdacd')
    b(0,-Z-.096,.765,win+.01,.348,.026,TRIM)
    for x in [-.464,.464]:
        b(x,-Z+.021,.585,.158,.012,.104,'bbb4a9')
        b(x,-Z+.028,.585,.147,.006,.095,'e6e0d7')
        b(x*1.29,-Z+.021,.394,.003,.01,.725,'ada699')
    r.d['daylights']=[[-.45,-2.22,1.38,.228],[.46,-2.22,1.38,.228]]
    # From the threshold the striped cover is on the left. The duvet with
    # the short woven throw is on the right. Both desks face the bed ends.
    bed_head=-Z+.06
    bed_end=bed_head+BED_D
    bed_mid=(bed_head+bed_end)*.5
    for s in (-1,1):
        x=s*(X-.026-BED_W*.5)
        inner=x-s*(BED_W/2-.026)
        for dx in [-BED_W/2+.027,BED_W/2-.027]:
            for zz in (bed_head+.028,bed_end-.028):
                b(x+dx,zz,.508,.054,.056,1.016,PANEL)
                b(x+dx,zz,1.016,.053,.056,.009,MAPLE)
            b(x+dx,bed_mid,.859,.046,BED_D-.11,.087,OAK)
        for zz in [bed_head+.028,bed_end-.028]:
            for y in (.142,.455,.822):
                b(x,zz,y,BED_W-.095,.04,.069,OAK)
        # Two freestanding two-drawer modules beneath each raised frame.
        chest_x=inner+s*(CHEST_D/2-.007)
        chest_z=bed_end-.066-CHEST_W/2
        for i in range(2):
            y=i*CHEST_H+.002
            b(chest_x,chest_z,y+CHEST_H/2,CHEST_D,CHEST_W,CHEST_H-.004,END)
            for dz in (-.447,.447):
                b(chest_x-s*.01,chest_z+dz,y+CHEST_H/2,CHEST_D,.018,CHEST_H-.003,MAPLE)
            # Twin scooped drawer pulls face the aisle.
            for k in range(2):
                v=y+.102+k*.202
                b(inner-s*.018,chest_z,v-.009,.021,.875,.178,OAK)
                b(inner-s*.019,chest_z,v+.084,.012,.177,.021,GROOVE)
                b(inner-s*.019,chest_z,v+.099,.014,.869,.005,GROOVE)
                for a in [-1,1]:
                    b(inner-s*.018,chest_z+a*.256,v+.089,.021,.363,.019,OAK)
                for a in range(-4,5):
                    h=.003+.0009*a*a
                    b(inner-s*.018,chest_z+a*.016,v+.08+h/2,.021,.016,h,OAK)
        r.block(x,bed_mid,.517,BED_W,BED_D,1.034)
        body(x,bed_mid,.954,.971,BED_D-.097,.145,SNOW,.056)
        cover='~3a3946' if s<0 else '~a6a0ac'
        body(x,bed_mid,1.023,.999,BED_D-.095,.059,cover,.039)
        edge_z=bed_mid+.016
        side=inner-s*.054
        line(side+s*.01,bed_head+.077,1.014,side+s*.01,bed_end-.045,1.014,.039,cover,14)
        line(x-.459,bed_end-.05,1.017,x+.459,bed_end-.05,1.017,.035,cover,12)
        height=.16 if s<0 else .283
        b(side-s*.011,edge_z,1.026-height/2,.034,BED_D-.154,height,cover)
        for i in range(11):
            z=bed_head+.149+i*.178
            line(side-s*.027,z,.995,side-s*.028,z+.025*sin(i),1.025-height,.006,cover,7)
        if s<0:
            for j in range(9):
                for off in [0,.024]:
                    z=bed_head+.213+j*.201+off
                    b(x,z,1.053,.963,.007,.0018,'~dedeee')
                    line(side-.016,z,1.053,side+.015,z,1.043,.0038,SNOW,6)
                    line(side+.015,z,1.043,side+.03,z,1.024,.0038,SNOW,6)
                    b(side+.029,z,.949,.002,.007,.157,'~ddddde')
        else:
            # Dark blue and pale diamond blanket. Its front fringe lies over
            # a second printed layer. Geometric motifs replace licensed art.
            z=bed_end-.456
            b(x,z,1.059,.987,.697,.012,NAVY)
            b(side-.026,z,.979,.015,.697,.155,NAVY)
            line(side+.012,z-.348,1.026,side+.012,z+.348,1.026,.039,NAVY,12)
            for i in range(-2,3):
                for j in [-1,0,1]:
                    if (i+j)%2==0:
                        rect(x+.18*i,z+.18*j,1.066,.183,.183,.002,'~bcbac8',pi/4)
                    else:
                        for u in [-1,1]:
                            for k in range(-3,4):
                                rect(x+.18*i+.022*k,z+.18*j+u*.022*k,1.067,.013,.013,.001,SNOW,pi/4)
            for j in range(-1,2):
                for i in range(-5,6):
                    b(side-.035,z+j*.213+.016*i,.979,.004,.016,.142-.023*abs(i),'~c6c0ca')
            for j in range(37):
                zz=z-.338+.0187*j
                line(side-.029,zz,.907,side-.036,zz+.002*sin(j),.874+.006*sin(1.3*j),.004,'~d9d5d3',5)
            for i in range(2):
                for j in range(19):
                    a=(j/19)*pi; q=(j+1)/19*pi
                    rad=.163-.057*i
                    line(side-.031,z+rad*cos(a),.744+rad*sin(a),side-.031,z+rad*cos(q),.744+rad*sin(q),.008,'~625a70',6)
        # Pillows are anchored at the window end. Distinct fabrics on the two beds.
        cushion(x,bed_head+.268,1.205,.804,.28,.313,'~938e9c' if s<0 else NAVY)
        cushion(x,bed_head+.429,1.145,.716,.25,.19,'~666275' if s<0 else SNOW)
        if s>0:
            for i in range(11):
                for j in range(2):
                    b(x-.264+.052*i,bed_head+.401-j*.019,1.247+j*.041,.02,.006,.018,SNOW)
            for j in range(2): b(x,bed_head+.559,1.121+j*.032,.59,.018,.026,NAVY)
        else:
            # The little tan bear beside the darker pillow.
            u=x-.202; v=bed_head+.633
            for xx,yy,sz in [(0,1.126,.071),(0,1.221,.057),(-.046,1.262,.021),(.046,1.262,.021),
                             (-.063,1.081,.033),(.063,1.081,.033)]:
                face(u+xx,v-.049,yy,sz,.086,'~ac8354',12)
            face(u,v+.036,1.201,.029,.018,'~e4bf8b',12)
            face(u,v+.052,1.213,.009,.005,'33231d')
            for q in [-1,1]:face(u+q*.023,v+.035,1.23,.006,.006,BLACK)

        # Vinyl and open-slot laundry bins visible beneath the pillows.
        z=bed_head+.533
        if s<0:
            b(x+.153,z,.026,.408,.715,.031,'e1d8d5')
            for q in (-1,1):
                b(x+.153,z+q*.35,.146,.407,.018,.25,'ede6e5')
                b(x+.153+q*.2,z,.272,.023,.716,.061,'f7f3f1')
                for i in range(13):
                    b(x+.153+q*.2,z-.334+i*.0556,.14,.02,.021,.21,'e4dcd9')
                for i in range(5):
                    b(x+.153+q*.2,z,.047+i*.048,.02,.703,.021,'e4dcd9')
        else:
            for i in range(3):
                b(x-.16,z,.071+i*.136,.404,.615,.127,'d6d5da')
                b(x-.364,z,.09+i*.136,.011,.366,.017,'bebdc4')
            b(x-.16,z,.418,.427,.636,.02,'ebe9e4')

        z=bed_end+.018+DESK_D/2
        y=DESK_H
        b(x,z,y-.015,DESK_W,DESK_D,.03,MAPLE)
        b(x,z+.193,y-.072,DESK_W-.091,.198,.08,OAK)
        r.block(x,z,y/2,DESK_W,DESK_D,y)
        for dx in (-.424,.424):
            for dz in (-.271,.271):
                b(x+dx,z+dz,.354,.034,.034,.708,BLACK)
            b(x+dx,z,.022,.034,.573,.034,BLACK)
        # The hutch straddles the *back* of each desk, along X.
        hutch=z-.145
        for dx in (-.403,.403):
            for dz in (-.105,.105):
                b(x+dx,hutch+dz,1.003,.036,.034,.535,'26242a')
            for ht in (.752,.994,1.246):
                b(x+dx,hutch,ht,.036,.24,.03,'29272a')
        b(x,hutch,1.267,.879,.268,.022,MAPLE)
        b(x,hutch,1.003,.788,.235,.018,OAK)
        b(x,hutch-.105,1.222,.793,.026,.064,SLATE)
        r.block(x,hutch,1.007,.855,.25,.542)
        # The dark back wraps around two short supports at the rear of the seat.
        seat_z=z+.371
        body(x,seat_z,.466,.47,.444,.063,'~33323b',.05)
        r.block(x,seat_z,.248,.47,.444,.496)
        for q in (-1,1):
            for f in (-1,1):
                u,v=x+q*.207,seat_z+f*.193
                line(u,v,.056,x+q*.173,seat_z+f*.164,.445,.014,CHROME)
                line(u-.021,v,.035,u+.021,v,.035,.035,'2a292b',12)
                line(u-.022,v,.035,u+.022,v,.035,.013,'494648',10)
            line(x+q*.173,seat_z+.164,.442,x+q*.166,seat_z+.221,.711,.014,BLACK)
            line(x+q*.173,seat_z-.164,.42,x+q*.173,seat_z+.164,.42,.014,BLACK)
        for i in range(-6,7):
            v=seat_z+.242-.00083*i*i
            ht=.22-.00125*i*i
            rect(x+i*.033,v,.772-.00042*i*i,.036,.031,ht,'~302f37',.049*i)
            face(x+i*.033,v-.015,.772+ht/2-.00042*i*i,.018,.03,'~302f37',12)
        r.block(x,seat_z+.222,.674,.44,.044,.43)
        # Books, stationery and the small personal fan.
        for j,c in enumerate(['7b4635','f0e7dd','363353'] if s<0 else ['23916b','ead956']):
            rect(x-s*.208,z+.142,y+.009+j*.016,.206,.263,.016,c,s*(.08+.029*j))
        if s<0:
            u=x+.21
            disk(u,hutch+.032,1.013,.043,.098,'faf4e2')
            for i in range(5):
                line(u,hutch+.029,1.063,u+(i-2)*.022,hutch+.035,1.167-.005*(i%3),.005,['314f6a','d15a4e','d4ac53'][i%3],6)
            u=x-.176
            b(u,hutch,1.289,.185,.135,.02,BLACK)
            face(u,hutch-.062,1.405,.125,.095,'25232a',32)
            face(u,hutch+.031,1.405,.111,.005,'101017',32)
            for j in range(5):
                a=j*2*pi/5
                line(u,hutch+.036,1.405,u+.080*sin(a),hutch+.036,1.405+.080*cos(a),.023,'24232b',8)
            for j in range(24):
                a=j*pi/12
                line(u,hutch+.055,1.405,u+.114*sin(a),hutch+.042,1.405+.114*cos(a),.0021,'383741',5)
                for radius,y1,m in [(.117,.04,'22232b'),(.072,.048,'424049')]:
                    line(u+radius*sin(a),hutch+y1,1.405+radius*cos(a),u+radius*sin(a+pi/12),
                         hutch+y1,1.405+radius*cos(a+pi/12),.006 if radius>.1 else .002,m,6)
            face(u,hutch+.049,1.405,.026,.009,'37353e')
            face(u,hutch+.058,1.405,.009,.001,'^c0c0bf')
            for dx in [-.125,.125]:
                line(u+dx*.56,hutch,1.291,u+dx,hutch,1.398,.01,BLACK)
        else:
            for i in range(3):
                u=x+.152*i-.15
                disk(u,hutch,1.28,.055,.072,'c5774a' if i==0 else 'ebe1ce')
                disk(u,hutch,1.341,.063,.019,'df8250' if i==0 else 'e3d4ba')
                if i:
                    for j in range(4):
                        line(u,hutch,1.353,u+.026*cos(j*1.57),hutch+.028*sin(j*1.57),1.406-.005*j,.017,'566b40',7)
            disk(x-.288,hutch,1.013,.041,.102,'8c703c')
            for j in range(6): b(x-.073,hutch+.017,.748+.021*j,.272,.199,.017,['645148','c6b299','dedcd1'][j%3])

    # Both wardrobes are built the same way round. Facing the entry, the shelf
    # is always left of the clothes rail. Open doors therefore do not mirror.
    front=Z-.035-WD
    for s in [-1,1]:
        cx=s*(X-.052-WL*.5)
        cz=front+WD*.5
        r.block(cx,cz,WH*.5,WL,WD,WH)
        b(cx,cz+.298,WH*.5,WL,.014,WH,'@ae7b4d')
        for u in (-.497,0,.497):
            b(cx+u,cz,WH*.5,.022,WD,WH,OAK)
        for ht in [.064,WH-.017]:
            b(cx,cz,ht,WL,WD,.031,MAPLE)
        for ht in [.025,1.646]:
            b(cx,cz+.018,ht,WL-.025,WD-.044,.033,END)
        for ht in (.704,1.125):
            b(cx+.249,cz+.02,ht,.48,WD-.048,.02,OAK)
        drawers(cx+.249,front+.01,.081,.472,.61)
        b(cx+.249,cz,.385,.47,WD-.067,.586,END)
        line(cx-.485,cz,1.561,cx-.016,cz,1.561,.014,CHROME)
        for i in range(5):
            u=cx-.407+i*.078
            line(u,cz,1.571,u,cz,1.503,.004,'90959e',6)
            mat=['~ece7e2','~393b45','~a4acaa','~31496d','~6a7167'][i]
            for q in (-1,1):
                line(u,cz,1.509,u,cz+.19*q,1.411,.009,CHROME,8)
                line(u,cz+.163*q,1.406,u,cz+.209*q,1.072,.041,mat,8)
            h=.612+.039*(i%3)
            body(u,cz,1.424-h/2,.069,.374,h,mat,.026)
            if s<0 and i==2:
                for k in range(14):
                    b(u,cz-.19,.838+.035*k,.055,.01,.013,'~353439')
        # The right-hand room door in the side panorama carries a mirror.
        dx=cx-.493
        b(dx,front-.246,1.021,.021,.49,1.887,OAK)
        r.block(dx,front-.246,1.021,.022,.49,1.887)
        for y in [.128,1.006,1.896]:
            disk(dx+.011,front-.017,y,.014,.061,CHROME,12)
        if s<0:
            b(dx+.012,front-.25,1.054,.008,.336,1.494,'^867e78')
            b(dx+.018,front-.25,1.054,.005,.318,1.473,'^b3b8bb')
            b(dx+.021,front-.25,1.054,.003,.313,1.469,'%abb1be')
            for n in [-1,1]:
                b(dx+.023,front-.25+.14*n,1.782,.011,.025,.033,CHROME)
                b(dx+.023,front-.25+.14*n,.326,.011,.025,.033,CHROME)
            disk(cx+.388,front+.125,1.667,.048,.169,'e9c841')
            disk(cx+.388,front+.125,1.819,.049,.026,'35558b')
            face(cx+.217,front+.069,1.76,.097,.121,'cc5427')
            face(cx+.217,front+.065,1.76,.057,.005,'f5bc46')
            for k in range(2):
                b(cx+.16+.198*k,front+.157,1.193,.17,.247,.113,'e7e7e0')
                disk(cx+.16+.198*k,front+.157,1.243,.056,.057,'73457c' if not k else '413f79')
        else:
            b(cx+.257,front+.15,1.292,.244,.152,.307,'f3e3c0')
            r.sign(cx+.257,front+.072,1.32,.199,.076,'Cereal','9c412c','f3e3c0',pi)
            disk(cx+.218,front+.124,.716,.078,.128,'e5ddca')
            for j in range(6):
                line(cx+.21,front+.145,.768,cx+.17+.021*j,front+.095,.913,.008,'e9ebe0')
            for j in range(4):
                b(cx+.259,front+.193,1.688+.035*j,.296,.255,.029,['8b8a89','8896ae'][j%2])
        # A side hook carries a colorful garment on the side seen at the door.
        u=cx-s*.536; v=front+.109
        line(cx-s*.503,v,1.618,u-.019*s,v,1.618,.008,'^544a3c')
        line(u,v,1.619,u,v,1.478,.005,'^544a3c')
        for q in [-1,1]:
            line(u,v,1.543,u,v+.163*q,1.443,.012,'^686263')
        color='~849249' if s>0 else '~397879'
        body(u,v,1.065,.082,.325,.856,color,.026)
        for f in [-1,1]:
            line(u,v+.11*f,1.47,u-s*.044,v+.235*f,.817,.061,color)
        if s<0:
            for j,mat in enumerate(['~c95350','~c1a038','~346579','~964d80','~679764']):
                b(u+.043,v,.793+j*.127,.008,.25,.079,mat)
                b(u,v-.158,.793+j*.127,.079,.008,.079,mat)
            # These items stand against the wardrobe in the front panorama.
            for dz in [0,.17]:
                xx=cx+.642
                disk(xx,front+dz,.021,.069,.315,'~2e2934')
                body(xx,front+dz-.061,.055,.136,.242,.105,'262533',.049)
                for i in range(5):disk(xx,front+dz,.126+i*.035,.07,.009,'~484047')
            r.block(cx+.642,front+.034,.165,.145,.421,.33)
        else:
            x=dx+.215
            line(dx+.018,front-.068,1.534,x,front-.073,1.495,.012,'383544')
            body(x,front-.085,.989,.229,.128,.943,'~254771',.051)
            for q in [-1,1]:
                line(x+q*.101,front-.103,1.384,x+q*.144,front-.15,.872,.051,'~265287')
                line(x+q*.108,front-.14,1.431,x,front-.157,1.286,.023,'~273d62')
                line(x+q*.096,front-.146,1.41,x+q*.096,front-.147,.586,.009,'~315887')
            b(x,front-.153,.903,.009,.006,.779,'~192f4c')
            for j in range(8):face(x-.015,front-.161,.629+j*.084,.006,.008,'8ba0b5',7)
            r.block(x,front-.145,.98,.373,.19,1.007)

    # One compact black refrigerator and a separate microwave share the sill.
    mw,md,mh=20*IN,18*IN,44*IN
    mz=-Z+.128+md*.5
    panel=mz+md*.5
    r.block(0,mz,mh/2,mw,md,mh)
    body(0,mz,.408,mw,md,.798,'24222a',.022)
    for y,h in [(.291,.543),(.692,.228)]:
        b(0,panel+.002,y,mw-.011,.026,h,'292832')
        b(0,panel+.019,y+h/2-.041,.469,.015,.029,'1d1b21')
        b(0,panel+.027,y+h/2-.054,.253,.005,.006,'^696776')
    b(-.042,panel+.017,.663,.067,.006,.092,'899959')
    b(.196,panel+.018,.625,.024,.006,.022,'42639a')
    body(0,mz,.956,.457,.385,.303,'282631',.016)
    front=mz+.198
    b(-.056,front,.959,.302,.019,.207,'14151c')
    b(-.056,front+.012,.963,.265,.009,.156,'34333d')
    b(.16,front,.959,.104,.017,.232,'1d1d27')
    for i in range(4):
        for j in range(3):
            b(.129+.029*j,front+.011,.902+.028*i,.017,.005,.012,'8b8a8e')
    b(.158,front+.011,.859,.072,.008,.019,'^787079')
    b(.157,front+.011,1.046,.078,.005,.032,'16345a')
    plaque(.157,front+.016,1.046,.068,.025,'12:00','6ed0ff','19324a')
    b(-.056,front+.018,.892,.226,.004,.009,'42404a')
    b(-.131,panel+.017,.763,.071,.003,.017,'^aca8a4')
    # Blue flower above the fridge and small framed picture on the sill.
    disk(0,mz,1.108,.034,.084,'748645')
    for i in range(14):
        a=i*pi/7
        face(.054*sin(a),mz,1.224+.054*cos(a),.019,.033,'3b79a0',9)
        face(.039*sin(a+.215),mz+.013,1.224+.039*cos(a+.215),.016,.023,'508bab',9)
    face(0,mz+.021,1.225,.029,.021,'274764')
    b(.619,-Z-.062,.846,.18,.019,.135,'51839f')
    b(.619,-Z-.05,.846,.151,.006,.106,'baccd7')
    b(.619,-Z-.046,.815,.148,.002,.043,'6d8760')
    b(-.681,-Z-.038,1.03,.309,.021,.494,'2b3659')
    plaque(-.681,-Z-.025,1.217,.292,.053,'FIGHT ON, STATE','ece9db','2b3659')
    for i in range(11):
        for j in range(4):
            b(-.778+.054*j,-Z-.026,1.155-.031*i,.039+.012*sin(i*3+j),.004,.004,'dad6cf')
    b(-.538,-Z+.199,.31,.385,.029,.619,'3b2d33')
    b(-.451,-Z+.215,.312,.172,.008,.56,'c59670')
    b(-.628,-Z+.215,.312,.16,.008,.56,'e9e4dc')
    for j in range(6):
        b(-.628,-Z+.22,.093+.083*j,.118,.003,.007,'747783')
        face(-.458+.058*sin(j*4),-Z+.219,.132+.062*j,.008,.006,'d2dbcd',8)
    b(.564,-Z+.211,.305,.42,.03,.609,'392b2d')
    for j,t in enumerate(['NICE CATCH','YOU GOT THIS','HOME GAME','ALL STAR','TEAM PLAYER','GOOD HUSTLE','PLAY BALL','HIGH FIVE','GO TEAM']):
        plaque(.564,-Z+.227,.558-.064*j,.39,.061,t,'eeeae0','483e44')
    for x in [-.538,.564]:r.block(x,-Z+.198,.304,.407,.036,.608)
    # The little two-tone rug sits past the camera, rather than under the desks.
    b(0,-.674,.003,.646,.939,.006,'+f1e9db')
    for i in range(9):
        for j in range(14):
            rect((i-4)*.066,-.674+(j-6.5)*.064,.00665,.042,.042,.0013,'+333552',pi/4)

    views=[
      ('eastDouble','East Halls',0,1.90,-pi/2,-.245),
      ('eastBed','Beds',-.08,.431,-pi/2+.32,-.35),
      ('eastDesk','Desk',.38,1.143,-.809,-.497),
      ('eastWindow','Window',0,-.156,-pi/2,-.312),
      ('eastDoor','Wardrobes',0,-.70,pi/2,-.245),
      ('eastFan','Study chair',-.34,1.192,-pi+.816,-.512)]
    for k,label,x,z,t,pitch in views:r.spawn(k,x,z,t,pitch)
    r.d['labels']={k:label for k,label,*_ in views}
    r.d['testWalk']=[[0,1.9,0],[0,1.23,0],[0,.56,0],[0,0,0],
                     [0,-.731,0],[0,-1.348,0],[.294,-1.258,0],[.252,-.46,0]]
    return r.d
