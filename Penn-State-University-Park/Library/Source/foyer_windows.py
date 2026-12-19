"""South gallery windows and the two lights over the basement returns.

Use the lawn model's sashes, stonework and glazing bars as the actual outside
of the room. Reveal depths and the inner stair screens remain estimates.
Coordinates are (x, lawnward, height), in metres as in foyer.py.
"""
import json
from pathlib import Path
from sashes import SIZES

FLOOR = 2.424
BAYS = (-6.38, -3.19, 0., 3.19, 6.38)


def _wall(g, left, right, base, top, z, depth, centres, width, low, high):
    """Solid piers and spandrels only. A pane always looks through a hole."""
    def strip(a, b, y0, y1):
        if b > a and y1 > y0:
            g.box((a+b)/2, z, (y0+y1)/2, b-a, depth, y1-y0, 'plaster')
    start = left
    for x in centres:
        a, b = x-width/2, x+width/2
        strip(start, a, base, top)
        strip(a, b, base, low)
        strip(a, b, high, top)
        start = b
    strip(start, right, base, top)


def _return(g, x, near, far, w, lo, hi):
    """Line the deep masonry recess up to the back of the exterior sash."""
    b = g.box
    mid = (near+far)/2
    depth = far-near
    for side in (-1, 1):
        # Painted lining, face casing and a fine raised inside bead.
        b(x+side*(w/2-.021), mid, (lo+hi)/2, .046, depth, hi-lo, 'cream')
        b(x+side*(w/2+.016), near-.034, (lo+hi)/2, .132, .083, hi-lo, 'cream')
        b(x+side*(w/2-.026), near-.084, (lo+hi)/2, .026, .023, hi-lo, 'trim')
    b(x, mid, hi-.019, w-.088, depth, .042, 'cream')
    b(x, near-.034, hi+.037, w+.164, .083, .074, 'trim')
    # The curtains are fixed to the old pelmets. Stop the sill short of
    # their pleats. The outside stone sill and drip course remain in place.
    b(x, mid, lo+.047, w-.088, depth, .095, 'limestone')
    b(x, near-.113, lo+.034, w+.258, .232, .122, 'limestone')
    b(x, near-.063, lo-.052, w+.149, .133, .05, 'trim')


def _stair_light(g, side, x):
    """Glazed screen into the return stair, separate from the outer window."""
    lo, hi, z, width = 1.016, 2.812, 7.794, 1.29
    g.group('Entrance | stair lights')
    left, right = sorted((side*4.149, side*7.699))
    _wall(g, left, right, -.008, 3.114, z, .226, [x], width, lo, hi)
    for s in (-1, 1):
        g.box(x+s*.62, z, (lo+hi)/2, .098, .248, hi-lo, 'cream')
        g.box(x+s*.653, z-.145, (lo+hi)/2, .12, .067, hi-lo, 'cream')
    for y in (lo+.026, hi-.026):
        g.box(x, z, y, 1.144, .247, .053, 'cream')
    g.box(x, z-.146, hi+.041, 1.426, .067, .082, 'trim')
    g.box(x, z-.158, lo+.012, 1.437, .16, .076, 'limestone')
    # Light muntins on the stair side keep the glass a single surface.
    for dx in (-.19, .19):
        g.box(x+dx, z+.014, (lo+hi)/2, .016, .04, hi-lo-.106, 'cream')
    g.box(x, z+.014, 2.31, 1.144, .043, .034, 'cream')
    g.face([(x+dx, z-.009, y) for dx, y in
            ((-.58, lo+.041), (.58, lo+.041), (.58, hi-.041), (-.58, hi-.041))],
           'crystal')


def _glass(g, remove, origin):
    """Replace the opaque glass solids only. The centre bay spans A and B."""
    shell = json.loads(Path(__file__).with_name('geometry.json').read_text(encoding='utf8'))
    found = set()
    g.group('South | exterior glazing')
    for part in ('A', 'B'):
        offset = 0
        for name, (vertices, faces) in shell[part].items():
            if name != 'South • Glazing':
                offset += len(faces)
                continue
            for i, face in enumerate(faces):
                pts = [vertices[j] for j in face]
                if not all(abs(x) < 7.10 and 15.80 < z < 15.84 and y < 10.2
                           for x, z, y in pts):
                    continue
                remove[part].append(offset+i)
                # Preserve the outer face, including the arched heads at
                # ground level. Double-sided shader, one depth per pane.
                if all(abs(z-15.829) < .0001 for _, z, _ in pts):
                    x = sum(p[0] for p in pts)/len(pts)
                    found.add((round(x/3.19), pts[0][2] > 6.15))
                    g.face([(x, z-origin, y-FLOOR) for x, z, y in pts], 'crystal')
            break
    expected = {(i, True) for i in range(-2, 3)} | {(-2, False), (2, False)}
    if found != expected:
        raise ValueError('South window bays no longer match the exterior glazing')


def fit(g, remove, origin):
    g.group('South | gallery reveals')
    centre, height, width = SIZES[1]
    low, high = centre-FLOOR-height/2, centre-FLOOR+height/2
    _wall(g, -7.765, 7.765, 4.14, 9.459, 10.482, .205, BAYS, width, low, high)
    for x in BAYS:
        _return(g, x, 10.3795, 15.82-origin, width, low, high)

    centre, height, width = SIZES[0]
    # The shallow arched outer head sits above the straight inside lintel.
    low, high = centre-FLOOR-height/2, 2.76
    for side in (-1, 1):
        x = side*6.38
        left, right = sorted((side*1.019, side*7.735))
        g.group('South | stair reveals')
        _wall(g, left, right, -.006, 2.76, 10.48, .218, [x], width, low, high)
        _return(g, x, 10.371, 15.82-origin, width, low, high)
        _stair_light(g, side, x)
    _glass(g, remove, origin)
