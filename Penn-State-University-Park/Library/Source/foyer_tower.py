"""Old Main visitor overlook and upper belfry floor, in the foyer's metres.

The public visits pictured by Onward State stop at the exterior walk BELOW
the dials. A separate, higher arch view illustrates the geometry of the
open belfry. There is no evidence of routine visitor access at that height.

Reference photos
  https://onwardstate.com/2025/04/22/photo-story-lion-ambassadors-host-old-main-bell-tower-tours/
    DSC_4443 and DSC_4455 show a stone parapet and a view up to the dial.
  https://onwardstate.com/2024/04/11/photo-story-a-look-inside-old-mains-bell-tower/
    Old-Main-Aidan-Conrad-1-9 shows the pale door with a round window.
  https://onwardstate.com/2022/04/28/photo-story-a-tour-of-old-mains-bell-tower/
    old-main-bell-tower-tour-9 places the opening below the louvers.

The outer edges and existing guards come from tower.py and its LiDAR
elevation bands. The floor joints, material shades, parapet thickness and
orientation of the single closed door are estimates. No service spaces,
machinery or ladder routes have been inferred.
"""
import json
from math import cos, sin, pi, sqrt, tan
from pathlib import Path

from foyer_mesh import Model


Z = 7.46 - 4.86
BASE = 2.424
VISITOR = 21.74 - BASE
BELFRY = 29.054 - BASE
K = tan(pi/8)
ROOT = Path(__file__).resolve().parent


def cutouts():
    """Locate the solid cap polygons and blind backs of the old balusters.

    IDs are triangle offsets within the unmodified A/B/C geometry streams,
    like extract_door(). Preserve all shaft, coping and turned profiles.
    The expected count is deliberately checked on each side, since the
    octagon is clipped into two batches with different face ordering.
    """
    shell = json.loads((ROOT/'geometry.json').read_text(encoding='utf8'))
    cuts = {'A': [], 'B': [], 'C': []}
    for batch in 'AB':
        start = 0
        for name, (coords, faces) in shell[batch].items():
            if name != 'Tower • Lower landing':
                start += len(faces)
                continue
            for j, face in enumerate(faces):
                v = [coords[i] for i in face]
                heights = [p[2] for p in v]
                lo, hi = min(heights), max(heights)
                # Only the upper, full-width caps of the octagonal drums.
                (x,z,_),(u,w,_),(s,t,_) = v
                area2 = abs((u-x)*(t-z)-(w-z)*(s-x))
                cap = hi-lo < 1e-5 and hi > 21.74 and area2 > 2.
                blind = (abs(lo-21.70) < 1e-5 and abs(hi-22.71706) < .001
                         and any(all(abs(p[ax]-center-sign*4.91) < 1e-5 for p in v)
                                 for ax,center in [(0,0), (1,7.46)] for sign in (-1,1)))
                if cap or blind:
                    cuts[batch].append(start+j)
            break
        if len(cuts[batch]) != 22:
            raise ValueError(f"Recheck lower tower geometry for {batch}: {len(cuts[batch])} cuts")
    return cuts


def xyz(a, u, r, h):
    return (u*cos(a)+r*sin(a), Z-u*sin(a)+r*cos(a), h-BASE)


def point(a, r, t, h):
    return xyz(a, t*K*r, r, h)


def strip(g, a, r, R, lo, hi, mat, left=-1., right=1.):
    """An octagonal sector with mitered ends. Angles advance clockwise."""
    def ring(h):
        return [point(a, d, u, h) for d, u in
                [(r,left),(r,right),(R,right),(R,left)]]
    g.loft(ring(lo), ring(hi), mat)


def slab(g, a, u, w, r, R, lo, hi, mat):
    g.box(*xyz(a, u, (r+R)/2, (lo+hi)/2), w, R-r, hi-lo, mat, a)


def deck(g, y, rings, count):
    """Stone paving sectors share one continuous, flat support plane."""
    flag = ('aaa497','aba698','a9a394','afa99c','a59f94')
    for i in range(8):
        a = i*pi/4
        strip(g, a, rings[0], rings[-1], y-.058, y-.005, '726f67')
        for j,(r,R) in enumerate(zip(rings,rings[1:])):
            for k in range(count):
                strip(g, a, r+.0028, R-.0028, y-.006, y, flag[(i*3+k*2+j)%5],
                      -1+2*k/count+.003, -1+2*(k+1)/count-.003)


