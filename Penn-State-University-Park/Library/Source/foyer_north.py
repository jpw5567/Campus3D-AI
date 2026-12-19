"""First-floor side passages under the gallery. Old Main sheets 3 and 4.

On sheet 3 the opening left of the stair leads to the large bay marked
111. The opening on the right leads to a shallower room with a short
side connection. The west and east strips beside the central block are
visible on both sheets. The paired north returns stop at a lower landing.
No independent lengths or room heights are given. Align the plan to
the adjoining gallery, north wall and modelled side windows.

The modern frontal photograph shows a lit, glazed upper panel and a
moulded lower panel through the left pair of columns. Much of the
opposite doorway is hidden. The shared detailing, transom subdivision,
swing and hardware are estimates, as are all the white room interiors.
"""
CENTRE, HALF, TRANSOM = 6.26, .822, 2.759
PIVOT, AXIS = .731, -7.797
TOP, SOUTH, EDGE = 3.36, -7.871, 7.628


def _alcove(g,s):
    """Continue the solid stair cheek as a painted return. The tile floor
    and gallery soffit already exist through to the north door."""
    g.group('Ground floor | north alcoves')
    b=g.box
    b(s*4.868,-6.322,1.971,.044,2.651,3.963,'plaster')
    for h,d,w,m in [(.083,.166,.074,'332921'),(.187,.042,.061,'base'),
                    (.91,.039,.026,'rim'),(3.704,.046,.054,'trim'),
                    (3.788,.107,.063,'cream')]:
        b(s*(4.889+w/2),-6.33,h,w,2.636,d,m)
    # Close the gap between the wall trim on the return and the casing.
    for edge in (1,-1):
        u,v=((4.88,CENTRE-.945) if edge<0 else (CENTRE+.945,7.55))
        b(s*(u+v)*.5,-7.598,.084,v-u,.097,.168,'332921')
        b(s*(u+v)*.5,-7.616,.19,v-u,.057,.054,'base')
    b(s*6.247,-7.611,3.748,2.756,.098,.132,'cream')
    b(s*6.247,-7.613,3.662,2.756,.064,.04,'trim')


def _door(g,s,hinges):
    x=CENTRE*s
    title='Ground floor | '+('east' if s>0 else 'west')+' north'
    def B(u,z,y,w,b,h,mat):
        g.box(x+u,z,y,w,b,h,mat)
    g.group(title+' casing')
    # Continuous threshold, with the only finish transition behind the stop.
    B(0,-7.76,.005,1.651,.262,.018,'limestone')
    B(0,-7.681,.014,1.595,.012,.003,'brass')
    for k in (-1,1):
        B(k*.803,-7.759,1.375,.057,.274,2.758,'cream')
        B(k*.829,-7.6,1.38,.157,.123,2.758,'cream')
        B(k*.889,-7.531,1.391,.051,.039,2.781,'trim')
        B(k*.921,-7.548,1.395,.027,.037,2.79,'limestone')
        B(k*.766,-7.716,1.097,.05,.035,2.194,'trim')
        B(k*.878,-7.561,.102,.154,.122,.206,'base')
        B(k*.813,-7.904,1.386,.135,.047,2.761,'paper')
        B(k*.78,-7.935,1.386,.022,.019,2.757,'rule')
        # Restrained round boss at the outer corner of the painted frame.
        g.ball(x+k*.837,-7.53,2.118,.027,.013,.027,'rim',8)
    B(0,-7.76,2.225,1.558,.271,.07,'cream')
    B(0,-7.76,2.734,1.607,.271,.055,'cream')
    B(0,-7.581,2.775,1.914,.147,.093,'cream')
    B(0,-7.568,2.848,2.008,.189,.053,'trim')
    B(0,-7.581,2.898,2.051,.167,.046,'limestone')
    B(0,-7.91,2.77,1.763,.046,.073,'paper')
    # Fixed glazed transom. Neither the upper light nor the glazed leaves
    # have a solid backing. Only the lower fields are solid.
    g.face([(x+u,-7.774,h) for u,h in [(-.775,2.257),(.775,2.257),
                                        (.775,2.708),(-.775,2.708)]],'crystal')
    for k in (-1,0,1):
        B(k*.391,-7.774,2.482,.035 if k==0 else .022,.049,.449,'cream')
    for k in (-1,1):
        name=title+(' left' if k<0 else ' right')
        hinges[name]=[x+PIVOT*k,AXIS,-k,'north',x,AXIS,0]
        g.group(name)
        for u in (.062,.674):
            B(u*k,AXIS,1.0985,.114,.076,2.155,'cream')
        for y,h in [(.118,.194),(.807,.184),(2.063,.226)]:
            B(.368*k,AXIS,y,.498,.076,h,'cream')
        B(.368*k,AXIS,.465,.498,.042,.5,'cream')
        # Single rectangular vision panel, with narrow inset beads.
        g.face([(x+k*u,AXIS,y) for u,y in
               [(.116,.897),(.621,.897),(.621,1.952),(.116,1.952)]],'crystal')
        for f in (-1,1):
            for y,height in [(.465,.500),(1.4245,1.051)]:
                for q in (-1,1):
                    B(k*(.368+q*.241),AXIS+f*.026,y,.017,.029,height,'trim')
                    B(k*.368,AXIS+f*.026,y+q*(height*.5-.009),.476,.029,.018,'trim')
            B(.062*k,AXIS+.041*f,.994,.069,.013,.218,'a37c49')
            for h in (.927,1.061):
                g.rod((x+.062*k,AXIS+.044*f,h),(x+.062*k,AXIS+.091*f,h),.013,'brass',8)
            g.rod((x+.062*k,AXIS+.091*f,.914),
                  (x+.062*k,AXIS+.091*f,1.074),.014,'brass',9)
        for y in (.222,1.108,2.028):
            g.rod((x+PIVOT*k,AXIS-.018,y-.056),
                  (x+PIVOT*k,AXIS-.018,y+.056),.012,'brass',8)


