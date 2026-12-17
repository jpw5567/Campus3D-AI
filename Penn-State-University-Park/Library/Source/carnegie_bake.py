"""Short-range hemispherical visibility for the real-time preview only.
One scalar per triangle corner, attached to vertices. No texture or colour maps.
"""
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
from math import pi,sin,cos,sqrt
import base64,json,hashlib
base=Path(__file__).resolve().parent
raw=(base/'carnegie.json').read_bytes()
payload=json.loads(raw)
v=[];f=[]
for pieces in payload.values():
    for pts,faces in pieces.values():
        off=len(v)
        f.extend([(a+off,b+off,c+off) for a,b,c in faces])
        v.extend([Vector(p) for p in pts])
tree=BVHTree.FromPolygons(v,f,all_triangles=True)
cast=tree.ray_cast
paths={}
def rays(n,key):
    if key not in paths:
        a=n.orthogonal().normalized()
        b=n.cross(a)
        dirs=[]
        for i in range(14):
            r=sqrt((i+.5)/14)
            t=i*2.39996
            dirs.append(a*(r*cos(t))+b*(r*sin(t))+n*sqrt(1-r*r))
        paths[key]=dirs
    return paths[key]
results=bytearray()
memo={}
for a,b,c in f:
    tri=[v[a],v[c],v[b]]
    n=(tri[2]-tri[0]).cross(tri[1]-tri[0]).normalized()
    nk=tuple(round(x*250) for x in n)
    dirs=rays(n,nk)
    centre=(v[a]+v[b]+v[c])*(1/3)
    for p,idx in zip(tri,(a,c,b)):
        key=idx,nk
        value=memo.get(key)
        if value is None:
            delta=centre-p
            pt=p+n*.007+delta*min(.23,.04/max(.01,delta.length))
            visibility=0.
            for d in dirs:
                dist=cast(pt,d,1.38)[3]
                if dist is not None:visibility+=1/(1+dist*2.36)
            value=round(255-214*visibility/len(dirs))
            memo[key]=value
        results.append(value)
(base/'carnegie-ao.json').write_text(json.dumps({'hash':hashlib.sha256(raw).hexdigest(),'levels':base64.b64encode(results).decode('ascii')}),encoding='ascii')
print('Rays',len(memo)*14,'corners',len(results),'mean',sum(results)/len(results))


