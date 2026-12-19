"""Resolve conflicts at the old 9 m terrain mesh. Keep the rest of campus unchanged.
Build once using Python and NumPy after editing the porch, steps or paving.
"""
from gradecheck import d,ob
import numpy as np,json,math
from pathlib import Path
import steidle,katz
base=Path(__file__).resolve().parent
H=np.array(d['dem']);hh=H.shape[1]
def basis(x,z):
 a,b=(x+2268)/9,(z+2070)/9
 i,j=np.floor(a).astype(int),np.floor(b).astype(int);a-=i;b-=j
 return np.stack([j*hh+i,(j+1)*hh+i+1,j*hh+i+np.where(a>b,1,hh)],1),np.stack([1-np.maximum(a,b),np.minimum(a,b),abs(a-b)],1)
def samples(m):
 points=[]
 for label,blocks in m.make().items():
  if m is steidle and not label.startswith(('171','177')): continue
  if m is katz and int(label[:3])<184:continue
  for mat,(v,t) in blocks.items():
   if mat.split()[-1]!='Paving':continue
   for a,b,c in np.array(v)[t]:
    nz=np.cross(b-a,c-a)[2]
    # Steidle thresholds have a closed underside. Only their upper faces touch feet.
    if abs(nz)<.01 or (m is steidle and nz<0):continue
    if m is steidle and label.startswith('171'):continue
    if m is katz and min(a[2],b[2],c[2])>5.13:continue
    n=min(75,max(3,int(max(np.linalg.norm(p-q)for p,q in [(a,b),(b,c),(a,c)])/.45)))
    v1,v2=np.triu_indices(n+1)
    pts=a+np.outer(v1/n,b-a)+np.outer((n-v2)/n,c-a)
    points.extend(pts)
 if m is steidle:
  for a in np.linspace(-1.48,1.48,90):
   points.append(steidle.point(a,9.41,2.025))
 pts=np.unique(np.round(points,4),axis=0)
 u,v,h=pts.T;c,s=math.cos(m.A),math.sin(m.A)
 return basis(m.X+c*u-s*v,m.Z+s*u+c*v),h
def fit(m):
 (idx,w),h=samples(m)
 base=H.flatten()
 def gap():return (base[idx]*w).sum(1)-ob+.143-h
 diff=gap()
 print(m.__name__,len(h),'top above paving before',diff.max().round(3),'under clearance',np.percentile(-diff,[10,50,90]).round(3))
 # Penalize only positive interference. Cap the change at nodes under a porch.
 for _ in range(190):
  excess=gap();i=excess.argmax()
  if excess[i]<.004:break
  base[idx[i]]-=w[i]*(excess[i]+.013)/(w[i]@w[i])
 changes=np.flatnonzero(abs(H.flatten()-base)>.00005)
 print(len(changes),'nodes. After',gap().max().round(3),'clearance',np.percentile(-gap(),[10,50,90]).round(3))
 return [[int(i//hh),int(i%hh),round(base[i],5)]for i in changes]
if __name__=='__main__':
 pts=fit(steidle)+fit(katz)
 (base/'grades.json').write_text(json.dumps(pts))
