"""Pattee and Paterno ground study, X toward Curtin Road, Z toward Paterno.

The OPP rings locate the *buildings*. Using them for the occupied ground level
is an estimate. Archive 547 suggests the front bays, piers and central stacks.
Sheet 556 shows an earlier east addition. Neither establishes today's partitions.
The connecting stair, gateway, navigation signs and floor heights are for the
walkthrough. West Pattee materials refer to the Collaboration Commons photos.
"""
from math import pi, sin, cos
from pathlib import Path


def strips():
    """Approximate both OPP rings with horizontal bands, dropping minor reveals."""
    import json
    points = json.loads(Path(__file__).with_name('library-footprint.json').read_text('utf8'))
    ring = [(19.8-float(v),float(u)+27) for u,v in points]
    # The two closed rings in plan.py meet at the link. Sample across the
    # combined envelope between the major changes of width. The paired outer
    # coordinates reproduce the offsets without interior walls at the join.
    edges = [(p,q) for pts in (ring[:71],ring[71:]) for p,q in zip(pts,pts[1:])]
    cuts = [min(z for x,z in ring),-42.4,-35.2,-33.55,-15.84,2.68,5.32,
            15.98,33.26,34.79,35.26,41.15,51.9,56.5,60.17,61.56,64.57,
            68.45,74.25,80.62,102.99,109.68,112.1,117.7,max(z for x,z in ring)]
    for a,b in zip(cuts,cuts[1:]):
        probe=(a+b)/2
        xs=[x+(X-x)*(probe-z)/(Z-z) for (x,z),(X,Z) in edges
            if min(z,Z)<=probe<max(z,Z)]
        yield round(min(xs),3),round(max(xs),3),round(a,3),round(b,3)


