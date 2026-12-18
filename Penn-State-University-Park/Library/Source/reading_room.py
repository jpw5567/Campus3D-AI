"""Field notes and placement source for the Paterno Family Humanities Reading Room.
X toward the interior of Pattee, Z along the facade toward Paterno. Y is up.
Origins and clearances are inferred from item 550, not construction dimensions.
"""
from math import pi
def hall():
    from interiors import Room
    r=Room('Pattee · Library study',(-14.4,54,-79.3,133.3))
    g=r.d
    g.update(pattee=True,layout={},fixed={},halfWidth=5.5,halfLength=34.05)
    g['support'].append([-5.5,5.5,-34.05,34.05,0])
    import stairhall,lower,middle
    lower.build(r)
    middle.build(r)
    stairhall.build(r)
    for x in [-5.5,5.5]:
        gaps=[(-34.05,-1.18),(1.18,34.05)] if x>0 else [(-34.05,34.05)]
        for lo,hi in gaps:r.block(x,(lo+hi)/2,2.85,.125,hi-lo,5.7)
    for z in [-34.05,34.05]:r.block(0,z,2.85,11,.13,5.7)
    def place(key,x,z,angle,w,d,h):
        g['layout'].setdefault(key,[]).append([round(x,4),0,round(z,4),round(angle,6)])
        r.block(x,z,h/2,w,d,h)
    for s in (-1,1):
        for side in (-1,1):
            x=side*2.69
            for j in range(7):
                z=s*(12.84+j*3.11)
                place('table',x,z,0,3.32,1.22,.76)
                for f in (-1,1):
                    for dx in (-1.20,-.4,.4,1.2):
                        place('chair',x+dx,z+.84*f,0 if f>0 else pi,.54,.50,.446)
                        r.block(x+dx,z+f*1.052,.675,.48,.066,.47)
                for dx in [-.86,.86]:
                    g['layout'].setdefault('lamp',[]).append([round(x+dx,4),.76,round(z,4),0])
                    r.block(x+dx,z,.802,.217,.174,.084)
                    r.block(x+dx,z,1.117,.045,.045,.546)
                    for d in [-.256,.256]:r.block(x+dx+d,z,1.216,.232,.232,.136)
            # Piers and perimeter cabinets.
            r.block(side*3.89,s*8.77,2.78,1.02,1.04,5.56)
            r.block(side*5.34,s*22.9,1.25,.48,22.3,2.5)
            r.block(side*5.34,s*5.34,1.2,.37,8.16,2.40)
            for i,u in enumerate([2.66,4.60,6.54]):
                key='blue' if ((i+int(s*side>0))%2==0) else 'orange'
                place(key,side*3.87,u*s,side*pi/2,.86,.94,.454)
                r.block(side*4.23,u*s,.62,.10,.78,.44)
                place(key+'Foot',side*2.80,(u+.02)*s,side*pi/2,.62,.73,.416)
            for u in (3.63,5.57):place('round',side*3.74,u*s,0,.61,.61,.56)
            place('tall' if s*side<0 else 'short',side*3.055,8.36*s,0,.43,.43,.62)
        r.block(0,33.87*s,1.24,11,.5,2.48)
    # Middle three tall windows face Pattee Mall. A side door takes the
    # fourth bay in each wing. Their historical destinations remain unresolved.
    g['fixed']={'mall':[-28.7,-23.2,-16.86,-5.08,0,5.08,16.86,23.2,28.7],
                'inner':[-28.7,-23.2,-16.86,-11.05,11.05,16.86,23.2,28.7],
                'sideDoors':[-11.95,11.46],'piers':[-8.77,8.77]}
    r.spawn('reading',-.39,2.38,-pi/2+.047,.068)
    r.spawn('lamps',-1.12,-11.30,-2.32,-.219)
    r.spawn('rrChair',-.92,-10.73,-2.11,-.485)
    r.spawn('rrWest',0,-20.27,-pi/2,.079)
    r.spawn('rrEast',0,9.93,pi/2,.083)
    r.spawn('rrLounge',.12,-8.18,pi/2,.05)
    r.spawn('rrDoor',1.39,-2.57,.594,-.04)
    r.spawn('rrShelf',-.11,-32.99,2.6,.018)
    return g
