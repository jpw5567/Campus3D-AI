"""Shared white study partitions. Metres in local Old Main coordinates.
Wall segments, openings, interactive hinges and the section share a source.
"""
from foyer_205 import door
class Level:
    def __init__(self,g,hinges,key,floor,clear):
        self.g,self.hinges,self.key=g,hinges,str(key)
        self.H,self.clear=floor,clear
        self.name='Level '+self.key+' | plan '
        self.walls,self.doors,self.posts=[],[],[]
        self.g.group(self.name+'rooms')
    def _box(self,a,b,c,d,y,t,m):
        if b-a>.0001 and d-c>.0001 and t>.0001:
            self.g.box((a+b)/2,(c+d)/2,self.H+y+t/2,b-a,d-c,t,m)
    def floor(self,a,b,c,d):
        self.g.group(self.name+'floor')
        self._box(a,b,c,d,-.12,.12,'paper')
    def ceiling(self,a,b,c,d):
        self.g.group(self.name+'ceiling')
        self._box(a,b,c,d,self.clear,.071,'paper')
    def slab(self,*bounds):
        self.floor(*bounds)
        self.ceiling(*bounds)
    def post(self,x,z,w,d):
        self.g.group(self.name+'piers')
        self.g.box(x,z,self.H+self.clear/2,w,d,self.clear,'paper')
        self.g.box(x,z,self.H+.057,w+.025,d+.025,.114,'rule')
        self.posts.append([x,z,w,d])
    def wall(self,axis,c,lo,hi,*doors):
        def pt(u):return (u,c) if axis else (c,u)
        def box(u,v,y,h,w,m):
            if v-u<.0001:return
            a,b=pt((u+v)/2)
            self.g.box(a,b,self.H+y+h/2,(v-u) if axis else w,w if axis else (v-u),h,m)
        def run(u,v):
            assert v>=u-.002,(self.key,axis,c,u,v,doors)
            if v-u<.0001:return
            self.g.group(self.name+'walls')
            self.walls.append([*pt(u),*pt(v)])
            box(u,v,0,self.clear,.114,'paper')
            box(u,v,.003,.098,.138,'rule')
            box(u,v,self.clear-.087,.038,.133,'rule')
        for op in sorted(doors):
            u,s=op[:2]
            r=op[2]/2 if len(op)>2 else .48
            run(lo,u-r)
            lo=u+r
            if s:self.exit(*pt(u),0 if axis else s,s if axis else 0)
        run(lo,hi)
    def exit(self,x,z,dx,dz):
        self.doors.append([x,z,dx,dz])
        label=self.name+'door '+str(len(self.doors))
        door(self.g,self.hinges,x,z,dx,dz,'opening',label,self.H,self.clear)
        hinge=self.hinges[label+' | opening leaf']
        hinge[3]='study'
    def out(self):
        return dict(walls=self.walls,doors=self.doors,posts=self.posts,floor=self.H,clear=self.clear)