def build(r):
    g=r.d
    y=-8.42
    up=-4.68
    h=3.44
    stone='d8d1c4'
    base='646264'
    steel='48535a'
    wood='9d714a'
    ink='16394e'
    b=r.box
    def wall(x,z,w,d):
        b(x,z,y+h/2,w,d,h,stone,True)
        b(x,z,y+.069,w+.018,d+.018,.138,base)
    def sign(x,z,a,msg,w=2.65,bg=ink,reverse=None):
        # Double-sided overhead guide with one face per direction.
        b(x,z,y+2.72,w if a==0 else .08,.08 if a==0 else w,.44,bg)
        for s in (-1,1):
            r.rod(x+s*w*.37*cos(a),z-s*w*.37*sin(a),y+2.89,
                  x+s*w*.37*cos(a),z-s*w*.37*sin(a),y+h,.014,steel)
        for q,text in ((a,msg),(a+pi,reverse or msg)):
            r.sign(x+.043*sin(q),z+.043*cos(q),y+2.72,w,.43,text,'ffffff',bg,q)
    outline=list(strips())
    last=None
    for l,t,a,d in outline:
        x,z=(l+t)/2,(a+d)/2
        r.floor(x,z,y,t-l,d-a,'cec6b5' if z < -31.8 else ('a6a8a8' if z<60 else 'b7b5b0'))
        for left,right in ([(l,20),(30,t)] if a==2.68 else [(l,t)]):
            b((left+right)/2,z,-4.93,right-left,d-a,.1,'e8e5da')
        for edge in (l,t):wall(edge,z,.16,d-a+.015)
        if last is None:wall(x,a,t-l,.16)
        else:
            for u,v in zip(last,(l,t)):
                if abs(u-v)>.015:wall((u+v)/2,a,abs(v-u)+.08,.16)
        last=l,t
    wall(x,d,t-l,.16)
    # The lower stair joins the first-floor cutout at x=20. Each flight
    # rises 1.87 m in eleven steps. The landing interrupts both rails.
    riser=(up-y)/22
    for run,x0 in enumerate((30,24.3)):
        level=y+run*11*riser
        step=4.3/11
        for i in range(11):
            x=x0-(i+.5)*step
            hei=level-y+(i+1)*riser
            b(x,4,y+hei/2,step,2.4,hei,'c6c2ba')
            r.support(x,4,y+hei,step,2.4)
            b(x+.43*step,4,y+hei+.002,.036,2.38,.004,'85796b')
        for side in (2.82,5.18):
            for i in (0,3,6,9,11):
                q=x0-i*step
                r.rod(q,side,level+i*riser,q,side,level+i*riser+.98,.024,steel)
            for height in (.53,.98):
                r.rod(x0,side,level+height,x0-4.3,side,level+1.87+height,.031,steel)
    b(25,4,y+.935,1.4,2.4,1.87,'c6c2ba')
    r.support(25,4,y+1.87,1.4,2.4)
    for side in (2.82,5.18):
        for height in (.53,.98):
            r.rod(24.3,side,y+1.87+height,25.7,side,y+1.87+height,.031,steel)
        # Guard against walking into the side of a stair. No invisible
        # head-high barriers at the top or bottom.
        for i in range(40):
            distance=(i+.5)*.25
            rise=min(1.87,distance*1.87/4.3)+max(0,(distance-5.7)*1.87/4.3)
            b(30-distance,side,y+(rise+.17)/2,.25,.08,rise+.17,'877665',True)
    # Sparse historic pier rhythm and stack bands. The full historic room
    # names, service tunnels and individual contents are intentionally omitted.
    for z in (-30.3,-25.1,-19.8,-14.3,-8.8,8.8,14.3,19.8,25.1,30.3):
        wall(-.64,z,.46,.46)
    for x0,x1 in ((15,25.6),(27.4,35.8)):
        for z in (-8.2,-6.5,-4.8,-3.1,7.7,9.4):
            x=(x0+x1)/2
            w=x1-x0
            b(x,z,y+1.02,w,.14,2.04,'55585a')
            r.block(x,z,y+1.03,w,.58,2.06)
            for j in range(7):b(x,z,y+.12+j*.318,w,.58,.04,'9b9990')
            for j in range(7):b(x0+j*w/6,z,y+1.03,.045,.61,2.06,'756855')
    # West crossover with open center 0.4..2.4. This is a navigation marker,
    # not an assertion that a masonry arch survives at this point.
    for side in (-1,1):
        x=1.4+side*1.13
        b(x,-31.8,y+1.22,.26,.42,2.44,wood,True)
        b(x,-31.8,y+.09,.3,.45,.18,steel)
    b(1.4,-31.8,y+2.94,2.52,.42,1.0,wood)
    # Rounded transition from jambs to header, entirely above head height.
    for i in range(20):
        height=.018+.15*(abs(i-9.5)/9.5)**3
        b(.45+i*.1,-31.8,y+2.44-height/2,.1,.42,height,wood)
    r.sign(1.4,-31.583,y+2.94,2.32,.42,'West Pattee','ffffff',ink)
    r.sign(1.4,-32.017,y+2.94,2.32,.42,'Pattee','ffffff',ink,pi)
    # Commons cues and a clear route to the west wing. Match the existing
    # palette but leave the W003 detail in its own walkable scene.
    for z in (-41,-46,-51,-56,-61):
        b(-1.64,z,y+1.72,.33,.49,3.44,'eeeadc',True)
        b(-.96,z-2.5,y+.23,.94,3.71,.46,'30888e',True)
        b(-1.34,z-2.5,y+.65,.19,3.67,.4,'438894',True)
        b(2.74,z,y+3.31,8.9,.145,.22,'b79674')
    sign(1.4,-23,0,'Pattee   /   Ground')
    sign(1.4,-2.3,0,'West Pattee   ↑',3.15,reverse='←   First floor stairs')
    sign(14,0,pi/2,'West Pattee   ↑',reverse='First floor stairs   ↑')
    sign(31.7,4,pi/2,'First floor stairs')
    sign(10,34,0,'Paterno   /   Ground')
    sign(10,60.2,0,'Paterno   /   Study outline',3.65)
    sign(10,88,0,'Paterno   /   Study outline',3.65)
    g['groundTest']=[[1.4,-31.8,y],[1.4,0,y],[32.4,0,y],[32.4,4,y],
                     [30.1,4,y],[25,4,y+1.87],[19,4,up]]
    g['groundEastTest']=[[1.4,-31.8,y],[1.4,0,y],[10,0,y],[10,62,y],[10,105,y]]
    g['groundNotes']='OPP 556 and 639 projected shell. Stair alignment, floor levels and connectors estimated. Paterno ground interior remains open.'
    r.spawn('ground',1.4,-29.8,pi/2,-.03,level=y)
    r.spawn('lowerStairs',32.4,4,pi,.12,level=y)
    r.spawn('groundEast',10,54.5,pi/2,0,level=y)
