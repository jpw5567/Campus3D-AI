"""Validate both architectural halves and their common join.

Run python Verify.py to check geometry.json alone.
Run blender --background LibraryWalk.blend --python-exit-code 1 -P Source/Verify.py
to check the saved materials, model and cameras too.
"""
import json
from collections import Counter
from math import isfinite
from pathlib import Path

try:
    import bpy
except ImportError:
    bpy = None

source = Path(__file__).resolve().parent
payload = json.loads((source/'geometry.json').read_text(encoding='utf8'))
assert set(payload) == set('ABCD')
assert payload['A'].keys() == payload['B'].keys()

def cut_edges(pts, faces):
    # Count each segment with multiplicity to detect extra centre caps.
    return Counter(tuple(sorted((tuple(pts[a]), tuple(pts[b]))))
                   for face in faces for a, b in zip(face, face[1:]+face[:1])
                   if pts[a][0] == pts[b][0] == 0)

total = 0
for section, parts in payload.items():
    count = 0
    for name, (pts, faces) in parts.items():
        assert all(len(v) == 3 and all(map(isfinite, v)) for v in pts), name
        assert all(len(f) == len(set(f)) == 3 and 0 <= min(f)
                   and max(f) < len(pts) for f in faces), name
        if section in 'AB':
            sign = -1 if section == 'A' else 1
            assert all(p[0]*sign >= 0 for p in pts), name
        if section == 'A':
            assert cut_edges(pts, faces) == cut_edges(*payload['B'][name]), name
        count += len(faces)
    print(section, len(parts), 'groups', count, 'triangles')
    total += count
print(total, 'triangles. All architectural centre edges match.')

towerTip=max(z for key,(pts,fs) in payload['A'].items() if 'Lantern' in key for x,y,z in pts)
assert abs(towerTip-46.04)<.001
import sys
sys.path.insert(0,str(source))
from sashes import ROWS,SIZES
assert ROWS==((3,2),(3,2),(2,2))
for side in 'AB':
    assert all('South • '+key in payload[side]for key in ['Glazing','Glazing bars','Painted sash','Cut stone'])
    glass=payload[side]['South • Glazing'][0]
    for x in (12.32,15.92,19.41,22.93,30.15):
        for level,(z,wheight,width) in enumerate(SIZES):
            points=[(u,h) for u,v,h in glass if v>14 and abs(abs(u)-x)<.62 and abs(h-z)<1.26]
            assert points and max(abs(u) for u,h in points)-min(abs(u) for u,h in points)<1.15
            if level==0:assert len(set(round(h,4) for u,h in points))>=5
print('Checked tower height, glazing profiles and sash divisions.')
court=json.loads((source/'court.json').read_text(encoding='utf8'))
for key,(vertices,faces) in court.items():
    assert vertices and faces and all(len(v)==3 and all(map(isfinite,v)) for v in vertices), key
    assert all(len(set(f))==len(f)==3 and min(f)>=0 and max(f)<len(vertices) for f in faces),key
assert {'Sweep steps','Coping','Bed wall','Dividers','Nosing','Apron','Guard','Bin'} <= set(court)
print('Court',sum(len(f) for v,f in court.values()),'triangles.')
for parts in payload.values():
    if 'North • Bowed pulls' in parts:
        verts,faces=parts['North • Bowed pulls']
        # No brass object can include a full-height door jamb.
        assert all(max(verts[i][2] for i in f)-min(verts[i][2] for i in f)<.51 for f in faces)
schwab=json.loads((source/'schwab.json').read_text(encoding='utf8'))
assert len(schwab)==16
for parts in schwab.values():
    for vs,fs in parts.values():
        assert vs and fs and all(len(v)==3 and all(map(isfinite,v)) for v in vs)
        assert all(len(set(f))==3 and min(f)>=0 and max(f)<len(vs) for f in fs)
