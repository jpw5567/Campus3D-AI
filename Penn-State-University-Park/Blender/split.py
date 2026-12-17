"""Export an existing full Library Walk scene to a NEW folder. Blender 4.5.
blender -b --factory-startup --disable-autoexec Campus.blend --python-exit-code 1 -P split.py -- NEW_FOLDER
"""
from pathlib import Path
import bpy,sys,json
from mathutils import Vector
import math
names={1:'Old-Main',3:'Schwab-Auditorium',4:'Carnegie',5:'Old-Botany',
       6:'Sparks',7:'Burrowes',8:'McAllister',9:'Henderson',10:'HUB-Robeson',
       11:'Willard',12:'Chandlee',13:'Pattee-Paterno',14:'Biobehavioral-Health',15:'Davey',16:'Pond'}
source=Path(bpy.data.filepath)
out=Path(sys.argv[sys.argv.index('--')+1]).resolve()
if not source.is_file() or any(bpy.data.libraries):raise RuntimeError('Open the self-contained original scene')
if out.exists() and any(out.iterdir()):raise FileExistsError('Choose an empty folder')
folder=out/'Buildings'
folder.mkdir(parents=True,exist_ok=True)
def info(col):
    ob=list(col.all_objects)
    return dict(collection=col.name,objects=len(ob),meshes=sum(o.type=='MESH' for o in ob),
                polygons=sum(len(o.data.polygons) for o in ob if o.type=='MESH'),
                cameras=sum(o.type=='CAMERA' for o in ob))
def current():
    return next(s for s in bpy.data.scenes if s.name.startswith('University Park'))
main=current()
original=dict(objects=len(main.objects),faces=sum(len(o.data.polygons) for o in main.objects if o.type=='MESH'))
sun=next(o for o in main.objects if o.name=='Warm daylight')
sunname=sun.name
world=main.world.name
keys={}
for i,name in names.items():
    coll=next(c for c in main.collection.children if c.name.startswith('%02d  '%i))
    keys[name]=info(coll)
    assert all(not o.parent or o.parent in coll.all_objects[:] for o in coll.all_objects)
assert len(keys)==15
del coll,main,sun
def empty():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    sc.render.resolution_x,sc.render.resolution_y=1440,900
    sc.render.resolution_percentage=100
    sc.render.engine='CYCLES'
    sc.cycles.samples=16
    sc.cycles.use_denoising=True
    sc.render.filepath='//Preview.png'
    return sc

def orient(sc,cam,center,distance):
    sc.camera=cam
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type!='VIEW_3D':continue
            v=area.spaces.active
            v.clip_start=.04
            v.clip_end=9000
            v.overlay.show_floor=False
            v.overlay.show_axis_x=False
            v.overlay.show_axis_y=False
            v.overlay.show_extras=False
            v.overlay.show_relationship_lines=False
            v.shading.type='SOLID'
            v.shading.light='STUDIO'
            v.shading.color_type='MATERIAL'
            v.shading.show_cavity=True
            v.shading.cavity_type='WORLD'
            rv=v.region_3d
            rv.view_perspective='PERSP'
            rv.view_location=center
            rv.view_rotation=cam.matrix_world.to_quaternion() if cam else Vector((.47,.72,-.55)).to_track_quat('-Z','Y')
            rv.view_distance=distance

def save(file):
    bpy.context.preferences.filepaths.save_version=0
    bpy.ops.wm.save_as_mainfile(filepath=str(file),compress=True,relative_remap=False)
    print(file.name,file.stat().st_size,flush=True)

# Each scene keeps its campus coordinates. Only its named collection is linked back.
for name,rec in keys.items():
    sc=empty()
    sc.name=name.replace('-',' ')
    with bpy.data.libraries.load(str(source),link=False) as (src,dst):
        dst.collections=[rec['collection']]
        dst.worlds=[world]
        if name!='Old-Main':dst.objects=[sunname]
    c=dst.collections[0]
    sc.collection.children.link(c)
    sc.world=dst.worlds[0]
    if name!='Old-Main':sc.collection.objects.link(dst.objects[0])
    bpy.context.view_layer.update()
    assert info(c)==rec,(info(c),rec)
    cams=[o for o in c.all_objects if o.type=='CAMERA']
    wanted={'Old-Main':'Front','Schwab-Auditorium':'Mall facade','Carnegie':'Carnegie steps','Old-Botany':'Old Botany'}.get(name)
    camera=next((o for o in cams if wanted and o.name.endswith(wanted)),cams[0])
    pts=[o.matrix_world@Vector(p) for o in c.all_objects if o.type=='MESH' for p in o.bound_box]
    lo,hi=[Vector([f(p[i] for p in pts) for i in range(3)]) for f in [min,max]]
    rec['camera']=camera.name
    orient(sc,camera,(lo+hi)/2,max(25,(hi-lo).length*.92))
    save(folder/(name+'.blend'))
    if (folder/(name+'.blend')).stat().st_size>=25*1024*1024:print('LARGE',name)
    del sc,c,cams,camera,dst

def link(sc):
    for name,rec in keys.items():
        file=folder/(name+'.blend')
        with bpy.data.libraries.load(str(file),link=True,relative=True) as (src,dst):
            dst.collections=[rec['collection']]
        c=dst.collections[0]
        assert c is not None
        sc.collection.children.link(c)
        assert c.library.filepath.startswith('//'),c.library.filepath
    bpy.context.view_layer.update()
    return next(o for o in sc.objects if o.type=='CAMERA' and o.name==keys['Pattee-Paterno']['camera'] and o.library)

sc=empty()
sc.name='University Park • 15 landmarks'
with bpy.data.libraries.load(str(source),link=False) as (src,dst):
    dst.worlds=[world]
    dst.objects=[sunname]
sc.world=dst.worlds[0]
sc.collection.objects.link(dst.objects[0])
# Blender needs a real destination before it can create portable relative links.
save(out/'Landmarks.blend')
cam=link(sc)
orient(sc,None,Vector((130,-100,12)),480)
sc.camera=cam
save(out/'Landmarks.blend')
del sc,cam
bpy.ops.wm.open_mainfile(filepath=str(source),load_ui=False,use_scripts=False)
sc=current()
bpy.context.window.scene=sc
# Drop the original landmark collection users before loading the linked replacements.
for other in list(bpy.data.scenes):
    if other!=sc:bpy.data.scenes.remove(other)
for rec in keys.values():
    c=sc.collection.children[rec['collection']]
    sc.collection.children.unlink(c)
sc.camera=None
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=False,do_recursive=True)
save(out/'University-Park.blend')
cam=link(sc)
sc.camera=cam
orient(sc,cam,cam.parent.matrix_world@Vector((0,-4.8,10.4)) if cam.parent else Vector((-76,8,12)),80)
assert len(sc.objects)==original['objects'],(len(sc.objects),original)
save(out/'University-Park.blend')
(out/'manifest.json').write_text(json.dumps({'campus':original,'buildings':keys},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
