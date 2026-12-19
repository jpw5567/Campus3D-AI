"""Restore the three level two rear windows shown on sheet 6 and the facade.
Reuse the exterior frames. Filter the center bay in BOTH original halves.
Run after the third-floor cuts because they split the same backing faces.
"""
import json
from pathlib import Path
from foyer_bayglass import GLASS,BACKING,_outside,_meets

SASH=(-4.36,0.,4.36)
LOW,HIGH=5.3525,7.5275
Z=-26.142
OPEN=[((x-.54,x+.54),(-26.19,-25.18),(LOW+.005,HIGH-.005)) for x in SASH]

def trim(tri):
    if min(p[1] for p in tri)>-25.18:return None
    q=[tri]
    for box in OPEN:
        if _meets(tri,box):q=[f for p in q for f in _outside(p,box)]
    return None if len(q)==1 and q[0] is tri else q

def fit(g,remove,origin):
    for (name,mat),(v,uv,F,ids) in list(g.m.items()):
        if not name.endswith(('backing','masonry returns')) or not F or min(v[1::3])>-25.18:continue
        g.group('205 | rear backing')
        keep=[]
        for j in range(0,len(F),3):
            tri=[v[k*3:k*3+3] for k in F[j:j+3]]
            pieces=trim(tri)
            if pieces is None:keep.extend(F[j:j+3])
            else:
                for p in pieces:g.face(p[::-1],mat)
        F[:]=keep
    shell=json.loads(Path(__file__).with_name('geometry.json').read_text(encoding='utf8'))
    for code in 'AB':
        offset=0
        cuts=set(remove[code])
        g.group('205 | rear stone')
        for name,(v,F) in shell[code].items():
            if name in BACKING or name==GLASS:
                local=[(x,z-origin,y-2.424) for x,z,y in v]
                for j,f in enumerate(F,offset):
                    if j in cuts:continue
                    tri=[local[i] for i in f]
                    if name==GLASS:
                        if all(abs(z-Z)<.014 and LOW-.002<=y<=HIGH+.002 and abs(x)<5 for x,z,y in tri):
                            cuts.add(j)
                        continue
                    pieces=trim(tri)
                    if pieces is None:continue
                    cuts.add(j)
                    for p in pieces:g.face(p,'b6a998')
            offset+=len(F)
        remove[code]=sorted(cuts)
    for x in SASH:
        end=-25.26
        depth=end-Z+.006
        g.group('205 | north reveal')
        for k in (-1,1):
            g.box(x+k*.545,(end+Z-.006)/2,(LOW+HIGH)/2,.032,depth,HIGH-LOW,'paper')
            g.box(x+k*.554,end+.013,(LOW+HIGH)/2,.047,.026,HIGH-LOW+.035,'rule')
        g.box(x,(end+Z-.006)/2,HIGH-.006,1.10,depth,.026,'paper')
        g.box(x,(end+Z+.062)/2,LOW-.006,1.17,depth+.068,.041,'rule')
        g.group('205 | north glass')
        g.face([(x+u,Z,y) for u,y in ((-.543,LOW),(.543,LOW),(.543,HIGH),(-.543,HIGH))],'crystal')
