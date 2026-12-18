"""Public room studies. Local X, Z and elevation in metres. All scene data
are primitive instances. The viewer only builds a room when first visited.
"""
import math
from pathlib import Path
import json
class Room:
    def __init__(self, name, bounds):
        self.d=dict(name=name,bounds=list(bounds),boxes=[],rods=[],signs=[],support=[],walls=[],views={})
    def box(self,x,z,y,w,d,h,c,solid=False):
        assert min(w,d,h)>0,(x,z,y,w,d,h)
        self.d['boxes'].append([x,z,y,w,d,h,c.lstrip('#')])
        if solid:self.block(x,z,y,w,d,h)
    def block(self,x,z,y,w,d,h):
        self.d['walls'].append([x-w/2,x+w/2,z-d/2,z+d/2,y-h/2,y+h/2])
        self.support(x,z,y+h/2,w,d)
    def support(self,x,z,y,w,d):
        self.d['support'].append([x-w/2,x+w/2,z-d/2,z+d/2,y])
    def floor(self,x,z,y,w,d,c):
        self.box(x,z,y-.07,w,d,.14,c)
        self.support(x,z,y,w,d)
    def stair(self,x,z0,z1,y0,y1,w,count,c):
        dz=(z1-z0)/count
        for i in range(count):
            h=(y1-y0)*(i+1)/count
            z=z0+(i+.5)*dz
            self.box(x,z,y0+h/2,w,abs(dz),abs(h),c)
            self.support(x,z,h+y0,w,abs(dz))
            self.box(x,z-dz*.43,y0+h+.001,w,.027,.006,'a89988')
    def rod(self,x,z,y,X,Z,Y,radius,c,n=10):
        self.d['rods'].append([x,z,y,X,Z,Y,radius,c.lstrip('#'),n])
    def sign(self,x,z,y,width,height,text,fg,bg,angle=0):
        self.d['signs'].append([x,z,y,width,height,text,fg,bg,angle])
    def spawn(self,key,x,z,yaw,pitch=0,level=0):
        self.d['views'][key]=[x,z,yaw,pitch,level]
def load():
    import library_rooms
    data={}
    for key,title,bounds,builder in library_rooms.studies:
        r=Room(title,bounds)
        builder(r)
        data[key]=r.d
    def tidy(a):
        if isinstance(a,float):return round(a,5)
        if isinstance(a,(list,tuple)):return [tidy(v) for v in a]
        if isinstance(a,dict):return {k:tidy(v) for k,v in a.items()}
        return a
    return tidy(data)
if __name__=='__main__':
    for key,g in load().items():
        print(key,len(g['boxes']),len(g['rods']),list(g['views']))
