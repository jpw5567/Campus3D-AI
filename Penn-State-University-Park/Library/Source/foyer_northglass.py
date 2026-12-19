"""Rear pavilion side lights, shared by the gallery and white plan rooms.

The office layout supplies openings at abs(x)=7.628. Keep the exterior
sashes, bars, sill and arched ground-floor heads. All selected openings
are subtracted together since the same three planes back both storeys.
"""
import json
from pathlib import Path
from foyer_bayglass import _outside

EDGE, PANE, SASH = 7.628, 8.468, 8.493
CENTRES = (-8.82, -12.55, -16.21, -19.87, -23.60)
# Width, lower edge, upper edge measured from the existing glass solids.
SIZES = ((1.067, .712, 2.796), (1.085, 5.3525, 7.5275))


def _lining(g, side, centre, level):
    w, bottom, top = SIZES[level]
    mid = (top+bottom)/2
    x = side*(EDGE+SASH)/2
    depth = SASH-EDGE
    for sign in (-1, 1):
        edge = centre+sign*w/2
        g.box(x, edge+.01*sign, mid, depth, .047, top-bottom, 'paper')
        g.box(side*(EDGE-.019), edge+.02*sign, mid, .038, .047, top-bottom+.055, 'rule')
    for y, sign in ((bottom+.014,-1), (top-.014,1)):
        g.box(x, centre, y+.022*sign, depth, w+.076, .044, 'paper')
    g.box(side*(EDGE-.065), centre, bottom-.027, .13, w+.119, .054, 'rule')


def fit(g, remove, origin, active):
    """Active entries are (sign, rounded z centre, storey 0 or 1)."""
    if not active:
        return
    shell = json.loads(Path(__file__).with_name('geometry.json').read_text(encoding='utf8'))
    for side, code in ((-1,'A'), (1,'B')):
        slots = sorted({(round(z, 2), level) for s, z, level in active if s == side})
        if not slots:
            continue
        g.group('Gallery | north wing side reveals')
        boxes = {}
        for z, level in slots:
            if z not in CENTRES or level not in (0, 1):
                raise ValueError('Unknown rear side window at %s' % ((side, z, level),))
            w, low, high = SIZES[level]
            boxes[z,level] = ((EDGE, SASH), (z-w/2-.003, z+w/2+.003),
                              (low-.003, high+.003))
            _lining(g, side, z, level)
        cuts = set(remove[code])
        counts = {slot:[0,0] for slot in slots}
        offset = 0
        for label, (verts, faces) in shell[code].items():
            if label not in ('South • Glazing', 'Halls • Continuous cores', 'Halls • Masonry'):
                offset += len(faces)
                continue
            points = [(side*x, z-origin, y-2.424) for x, z, y in verts]
            for i, f in enumerate(faces, offset):
                if i in cuts:
                    continue
                tri = [points[j] for j in f]
                if not all(EDGE < x < SASH and z < -5 for x, z, _ in tri):
                    continue
                if label == 'South • Glazing':
                    # Preserve the original arch profile at ground level.
                    # One surface at the depth of the old glazing centre.
                    for slot, (_, (a,b), (lo,hi)) in boxes.items():
                        if all(a < z < b and lo < h < hi for _,z,h in tri):
                            counts[slot][0] += 1
                            cuts.add(i)
                            if all(abs(x-8.479) < .0001 for x,_,_ in tri):
                                g.face([(side*PANE, z, y) for _,z,y in tri], 'crystal')
                                counts[slot][1] += 1
                            break
                else:
                    pieces = [tri]
                    for box in boxes.values():
                        pieces = [part for p in pieces for part in _outside(p, box)]
                    if len(pieces) == 1 and pieces[0] is tri:
                        continue
                    cuts.add(i)
                    for piece in pieces:
                        g.face([(side*x, z, y) for x,z,y in piece], 'limestone')
            offset += len(faces)
        for (z, level), numbers in counts.items():
            if numbers != ([56,13] if level == 0 else [12,2]):
                raise ValueError('Unexpected rear pane at %s' % ((code, z, level, numbers),))
        remove[code] = sorted(cuts)
