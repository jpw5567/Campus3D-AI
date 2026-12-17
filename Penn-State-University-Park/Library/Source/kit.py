"""Metric mesh primitives for Old Main.

A and B are spatial partitions of a single building. Both run the same
profiles at the same detail level, then clip at x = 0. Building in world
order instead of reflecting the mesh preserves inscriptions and clocks.
"""
from math import pi, sin, cos, sqrt
import json
from pathlib import Path
def cross(a,b):
    x,y,z=a; u,v,w=b
    return y*w-z*v,z*u-x*w,x*v-y*u
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def unit(a):
    d=sqrt(sum(x*x for x in a))
    return tuple(x/d for x in a)

class Kit:
    def __init__(self,section):
        self.s={'A':-1,'B':1}.get(section,0)
        self.groups={}
        self.lookup={}
        self.group("Structure")
    def group(self,name):
        self.v,self.f=self.groups.setdefault(name,[[],[]])
        self.ids=self.lookup.setdefault(name,{})
    def poly(self,p):
        s=self.s
        # Trigonometric arc endpoints on the cut plane have tiny residuals.
        # Snap before clipping so the two halves share identical boundary
        # edges and do not produce coincident caps inside arches.
        p=[(0,y,z) if s and abs(x)<1e-9 else (x,y,z) for x,y,z in p]
        if s and not any(s*a[0]>0 for a in p):return
        if any(s*a[0]<0 for a in p):
            poly=[]
            for a,b in zip(p,p[1:]+p[:1]):
                if s*a[0]>=0: poly.append(a)
                if a[0]*b[0]<0:
                    t=a[0]/(a[0]-b[0])
                    poly.append((0,a[1]+t*(b[1]-a[1]),a[2]+t*(b[2]-a[2])))
            p=poly
        idx=[]
        for v in p:
            q=tuple(round(x,5) for x in v)
            i=self.ids.setdefault(q,len(self.v))
            if i==len(self.v):self.v.append(q)
            if not idx or idx[-1]!=i:idx.append(i)
        if len(idx)<3:return
        a=idx[0]
        for b,c in zip(idx[1:],idx[2:]):
            if a==b or b==c or a==c:continue
            if any(abs(x)>1e-10 for x in cross(sub(self.v[b],self.v[a]),sub(self.v[c],self.v[a]))): self.f.append((a,b,c))
    def mesh(self,verts,faces):
        for f in faces:self.poly([verts[i] for i in f])
    def box(self,x,y,z,w,d,h,b=0):
        if x*self.s+w*.5<=0:return
        assert min(w,d,h)>0,(w,d,h)
        m=(x,y,z);r=(w*.5,d*.5,h*.5)
        b=min(b,.9*min(r))
        def point(signs,k):
            return tuple(m[i]+signs[i]*(r[i] if k==i else r[i]-b) for i in range(3))
        for k in range(3):
            for a in (-1,1):
                signs=[a]*3;face=[]
                for u,v in ((-1,-1),(1,-1),(1,1),(-1,1)):
                    signs[(k+1)%3]=u;signs[(k+2)%3]=v*a
                    face.append(point(signs,k))
                self.poly(face)
        if b<=0:return
        for a in (-1,1):
            for c in (-1,1):
                for e in (-1,1):
                    vs=[point((a,c,e),k) for k in range(3)]
                    self.poly(vs[::a*c*e])
                for k in range(3):
                    j=(k+1)%3
                    signs=[a]*3; signs[j]=c
                    poly=[]
                    for t,q in ((-1,k),(-1,j),(1,j),(1,k)):
                        signs[(k+2)%3]=t*a*c
                        poly.append(point(signs,q))
                    self.poly(poly)
    def loft(self,a,b):
        self.poly(a[::-1]); self.poly(b)
        for i in range(len(a)): self.poly([a[i-1],a[i],b[i],b[i-1]])
    def cyl(self,x,y,z,r,h,n=16,top=None,rot=0):
        if top==None:top=r
        uv=[(cos(rot+i*2*pi/n),sin(rot+i*2*pi/n)) for i in range(n)]
        self.loft(*[[(x+rad*u,y+rad*v,z+dz) for u,v in uv] for rad,dz in [(r,-h*.5),(top,h*.5)]])
    def rod(self,p1,p2,r,n=8):
        if p1==p2:return
        w=unit(sub(p2,p1)); u=unit(cross(w,(0,0,1) if abs(w[2])<.9 else (1,0,0)))
        v=cross(w,u)
        uv=[(r*cos(i*2*pi/n),r*sin(i*2*pi/n)) for i in range(n)]
        self.loft(*[[tuple(z+a*x+b*y for z,x,y in zip(p,u,v)) for a,b in uv] for p in (p1,p2)])
    def extrude(self,points2d,y0,y1):
        p=list(points2d)
        if sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))>0:p.reverse()
        self.loft(*[[(x,y,z) for x,z in p] for y in sorted((y0,y1))])
    def ring(self,x,y,z,outer,inner,h,n=32):
        levels=[(inner,-h/2),(outer,-h/2),(outer,h/2),(inner,h/2)]
        loops=[[(x+r*cos(i*2*pi/n),y+r*sin(i*2*pi/n),z+dz) for i in range(n)] for r,dz in levels]
        for a,b in zip(loops,loops[1:]+loops[:1]):
            for i in range(n): self.poly([a[i-1],a[i],b[i],b[i-1]])
if __name__=='__main__':
    import tower, stairs, portico,sys
    parts=[tower,stairs,portico]
    if 'partial' not in sys.argv:
        import halls
        parts.append(halls)
    scene={}
    # The optional coarse export is for distance testing. Never combine
    # levels on opposite sides of shared mouldings or text.
    fine='coarse' not in sys.argv
    for section in 'AB':
        g=Kit(section)
        for part in parts:part.build(g,fine)
        scene[section]={k:v for k,v in g.groups.items() if v[1]}
        print(section,len(scene[section]),sum(len(f) for v,f in scene[section].values()),'triangles')
    import hardware, armillary, lanterns,entries
    for style,parts in [('C',[hardware,lanterns]),('D',[armillary])]:
        g=Kit(style)
        for part in parts:part.build(g)
        if style=='C':
            paths=entries.steps(g)
            Path(__file__).with_name('return-rails.json').write_text(json.dumps(paths),encoding='utf8')
        scene[style]={k:v for k,v in g.groups.items() if v[1]}
        print(style,len(scene[style]),sum(len(f) for v,f in scene[style].values()),'triangles')
    filename='geometry-coarse.json' if not fine else 'geometry.json'
    Path(__file__).with_name(filename).write_text(json.dumps(scene,ensure_ascii=False,separators=(',',':')),encoding='utf8')
