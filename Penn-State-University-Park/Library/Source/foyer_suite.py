"""Second-floor end wings traced independently from sheets 5 and 6.

The fixed outer walls, windows, and the suite thresholds register the plan.
Only breaks in the diagram are passable. Leaf sizes, swings, and offsets
for clearance are approximations. No furnishings or room uses are assumed.
"""
from foyer_wings import STOREY
from foyer_exits import shift

L,R,N,S=25.86,34.94,-12.18,13.88
F=STOREY
HALF=.46
THICK=.064

def fit(g,s,wall,deck,stripes,bays,hinges):
    group=('East | plan 203' if s>0 else 'West | plan 208')
    g.group(group+' outside')
    deck(s,F,[(25.676,N),(R,N),(R,S),(25.676,S)])
    wall(s,F,0,1,R,N,S)
    wall(s,F,1,-1,N,L,R)
    wall(s,F,1,1,S,L,R)
    for z,k in [(N,-1),(S,1)]:
        gap=shift(s*L)+k*1.391
        g.box(s*(L-.065),(gap+z)/2,F+1.68,.13,abs(gap-z),3.36,'paper')
        g.box(s*(L+.014),(gap+z)/2,F+.061,.028,abs(gap-z),.122,'rule')
    stripes(s,F,L,R,lambda u:N,S)
    walls,doors=[],[]
    bays.append([s,F,0,L,R,S,[],N,walls,doors])
    h,v=partition_tools(g,s,group,walls,doors,hinges)
    if s<0:
        # 208. North approach, three window rooms and the short return
        # beside the two rooms at the northern end.
        h(-8.54,L,R,(28.22,-1,-1),(29.83,-1,1))
        v(29.06,N,-8.54-THICK)
        v(30.58,-8.54+THICK,-5.52-THICK,(-7.42,1,-1))
        h(-5.52,29.44,R,(30.02,1,-1))
        v(29.44,-5.52+THICK,-1.30)
        h(-2.37,29.44+THICK,R)
        v(31.43,-2.37+THICK,3.98-THICK,(-.74,1,-1))
        # Narrow south continuation with a pair of small side alcoves.
        h(3.98,L,R,(26.96,1,-1))
        v(29.44,3.98+THICK,S,(5.10,1,-1),(8.38,1,-1))
        h(7.44,29.44+THICK,R)
        h(5.83,L,27.44)
        h(7.44,L,27.44)
        v(27.44,7.44+THICK,9.51-THICK,(8.39,-1,-1))
        h(9.51,L,29.44-THICK,(28.40,1,1))
    else:
        # 203. Larger common space and a long straight wall of three doors.
        h(-5.43,L,R,(28.16,-1,-1),(30.00,-1,1))
        v(28.88,N,-5.43-THICK)
        v(31.31,-5.43+THICK,6.64-THICK,(-4.34,1,-1),(-.84,1,-1),(2.65,1,-1))
        h(-2.36,31.31+THICK,R)
        h(.67,31.31+THICK,R)
        # Sheet 5, rotated. Fit the two doors around the first return
        # without swinging either leaf across the inner passage.
        h(3.86,L,31.31-THICK,(27.82,1,1),(29.96,1,1))
        v(28.48,3.86+THICK,6.64-THICK)
        h(6.64,L,R,(27.82,1,1))
        h(5.30,L,27.15)
        v(27.15,3.86+THICK,5.30-THICK,(4.58,-1,-1))
        # A second, narrow bay just inside the outer window. Its plan
        # opens into the large room. The adjacent arc is not dimensioned.
        h(11.14,L,26.78)
        v(26.78,11.14+THICK,S,(12.28,1,1))


def partition_tools(g,s,group,walls,doors,hinges,F=STOREY):
    def part(vertical,axis,left,right,*gaps):
        # vertical walls have constant abs(x), horizontal ones constant z.
        # A gap is (distance along wall, normal of open leaf, hinge side).
        g.group(group+' partitions')
        def coord(t,d):
            return (s*(axis+d),t) if vertical else (s*t,axis+d)
        def bar(a,b,low,high,d1,d2,m='paper'):
            if b<=a:return
            x,z=coord((a+b)/2,(d1+d2)/2)
            w,k=(d2-d1,b-a) if vertical else (b-a,d2-d1)
            g.box(x,z,F+(low+high)/2,w,k,high-low,m)
        def solid(a,b):
            if b<=a:return
            bar(a,b,0,3.36,-THICK,THICK)
            for q in (-1,1):
                lo,hi=sorted([q*THICK,q*(THICK+.015)])
                bar(a+.012,b-.012,0,.122,lo,hi,'rule')
            x,z=coord(a,0)
            u,v=coord(b,0)
            walls.append([min(x,u),max(x,u),min(z,v),max(z,v)])
        edge=left
        for mid,n,side in sorted(gaps):
            a,b=mid-HALF,mid+HALF
            assert edge<a and b<right,(group,axis,edge,a,b,right)
            solid(edge,a)
            edge=b
            bar(a,b,2.194,3.36,-THICK,THICK)
            bar(a,b,2.139,2.194,-.084,.084,'rule')
            for q in (-1,1):
                j=mid+q*.437
                bar(j-.023,j+.023,0,2.139,-.084,.084,'rule')
                bar(j-.011,j+.011,.01,2.136,-.088,-.083,'pencil')
                bar(j-.011,j+.011,.01,2.136,.083,.088,'pencil')
            bar(a+.046,b-.046,-.003,.006,-.092,.092,'rule')
            cx,cz=coord(mid,0)
            dx,dz=(s*n,0) if vertical else (0,n)
            label=group+' door '+str(len(doors)+1)
            g.group(label)
            doors.append([cx,cz,dx,dz])
            hx,hz=coord(mid+side*.401,0)
            direction=-side*dx if vertical else s*side*dz
            hinges[label]=[hx,hz,direction,'partition',cx,cz,F]
            bar(mid-.401,mid+.401,.014,2.129,-.025,.025)
            lock=mid-side*.307
            for q in (-1,1):
                u,v=sorted((q*.025,q*.037))
                bar(lock-.026,lock+.026,.949,1.126,u,v,'rule')
                u,v=sorted((q*.037,q*.076))
                bar(lock-.011,lock+.011,1.028,1.05,u,v,'pencil')
                u,v=sorted((q*.076,q*.097))
                hand=lock+side*.055
                bar(hand-.069,hand+.069,1.027,1.051,u,v,'pencil')
            g.group(group+' partitions')
        solid(edge,right)
    def h(*a):part(False,*a)
    def v(*a):part(True,*a)
    return h,v
