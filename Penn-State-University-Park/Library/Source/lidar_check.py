"""Independent Old Main height check using the April 2025 University Park laser survey.

Run python lidar_check.py or pass an existing copy of 230019350.las as argument.
Only selected ranges (about 28 MB) are read. Nothing is written. Requires NumPy.
Source, sampling limitations, axes and interpretation are in lidar_notes.md.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import math
from pathlib import Path
from struct import unpack_from
from urllib.request import Request, urlopen

import numpy as np


URL = ('https://www.pasda.psu.edu/download/psu_opp/2025Orthophotos/'
       'LIDAR/ClassifiedTiles/230019350.las')
FT = 1200 / 3937  # metres per US survey foot
# Flight strips selected from the specific 2025 tile, not a full survey of all returns.
STRIPS = (135, 140, 145, 255, 260, 265, 915, 920)
POINT = np.dtype([('x', '<i4'), ('y', '<i4'), ('z', '<i4'), ('attributes', 'V4'),
                  ('classification', 'u1'), ('misc', 'V3'), ('strip', '<u2'), ('time', '<f8')])


def read_bytes(path, offset, length):
    if path is not None:
        with path.open('rb') as f:
            f.seek(offset)
            data = f.read(length)
    else:
        headers = {'Range': f'bytes={offset}-{offset+length-1}'}
        with urlopen(Request(URL, headers=headers), timeout=60) as r:
            if r.status != 206 or not r.headers.get('Content-Range', '').startswith(f'bytes {offset}-'):
                raise ValueError('Expected a byte range response. Use a local LAS instead.')
            data = r.read(length)
    if len(data) != length:
        raise ValueError('Incomplete LAS range')
    return data


def points(path):
    h = read_bytes(path, 0, 375)
    offset, _, fmt, stride = unpack_from('<IIBH', h, 96)
    count = unpack_from('<Q', h, 247)[0]
    if (h[:4], fmt, stride, offset, count) != (b'LASF', 6, POINT.itemsize, 377, 22973996):
        raise ValueError('The LAS tile layout has changed. Recheck the flight strips.')
    sx, sy, sz, ox, oy, oz = unpack_from('<6d', h, 131)
    # Projected OPP rear outer wing corners in PA North NAD83(2011), US survey ft.
    x0, y0 = 1937144.077, 229439.178
    dx, dy = 1937312.773 - x0, 229604.479 - y0
    angle = math.atan2(dy, dx)
    c, s = math.cos(angle), math.sin(angle)

    def strip(i):
        start, length = count * i // 1000, count * 5 // 1000
        data = read_bytes(path, offset + start * stride, length * stride)
        p = np.frombuffer(data, dtype=POINT)
        x = p['x'] * sx + ox - x0
        y = p['y'] * sy + oy - y0
        a, b = (c*x+s*y)*FT, (s*x-c*y)*FT
        # Move the origin across to the observed tower centreline.
        a -= 35.62
        keep = (np.abs(a) < 43) & (b > -18) & (b < 47)
        return np.column_stack((a, b, p['z']*sz + oz, p['classification'], p['strip']))[keep]

    with ThreadPoolExecutor(max_workers=4) as pool:
        return np.vstack(list(pool.map(strip, STRIPS)))


def check(data, profiles):
    x, b, z, cls, strip = data.T
    def band(v, lo, hi):
        return (lo <= v) & (v < hi)

    centre = abs(x) < 2.5
    floor = centre & band(b,40.4,41.0) & band(z,1165,1170)
    base = np.median(z[floor])
    roof = cls == 6
    r = np.hypot(x, b - 17.01)
    print(f'{len(data)} local returns. Heights in US survey feet NAVD88 and metres above approach.')
    print(f'{"sample":28s}{"count":>8s}   feet p10 / median / p90     m p10 / median / p90')

    def report(label, mask):
        if np.any(mask):
            q = np.percentile(z[mask], [10,50,90])
            print(f'{label:28s}{mask.sum():8d}  '+ ' '.join(f'{v:7.2f}' for v in q)
                  + '  ' + ' '.join(f'{v:6.2f}' for v in (q-base)*FT))

    report('Stair approach', floor)
    report('Terrace', centre & band(b,32,34) & band(z,1174,1177))
    report('Main roof ridge', roof & band(x,12,22) & band(b,16.5,17.5))
    report('East wing ridge', roof & band(x,29.6,30.6) & band(b,10,16))
    report('East wing front eave', roof & band(x,26,34) & band(b,28.4,29.15) & (z>1210))
    report('Recessed front eave', roof & band(x,12,23) & band(b,24.5,25.15) & (z>1210))
    report('Portico front cornice', roof & (abs(x)<10) & band(b,31.5,32.15) & (z>1210))
    report('Portico higher roof', roof & (abs(x)<10) & band(b,29.7,30.3) & (z>1224))
    report('Tower landing level', roof & band(r,3.6,4.3) & band(z,1238,1241))
    report('Tower parapet top', roof & band(r,4.3,5.6) & band(z,1242,1244))
    report('Clock stage upper ledge', roof & band(r,3.4,4.1) & band(z,1258,1261))
    report('Belfry upper ledge', roof & band(r,2.7,3.7) & band(z,1290,1293))
    report('Dome neck', roof & (r<1.5) & band(z,1302.5,1304))
    report('Lantern upper ledge', roof & band(r,.7,1.25) & band(z,1311,1313))
    report('Lantern cap taper', roof & (r<.6) & band(z,1314,1317))
    peak = z[(r<1) & roof].max()
    print(f'Highest tower sample {peak:.2f} ft, {(peak-base)*FT:.2f} m above approach')
    if profiles:
        for a in np.arange(33,42.1,.5):
            report(f'Centre b={a:.1f}', centre & (abs(b-a)<.21) & (z<1177))
        for a in np.arange(23,33,.25):
            for label, lo, hi in [('portico',0,10),('front',13,23),('wing',26,34)]:
                report(f'{label} b={a:.2f}', roof & (abs(b-a)<.12) & band(x,lo,hi) & (z>1208))
        for a in range(1239,1320):
            v = r[roof & (r<6.5) & band(z,a,a+1)]
            if len(v):
                print(f'{a} ft (base of band {(a-base)*FT:.2f} m) n={len(v)} radius p10/50/90',
                      np.round(np.percentile(v,[10,50,90]),2))
        print('Highest 12 classified building points (x, b, ft NAVD88, class, strip)')
        k = data[roof & (r<2)]
        print(np.round(k[k[:,2].argsort()[-12:]],3))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', nargs='?', type=Path)
    parser.add_argument('--profiles', action='store_true')
    args = parser.parse_args()
    check(points(args.path), args.profiles)
