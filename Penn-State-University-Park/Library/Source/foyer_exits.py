"""Walk the main side entrances without switching scenes.
Exterior coordinates are kept in geometry.json. The two office corridors
use the measured exterior thresholds as endpoints. The slight change of
bearing, plaster reveals, fanlights and vestibule slopes are estimates.
"""
import json
from pathlib import Path
from math import sin, cos, pi
from foyer_side_detail import paired,fanlight,sidelights

START,END=7.78,31.86
AXIS={1:2.16,-1:2.36}
def shift(x):
    return AXIS[1 if x>0 else -1]*min(1,max(0,(abs(x)-START)/(END-START)))

def install(g,holes,origin):
    pivots={}
    # Use the same linear registration for walls, stair nosings and vaults.
    # Only the two side wing assemblies change bearing.
    for (section,key),(v,t,f,ids) in g.m.items():
        if ' | plan ' not in section:continue
        for j in range(0,len(v),3):
            v[j+1]=round(v[j+1]+shift(v[j]),5)
    # The internal glass pairs had previously been frozen in their open pose.
    # Store the closed pose so both Blender and the walk use real hinge axes.
    for (section,key),value in list(g.m.items()):
        if not section.endswith(' | open glass doors'):continue
        s=1 if section.startswith('East') else -1
        v,t,F,ids=g.m.pop((section,key))
        for i in range(0,len(F),3):
            tri=[v[o*3:o*3+3] for o in F[i:i+3]]
            k=1 if tri[0][1]>0 else -1
            px,pz=7.704*s,1.154*k
            name=leafname(s,k,'arch')
            pivots[name]=[px,pz,-s*k,'arch']
            g.group(name)
            g.face([(px+s*k*(z-k*1.227),pz-s*k*(x-px),max(h,.021)) for x,z,h in tri],key)
    for s in (-1,1):
        vestibule(g,s,pivots)
    shell=json.loads((Path(__file__).parent/'geometry.json').read_text('utf8'))
    for code,s in [('A',-1),('B',1)]:
        zc=AXIS[s]+origin
        counts=[0,0,0,0]
        cuts=set(holes[code])
        offset=0
        for label,(v,faces) in shell[code].items():
            if label not in ('Halls • Continuous cores','Halls • Masonry','North • Panelled leaves','North • Bowed pulls','North • Fanlight glass'):
                offset+=len(faces)
                continue
            for i,f in enumerate(faces):
                tri=[v[j] for j in f]
                x,z,h=zip(*tri)
                a=[s*j for j in x]
                if min(h)>11 or max(h)<2.225:continue
                if label.endswith('cores'):
                    if max(a)-min(a)>.005 or min(a)<23 or max(z)<4 or min(z)>9:continue
                    counts[0]+=1
                elif label.endswith('Masonry'):
                    if min(a)<35.1 or max(z)-min(z)<28:continue
                    if max(a)<=35.38:counts[0]+=1
                    elif min(a)>35.88 and min(h)>2.24 and max(h)<2.45:
                        # Cut the running stone belt at the opening. Keep its
                        # original profile and both masonry returns.
                        g.group(('East' if s>0 else 'West')+' | outside belt')
                        for k in (-1,1):
                            g.face([(u,w-origin if k*(w-zc)>.93 else AXIS[s]+k*.93,y-2.424) for u,w,y in tri],'b6a998')
                        counts[1]+=1
                    else:continue
                else:
                    if min(a)<35.7 or min(h)<2.31 or max(abs(j-zc) for j in z)>.926:continue
                    # The fixed exterior mesh retains the stone arch, tracery,
                    # lantern, architrave and sill. Replace its opaque glazing
                    # and over-thick display doors with a working assembly.
                    counts[3 if label.endswith('glass') else 2]+=1
                cuts.add(offset+i)
            offset+=len(faces)
        assert counts==[14,16,1728 if s>0 else 1456,104 if s>0 else 80], (s,counts)
        holes[code]=sorted(cuts)
    assert len(pivots)==12
    return pivots

def leafname(s,k,kind):
    return ('East' if s>0 else 'West')+' | '+kind+' leaf '+('north' if k<0 else 'south')

def vestibule(g,s,pivots):
    z=AXIS[s]
    # The exterior stone sill rises 17.5 mm above the outer landing.
    # Pitch the floor down 101.5 mm to meet the top of this stone.
    slope=-.1015/(34.89-32.12)
    room=('East' if s>0 else 'West')+' | side vestibule'
    def B(d,q,y,w,b,h,m):g.box(s*d,z+q,y,w,b,h,m)
    def P(d,q,y):return s*d,z+q,y
    g.group(room)
    # Sides, vaulted soffit, jamb returns and fanlight at the inner pair.
    for k in (-1,1):
        B(31.94,k*1.159,1.127,.16,.482,2.254,'plaster')
        B(33.67,k*1.475,1.925,3.30,.15,4.11,'plaster')
        B(33.67,k*1.374,.025,3.30,.055,.226,'shadow')
        B(33.67,k*1.372,.172,3.30,.068,.054,'wood')
        B(33.67,k*1.376,.91,3.30,.054,.045,'rim')
    # Continue the first-floor vault, leaving open transoms at both ends.
    def vault(d,a):return P(d,1.4*cos(a),2.54+1.4*sin(a))
    for j in range(24):
        a,b=j*pi/24,(j+1)*pi/24
        g.face([vault(END,a),vault(END,b),vault(35.1675,b),vault(35.1675,a)],'plaster')
    for outer in (False,True):
        fanlight(g,P,B,vault,outer)
        paired(g,P,B,s,z,pivots,room,leafname,outer)
    if s>0:sidelights(g,P,B)
    B(31.99,0,-.063,.26,2.8,.126,'tile')
    B(31.916,0,.006,.231,1.751,.012,'brass')
    for a,b,w in [(32.12,34.89,1.4),(34.89,35.184,1.4),(35.184,35.6765,.909)]:
        corners=[(a,-w),(a,w),(b,w),(b,-w)]
        g.loft(*[[P(d,u,max(-.1015,slope*(d-32.12))+y) for d,u in corners] for y in (-.107,0)],'tile')
    # Cover the bevel where the old stone sill meets the new tile.
    B(35.682,0,-.102,.058,1.798,.009,'brass')
    for k in (-1,1):
        B(35.26,k*1.149,1.222,.185,.502,2.66,'plaster')
        B(35.494,k*.929,1.223,.642,.062,2.658,'cream')
        B(35.178,k*.94,1.23,.113,.100,2.644,'wood')
        B(35.141,k*.989,1.231,.066,.044,2.642,'rim')
    from foyer_art import pendant
    pendant(g,s*33.644,z,3.934,1.12)
