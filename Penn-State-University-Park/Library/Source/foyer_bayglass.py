"""Exterior work for the office windows which have matching inside reveals.

The original building uses thick, opaque glass on top of solid backing
planes. Select only bays the office layout reaches. Leave their sashes,
bars, sills and stonework in the original exterior mesh and AO stream.
"""
import json
from pathlib import Path
from wingGlass import panes

GLASS = 'South • Glazing'
BACKING = {'Halls • Continuous cores', 'Halls • Masonry'}


def _opening(bounds):
    """Return cutting volume, glass normal axis and outside face.

    Work in positive half-wing coordinates (abs(x), south, height).
    The inner limits are the white wall positions in the office plan.
    """
    a, b, c, d, low, high = bounds
    margin = .003
    height = low-margin, high+margin
    if a > 35:
        return ((34.94, b), (c-margin, d+margin), height), 0, b
    if d < 0:
        depth, face = (c, -12.18 if c < -12 else -4.87), c
    elif c > 14:
        depth, face = (13.88, d), d
    elif 10 < c < 11.1:
        depth, face = (10.03, d), d
    else:
        raise ValueError('No connecting wall for office glass at %s' % (bounds,))
    return ((a-margin, b+margin), depth, height), 1, face


def _meets(poly, box):
    return all(max(p[i] for p in poly) > lo and min(p[i] for p in poly) < hi
               for i, (lo, hi) in enumerate(box))


def _outside(poly, box):
    """Convex pieces of polygon minus box. Split only at actual intersections."""
    if not _meets(poly, box):
        return [poly]
    pieces = []
    inside = poly
    for axis, (lo, hi) in enumerate(box):
        for direction, edge in ((1, lo), (-1, hi)):
            kept, rejected = [], []
            a = inside[-1]
            for b in inside:
                da = direction*(a[axis]-edge)
                db = direction*(b[axis]-edge)
                if da*db < 0:
                    t = da/(da-db)
                    hit = tuple(x+t*(y-x) for x, y in zip(a, b))
                    kept.append(hit)
                    rejected.append(hit)
                if db >= 0:
                    kept.append(b)
                if db <= 0:
                    rejected.append(b)
                a = b
            if len(kept) < 3:
                # The box missed the actual polygon. Retain the original face.
                return [poly]
            if len(rejected) >= 3:
                pieces.append(rejected)
            inside = kept
    return pieces


def fit(g, remove, origin, active):
    """Install the exterior glass after the existing doorway and core cuts."""
    if not active:
        return
    shell = json.loads(Path(__file__).with_name('geometry.json').read_text(encoding='utf8'))
    for code, side in (('A', -1), ('B', 1)):
        selected = sorted(bounds for part, bounds in active if part == code)
        if not selected:
            continue
        bays = panes(shell, code)
        cuts = set(remove[code])
        boxes = [_opening(bounds)[0] for bounds in selected]
        wing = 'West' if side < 0 else 'East'
        offset = 0
        for label, (vertices, faces) in shell[code].items():
            if label == GLASS:
                g.group(wing+' | office window glass')
                for bounds in selected:
                    _, axis, outer = _opening(bounds)
                    count = 0
                    for j in bays[bounds]:
                        cuts.add(offset+j)
                        points = [(vertices[i][0], vertices[i][1]-origin,
                                   vertices[i][2]-2.424) for i in faces[j]]
                        sign = side if axis == 0 else 1
                        if all(abs(sign*p[axis]-outer) < .0001 for p in points):
                            g.face(points, 'crystal')
                            count += 1
                    # Rectangular upper pane or the arched lower pane.
                    if (len(bays[bounds]), count) not in ((12, 2), (56, 13)):
                        raise ValueError('Check office glazing at %s %s' % (code, bounds))
            elif label in BACKING:
                g.group(wing+' | office masonry backing')
                points = [(side*x, z-origin, y-2.424) for x, z, y in vertices]
                for j, face in enumerate(faces):
                    if offset+j in cuts:
                        continue
                    tri = [points[i] for i in face]
                    # Ignore fine stone and returns outside the reveal depths.
                    if not (any(-13.30 < z < -12.18 or -5.79 < z < -4.87 or 10.03 < z < 10.97 or
                                13.88 < z < 14.97 or 34.94 < x < 35.83
                                for x, z, _ in tri)):
                        continue
                    pieces = [tri]
                    for box in boxes:
                        if _meets(tri, box):
                            pieces = [part for p in pieces for part in _outside(p, box)]
                    if len(pieces) == 1 and pieces[0] is tri:
                        continue
                    cuts.add(offset+j)
                    for piece in pieces:
                        g.face([(side*x, z, y) for x, z, y in piece], 'b6a998')
            offset += len(faces)
        remove[code] = sorted(cuts)