# Pixel checks on the 1024px diagrams: west sheet = east + (167,-3).
# Vertical runs at columns 386,400,452,466 on sheet 3 separate the two
# side strips and the centre. Wall breaks agree on both sheets. Preserve
# the open 111 space rather than modelling a boxed corridor around it.
# Window jambs constrain the east cross walls more tightly than plan pixels.
NORTH, STAIR, MID = -25.26, -22.58, -23.92
INNER, TURN, OUTER = 1.86, 4.68, 5.94
BASE, RISE = -3.347, 3.347/20
# (x, z, outward x, outward z, label). The plan indicates openings, not
# hardware. Swing into the wider space so the two narrow aisles stay clear.
DOORS = [
    (-3.92,-13.06,-1,0,'West lower bay'),
    (-3.92,-14.99,-1,0,'West middle bay'),
    (3.91,-9.53,1,0,'East foyer link'),
    (3.91,-12.49,1,0,'East lower bay'),
    (3.91,-14.70,1,0,'East middle bay'),
    (3.91,-16.97,1,0,'East upper bay'),
    (3.91,-19.96,1,0,'East end bay'),
]
for sign, label in ((-1,'West'),(1,'East')):
    for i, z in enumerate((-15.21,-18.28,-21.14)):
        DOORS.append((sign*2.55,z,-sign,0,label+' centre '+str(i+1)))
    DOORS.append((sign*6.78,STAIR,0,-1,label+' end return'))

# (axis, fixed coordinate, start, end). The opening in the middle of
# the stair wall and the step around the short east partition stay open.
WALLS = [
    (0,-3.92,-17.503,-11.61), (1,-11.61,-EDGE,-3.92),
    (1,-14.43,-EDGE,-3.92),
    # Both floor sheets show a narrow opening at the far end of the
    # west aisle and a shorter break in the L by the east windows.
    # Model the wall ends only. Neither sheet establishes a door leaf.
    (1,-17.56,-EDGE,-3.79), (1,-17.56,-2.89,-2.607),
    (0,-2.55,STAIR,-13.79), (0,2.55,STAIR,-13.79),
    (0,3.91,STAIR,SOUTH), (1,-10.16,3.91,EDGE),
    (1,-13.27,3.91,EDGE), (1,-15.52,3.91,EDGE),
    (1,-19.15,3.91,EDGE), (0,6.16,-15.52,-14.207),
    (1,-14.15,6.103,6.30), (1,-14.15,7.06,EDGE),
    (1,STAIR,-EDGE,-.937), (1,STAIR,.937,EDGE),
    (0,-OUTER,NORTH,STAIR), (0,OUTER,NORTH,STAIR)
]


