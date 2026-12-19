"""Make the map from the game mesh. Coordinates are foyer x and z, in m.
Main floors use a horizontal cut. Tread symbols are diagrammatic, anchored
to the modeled flight extents. The two lower routes are separate studies.
"""
from pathlib import Path
import json
from collections import defaultdict
from math import pi, sin, cos
from foyer_exits import shift
SRC=Path(__file__).resolve().parent

def number(x):
    return f'{x:.2f}'.rstrip('0').rstrip('.') or '0'

def strokes(seg):
    # Merge collinear fragments of long wall faces, leaving real breaks.
    paths=set()
    runs=defaultdict(list)
    for a,b in seg:
        a,b=sorted((tuple(round(v,2) for v in a),tuple(round(v,2) for v in b)))
        if a==b:continue
        if a[0]==b[0]:runs[0,a[0]].append((a[1],b[1]))
        elif a[1]==b[1]:runs[1,a[1]].append((a[0],b[0]))
        else:paths.add((a,b))
    for (k,c),parts in runs.items():
        p=sorted(parts)
        start,end=p[0]
        for l,r in p[1:]+[(999,999)]:
            if l>end+.012:
                paths.add(((start,c),(end,c)) if k else ((c,start),(c,end)))
                start,end=l,r
            else:end=max(end,r)
    return ''.join('M'+number(x)+' '+number(z)+'L'+number(u)+' '+number(v) for (x,z),(u,v) in sorted(paths))

LABELS={
 '1':[(-28.47,-5.12,'116'),(-13.8,-1.88,'113'),(-9.64,4.64,'120'),(-28.72,5.7,'117'),
 (9.93,-3.84,'100'),(9.26,6.75,'101'),(16.26,5.22,'102'),(23.78,6.66,'103'),
 (30.48,9.61,'104'),(28.85,-1.45,'105'),(19.5,-3.46,'107'),(15.42,-1.59,'108'),(0,-12.55,'111'),(0,1.74,'Foyer')],
 '2':[(0,-16.9,'205'),(-27.48,.25,'208'),(28.6,.21,'203'),(-16.46,7.23,'210'),(16,7.1,'201'),(-14.52,-3.62,'206A'),(13.5,1.03,'200'),(0,1.28,'Gallery')],
 'B':[[0,0,'001'],[13.88,.91,'002'],[28.82,3.99,'005'],[33.2,-1.7,'006'],[28.55,-1.7,'007'],[13.84,-3.08,'011'],[0,-15.3,'012'],[-30.52,-2.47,'017'],[-28.73,9.54,'018'],[-14.45,5.95,'020']],
 '3':[],'4':[],
 'T':[(0,2.62,'Clock')],'U':[]}

