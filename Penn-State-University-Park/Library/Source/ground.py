"""Replace small patches of campus paving only. Join the edges to the sampled terrain."""
from pathlib import Path
from math import floor
import json
from creamery_street import face
def grade_grid(r,oldU,oldV,f):
    data={(x,z):h for x,z,h,b in json.loads(Path(__file__).with_name('broad.json').read_text())}
    U=sorted(set(list(range(-58,-12,2))+oldU+[29.2,30.23,34.86,41.89,46.18,47.21,48.5,40,45,-49.71,-44.06,-37.45]))
    V=sorted(set(oldV+[-9.92,-8.52,-7.92,-6.88,-6.35,-.36,6.61,8.74,14,14.31,17.25,17.6,22.8,23.24,24.45]))
    def h(u,v):
        x,z=floor(u),floor(v)
        dem=sum(data[a,b]*(1-abs(a-u))*(1-abs(b-v))for a in [x,x+1]for b in [z,z+1])
        if u<-12:
            if -42<=u<=-38 and -6.88<=v<=2.28:return min(dem,-.71 if v<-5.39 else -.37)
            if -50<=u<=-44 and -6.88<=v<=2.28:return -.66 if v<-4.8 else min(dem,-.252)
            return dem
        if v<-9:return dem
        if u>=29.2 and v>=-.36:
            return round(dem*min(1,max(0,(u-46.18)/2.32,(v-22.8)/1.65)),4)
        if u>=40 and v<0:return dem if v<-.36 else 0
        if u>27.5 and v>11.78:
            return round(dem*max(0,1-(u-27.5)/1.7),4)
        return f(u,v)
    return U,V,[[round(h(u,v),5)for u in U]for v in V]
def plaza(r):
    u,v,g=r.d['grade']
    def y(x,z):return g[v.index(z)][u.index(x)]
    def skirt(pts):
        for a,b in zip(pts,pts[1:]):
            p=[*a,y(*a)];q=[*b,y(*b)]
            face(r,[p,q,[*b,q[2]-.36],[*a,p[2]-.36]],'918977')
    skirt([(x,-9.92) for x in u if x<=40])
    skirt([(x,24.45)for x in u if x>=29.2])
    skirt([(29.2,z)for z in v if z>=15])
    skirt([(48.5,z)for z in v if z>=0])
    skirt([(40,z)for z in v if z<=0])
    skirt([(x,0)for x in u if x>=40])
    skirt([(-58,z)for z in v if z<=2.28])
    for j in range(6):
        for x in (36.285,40.445):
            z=[1.518,5.307,9.10,12.928,16.69,20.472][j]
            for a in (-1,1):
                # Fine pale masonry seams across the two brick fields.
                r.box(x,z+a*1.738,.001,3.737,.013,.002,'a68c75')