def visitor(g):
    g.group('Tower | visitor walk')
    deck(g, 21.74, (3.005, 3.53, 4.095, 4.675), 5)
    # The original distant-view model had no hollow space between its
    # outer parapet and clock shaft. Continue the shaft down to the walk.
    g.group('Tower | lower clock plinth')
    for i in range(8):
        a = i*pi/4
        for p,q,r,m in [(21.699,21.929,3.104,'958576'),
                        (21.929,21.988,3.115,'c0b49f'),
                        (21.988,22.366,3.035,'beae94'),
                        (22.366,22.374,3.028,'887c6a'),
                        (22.374,22.768,3.035,'c7baa2')]:
            strip(g, a, 2.942, r, p, q, m)
        if i % 2:
            continue
        # Projecting lining of the four faces below the existing shutters.
        slab(g,a,0,1.72,3.005,3.302,21.708,22.818,'b9aa90')
        for s in (-1,1):
            slab(g,a,1.05*s,.59,2.90,3.331,21.708,22.79,'c6b99f')
            slab(g,a,1.205*s,.22,3.311,3.431,21.71,22.758,'b6a88e')
            slab(g,a,1.205*s,.35,3.234,3.492,21.699,21.963,'a99c87')
        if i!=4:
            slab(g,a,0,1.511,3.303,3.335,21.70,21.90,'9d917f')
            slab(g,a,0,1.511,3.302,3.319,22.178,22.188,'8e8370')

    g.group('Tower | open stone balustrade')
    for i in range(8):
        a = i*pi/4
        # A strip of weathering and squared coping blocks. Four of the
        # faces retain all five original turned limestone balusters.
        strip(g,a,4.59,4.946,21.703,21.806,'ac9e89')
        strip(g,a,4.581,4.939,22.596,22.657,'baa68b')
        strip(g,a,4.559,4.937,22.647,22.717,'b19f80')
        strip(g,a,4.534,4.998,22.709,22.835,'92816a')
        for side in range(4):
            strip(g,a,4.534,5.,22.834,22.84,'d3c5aa',
                  -.998+.5*side,-.502+.5*side)
        if i % 2:
            # Existing diagonal wall faces remain on the exterior.
            strip(g,a,4.635,4.893,21.77,22.611,'b7a891')
            strip(g,a,4.630,4.638,22.156,22.165,'938670')
        else:
            for s in (-1,1):
                # Keep the opening between u=-.84 and u=.84 clear.
                def cheek(h):
                    return [xyz(a,*p,h) for p in
                            [(s*.84,4.635),(s*4.635*K,4.635),
                             (s*4.91*K,4.91),(s*.84,4.91)]][::s]
                g.loft(cheek(21.778),cheek(22.608),'b7a891')
                slab(g,a,s*.932,.184,4.621,4.889,21.77,22.609,'c8baa3')
            slab(g,a,0,1.701,4.694,5.08,21.765,21.815,'c4b69e')
            slab(g,a,0,1.702,4.694,5.08,22.592,22.651,'c7b99e')

    # The visit photographs establish a single pale leaf with round wired
    # glass below a louvre. The facing direction is an estimate.
    g.group('Tower | closed round-window door')
    a = pi
    slab(g,a,0,1.14,3.304,3.343,21.741,23.606,'4a433c')
    slab(g,a,0,.955,3.333,3.351,21.751,23.479,'d6d0c1')
    for s in (-1,1):
        slab(g,a,s*.544,.104,3.319,3.434,21.738,23.588,'c8baa1')
        slab(g,a,s*.552,.142,3.414,3.456,21.738,23.588,'d4c5a9')
    slab(g,a,0,1.276,3.319,3.458,23.486,23.614,'d5c4a6')
    slab(g,a,0,1.0,3.34,3.467,21.738,21.763,'7e7a6c')
    for s in (-1,1):
        slab(g,a,0,.006,3.35,3.354,21.763 if s<0 else 23.36,
             22.96 if s<0 else 23.479,'8f8477')
    g.rod(xyz(a,0,3.346,23.16),xyz(a,0,3.368,23.16),.207,'a59d8d',32)
    g.rod(xyz(a,0,3.367,23.16),xyz(a,0,3.372,23.16),.184,'3e464c',32)
    for j in range(-6,7):
        u = .026*j
        half = sqrt(.182**2-u**2)
        g.rod(xyz(a,u,3.374,23.16-half),xyz(a,u,3.374,23.16+half),.002,'868584',4)
        g.rod(xyz(a,-half,3.374,23.16+u),xyz(a,half,3.374,23.16+u),.002,'868584',4)
    slab(g,a,.391,.066,3.349,3.385,22.557,22.783,'756d62')
    g.rod(xyz(a,.389,3.382,22.705),xyz(a,.389,3.421,22.705),.023,'787469',10)
    g.rod(xyz(a,.39,3.421,22.705),xyz(a,.251,3.421,22.705),.0135,'afa99c',8)


def belfry(g):
    # The four upper openings and their 20 stone balusters are already
    # present in the exterior. Avoid duplicating them or obscuring the view.
    g.group('Tower | arch floor study')
    y = BELFRY+BASE
    deck(g, y, (.69,1.41,2.263), 2)
    def center_ring(radius, h):
        return [point(i*pi/4, radius, -1., h) for i in reversed(range(8))]
    g.loft(center_ring(.69, y-.058), center_ring(.69, y-.005), '726f67')
    g.loft(center_ring(.687, y-.006), center_ring(.687, y), 'aba599')
    for i in range(4):
        a = i*pi/2
        slab(g,a,0,1.401,2.198,2.245,y-.017,y+.091,'bbad94')
        for sign in (-1,1):
            slab(g,a,.697*sign,.066,1.843,2.228,y-.018,y+.111,'ac9d85')


def build(g: Model):
    visitor(g)
    belfry(g)