def _runs():
    runs=[]
    for axis,c,l,r in WALLS:
        centres=sorted(p[1-axis] for p in DOORS if p[axis]==c and p[axis+2] and l<p[1-axis]<r)
        for a,b in zip([l]+[k+.48 for k in centres],[k-.48 for k in centres]+[r]):
            assert a<b, (axis,c,a,b)
            runs.append((axis,c,round(a,4),round(b,4)))
    assert len(runs)==len(WALLS)+len(DOORS)
    return runs


def _panel(g,l,r,a,b,y,t,mat='paper'):
    g.box((l+r)/2,(a+b)/2,y,r-l,b-a,t,mat)


def _rooms(g,hinges):
    from foyer_205 import door
    from foyer_northglass import CENTRES
    g.group('111 | continuous floor and soffit')
    def panel(*args):
        _panel(g,*args)
    # The rear landing also covers the centre of the basement approach.
    panel(-EDGE,EDGE,STAIR,SOUTH,-.071,.142)
    panel(-INNER,INNER,NORTH,STAIR,-.071,.142)
    panel(-EDGE,EDGE,NORTH,SOUTH,TOP+.064,.128)
    for x in range(-7,8):
        panel(x-.004,x+.004,NORTH if abs(x)<INNER or abs(x)>OUTER else STAIR,
              SOUTH,.0007,.0014,'e2eaf0')
    for z in range(-22,-7):
        panel(-EDGE,EDGE,z-.004,z+.004,.0011,.0022,'e2eaf0')
    for s in (-1,1):
        # Side lights use the existing exterior frames, at their actual axes.
        a,b=sorted((s*EDGE,s*(EDGE+.124)))
        for l,r in zip([NORTH]+[t+.5335 for t in sorted(CENTRES)],
                       [t-.5335 for t in sorted(CENTRES)]+[SOUTH]):
            panel(a,b,l,r,TOP/2,TOP)
        for t in CENTRES:
            panel(a,b,t-.5335,t+.5335,.356,.712)
            panel(a,b,t-.5335,t+.5335,(2.796+TOP)/2,TOP-2.796)
        panel(*sorted([s*(EDGE-.018),s*EDGE]),NORTH,SOUTH,.059,.118,'rule')
        panel(*sorted((s*OUTER,s*EDGE)),NORTH,STAIR,-.071,.142)
        # Keep the rectangular transom above the north outside pair clear.
        panel(*sorted((s*.999,s*EDGE)),NORTH-.114,NORTH,TOP/2,TOP)
        # The first opening under each of the grand stair returns.
        center=s*CENTRE
        a,b=((-EDGE,3.91) if s<0 else (3.91,EDGE))
        for lo,hi in [(a,center-HALF),(center+HALF,b)]:
            panel(lo,hi,-7.9,-7.88,TOP/2,TOP)
        panel(center-HALF,center+HALF,-7.9,-7.88,(TOP+TRANSOM)/2,TOP-TRANSOM)
    panel(-.999,.999,NORTH-.114,NORTH,(3.243+TOP)/2,TOP-3.243)

    g.group('111 | shared wall runs')
    runs=_runs()
    for axis,c,a,b in runs:
        def strip(lo,hi,y,h,m):
            if axis:panel(a,b,c+lo,c+hi,y,h,m)
            else:panel(c+lo,c+hi,a,b,y,h,m)
        strip(-.057,.057,1.68,3.36,'paper')
        for k in (-1,1):
            lo,hi=sorted((k*.057,k*.074))
            strip(lo,hi,.058,.116,'rule')
            strip(lo,hi,3.322,.042,'rule')
    # Two repeated outlines are visible between the long walls. Preserve
    # their footprint only. The plan gives no reliable height or use.
    g.group('111 | plan outlines')
    for z in (-13.61,-20.10):
        panel(-.66,.66,z-.015,z+.015,.004,.003,'rule')
        for s in (-1,1):
            for d in (-.55,.55):
                panel(*sorted((s*.66,s*2.02)),z+d-.012,z+d+.012,.004,.003,'rule')
            for x in (.66,2.02):
                panel(s*x-.012,s*x+.012,z-.538,z+.538,.004,.003,'rule')
    for entry in DOORS:
        door(g,hinges,*entry,prefix='111',H=0)
    return [p[:4] for p in DOORS],runs


