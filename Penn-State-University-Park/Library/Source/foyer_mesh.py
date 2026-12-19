"""Local coordinates (x, lawnward z, height y). Mesh winding is Y up after swapping axes."""
from math import pi,cos,sin,sqrt
from collections import defaultdict
from pathlib import Path
import json

colors=dict(crystal='c4dce4',tile='9e5036',plaster='efe1be',marble='c39b68',iron='302625',brass='b78945',runner='493432',glow='fff2d8',opal='ffedbe',glass='cde4ec',north='ffffff',east='ffffff',west='ffffff',wood='69412a',limestone='dfcda7',base='895b36',cream='f6e9cb',dark='37271c',shadow='503927',rim='a17945',oak='543321',trim='ffe8b9',frame='5f442a',carpet='3a2922')
def sub(a,b):return tuple(u-v for u,v in zip(a,b))
def cross(a,b):
 x,z,y=a;u,w,v=b
 return z*v-y*w,y*u-x*v,x*w-z*u
def unit(v):
 n=sqrt(sum(x*x for x in v)) or 1
 return tuple(x/n for x in v)
def add(a,b,t=1):return tuple(x+y*t for x,y in zip(a,b))
class Model:
 def __init__(self):
  self.current='Building';self.m={};self.labels=[]
 def group(self,name):self.current=name
 def face(self,vs,mat,uv=None):
  verts,uvs,indices,ids=self.m.setdefault((self.current,mat),([],[],[],{}))
  f=[]
  for i,p in enumerate(vs):
   p=tuple(round(float(v),5) for v in p)
   tex=(0,0) if uv is None else tuple(round(float(v),6) for v in uv[i])
   token=(*p,*tex)
   idx=ids.setdefault(token,len(ids))
   if idx==len(verts)//3:verts.extend(p);uvs.extend(tex)
   f.append(idx)
  for i in range(1,len(f)-1):
   if len({f[0],f[i],f[i+1]})==3:indices.extend((f[0],f[i+1],f[i]))
 def box(self,x,z,y,w,d,h,mat,angle=0):
  assert min(w,d,h)>0,(w,d,h,self.current)
  c,s=cos(angle),sin(angle)
  def pt(a,b,t):
   return (x+a*w*c*.5+b*d*s*.5,z+b*d*c*.5-a*w*s*.5,y+t*h*.5)
  low=[pt(a,b,-1) for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]
  high=[(a,b,k+h) for a,b,k in low]
  self.loft(low,high,mat)
 def loft(self,lo,hi,mat,caps=True):
  if caps:self.face(lo[::-1],mat);self.face(hi,mat)
  for i in range(len(lo)):self.face([lo[i-1],lo[i],hi[i],hi[i-1]],mat)
 def rod(self,a,b,r,mat,n=10,r2=None):
  if a==b:return
  if r2 is None:r2=r
  axis=unit(sub(b,a))
  u=unit(cross(axis,(0,0,1) if abs(axis[2])<.9 else (1,0,0)))
  v=cross(axis,u)
  def ring(p,r):return [add(add(p,u,r*cos(i*2*pi/n)),v,r*sin(i*2*pi/n)) for i in range(n)]
  self.loft(ring(a,r),ring(b,r2),mat)
 def ball(self,x,z,y,rx,rz,ry,mat,n=12):
  m=max(5,n//2)
  for k in range(m+1):
   a=k*pi/m-pi/2
   row=[(x+rx*cos(a)*cos(j*2*pi/n),z+rz*cos(a)*sin(j*2*pi/n),y+ry*sin(a)) for j in range(n)]
   if k:self.loft(prev,row,mat,False)
   prev=row
 def label(self,x,z,y,width,height,text,color,angle=0):
  self.labels.append([x,z,y,width,height,text,color,angle])
 def export(self):
  meshes=[[k,m,v,t,f] for (k,m),(v,t,f,_) in self.m.items() if f]
  data=dict(meshes=meshes,colors=colors,labels=self.labels)
  assert all(m in colors or (len(m)==6 and int(m,16)>=0) for _,m,*_ in meshes)
  print(len(meshes),'batches',sum(len(f)//3 for *_,f in meshes),'triangles')
  return data

def extract_door(g,origin):
 """Recover the detailed moving leaves from the exterior. Keep original triangle
 indices for the exterior AO stream. Remove hidden cores only where they intrude."""
 shell=json.loads((Path(__file__).parent/'geometry.json').read_text(encoding='utf8'))
 holes={}
 for k in 'ABC':
  offset=0
  remove=[]
  for label,(v,faces) in shell[k].items():
   if label in ['Halls • Continuous cores','Halls • Masonry','Entrance • Rebated head and jambs','Entrance • Panelled leaves','Entrance • Bowed pulls • smooth']:
    for i,f in enumerate(faces):
     vs=[v[j] for j in f];xs,zs,ys=zip(*vs)
     if min(ys)>5.2 or max(ys)<2.424:continue
     if min(zs)>16.02 or max(zs)<-3.4:continue
     if min(xs)>.94 or max(xs)<-.94:continue
     if 'Continuous cores' in label:pass
     elif 'Masonry' in label and min(zs)>=15.125 and max(zs)<=15.376:pass
     elif 'Rebated' in label and min(zs)>=15.638 and max(zs)<=15.738 and max(ys)-min(ys)>2.8:pass
     elif 'Panelled' in label or 'pulls' in label:
      g.group('SlideL' if sum(xs)<0 else 'SlideR')
      g.face([(x,z-origin,y-2.424) for x,z,y in vs],'brass' if 'pulls' in label else 'b88f5e' if min(zs)>15.835 else 'b18c62')
     else:continue
     remove.append(offset+i)
   offset+=len(faces)
  holes[k]=remove
 return holes
