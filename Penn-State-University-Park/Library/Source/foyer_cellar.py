"""Old Main basement study. Penn State diagram 1 is upside-down relative
to 2. Register at the lower lobby, piers and entry landings, with the
portico at positive z. Passages in the wall runs are estimated from plan
breaks. The public sheets do not document materials or exact door swings.
"""
from pathlib import Path
import json
from foyer_level import Level
from foyer_bayglass import _outside

H=-3.347
A=-4.076
E=34.94
K=25.43
N=-12.18
S=13.25
BREAK=13.88
SW=16.46
CX=12.752
CZ=-6.021
R=(H-A)/4

def _shell(g,hinges,remove,origin):
    # The outer stone, courtyard steps and entry jambs predate the basement.
    # Retain the modeled panelled leaves and their hardware, on new hinges.
    raw=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))
    cuts=[((34.76,36.015),(1.433,2.909),(-3.353,-1.323))]
    for s in (-1,1):
        cuts.append((tuple(sorted((s*CX-.526,s*CX+.526))),(-5.968,-4.73),(-4.084,-2.128)))
        cuts.append((tuple(sorted((s*25.39,s*34.98))),(11.045,(BREAK+.065 if s<0 else S+.05)),(H-.031,-.228)))
    def subtract(tris):
        for b in cuts:
            tris=[piece for p in tris for piece in _outside(p,b)]
        return tris
    for code in 'ABC':
        masked=set(remove.get(code,[]))
        off=0
        for name,(v,F) in raw[code].items():
            start=off
            off+=len(F)
            door=name in ('North • Panelled leaves','North • Bowed pulls')
            if not door and name not in ('Halls • Continuous cores','Halls • Masonry','Terrace • Retaining walls'):
                continue
            pts=[(x,z-origin,y-2.424) for x,z,y in v]
            for i,f in enumerate(F,start):
                if i in masked:continue
                tri=[pts[j] for j in f]
                if min(p[2] for p in tri)>-.32:continue
                if door:
                    x,z,y=(sum(t)/3 for t in zip(*tri))
                    if code!='C':continue
                    if x>=36 and abs(z-2.171)<.75:
                        s=1 if z>2.171 else -1
                        label='Level B | lower east '+str(s)
                        hinges[label]=[36.061,round(2.171+s*.734,4),-s,'subexit',36.061,2.171,H]
                    elif abs(abs(x)-CX)<.56 and z< -5.94:
                        s=1 if x>0 else -1
                        label='Level B | court '+str(s)
                        hinges[label]=[round(s*CX+.525,4),CZ,-1,'subexit',s*CX,CZ,A]
                        # Keep the original silhouette but clear the masonry recess.
                        tri=[(s*CX+(u-s*CX)*.949,w,h+.008) for u,w,h in tri]
                    else:continue
                    masked.add(i)
                    g.group(label)
                    g.face(tri,'brass' if 'pulls' in name else 'paper')
                else:
                    pieces=subtract([tri])
                    if len(pieces)==1 and pieces[0] is tri:continue
                    masked.add(i)
                    g.group('Level B | masonry edges')
                    for p in pieces:g.face(p,'b6a998')
        remove[code]=sorted(masked)
    # Existing window cuts may already have replaced a tall masonry face.
    g.group('Level B | masonry edges')
    for (name,m),(v,uv,F,ids) in list(g.m.items()):
        if not name.endswith(('masonry backing','cut backing','masonry returns')):continue
        keep=[]
        for j in range(0,len(F),3):
            tri=[v[u*3:u*3+3] for u in F[j:j+3]]
            pieces=subtract([tri])
            if len(pieces)==1 and pieces[0] is tri:keep.extend(F[j:j+3])
            else:
                for p in pieces:g.face(p,m)
        F[:]=keep
    assert sum(h[3]=='subexit' for h in hinges.values())==4

