"""Regression checks for the detailed Old Main entrance, in metres (+Y to lawn).

Before export: python Thresholds.py --source --self-test
After export:  python Thresholds.py [path/to/geometry.json]
Either form leaves the files untouched and exits nonzero on failure. Add this
to the normal Verify.py checks. For a different entrance change DOORS, the
aperture dimensions and the section probes together. The 30 mm minimum is
a modeling allowance, not a measurement of Old Main.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

DOORS = (-3.19, 0., 3.19)
ALLOWANCE = .030


def require(test, message):
    if not test:
        raise ValueError(message)


def source_mesh():
    sys.dont_write_bytecode = True
    import halls, hardware, kit
    groups = {}
    for section in 'ABC':
        g = kit.Kit(section)
        (hardware if section == 'C' else halls).build(g)
        groups[section] = g.groups
    return groups


def triangles(mesh):
    pts, faces = mesh
    for a, b, c in faces:
        yield tuple(pts[a]), tuple(pts[b]), tuple(pts[c])


def edges(tris, seam=False):
    return Counter(tuple(sorted((a, b))) for t in tris
                   for a, b in zip(t, t[1:]+t[:1])
                   if not seam or a[0] == b[0] == 0)


def clipped(poly, bounds):
    # Clip whole triangles. A stringcourse can cross every door without
    # having even one vertex inside an opening.
    for axis, (lo, hi) in enumerate(bounds):
        for limit, sign in ((lo, 1), (hi, -1)):
            result = []
            for a, b in zip(poly, poly[1:]+poly[:1]):
                da = (a[axis]-limit)*sign
                db = (b[axis]-limit)*sign
                if da >= 0:
                    result.append(a)
                if (da < 0) != (db < 0):
                    t = da/(da-db)
                    result.append(tuple(p + t*(q-p) for p, q in zip(a, b)))
            if not result:
                return []
            poly = result
    return poly


def obstruction(wall, u, crest):
    # Clear the leaf faces, the visible ellipse and the projecting crown.
    zones = [
        ('leaves', .918, 15.825, 2.45, 5.19),
        ('transom', .82, 15.729, 5.36, 5.66),
        ('transom', .55, 15.729, 5.66, 5.87),
        ('transom', .21, 15.729, 5.87, 5.98),
        ('crown', 1.19, 16.045, 5.30, crest + ALLOWANCE),
    ]
    for name, width, y, bottom, top in zones:
        bounds = ((u-width, u+width), (y, 16.65), (bottom, top))
        for tri in wall:
            hit = clipped(tri, bounds)
            if hit:
                return '%s obstructed at (%.4f, %.4f, %.4f)' % ((name,) + hit[0])


def check(scene):
    a, b = scene['A'], scene['B']
    require(a.keys() == b.keys(), 'A/B group mismatch')
    for group in a:
        require(edges(triangles(a[group]), True) == edges(triangles(b[group]), True),
                'Unmatched center seam in ' + group)

    def nearby(name, sections='AB'):
        tris = []
        for section in sections:
            mesh = scene[section][name]
            for t in triangles(mesh):
                if (max(v[1] for v in t) > 15.58 and min(v[1] for v in t) < 16.7
                    and min(v[2] for v in t) < 6.65 and max(v[2] for v in t) > 2.38
                    and max(v[0] for v in t) > -4.55 and min(v[0] for v in t) < 4.55):
                    tris.append(t)
        require(tris, 'Missing front geometry in ' + name)
        return tris

    wall = nearby('Halls • Masonry')
    trim = nearby('Entrance • Double doors and fanlights')
    glass = nearby('Entrance • Fanlight glass')
    heads = nearby('Entrance • Rebated head and jambs', 'C')
    leaves = nearby('Entrance • Panelled leaves', 'C')
    for u in DOORS:
        label = 'Door x=%+.2f: ' % u

        def probe(tris, name, dx, y, z):
            box = ((u+dx-.003, u+dx+.003), (y-.004, y+.004), (z-.003, z+.003))
            require(any(clipped(t, box) for t in tris), label + 'missing ' + name)

        pane = [t for t in glass if all(abs(v[0]-u) < 1.03 for v in t)]
        require(pane and set(edges(pane).values()) == {2}, label + 'open or missing glass cap')
        probe(pane, 'fanlight crown', 0, 15.728, 6.012)
        probe(trim, 'keystone', 0, 16.192, 6.26)
        for s in (-1, 1):
            probe(trim, 'jamb cap', s*1.105, 16.223, 5.29)
            probe(leaves, 'leaf top', s*.468, 15.824, 5.17)
            probe(heads, 'head rail', s*.76, 16.078, 5.28)
            probe(heads, 'transom rebate', s*.76, 15.72, 5.345)
            probe(heads, 'head cap', s*.76, 16.069, 5.339)
        crest = max(z for t in trim for x, y, z in t if abs(x-u) < 1.21)
        error = obstruction(wall, u, crest)
        require(not error, label + str(error))
        # Measure the actual underside over this bay, including bevels.
        section = ((u-1.19, u+1.19), (16.045, 16.65), (5.3, 6.65))
        bottom = min((p[2] for t in wall for p in clipped(t, section)), default=None)
        require(bottom is not None, label + 'missing stringcourses')
        for dx in (-1., 0., 1.):
            probe(wall, 'lower stringcourse', dx, 16.178, 6.375)
            probe(wall, 'upper stringcourse', dx, 16.162, 6.492)
        print(label + 'crest %.4f m, course %.4f m, clearance %.1f mm' %
              (crest, bottom, 1000*(bottom-crest)))
    print('PASS: three doors, six jamb caps, closed glass, head rails, courses and A/B seams.')


def self_test():
    # Original course heights, both crossing the opening from end to end.
    for z, y, half in ((6.032, 16.178, .0335), (6.152, 16.162, .076)):
        a, b, c, d = [(x, y, h) for x, h in
                      ((-24, z-half), (24, z-half), (24, z+half), (-24, z+half))]
        for u in DOORS:
            require(obstruction([(a, b, c), (a, c, d)], u, 6.289),
                    'Failed to detect old course at %.3f' % z)
    print('PASS: both former course heights rejected at all three doors.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('mesh', nargs='?', type=Path, default=Path(__file__).with_name('geometry.json'))
    mode.add_argument('--source', action='store_true', help='test halls and hardware in memory')
    parser.add_argument('--self-test', action='store_true', help='also test former obstruction')
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        check(source_mesh() if args.source else json.loads(args.mesh.read_text(encoding='utf8')))
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('FAIL: ' + str(exc))