print('Schwab',sum(len(f) for parts in schwab.values() for v,f in parts.values()),'triangles. Door hardware is isolated.')
buildings={'Schwab':schwab}
for stem,title,series in [('carnegie','Carnegie',None),('botany','Old Botany',None),
                          ('sparks','Sparks',60),('burrowes','Burrowes',70),('mcallister','McAllister',80),('henderson','Henderson',90),('hub','HUB-Robeson',100),('willard','Willard',110),('chandlee','Chandlee',120),
                          ('library','Pattee',130),('bbh','BBH',140),('davey','Davey',150),('pond','Pond',160),
                          ('steidle','Steidle',170),('katz','Lewis Katz',180)]:
    path=source/(stem+'.json')
    if series:
        assert path.exists() and (source/(stem+'.py')).exists(),stem
    groups=json.loads(path.read_text(encoding='utf8'))
    assert groups,stem
    for block,parts in groups.items():
        if series:assert series<=int(block.split()[0])<series+10,(stem,block)
        for label,(verts,faces) in parts.items():
            assert len(label.split(' ',1)[0])==6,(stem,label)
            assert verts and faces and all(len(v)==3 and all(map(isfinite,v)) for v in verts),(stem,label)
            assert all(len(set(f))==len(f)==3 and min(f)>=0 and max(f)<len(verts) for f in faces),(stem,label)
    # The original linked master predates these two standalone studies.
    if stem not in ('steidle','katz'):
        buildings[title]=groups
    print(title,len(groups),'sections',sum(len(f) for p in groups.values() for v,f in p.values()),'triangles.')
assert {'45','46','47','48'}<={k[:2] for k in buildings['Old Botany']}
foyer=json.loads((source/'foyer.json').read_bytes())
assert foyer['meshes'] and all((source/'Fresco'/(name+'.jpg')).is_file()
    for name in ('east','north','west','portraits','damask','chintz'))
face_count=0
for group,material,points,uv,indices in foyer['meshes']:
    assert points and len(points)%3==0 and all(map(isfinite,points)),group
    assert len(uv)==len(points)//3*2 and all(map(isfinite,uv)),group
    assert indices and len(indices)%3==0 and min(indices)>=0 and max(indices)<len(points)//3,group
    face_count+=len(indices)//3
print('Old Main interior and tower studies',len(foyer['meshes']),'meshes',face_count,'triangles.')
if bpy is not None:
    campus=bpy.context.scene
    assert len(buildings)==14
    assert 'Pattee' in campus.camera.name
    assert campus.render.resolution_x*9==campus.render.resolution_y*16
    axis=campus.objects['Old Botany    •    Mall axis']
    assert max(abs(a-b) for a,b in zip(axis.location,(65.4233475,-117.5519775,.3270807222)))<.0001
    assert abs(axis.rotation_euler.z-.7745)<.0001
    for sign,text in [('Old Botany title','Old Botany Building'),('Old Botany plaque','Department of Asian Studies')]:
        item=campus.objects[sign]
        assert item.data.body==text and item.parent==axis
    for title,groups in buildings.items():
        heading=title+'    •    Mall axis'
        assert any(o.type=='CAMERA' and o.parent and o.parent.name==heading for o in campus.objects),title
        for block,parts in groups.items():
            c=bpy.data.collections[title+'   /   '+block]
            assert len(c.objects)==len(parts),(title,block)
            for ob in c.objects:
                assert ob.name in campus.objects and ob.parent.name==heading
                key=ob.data.materials[0].name.split('  /  ',1)[1]
                assert len(ob.data.polygons)==len(parts[key][1]),(title,block,key)
                assert len(ob.data.vertices)==len(parts[key][0]),(title,block,key)
                if key.endswith((' BotBrick',' Shingle')):assert ob.data.uv_layers.get('Metres')
        print('Verified',title,'geometry and camera.')
    assert 'Court   /   Apron' in campus.objects
    assert not any(im.source=='FILE' and not im.packed_file for im in bpy.data.images)
    assert bpy.data.collections['Old Main approaches'].objects
    print('Saved scene has',1+len(buildings),'buildings, packed terrain and cameras.')
    study = bpy.data.scenes['Old Main   |   Natural daylight']
    assert study.camera and study.world
    assert study.view_layers[0].material_override is None
    assert any(o.type == 'LIGHT' and o.data.type == 'SUN' for o in study.objects)
    materials = set()
    for section, parts in payload.items():
        for name, (pts, faces) in parts.items():
            ob = study.objects[section + '   ' + name]
            assert ob.parent.name.startswith('Old Main')
            assert len(ob.data.polygons) == len(faces), name
            assert len(ob.data.vertices) == len(pts), name
            assert len(ob.data.materials) > 0, name
            materials.update(ob.data.materials[f.material_index].name
                             for f in ob.data.polygons)
    for key,(vertices,faces) in court.items():
        item=study.objects['Court   /   '+key]
        assert len(item.data.polygons)==len(faces) and len(item.data.vertices)==len(vertices),key
        assert item.parent.name.startswith('Old Main') and item.data.materials[0],key
    assert len(materials) >= 5
    print('Verified saved model with', len(materials), 'surface finishes.')
