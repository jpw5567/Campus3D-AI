"""Run Blender in background with -P check.py -- PATH_TO_BLENDER_FOLDER."""
import bpy,sys,json,math
from pathlib import Path
root=Path(sys.argv[sys.argv.index('--')+1]).resolve() if '--' in sys.argv else Path(__file__).resolve().parent
data=json.loads((root/'manifest.json').read_text(encoding='utf8'))
items=data['buildings']
def check(c,expected):
    ob=list(c.all_objects)
    assert len(ob)==expected['objects'],c.name
    assert sum(o.type=='MESH' for o in ob)==expected['meshes'],c.name
    assert sum(len(o.data.polygons) for o in ob if o.type=='MESH')==expected['polygons'],c.name
    assert sum(o.type=='CAMERA' for o in ob)==expected['cameras'],c.name
    assert any(o.name==expected['camera'] for o in ob),c.name
    assert all(math.isfinite(n) for o in ob for row in o.matrix_world for n in row)
def open_scene(f):
    bpy.ops.wm.open_mainfile(filepath=str(f),load_ui=False,use_scripts=False)
    scene=bpy.context.scene
    assert scene.camera and scene.world,f.name
    assert not any(o.is_missing for o in bpy.data.objects),f.name
    assert all(i.packed_file for i in bpy.data.images if i.source=='FILE'),f.name
    return scene
for slug,expected in items.items():
    s=open_scene(root/'Buildings'/(slug+'.blend'))
    assert not bpy.data.libraries
    assert s.camera.name==expected['camera']
    check(s.collection.children[expected['collection']],expected)
    print('OK',slug,flush=True)
for name in ['Landmarks','University-Park']:
    f=root/(name+'.blend')
    if name=='University-Park' and not f.is_file():
        print('Optional site file absent, checking the landmark assembly only.')
        continue
    s=open_scene(f)
    assert len(bpy.data.libraries)==len(items)
    for slug,expected in items.items():
        c=s.collection.children[expected['collection']]
        assert c.library.filepath.replace(chr(92),'/')=='//Buildings/'+slug+'.blend',(slug,c.library.filepath)
        assert not c.library.is_missing
        check(c,expected)
    polygons=sum(len(o.data.polygons) for o in s.objects if o.type=='MESH')
    if name=='University-Park':
        assert polygons==data['campus']['faces'] and len(s.objects)==data['campus']['objects']
    else:
        assert polygons==sum(m['polygons'] for m in items.values())
    print('Verified',name,len(s.objects),'objects,',polygons,'polygons,',len(bpy.data.libraries),'links',flush=True)