def _lobby(L):
    # Paired piers in 012, and the four-column grid in 001.
    X=lambda *a:L.wall(0,*a)
    Z=lambda *a:L.wall(1,*a)
    L.slab(-7.63,7.63,-22.58,7.794)
    for s in (-1,1):
        X(s*7.63,-22.58,7.794,(.91,0,2.5))
        # The western column line opens onto the aisle. A thin dashed
        # beam on sheet 2 does not close the space between posts.
        if s<0:
            X(-4.59,-6.65,-3.51,(-5.05,1))
            X(-4.59,1.76,5.14)
        else:
            X(4.59,-6.65,5.14,(.91,0,2.5))
            Z(-.61,4.59,7.63,(6.73,-1))
        for z in (-19.61,-12.35):
            L.post(s*1.52,z,.87,1.34)
        for z in (-6.65,-3.51,-.75,1.76,5.14):
            L.post(s*4.59,z,.59,.69)
            L.post(s*7.63,z,.45,.64)
        L.post(s*1.52,-6.65,.86,.62)
        L.post(s*1.52,-3.51,.86,.62)
        Z(1.76,*sorted((s*4.59,s*7.63)),(s*6.10,1))
        Z(5.14,*sorted((s*4.59,s*7.63)))
    X(-1.91,5.14,7.794,(6.46,-1))
    X(4.15,5.14,7.794,(6.46,1))
    # Central thresholds line up with existing double return stair landings.
    # Two rooms under the transverse beams. Reach 012 via the west
    # aisle, never through the room backs along the center line.
    Z(-6.65,-4.59,7.63)
    Z(-3.51,-4.59,4.59,(2.95,1))
    X(-1.49,-6.65,-3.51)
    Z(5.14,-4.59,4.59,(0,0,2.14))
    # The short projecting pockets beside the rear flights have no door marks.
    Z(-22.58,-6.05,6.05,(0,1))
    for s in (-1,1):
        a,b=sorted((s*6.05,s*7.63))
        L.slab(a,b,-25.26,-22.58)
        X(7.63*s,-25.26,-22.58)
        X(6.01*s,-25.26,-22.58)
        Z(-25.26,a,b)
    Z(7.794,-7.63,7.63,(0,-1))
    # Cap the open edges above both basement walls up to the underside of
    # the upper landings. Dashed spans on the source are suggested as
    # shallow beam studies, keeping the unsurveyed soffit neutral.
    L.g.group('Level B | lower returns')
    for width,z,y in [(12.11,-22.58,-.142),(15.26,7.794,-.163)]:
        L.g.box(0,z,(y-.387)/2,width,.116,y+.387,'paper')
    L.g.group('Level B | diagram spans')
    for z in (-6.65,-3.51,5.14):
        L.g.box(0,z,-.512,9.17,.347,.25,'paper')
    for s in (-1,1):
        L.g.box(s*4.59,-.755,-.52,.348,11.79,.266,'paper')
    for z in (-19.61,-12.35):
        L.g.box(0,z,-.50,3.04,1.33,.226,'paper')

def _crossings(L):
    # Corridors have a common through axis. The east end doglegs towards
    # the undercroft door, whose centre is fixed by the exterior model.
    X=lambda *a:L.wall(0,*a)
    Z=lambda *a:L.wall(1,*a)
    for s in (-1,1):
        a,b=sorted([s*7.63,s*K])
        cx=s*CX
        # Recesses for the two downward thresholds in the light wells.
        L.slab(a,cx-.781,-4.87,7.794)
        L.slab(cx+.781,b,-4.87,7.794)
        L.slab(cx-.781,cx+.781,-3.675,7.794)
        L.ceiling(cx-.781,cx+.781,-4.87,-3.675)
        Z(-4.87,a,b,(cx,0,1.562))
        Z(7.794,a,b)
        X(s*K,N,-4.87)
        end=BREAK if s<0 else S
        X(s*K,7.794,end)
        Z(N,*sorted((s*K,s*E)))
        if s<0:Z(BREAK,-E,-K,(-30.13,-1))
        else:Z(S,K,E)
        L.slab(*sorted((s*K,s*E)),N,end)
    X(-E,N,BREAK)
    X(E,N,S,(2.171,0,1.46))
    # East wing. Screen and deep return near 011. The two northern
    # pass-throughs connect the cross hall and the court.
    Z(-.53,7.63,K,(9.63,-1),(20.02,-1),(24.68,0,1.12))
    Z(2.28,7.63,K,(13.20,0,1.54),(22.87,1))
    X(18.83,-4.87,-.53)
    X(23.15,-4.87,-.53)
    Z(-3.06,7.63,11.14,(10.55,1))
    X(11.14,-4.87,-3.06)
    X(11.73,2.28,7.794,(5.86,1))
    X(18.21,2.28,7.794,(3.21,1))
    X(21.61,2.28,7.794,(5.54,1))
    X(23.96,6.40,7.794,(7.12,-1))
    Z(5.05,7.63,11.73,(9.65,1))
    Z(5.05,13.40,18.21,(16.68,1))
    Z(5.05,18.21,21.61,(20.42,1))
    Z(6.40,23.96,K)
    # West wing, including the shaft with the cross on the plan.
    Z(-.53,-K,-7.63,(-24.68,0,1.12),(-22.37,-1),(-20.37,-1),(-18.32,-1),(-15.28,1),(-10.40,-1))
    Z(2.28,-21.59,-7.63,(-19.22,1),(-16.43,1),(-11.73,1))
    X(-23.15,-4.87,-.53)
    X(-21.59,-4.87,-.53)
    X(-14.70,-4.87,-.53)
    X(-11.23,-4.87,-.53,(-2.57,1))
    X(-17.47,-4.87,-2.03)
    Z(-2.03,-21.59,-17.47,(-20.03,-1))
    X(-19.13,-2.03,-.53)
    X(-16.03,-2.03,-.53,(-1.26,-1))
    Z(-2.03,-17.47,-16.03)
    X(-17.47,-2.03,-.53)
    Z(3.84,-21.59,-17.47)
    X(-21.59,2.28,7.794)
    X(-17.47,2.28,3.84)
    X(-12.55,2.28,5.12)
    X(-9.86,2.28,5.12)
    Z(5.12,-12.55,-7.63,(-11.43,1),(-8.74,1))
    X(-K,-4.87,7.794,(.91,-1),(4.72,0,1.14))
    X(K,-4.87,7.794,(1.63,0,2.32),(4.47,0,1.32))

