"""Old Main lower stairs, a white study of the two returns by the south lobby.

Penn State Old Main diagrams, PDF pp. 1 and 3, facing opposite directions:
https://equity.psu.edu/staff/evacuation-maps/old-main.pdf
The DN label starts on the flight by the outside wall. Both lower flights
return under the top landings and meet below the vestibule. The plan cut
on p. 3 hides several lower steps visible on p. 1. Tread lines suggest an
8 + 14 split. The floor datum, wall thickness, handrails and lobby
thresholds are estimates. foyer_cellar fits the north door to this landing.

Coordinates (x, z, y) in metres from the foyer, positive z toward the lawn.
Keep the dimensions in foyer_lower.js in sync. The host supplies the upper
vestibule slab and its walls. Each side cut spans abs(x)=2.125..7.67,
z=7.794..10.38. The lower landing crosses under the centre of the vestibule.
"""
from math import pi, cos, sin
from foyer_mesh import colors

NORTH, MID, SOUTH = 7.794, 9.09, 10.38
CUT, UPPER, LOWER, TURN, OUTER = 2.125, 4.38, 2.60, 6.40, 7.67
TOP, BASE, SLAB = 0., -3.347, .166
RISE = -BASE/22
HALF = -RISE*8
# The same ink and white as the corridor plan study. Cool tones distinguish
# vertical faces and shaded returns when glancing down from the top step.
INK, RULE, PAPER = 'pencil', 'rule', 'paper'
WASH, SHADE, EDGE = 'e2eaf0','b8cbd6','869aa9'


def _flight(g,s,top,to,h,n,z0,z1):
    """n risers, n-1 treads. Each end abuts a horizontal landing."""
    delta=(to-top)/(n-1)
    width=z1-z0
    mid=(z0+z1)/2
    d=1 if delta>0 else -1
    for i in range(n):
        a=top+delta*i
        y=h-RISE*i
        # Vertical riser slopes down in the travel direction. The portion
        # below the treads is closed by the cut string against the centre.
        # At the start of each flight the landing slab itself is already
        # the first riser. A second face here flickers when looking back up.
        if i:
            g.face([(s*a,z0,y-RISE),(s*a,z1,y-RISE),
                    (s*a,z1,y),(s*a,z0,y)][::s*d],WASH)
        # The fine return runs down the face of the nosing. No part rises
        # above the walking height encoded in lowerFloor().
        g.box(s*(a+.004*d),mid,y-.012,.012,width-.024,.020,INK)
        g.box(s*(a+.002*d),mid,y-.032,.006,width-.024,.014,SHADE)
        if i==n-1:
            continue
        b=a+delta
        y-=RISE
        g.face([(s*a,z0,y),(s*b,z0,y),(s*b,z1,y),(s*a,z1,y)][::s*d],PAPER)
        # A narrow graphite line at each end makes the change of level readable.
        for z in [z0+.032,z1-.032]:
            g.box(s*(a+b)/2,z,y+.001,abs(delta)-.012,.014,.002,RULE)
        for z,j in [(z0,1),(z1,-1)]:
            g.face([(s*a,z,y-.312),(s*b,z,y-.312),
                    (s*b,z,y),(s*a,z,y)][::s*d*j],SHADE)
    # A bottom return closes the landing side of the last riser.
    g.box(s*(to-.018*d),mid,h-n*RISE-.078,.036,width,.156,SHADE)


def _rails(g,s):
    """Centre balustrades, wall rails and the guard at the upper landing."""
    def bar(a,b,r,mat=INK):
        g.rod((s*a[0],a[1],a[2]),(s*b[0],b[1],b[2]),r,mat,7)
    for start,stop,h,n,near,far in [
            (UPPER,TURN,TOP,8,MID+.054,SOUTH-.113),
            (TURN,LOWER,HALF,14,MID-.054,NORTH+.113)]:
        dx=(stop-start)/(n-1)
        for i in range(n):
            a=start+dx*i
            y=h-i*RISE
            # Posts meet either a nosing or the turning landing.
            if i in (0,n-1) or i%2==0:
                bar((a,near,y-.085),(a,near,y+.912),.017,EDGE)
            if i in (0,n-1) or i%4==0:
                face=NORTH+.015 if far<MID else SOUTH-.015
                bar((a,far,y+.913),(a,far,y+.795),.013,INK)
                bar((a,far,y+.795),(a,face,y+.795),.012,INK)
            if i==n-1:
                continue
            bar((a+dx*.50,near,y-RISE),(a+dx*.50,near,y+.83),.009,RULE)
        h2=h-RISE*(n-1)
        for z in (near,far):
            bar((start,z,h+.918),(stop,z,h2+.918),.026)
        bar((start,near,h+.130),(stop,near,h2+.130),.013,EDGE)
        # A wide diagonal wash on each string and a crisp top edge.
        for z in (near,far):
            bar((start,z,h-.12),(stop,z,h2-.12),.036,RULE)
            bar((start,z,h-.076),(stop,z,h2-.076),.009,INK)
        # Bend the wall rail back to the wall at both ends.
        wall=NORTH if far<MID else SOUTH
        for x,y in ((start,h),(stop,h2)):
            bar((x,far,y+.918),(x,wall,y+.918),.026)
    # Rounded return at the turn between the two sloping centre rails.
    cap=[]
    for i in range(8):
        t=pi*i/7
        cap.append((TURN+.103*sin(t),MID+.054*cos(t),HALF+.918+RISE*(1.-i/7)))
    for a,b in zip(cap,cap[1:]):
        bar(a,b,.026)
    # The top landing spans the lower return. Guard the exposed short edge.
    bar((UPPER,NORTH+.122,-.046),(UPPER,NORTH+.122,.918),.021)
    for y in [.108,.918]:
        bar((UPPER,NORTH+.122,y),(UPPER,MID+.054,y),.025 if y>.5 else .014)
    for i in range(1,9):
        z=NORTH+.122+i*(MID+.054-NORTH-.122)/9
        bar((UPPER,z,.108),(UPPER,z,.913),.011,EDGE)
    # A short vertical return anchors the final centre post to the lower slab.
    bar((LOWER,MID-.054,BASE),(LOWER,MID-.054,BASE+.918+RISE),.019)


