"""Side rooms reached by the doors already indicated on the two floor maps.
Upper end partitions differ on the two wings. Plan studies below remain
schematic and stop at the first unresolved suite boundary.
"""
import json
from pathlib import Path
from foyer_wings import DOORS,STOREY
from foyer_exits import shift
from wingGlass import panes
import foyer_cross

# Entries across each passage, in x order. Narrow strips at the stairs
# and odd end bays account for the jog in the exterior and the return flight.
# Each range has a walkable room. The grouped doors share the same space.
BAYS={
(1,1, 1):[(11.65,25.65)],
(-1,1, 1):[(8.02,21.69),(21.85,25.65)]
}

def fit(g,remove,origin,hinges):
    from foyer_bayglass import fit as glassfit
    shell=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))
    lights={k:panes(shell,k) for k in ('A','B')}
    active=set()
    bays=[]
    # The glazed edges belong to the original masonry, not to the slightly
    # skewed corridor. Clip only panes that fit entirely in their own wall.
    def wall(s,floor,axis,sign,face,a,b):
        code='B' if s>0 else 'A'
        def slab(u,v,low,high,da,db,m):
            if v<=u or high<=low:return
            mid=(u+v)*.5
            d=face+sign*(da+db)*.5
            x,z,w,l=(mid,d,v-u,db-da) if axis==1 else (d,mid,db-da,v-u)
            g.box(s*x,z,(low+high)/2,w,l,high-low,m)
        start=a
        for bounds in sorted(lights[code],key=lambda k:k[2-2*axis]):
            x0,x1,z0,z1,bot,top=bounds
            if not floor<bot<floor+1.5:continue
            u,v,q=((x0,x1,(z0+z1)/2) if axis else (z0,z1,(x0+x1)/2))
            depth=sign*(q-face)
            if depth<.3 or depth>1.17 or u<a+.023 or v>b-.023:continue
            if axis and abs(z1-z0)>.04 or not axis and abs(x1-x0)>.04:continue
            assert (code,bounds) not in active
            active.add((code,bounds))
            ll,rr=u+.028,v-.028
            low=bot+.018
            high=top-(.037 if floor else .143)
            slab(start,ll,floor,floor+3.36,0,.127,'paper')
            # Housing inside the painted lining. Avoid two different
            # finishes on the same horizontal plane, especially at an angle.
            slab(ll,rr,floor,low-.029,0,.127,'paper')
            slab(ll,rr,high+.024,floor+3.36,0,.127,'paper')
            for t in [ll,rr]:
                slab(t-.021,t+.021,low-.029,high+.024,-.021,depth-.033,'rule')
                slab(t-.006,t+.006,low-.003,high+.003,-.035,-.019,'pencil')
            slab(ll-.024,rr+.024,high,high+.041,-.027,depth-.028,'rule')
            slab(ll-.056,rr+.056,low-.052,low,-.072,depth-.028,'rule')
            start=rr
        slab(start,b,floor,floor+3.36,0,.127,'paper')
        slab(a,b,floor,floor+.122,-.018,0,'rule')
        slab(a,b,floor+3.29,floor+3.35,-.015,0,'rule')

    def deck(s,floor,border):
        for h in [floor-.111,floor+3.36]:
            g.loft(*[[(s*u,v,h+t) for u,v in border] for t in (0,.108)],'paper')
    def stripes(s,floor,l,r,near,far):
        # Faint metre registration marks distinguish reconstructed surfaces
        # from the unverified plan. No furnishings are inferred.
        for a in range(int(l)+1,int(r)+1):
            if a<l+.15 or a>r-.15:continue
            low,high=sorted((near(a),far))
            g.box(s*a,(low+high)/2,floor-.001,.008,high-low-.09,.002,'e2eaf0')
        for z in range(-6,15):
            a,b=sorted((near(l),far));c,d=sorted((near(r),far))
            if max(a,c)+.07<z<min(b,d)-.07:
                g.box(s*(l+r)/2,z,floor-.0005,r-l-.09,.008,.002,'e2eaf0')

    for (s,level,side),spans in BAYS.items():
        floor=STOREY*level
        sideDoors=DOORS[s,level][int(side>0)]
        for l,r in spans:
            doors=[u for u in sideDoors if l<u<r]
            assert doors and min(min(u-l,r-u) for u in doors)>.52,(s,level,side,doors,l,r)
            end=(-4.87 if side<0 else (13.88 if l>25 else 10.03))
            g.group(('East' if s>0 else 'West')+' | plan bay %d %+.2f'%(level+1,side*l))
            def near(a):return shift(s*a)+side*1.58
            a0=1.397
            deck(s,floor,[(l,shift(s*l)+side*a0),(r,shift(s*r)+side*a0),(r,end),(l,end)])
            # Close the 4 mm shadow line at either edge of the return walls.
            for x,d in [(l,-1),(r,1)]:
                z=near(x)-side*.018
                if x==8.02 and level==0 and (s,side) in foyer_cross.CENTRES:
                    foyer_cross.ends(g,s,side,*sorted([z,end]))
                    continue
                width=.064
                g.box(s*(x+width*d/2),(z+end)/2,floor+1.68,width,abs(z-end)+.009,3.36,'paper')
                g.box(s*(x-d*.01),(z+end)/2,floor+.061,.02,abs(z-end),.122,'rule')
            wall(s,floor,1,side,end,l,r)
            stripes(s,floor,l,r,near,end)
            bays.append([s,floor,side,l,r,end,doors])
    import foyer_suite,foyer_arcade,foyer_south,foyer_groundends,foyer_groundwing
    foyer_groundends.fit(g,wall,deck,stripes,bays,hinges)
    g.groundwing=foyer_groundwing.fit(g,wall)
    for s in (-1,1):foyer_suite.fit(g,s,wall,deck,stripes,bays,hinges)
    g.arcade=foyer_arcade.fit(g,wall)
    g.south=foyer_south.fit(g,hinges)
    assert sum(len(b[6]) for b in bays)==10
    print('Plan entries',len(bays),'clear office windows',len(active))
    glassfit(g,remove,origin,active)
    return bays
