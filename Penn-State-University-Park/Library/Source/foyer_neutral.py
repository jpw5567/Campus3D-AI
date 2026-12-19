"""Study faces of shared historic walls in the Old Main walk.

Foyer and passage plaster originally wrapped the entire partition. The
opposite side then appeared as a yellow wall inside an otherwise white
office. Transfer just those triangles into the paper material. At the
south stairs the two rooms and gallery share a few long surfaces, so
cut the finish at the existing return walls and the floor slab. No
overlay, added lining thickness or obstruction at a door or a window.
"""
from foyer_exits import shift

EPS = .00002


def split(poly, axis, at):
    """Split a convex face, keeping the two exact matching boundary edges."""
    if not poly:
        return [], []
    lower, upper = [], []
    p = poly[-1]
    for q in poly:
        a, b = p[axis]-at, q[axis]-at
        if a*b < 0:
            v = tuple(round(c+(d-c)*a/(a-b),5) for c,d in zip(p,q))
            lower.append(v)
            upper.append(v)
        if b <= 0:
            lower.append(q)
        if b >= 0:
            upper.append(q)
        p=q
    return lower, upper


def south(poly):
    """Stair-facing pieces on either side of the front vestibule."""
    left, rest = split(poly, 0,-2.185)
    middle, right = split(rest, 0,2.185)
    return [left,right], [middle]


def on(pts, axis, value):
    return all(abs(p[axis]-value) < EPS for p in pts)


def faces(section, pts):
    # The hall turns slightly at the foyer. Work in the bearing of each
    # side passage, including the strips over all individual openings.
    if section.endswith(' | plan corridor 1'):
        if all(abs(abs(z-shift(x))-1.58)<EPS for x,z,y in pts):
            return [pts],[]
    elif section in ('Gallery | surrounds','Foyer | surrounds') or ' | hall transfer ' in section:
        if all(abs(abs(x)-7.891)<EPS for x,z,y in pts):
            return [pts],[]
    elif section=='Rear | plaster' and on(pts,1,-7.8755):
        return [pts],[]
    elif section=='Entrance | vestibule':
        if on(pts,1,10.356):
            return south(pts)
        if all(abs(abs(x)-2.185)<EPS for x,z,y in pts):
            return [pts],[]
        if all(abs(abs(x)-7.6505)<EPS for x,z,y in pts):
            lower,upper=split(pts,2,4.11)
            return [lower],[upper]
        if all(abs(abs(x)-7.8955)<EPS for x,z,y in pts):
            return [pts],[]
    elif section=='Entrance | glazed inner doors':
        if on(pts,1,7.9045) or on(pts,1,7.8935):
            return south(pts)
    elif section=='Entrance | stair lights' and on(pts,1,7.907):
        return [pts],[]
    elif section=='South | stair reveals' and on(pts,1,10.371):
        return south(pts)
    elif section=='Gallery | floors' and on(pts,2,3.9305):
        hall,landing=split(pts,1,7.794)
        stairs,vestibule=south(landing)
        return stairs,vestibule+[hall]
    return [],[pts]


def fit(g):
    start=g.current
    count=0
    for (section,material),(points,uv,indices,ids) in list(g.m.items()):
        if section=='South | stair reveals' and material in ('cream','limestone'):
            # The casing overlaps its jamb liner by 7.5 mm and the stool
            # overlaps the sill by 3 mm. Tuck the cut ends 2 mm behind the
            # finished wall so they remain covered, never coplanar with it.
            for i in range(1,len(points),3):
                if abs(points[i]-10.371)<EPS:points[i]=10.373
            continue
        if material!=('cream' if section=='Gallery | floors' else 'plaster'):
            continue
        keep=[]
        # Rebuild only clipped faces in their own group. This also avoids
        # reusing vertex indices from before the wing bearing was applied.
        g.group(section+' | inside finish')
        for j in range(0,len(indices),3):
            face=indices[j:j+3]
            tri=[tuple(points[i*3:i*3+3]) for i in face]
            neutral,warm=faces(section,tri)
            if not any(len(p)>=3 for p in neutral):
                keep.extend(face)
                continue
            count+=1
            for pieces,tint in ((neutral,'paper'),(warm,material)):
                for p in pieces:
                    if len(p)>=3:
                        # Model.face expects coordinates before the winding flip.
                        g.face(p[::-1],tint)
        indices[:]=keep
    g.group(start)
    return count