def lower(g):
    """Add the two mirrored staircases. The level below has one common landing."""
    colors.setdefault(PAPER,'fffefa')
    colors.setdefault(INK,'506879')
    colors.setdefault(RULE,'bbc6c6')
    span=SOUTH-NORTH
    z=(SOUTH+NORTH)/2
    g.group('Lower study | central landing')
    g.box(0,z,BASE-.082,2*LOWER,span,.164,PAPER)
    # Continue the white underside across the bottom of the tiled vestibule.
    g.box(0,z,-SLAB-.002,2*CUT,span-.008,.012,WASH)
    # The playable basement builds the partition and door at NORTH.
    for front,sign in [(SOUTH,-1)]:
        # Slip the white lining under the floor and into the opening
        # by 8 mm. Its cap must not appear on the vestibule paving.
        g.box(0,front-sign*.038,(BASE-.011)/2,2*OUTER,.092,-BASE-.011,PAPER)
        g.box(0,front+sign*.008,BASE+.047,2*OUTER,.015,.094,SHADE)
        g.box(0,front+sign*.011,BASE+.099,2*OUTER,.013,.013,INK)

    for i in range(-2,3):
        g.box(i,z,BASE+.001,.012,span-.09,.002,RULE)
    for s in (-1,1):
        g.group('Lower study | '+('east' if s>0 else 'west')+' landing')
        g.box(s*(UPPER+CUT)/2,z+.002,-SLAB/2,UPPER-CUT,span-.008,SLAB,PAPER)
        g.box(s*(UPPER+CUT)/2,z,-SLAB-.002,UPPER-CUT,span-.008,.012,WASH)
        g.box(s*UPPER,z,-SLAB+.012,.018,span-.012,.024,INK)
        g.box(s*(OUTER+TURN)/2,z,HALF-.086,OUTER-TURN,span,.172,PAPER)
        g.box(s*(OUTER+.044),z,(HALF-.004)/2,.088,span-.008,-HALF-.004,PAPER)
        g.box(s*(OUTER-.018),z,HALF+.044,.032,span,.087,RULE)
        g.box(s*(OUTER-.026),z,HALF+.094,.028,span,.014,INK)
        # The small opaque return beneath the top landing follows the thick
        # line on the lower-level diagram. Stop at the common vestibule.
        g.box(s*(UPPER+LOWER)/2,MID+.048,(BASE-SLAB)/2,UPPER-LOWER,.096,-BASE-SLAB,WASH)
        g.box(s*(LOWER+.046),(MID+SOUTH)/2,(BASE-SLAB)/2,.092,SOUTH-MID,-BASE-SLAB,WASH)
        g.box(s*(LOWER-.005),MID+.031,(BASE-SLAB)/2,.011,.06,-BASE-SLAB,EDGE)
        g.box(s*(LOWER-.008),(MID+SOUTH)/2,BASE+.045,.015,SOUTH-MID,.09,SHADE)
        for x in [UPPER-.076,TURN+.100]:
            for a,b,y in [(NORTH+.12,MID-.08,HALF),(MID+.10,SOUTH-.11,HALF)] if x>TURN else [(NORTH+.13,SOUTH-.11,0)]:
                g.box(s*x,(a+b)/2,y+.001,.015,b-a,.002,RULE)
        g.group('Lower study | '+('east' if s>0 else 'west')+' stair')
        _flight(g,s,UPPER,TURN,TOP,8,MID,SOUTH)
        _flight(g,s,TURN,LOWER,HALF,14,NORTH,MID)
        # The two stair ribbons meet a common opaque string in the middle.
        # This prevents an eye-level gap into the unseen space under the steps.
        g.face([(s*UPPER,MID+.008,-2.47),(s*TURN,MID+.008,HALF-.212),
                (s*TURN,MID+.008,HALF-.016),(s*UPPER,MID+.008,-.153)][::s],WASH)
        _rails(g,s)