def _stairs(g):
    """Two U turns flank the outside doors on sheets 3 and 4. The arrows
    on basement sheet 1 confirm the direction of return. The two equal
    ten-riser flights and the landing elevation use the model's lower
    datum. The lower landing connects to room 012.
    """
    def panel(*args):
        _panel(g,*args)
    g.group('111 | north lower landing')
    panel(-INNER,INNER,MID,STAIR,BASE-.071,.142)
    panel(-INNER,INNER,MID-.114,MID,(BASE-.142)/2,-BASE-.142)
    # The wall of 012 and its opening are now part of foyer_cellar.
    panel(-OUTER,OUTER,NORTH-.114,NORTH,BASE/2,-BASE)
    for side in (-1,1):
        g.group('111 | '+('east' if side>0 else 'west')+' return stairs')
        def rect(l,r,*args):
            panel(*sorted((side*l,side*r)),*args)
        def line(a,b,r,mat='pencil'):
            g.rod((side*a[0],a[1],a[2]),(side*b[0],b[1],b[2]),r,mat,7)
        rect(OUTER,OUTER+.114,NORTH,STAIR,BASE/2,-BASE)
        rect(INNER,OUTER,NORTH,STAIR,BASE-.071,.142)
        rect(TURN,OUTER,NORTH,STAIR,.75*BASE,-BASE/2)
        rect(INNER-.036,INNER,NORTH,MID,-.16,.056)
        # Low divider follows the first flight, not a level wall.
        outline=[(INNER,MID-.045),(TURN,MID-.045),(TURN,MID+.045),(INNER,MID+.045)]
        g.loft([(side*x,z,BASE) for x,z in outline],
               [(side*x,z,-9*RISE*(x-INNER)/(TURN-INNER)) for x,z in outline],'paper')
        for start,end,lo,hi,y in ((INNER,TURN,NORTH,MID-.045,0),
                                  (TURN,INNER,MID+.045,STAIR,BASE/2)):
            step=(end-start)/9
            for i in range(9):
                a,b=sorted((start+step*i,start+step*(i+1)))
                top=y-(i+1)*RISE
                rect(a,b,lo,hi,(BASE+top)/2,top-BASE)
                nose=start+step*i+.009*(1 if step>0 else -1)
                rect(nose-.009,nose+.009,lo+.015,hi-.015,top+.001,.002,'rule')
            for z in (lo+.097,hi-.097):
                line((start,z,y+.88),(end,z,y-9*RISE+.88),.024)
                for i in (0,3,6,9):
                    x=start+step*i
                    top=y-i*RISE
                    line((x,z,top-RISE),(x,z,top+.88),.014,'rule')
        # Guard the top landing over the inner end of the lower return.
        for z in (MID+.074,(MID+STAIR)/2,STAIR-.084):
            line((INNER-.045,z,0),(INNER-.045,z,.935),.017)
        line((INNER-.045,MID+.074,.935),(INNER-.045,STAIR-.084,.935),.024)
        line((INNER-.045,MID+.074,.524),(INNER-.045,STAIR-.084,.524),.013,'rule')


def fit(g,hinges,remove,origin):
    for side in (-1,1):
        _alcove(g,side)
        _door(g,side,hinges)
    plan=_rooms(g,hinges)
    _stairs(g)
    return plan