def make(data):
    for k in ('3','4'):LABELS[k]=data['upper'][k]['labels']
    raw={k:[[],[]] for k in LABELS}
    for name,m,V,uv,I in data['meshes']:
        if name in data['hinges'] or name.startswith(('Slide','Inner')):continue
        ys=V[2::3]
        if not ys:continue
        low,high=min(ys),max(ys)
        for key,y in [('1',1.15),('2',5.47),('B',-2.19),('3',10.894),('4',13.57),('T',19.98),('U',27.94)]:
            if not low<=y<=high:continue
            if key=='B' and not ('lower' in name.lower() or 'return stairs' in name or 'Level B' in name or name=='Basement wells | lining'):continue
            if key in ('3','4') and ('backing' in name or name.startswith('Attic | retained') or name.startswith('Upper stair')):continue
            if key in ('T','U') and not name.startswith('Tower'):continue
            if key in ('1','2') and any(t in name for t in ('backing','bronze','plinth','Lantern','lantern','chandelier','sofa')):continue
            out=raw[key][int(m in ('crystal','glass'))]
            for i in range(0,len(I),3):
                a,b,c=I[i:i+3]
                if min(ys[a],ys[b],ys[c])>y or max(ys[a],ys[b],ys[c])<=y:continue
                hit=[]
                for u,v in ((a,b),(b,c),(c,a)):
                    if (ys[u]>y)==(ys[v]>y):continue
                    t=(y-ys[u])/(ys[v]-ys[u])
                    hit.append(tuple(V[u*3+j]+t*(V[v*3+j]-V[u*3+j]) for j in (0,1)))
                if len(hit)==2:out.append(hit)
    # The dormer sills are above the cut. Project just the actual
    # glazing and jamb depths, so the map still shows high windows.
    from foyer_dormers import LIGHTS,PANE
    for ax,sign,face,c,w in LIGHTS:
        def spot(u,d):
            t=face-sign*d
            return (t,c+u) if not ax else (c+u,t)
        raw['4'][1].append((spot(-.49,PANE),spot(.49,PANE)))
        for u in (-.49,.49):raw['4'][0].append((spot(u,w),spot(u,PANE)))
    import foyer_bglass,foyer_bstairs
    foyer_bglass.project(raw['B'])
    marks={'1':{(0,7.794,1,.96),(0,10.96,1,.96)},'2':set(),'B':set(),'3':set(),'4':set(),'T':set(),'U':set()}
    for name,(x,z,d,kind,*rest) in data['hinges'].items():
        if kind=='rear':cx,cz,floor=rest[0],z,4.32
        elif len(rest)==3:cx,cz,floor=rest
        else:cx,cz,floor=x,0,0
        if not rest:
            # Each pair uses one center. The first arch sits on the foyer wall.
            from foyer_exits import AXIS
            cz=AXIS[1 if x>0 else -1] if kind!='arch' else 0
            marks['1'].add((x,cz,0,.65))
            continue
        along=int(abs(x-cx)>abs(z-cz))
        r=.81 if kind in ('rear','garden','court','north','suite') else .39
        marks['4' if floor>12 else '3' if floor>9 else 'B' if floor<0 else '2' if floor else '1'].add((cx,cz,along,r))
    result={}
    for key,(walls,glass) in raw.items():
        gates=[]
        for x,z,k,r in sorted(marks[key]):
            u,v=(r,0) if k else (0,r)
            gates.append(((x-u,z-v),(x+u,z+v)))
        stairs=[]
        if key in ('1','2'):
            for i in range(13):
                z=-1.1-.30*i;stairs.append(((-1.5,z),(1.5,z)))
            for s in [-1,1]:
                for i in range(11):
                    x=s*(1.55+i*.3);stairs.append(((x,-7.21),(x,-5)))
                for i in range(10 if key=='2' else 0):
                    z=-1.925-i*.32
                    stairs.append(((s*21.97,z+shift(s*21.97)),(s*25.2,z+shift(s*25.2))))
        if key in ('B','1'):
            stairs.extend(foyer_bstairs.lines(first=key=='1'))
            for s in [-1,1]:
                for i in range(10):
                    u=s*(1.86+i*.282);stairs.append(((u,-25.26),(u,-22.58)))
                    x=s*(3.05+i*.335);stairs.append(((x,7.8),(x,10.36)))
        if key in ('2','3','4'):
            for j in range(12):
                v=4.58+3.16*j/12
                stairs.append(((7.92,v),(11.2,v)))
                if key!='2':
                    for s in [-1,1]:stairs.append(((s*21.96,4.08-v),(s*25.22,4.08-v)))
            for x,z,u,v in [(9.56,4.58,9.56,7.74),(-23.6,-.50,-23.6,-3.66),(23.6,-.50,23.6,-3.66)]:
                if key!='2' or x>0 and x<11:walls.append(((x,z),(u,v)))
            if key=='4':
                for j in range(14):stairs.append(((5.99-j*.24,3.11),(5.99-j*.24,4.42)))
        if key=='B':
            for i in range(11):
                x=-31.46-i*.33
                stairs.append(((x,15.16),(x,16.46)))
            for z in (15.16,16.46):walls.append(((-36,z),(-31.46,z)))
            for L,R,b,t in [(-5.94,5.94,-25.26,-22.58),(-7.67,7.67,7.79,10.38)]:
                corners=[(L,b),(R,b),(R,t),(L,t)]
                walls.extend(zip(corners,corners[1:]+corners[:1]))
        if key in ('T','U'):
            for r in ([3.75,4.62] if key=='T' else [1.77]):
                pts=[(r*cos(pi*i/4+pi/8)/cos(pi/8),2.6+r*sin(pi*i/4+pi/8)/cos(pi/8)) for i in range(8)]
                walls.extend(zip(pts,pts[1:]+pts[:1]))
        result[key]=dict(walls=strokes(walls),glass=strokes(glass),doors=strokes(gates),stairs=strokes(stairs),labels=LABELS[key],count=len(marks[key]))
    return result

def standalone(first,number='1'):
    result=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-38 -28 76 45"><rect x="-38" y="-28" width="76" height="45" fill="white"/>']
    for k,w,c in [('stairs',.075,'#94a8b6'),('walls',.116,'#24435c'),('glass',.165,'#028888'),('doors',.24,'#cf5526')]:
        result.append(f'<path d="{first[k]}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
    def text(x,z,size,string,align='middle',color='#143950',bold=600):
        result.append(f'<text x="{x}" y="{z}" fill="{color}" font-family="Segoe UI, Arial, sans-serif" font-size="{size}" text-anchor="{align}" font-weight="{bold}">{string}</text>')
    for x,z,label in first['labels']:text(x,z+.30,.84,label)
    text(-34.94,-23,1.49,'Old Main  /  '+('Basement' if number=='B' else 'Level '+number),'start')
    text(-34.94,-21.3,.88,'1.15 m cut with high windows projected' if number in ('4','B') else 'Game geometry at 1.15 m above the floor','start',bold=400)
    text(12,-23,1.26,'Reading the plan','start')
    for i,(k,c) in enumerate([('Walls and columns','#24435c'),('Glass','#028888'),('Modeled doorways','#cf5526'),('Stair outlines','#94a8b6')]):
        yy=-20.74+1.52*i
        result.append(f'<path d="M12 {yy-.29}h1.5" stroke="{c}" stroke-width=".22"/>')
        text(14,yy,.9,k,'start',bold=500)
    text(-34.94,-18.5,.87,'The diagram locates openings. Room sizes','start',bold=400)
    text(-34.94,-17.1,.87,'and door swings are estimates.','start',bold=400)
    text(0,15.95,.86,'PORTICO   /   OLD MAIN LAWN')
    text(0,-27.14,.82,'REAR ENTRANCE' if number=='1' else 'REAR')
    result.append('</svg>')
    (SRC.parent/'OldMainViews'/('Level'+number+'-Model.svg')).write_text(''.join(result),encoding='utf8')
if __name__=='__main__':
    levels=make(json.loads((SRC/'foyer.json').read_text('utf8')))
    for key in ('1','3','4','B'):standalone(levels[key],key)
    for k,a in levels.items():print(k,a['count'],len(a['walls']))