def _ends(L):
    X=lambda *a:L.wall(0,*a)
    Z=lambda *a:L.wall(1,*a)
    # 017 and 018 have very different footprints. The little north run
    # connects the three perimeter rooms in the northwest corner.
    Z(-5.87,-E,-31.86)
    X(-31.86,N,-5.87,(-6.57,-1))
    X(-28.58,N,-7.27)
    Z(-7.27,-31.86,-K,(-29.87,0,1.03),(-26.96,0,1.02))
    # The long 017 / 018 partition is solid. The 018 doorway opens
    # off a narrow return at the very east end beside the stair hall.
    Z(6.32,-E,-K,(-26.15,1))
    X(-26.86,3.68,6.32)
    Z(3.68,-26.86,-K)
    X(-31.76,6.32,9.45,(8.69,-1))
    Z(9.45,-E,-31.76)
    # 006/007. The central aisle is a shared spur. Each side has an
    # independent door and a set of small outward-facing rooms.
    Z(-.26,K,E,(26.84,-1),(30.11,-1),(32.54,-1))
    X(29.10,N,-3.26,(-10.44,-1),(-7.49,-1),(-4.78,-1))
    X(31.31,N,-.26,(-10.20,1),(-7.34,1),(-4.61,1),(-1.94,0,1.0))
    for z in (-9.15,-5.97):
        Z(z,K,29.10)
        Z(z,31.31,E)
    Z(-2.87,31.31,E)
    # Rise of the diagram toward the outer opening is a dogleg in plan.
    Z(2.94,K,E,(27.35,1),(30.14,1))
    X(31.31,2.94,5.14)
    X(29.39,5.88,8.21)
    Z(5.88,K,E,(27.11,1),(30.15,0,1.13),(32.80,1))
    Z(8.21,27.88,31.73,(30.19,0,1.15))
    X(28.63,9.26,S)
    X(31.81,8.21,S,(11.54,1))
    Z(9.43,31.81,E,(33.11,-1))

def _exits(g):
    g.group('Level B | lower east reveal')
    B=g.box
    # The east arch is a separate lower entrance under the landing.
    B(35.50,2.171,H-.066,1.12,1.514,.132,'paper')
    for s in (-1,1):
        B(35.49,2.171+.772*s,H+1.019,1.10,.106,2.04,'paper')
    B(35.48,2.171,H+2.081,1.08,1.616,.096,'paper')
    B(34.94,2.171,H+2.523,.114,1.50,.874,'paper')
    for s in (-1,1):
        x=CX*s
        g.group('Level B | court threshold '+str(s))
        # Four risers reconcile the gallery's base with the measured court
        # doorstep. Keep the low doorway and white passage independent.
        for k in range(4):
            h=H-R*(k+1)
            B(x,-3.675-(k+.5)*.28,h-.095,1.562,.28,.19,'paper')
            B(x,-3.675-k*.28-.012,h+.001,1.517,.018,.002,'rule')
        B(x,-5.31,A-.081,1.58,1.03,.162,'paper')
        for d in (-1,1):
            B(x+d*.781,-4.2725,A+1.8445,.096,1.195,3.689,'paper')
            B(x+d*.545,-5.418,A+.999,.085,1.096,1.998,'paper')
            u=x+.64*d
            g.rod((u,-3.662,H+.92),(u,-4.735,A+.92),.024,'pencil',8)
            for k in (0,2,3):
                g.rod((u,-3.675-k*.28-.02,H-R*(k+1)),
                      (u,-3.675-k*.28-.02,H-.19*k+.913),.012,'rule',6)
        B(x,-5.42,A+2.018,1.22,1.10,.122,'paper')
        B(x,-4.869,A+2.856,1.57,.114,1.706,'paper')

def fit(g,hinges,remove,origin):
    _shell(g,hinges,remove,origin)
    level=Level(g,hinges,'B',H,2.96)
    _lobby(level)
    _crossings(level)
    _ends(level)
    _exits(g)
    import foyer_bexit,foyer_bglass,foyer_bstairs
    foyer_bexit.fit(g,level,remove,origin)
    foyer_bglass.fit(g,remove,origin)
    foyer_bstairs.fit(g)
    return level.out()
