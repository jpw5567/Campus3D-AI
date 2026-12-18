"""Consume one set of local-metre objects for the campus and its Blender file."""
import json,math
from pathlib import Path
D=Path(__file__).resolve().parent
catalog=(D.parents[1] if (D.parents[1]/'SharedOutdoor'/'assets.json').is_file() else D.parents[2])/'SharedOutdoor'
def entries():return json.loads((D/'outdoor_placements.json').read_text(encoding='utf8'))
def records():
    return json.loads((catalog/'assets.json').read_text(encoding='utf8'))
def in_game(buildings):
    stock=records()
    owners={a['name']:a for a in buildings}
    sets={}
    used=set()
    for e in entries():
        key=e['model']; assert e['id'] not in used
        used.add(e['id'])
        a=owners[e['site']]
        x,y,z,angle=e['pose']
        m=stock[key]
        w,d,h=m['size']
        assert all(math.isfinite(q) for q in (x,y,z,angle))
        # Walking extents use the object profile in the local campus frame.
        dx=abs(math.cos(angle))*w+abs(math.sin(angle))*d
        dy=abs(math.cos(angle))*d+abs(math.sin(angle))*w
        a['solids'].append([x,y,dx,dy,z-.025,z+h])
        target=sets.setdefault(key,dict(mesh=m['mesh'],size=m['size'],placements=[]))
        target['placements'].append(e)
    return sets
