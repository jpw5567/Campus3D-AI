"""Photo study of the Berkey terrace. Lengths in metres.
Planting, paving and trees follow the University Park base map.
The tables and bench positions are estimates from the two approach views.
"""
from creamery_street import bed,tree,basket,recycle,face,STEEL,AL,BLK,Frame
from creamery_shell import cylinder,link
from mingle import dining,pedestal
from math import pi,sin,cos
from random import Random
from pathlib import Path
import json

TREES=[(33.43,11.82,12.4),(33.12,20.08,11.3),(43.04,3.61,12.9),(44.11,11.73,12.6),(43.69,19.32,13)]
LIMESTONE=':c7b698'
def bench(r,x,z,angle):
    # Ribbon steel seat and two continuous circular arms. The rails
    # continue down to separate mounting plates.
    f=Frame(r,x,z,angle)
    color='^25292b'
    for s in (-1,1):
        u=s*.945
        for t in (-1,1):
            v=.21*t
            f.tube(u,v,.237,.017,.45,color)
            f.box(u,v,.014,.075,.063,.022,color)
            for i in (-1,1):f.tube(u+.021*i,v,.024,.006,.012,AL,5)
        f.box(u,0,.396,.042,.478,.056,color)
        def point(a):return (*f.pt(u,.213*cos(a)),.529+.213*sin(a))
        for i in range(24):r.rod(*point(i*pi/12),*point((i+1)*pi/12),.017,color,7)
    for j in range(7):
        f.box(0,(j-3)*.068,.434+(j-3)**2*.001,1.862,.056,.022,color)
    f.box(0,0,.4,.047,.454,.055,color)
    r.block(x,z,.218,.452 if angle else 1.90,1.90 if angle else .452,.436)
    for s in (-1,1):
        r.block(*f.pt(.945*s,0),.371,.446 if angle else .038,.038 if angle else .446,.742)

def plant(r,x,z,rng,y=.231,flower=False):
    a=rng.random()*pi
    h=rng.uniform(.19,.34)
    for i in range(6):
        v=i*1.047+a
        def q(u,w,t):return [x+cos(v)*u-sin(v)*w,z+sin(v)*u+cos(v)*w,y+h*t]
        c=rng.choice(['355729','50752c','55782e','4d6c27','67803b','749342'])
        face(r,[q(0,0,0),q(.174,-.095,.86),q(.316,0,.8),q(.158,.093,.91)],c)
        face(r,[q(.174,-.095,.86),q(.168,-.067,1),q(.282,-.05,.98),q(.316,0,.8)],c)
    if flower:
        r.rod(x,z,y,x+.01,z,y+h+.119,.009,'677637',5)
        for j in range(5):
            u=j*2*pi/5
            cylinder(r,x+cos(u)*.052,z+sin(u)*.052,y+h+.08+.02*(j%2),.053,.067,rng.choice(['eff3d2','e6eabe','f8f7df','f2efc6']),6)
        cylinder(r,x,z,y+h+.127,.061,.052,'fafae5',6)

def mapped(r):
    regions=json.loads(Path(__file__).with_name('areas.json').read_text(encoding='utf8'))
    rng=Random(212)
    for i in [798,799,451,797]:
        pts=regions['wall'+str(i)]['poly']
        # Move the cap in by one half of its thickness at outside boundaries.
        x0,x1,z0,z1=regions['wall'+str(i)]['box']
        ring=[(x+(.113 if x<(x0+x1)/2 else -.113),z+(.111 if z<(z0+z1)/2 else -.111))for x,z in pts]
        bed(r,ring,.403)
        # Fill the planter in bands, respecting the two recesses for benches.
        a,b,e,f=x0+.149,x1-.149,z0+.146,z1-.146
        bands=[(a,b,e,f)] if i!=797 else [(a,46.045,e,f),(46.04,b,e,10.21),(46.04,b,13.66,17.83),(46.04,b,21.27,f)]
        for l,k,o,n in bands:
            r.box((l+k)*.5,(o+n)*.5,.065,k-l,n-o,.33,'5e5337',True)
            if k-l<1.2:continue
            for m in range(round((k-l)*(n-o)*2.7)):
                plant(r,rng.uniform(l+.189,k-.189),rng.uniform(o+.192,n-.192),rng,.231,(i==798 or m%6==1)and m%3!=0)
        for l,p in zip(ring,ring[1:]+ring[:1]):
            for h in (.127,.248):
                link(r,l,p,h,.011,.216,'806f5e')
    for x,z,h in TREES:tree(r,x,z,h,3.92,rng)
    # Two notches in the long planter coincide with the backless seats.
    for z in (11.92,19.56):bench(r,46.618,z,pi/2)
    # The southern approach has two more seats flanking the gap.
    for x in (35.86,40.69):bench(r,x,-.87,0)
    basket(r,42.417,-.833)
    for j in range(13):
        for v in (2.488,6.177): plant(r,30.72+j*.293,v+(.253 if v<4 else -.253),rng,.232,j%3==1)

def patio(r):
    # Clearance to the piers determines the count under the canopy.
    for i,x in enumerate((6.98,9.29,11.58,14.37,16.71,21.96,24.28)):
        dining(r,x,.827,.21+pi/3,gap=(i in (0,5)))
    for i,z in enumerate((2.514,4.846,7.213)):
        dining(r,26.586,z,.439,gap=(i==2))
    pedestal(r,28.296,8.005)
    r.d['parasols']=[]
    for j,z in enumerate((1.518,5.307,9.10,12.928,16.69,20.472)):
        for x in (36.285,40.445):
            r.d['parasols'].append([x,z])
            dining(r,x,z,.17+(j%2)*.46,True)
    for x,z in [(4.03,-.78),(-4.16,-2.43),(27.897,.271),(27.897,.925),(28.331,11.006),(34.539,1.718)]:
        basket(r,x,z)
    for x in (26.398,26.854):recycle(r,x,-.297,angle=pi)
    for x,z in [(23.77,-1.294),(28.587,2.399),(29.634,10.94),(6.28,-1.592),(27.779,6.15)]:
        r.box(x,z,.002,.218,.218,.004,'^3b4041')
        for i in range(5):r.box(x-.084+.042*i,z,.005,.017,.19,.004,'292d32')
    mapped(r)
