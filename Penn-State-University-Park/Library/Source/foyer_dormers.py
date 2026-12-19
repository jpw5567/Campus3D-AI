"""White fourth-floor dormer wells registered to the existing Old Main shell.
The sash and gabled cap remain in halls.py. Depth is positive into the room.
The plan locates openings but supplies no section or frame details.
"""
from foyer_bayglass import _outside, _meets
from foyer_upper import roof

R=.463
DEPTH=2.969
PANE=.279
TOP=15.044

def lights():
    # axis, sign, face, centre, inward distance to the white lining
    for s in [-1,1]:
        for x in (13.76,17.26,20.76):yield 1,1,10.14,s*x,1.14
        for x in (10.8,14.64,18.48,22.32):yield 1,-1,-5.04,s*x,1.09 if x<22 else .380
        yield 1,1,14.39,30.15*s,1.59
        yield 1,-1,-12.76,30.15*s,1.76
        for z in (-5.48,-2.32,.84,4.,7.16):yield 0,s,s*35.58,z,1.53
        for z in (-21.45,-16.96,-12.48):yield 0,s,s*7.72,z,.72
        yield 1,-1,-25.15,s*2.065,1.40

def base(face):
    return 14.075 if face==-25.15 else 13.784

def volume(light):
    ax,s,f,c,wall=light
    b=[(c-R,c+R)]*2
    b[ax]=tuple(sorted((f-.276*s,f-s*DEPTH)))
    return (*b,(base(f),TOP))

LIGHTS=list(lights())
BOXES=[volume(q) for q in LIGHTS]

def trim(g):
    # The cut extends through the main wall, turns under the pitch
    # and closes again above the flat plaster. Do not clip the office
    # partitions, nor any door or moving part.
    for (name,m),(v,uv,faces,ids) in list(g.m.items()):
        if name not in ('Level 4 | plan envelope','Attic | sloped ceiling','Attic | retained exterior') and not (name.startswith('Upper stair ') and name.endswith('lining')):continue
        if not v or max(v[2::3])<13.78:continue
        g.group(name)
        keep=[]
        # Index cutting boxes in metre cells before clipping the ceiling.
        cells={}
        for b in BOXES:
            for i in range(int(b[0][0])-2,int(b[0][1])+3):
                for j in range(int(b[1][0])-2,int(b[1][1])+3):
                    cells.setdefault((i,j),[]).append(b)
        old=faces[:];faces.clear()
        for j in range(0,len(old),3):
            face=old[j:j+3]
            tri=[tuple(v[k*3:k*3+3]) for k in face]
            bins=cells.get((int(tri[0][0]),int(tri[0][1])),[]) if name=='Attic | sloped ceiling' else BOXES
            parts=[tri]
            for cut in bins:
                if _meets(tri,cut):parts=[q for t in parts for q in _outside(t,cut)]
            if len(parts)==1 and parts[0] is tri:keep.extend(face)
            else:
                for part in parts:
                    g.face(part[::-1],m)
        faces.extend(keep)
    for q in LIGHTS:lining(g,*q)

def lining(g,axis,s,f,c,w):
    def pt(u,d,y):
        a=f-s*d
        return (a,c+u,y) if axis==0 else (c+u,a,y)
    def box(u,d,y,width,depth,h,m):
        a,b=(depth,width) if axis==0 else (width,depth)
        g.box(*pt(u,d,y),a,b,h,m)
    def surround(distance,half,lo,hi,t,thick,tint):
        for k in (-1,1):box(k*half,distance,(lo+hi)/2,t,thick,hi-lo,tint)
        for y in (lo,hi):box(0,distance,y,2*half+t,thick,t,tint)
    lo=base(f)
    g.group('Level 4 | dormer glass')
    g.face([pt(u,PANE,h) for u,h in [(-.494,lo-.013),(.494,lo-.013),(.494,TOP+.017),(-.494,TOP+.017)]],'crystal')
    g.group('Level 4 | dormer reveals')
    surround(.296,.452,lo+.015,TOP-.009,.034,.032,'rule')
    # A projecting sill and two splayed cheeks meet the old gable frame.
    box(0,(PANE+w+.099)/2,lo-.008,1.054,w+.091-PANE,.052,'paper')
    box(0,w+.086,lo-.026,1.063,.048,.044,'rule')
    box(0,(PANE+DEPTH+.004)/2,TOP-.001,.947,DEPTH-PANE-.004,.04,'paper')
    box(0,DEPTH-.009,14.918,.951,.035,.28,'paper')
    for k in (-1,1):
        u=k*(R-.005)
        box(u,(PANE+w)/2,(lo+TOP)/2,.024,w-PANE+.03,TOP-lo+.031,'paper')
        # The triangular cheeks end at the sloped plaster, leaving the
        # player's headroom unchanged on the room side of the wall.
        for i in range(14):
            a=w+(DEPTH-w)*i/14
            b=w+(DEPTH-w)*(i+1)/14
            def edge(d):
                x,z,_=pt(u,d,0)
                return pt(u,d,roof(x,z)-.017)
            g.face([edge(a),edge(b),pt(u,b,TOP),pt(u,a,TOP)],'paper')
        x,z,_=pt(u,w,0)
        top=max(lo+.025,roof(x,z)-.005)
        box(k*.472,w+.008,(lo+top)/2,.042,.046,top-lo,'rule')
