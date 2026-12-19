"""Continuous second-floor structure under the white plans.
The top finish is supplied by each room. A lower course also spans gaps
between partitions and the strip behind unfinished rooms. Leave the main
atrium and the two return flights open. Dimensions here are study limits.
"""
from foyer_exits import shift
from foyer_wings import STAIR, HALF, FRONT, BACK

def fit(g):
    g.group('Second floor | structural deck')
    def course(corners):
        g.loft(*[[(x,z,h) for x,z in corners] for h in (4.038,4.153)],'paper')
    def rect(x1,x2,z1,z2):
        course([(x1,z1),(x2,z1),(x2,z2),(x1,z2)])
    # The north block, including the zones not accessible through the plan.
    rect(-7.761,7.761,-25.362,-7.764)
    for s in (-1,1):
        # Keep the entire slab recessed inside the original stone shell.
        west,east=STAIR-HALF-.018,STAIR+HALF+.018
        rect(s*7.78,s*west,-4.995,10.173)
        rect(s*east,s*35.09,-12.35,14.148)
        # The two cut edges track the same local bearing as the stair.
        def lip(u,d):return (s*u,shift(s*u)-d)
        course([lip(west,FRONT-.003),lip(east,FRONT-.003),
                (s*east,10.173),(s*west,10.173)])
        course([(s*west,-4.995),(s*east,-4.995),lip(east,BACK+.005),lip(west,BACK+.005)])
