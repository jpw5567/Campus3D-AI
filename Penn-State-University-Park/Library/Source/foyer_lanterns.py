"""Four visible rear-bay lanterns in the head-on Penn State stair view.
Re-use the metal/opal palette of the central fixture. Estimates in metres.
The upper pair replaces two lamps previously at the front of the rear piers.
"""
from math import pi,sin,cos
from foyer_art import _turn,_wire,DARK,BRASS,EDGE

def fixture(g,s,high):
    x,z=s*6.08,-6.115
    h,top=(7.14,9.46) if high else (2.835,3.933)
    g.group('Back lantern | '+('gallery' if high else 'foyer')+(' east' if s>0 else ' west'))
    _turn(g,x,z,top,[(t,r,m) for t,r,m in
        [(-.084,.013,DARK),(-.061,.024,EDGE),(-.053,.023,BRASS),(-.026,.061,BRASS),
         (-.021,.067,EDGE),(-.006,.069,DARK),(.014,.064,BRASS)]])
    # Tapered suspension loop, chain of alternating oval links, canopy ring.
    low,up=h+.388,top-.085
    n=max(3,round((up-low)/.069))
    for j in range(n):
        a=pi*(.25+j*.5)
        c=low+(up-low)*(j+.5)/n
        g.rod((x,z,c-.012),(x,z,c+.012),.0045,DARK,5)
        link=[(x+cos(a)*.016*cos(t),z+sin(a)*.016*cos(t),c+((up-low)/n*.5+.008)*sin(t))
              for t in (i*pi/5 for i in range(11))]
        _wire(g,link,.0045,BRASS,5)
    _turn(g,x,z,h,[(-.211,.01,DARK),(-.194,.023,BRASS),(-.183,.014,EDGE),(-.172,.127,'glow'),
                    (-.163,.145,DARK),(-.153,.147,EDGE),(-.145,.139,BRASS),
                    (-.14,.134,'glow'),(.142,.134,'glow'),(.151,.14,BRASS),
                    (.156,.146,EDGE),(.167,.146,DARK),(.183,.131,BRASS),(.186,.125,EDGE),
                    (.196,.116,BRASS),(.237,.067,'glow'),(.247,.06,BRASS),
                    (.256,.065,EDGE),(.267,.04,DARK),(.274,.019,BRASS),
                    (.309,.019,BRASS),(.318,.032,EDGE),(.335,.016,BRASS)],20)
    for j in range(6):
        a=j*pi/3
        def q(r,y):return (x+r*cos(a),z+r*sin(a),h+y)
        g.rod(q(.136,-.159),q(.136,.181),.0053,BRASS,7)
        _wire(g,[q(r,y) for r,y in ((.132,.174),(.123,.211),(.098,.248),(.061,.272),(.018,.286))],.006,EDGE,6)
        _wire(g,[q(r,y) for r,y in ((.132,-.164),(.082,-.175),(.008,-.184))],.004,BRASS,5)
    _wire(g,[(x+.032*cos(t),z,h+.36+.04*sin(t)) for t in (i*pi/7 for i in range(15))],.007,BRASS,7)

def fit(g):
    for sign in (-1,1):
        for high in (False,True):fixture(g,sign,high)
