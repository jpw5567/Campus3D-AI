"""Editable natural-light Old Main. Run kit.py first if the model has changed.
Standalone blend  /  blender -b --factory-startup -P scene.py -- save
With survey trees /  blender -b --factory-startup -P scene.py -- save trees
Camera renders   /  blender -b --factory-startup -P scene.py -- Front Handles
Optional campus  /  blender -b --factory-startup --disable-autoexec PennState.blend -P scene.py -- map
Campus views     /  append Botany, Mall, Sparks, Burrowes or McAllister after map
"""
import bpy,json,sys,math
from pathlib import Path
from mathutils import Vector
base=Path(__file__).resolve().parent
out=base.parent if base.name=='Source' else base
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
sys.path.insert(0,str(base))
import finishes
onmap='map' in args
if onmap:
    campus=bpy.context.scene
    assert bpy.data.collections.get('Old Main') and len(campus.objects)>200
    for ob in list(bpy.data.collections['Old Main'].objects):
        if ob.type!='MESH' or not ob.name.startswith('Old Main ·'):continue
        # Original campus export batches together the building, bronze
        # armillary, historic bell and both flagpoles by material. Preserve
        # the neighbouring lawn exhibits at their original coordinates.
        import bmesh
        mesh=bmesh.new();mesh.from_mesh(ob.data)
        def in_building(v):
            x,y,z=ob.matrix_world @ v.co
            return not any((x-u)**2+(y+w)**2<r*r for u,w,r in (
                (153.73,231.73,3),(233.36,243.64,12),(255.46,221.97,12)))
        bmesh.ops.delete(mesh,geom=[v for v in mesh.verts if in_building(v)],context='VERTS')
        if len(mesh.faces):
            mesh.to_mesh(ob.data);ob.data.update()
            ob.name=ob.name.replace('Old Main ·','Lawn exhibits ·')
            print(ob.name,len(mesh.faces))
        else:bpy.data.objects.remove(ob,do_unlink=True)
        mesh.free()
    for ob in list(campus.objects):
        if ob.type=='LIGHT':ob.hide_render=True
    assert bpy.data.collections.get('Old Main approaches'), 'Start from the new Walk.html export (see README)'
    assert not bpy.data.collections.get('Schwab Auditorium (Charles M)')
    assert not bpy.data.collections.get('Carnegie Building'), 'Use the new campus export to remove the placeholder'
    campus.name='University Park   |   Library Walk'
    # Pigment colours for Solid preview, with fully packed maps for F12.
    for ob in campus.objects:
        if ob.type!='MESH' or not ob.data.materials:continue
        tag=ob.data.materials[0].name
        # Flat pavement overlays sit above the DEM for depth precision. Keep them
        # receiving shadows without casting false stripes across the grass.
        if tag in ('grass','mallBrick','mallPaver','concrete','mulchBed','asphalt') and any(c.name=='Pavement' for c in ob.users_collection):
            ob.visible_shadow=False
        if tag in ('bough','sprig'):
            ob.hide_viewport=True # alpha cutouts render correctly at F12
        attr=ob.data.color_attributes.get('Pigment')
        if attr and len(attr.data)>0 and ob.data.materials[0].get('preview') is None:
            m=ob.data.materials[0]
            first=tuple(attr.data[0].color)
            colours={'mallBrick':'ba7460','mallPaver':'cfc5b5','mulchBed':'554030','asphalt':'686e73','grass':'73904d','concrete':'cbbfab'}
            m.diffuse_color=finishes.rgb(colours[tag]) if tag in colours else first
            m['preview']=True
else:bpy.ops.wm.read_factory_settings(use_empty=True)
detail=bpy.data.scenes.new('Old Main') if onmap else bpy.context.scene
detail.name='Old Main   |   Natural daylight'
model=bpy.data.collections.new('01   OLD MAIN    /    Architecture')
detail.collection.children.link(model)
if onmap:campus.collection.children.link(model)
def attach(name,data,col=model,par=None):
    obj=bpy.data.objects.new(name,data);col.objects.link(obj)
    if par:obj.parent=par
    return obj
root=attach('Old Main    •    common axis',None)
root.location=(179.96,-166.44,.3270807222);root.rotation_euler.z=.7745
root['Units']='Metres. The entrance faces local -Y. Centre is X = 0.'
root['Materials']='Procedural surfaces and analytic sky. F12 renders the current camera.'
paints={}
def obj(name,v,f,col,mat=None):
    data=bpy.data.meshes.new(name)
    data.from_pydata(v,[],f)
    if data.validate(verbose=False):print('corrected',name)
    data.update()
    o=attach(name,data,col,root)
    if mat:o.data.materials.append(mat)
    return o
groups=json.loads((base/'geometry.json').read_text(encoding='utf8'))
for style,caption in [('A','West wing'),('B','East wing'),('C','Entrance • forged details'),('D','Armillary • terrace')]:
    col=bpy.data.collections.new(style+'    /    '+caption)
    model.children.link(col)
    count=0
    for name,(v,f) in groups[style].items():
        if style in 'AB':assert all((x<=0 if style=='A' else x>=0) for x,y,z in v)
        o=obj(style+'   '+name,[(x,-y,z) for x,y,z in v],[(c,b,a) for a,b,c in f],col)
        finishes.coat(o.data,name,v,f,paints)
        if 'smooth' in name.lower():
            for face in o.data.polygons:face.use_smooth=True
        count+=len(o.data.polygons)
    print(style,caption,count,flush=True)
studio=bpy.data.collections.new('02   LAWN    /    Presentation landscape')
detail.collection.children.link(studio)
# A continuous grade at every path boundary. The standalone backdrop is
# intentionally schematic. The campus map has its own terrain and routes.
grass=finishes.make_material('Lawn')
court=json.loads((base/'court.json').read_text(encoding='utf8'))
def tint(name,hexcode):
    m=bpy.data.materials.new(name)
    m.diffuse_color=finishes.rgb(hexcode)
    return m
palette={'Lawn':grass,'Approach':paints['Pavement'],'Apron':paints['Tread'],
  'Dividers':tint('Exposed aggregate','887967'),'Joints':tint('Saw cuts','908375'),
  'Sweep steps':paints['Tread'],'Nosing':paints['Column'],'Riser':paints['Ashlar'],
  'Bed wall':paints['Ashlar'],'Coping':paints['Tread'],'Coping seam':tint('Cap joints','8b806f'),
  'Mulch':tint('Mulch','57402f'),'Edging':paints['Column'],'Guard':tint('Pale enamel','eae5d9')}
for k,co in dict(Sage='668248',Shade='39572e',Heather='b094d5',Violet='775ca7',Cream='fdf8e4',Bin='272329').items():
    palette[k]=tint(k,co)
for key,(v,f) in court.items():
    item=obj('Court   /   '+key,[(x,-y,z) for x,y,z in v],[(c,b,a) for a,b,c in f],studio,palette[key])
    if onmap:model.objects.link(item)
# Continue the studio lawn from each sampled boundary vertex. The game uses its own DEM.
border={}
for key in ['Lawn','Apron','Approach']:
    for x,y,z in court[key][0]:
        if min(abs(abs(x)-24),abs(y-29.8),abs(y-53))<.0001:border[x,y]=max(border.get((x,y),-100),z)
from math import atan2
contour=sorted(border,key=lambda a:atan2(a[1]-41.4,a[0]))
v=[];f=[]
for x,y in contour:
    z=border[x,y]
    v.extend([(x,-y,z),(x*1.6,-41.4-(y-41.4)*1.6,z-.055),(x*40,-41.4-(y-41.4)*40,z-4.)])
for i in range(0,len(v),3):
    j=(i+3)%len(v)
    for k in range(2):f.append((i+k,j+k,j+k+1,i+k+1))
obj('Lawn backdrop',v,f,studio,grass)
if 'trees' in args:
    import grove
    grove.plant(detail,root)
world=finishes.daylight()
def orient(o,pos,tgt):
    o.location=pos
    o.rotation_euler=(Vector(tgt)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
light=bpy.data.lights.new('Late morning   /   key','SUN');light.energy=3.46;light.angle=.038;light.color=(1.,.906,.781)
sun=attach('Sun   /   morning',light,model,root);orient(sun,(-.767,-.83,1.08),(0,0,0))
def camera(key,pos,tgt,lens):
    d=bpy.data.cameras.new('Old Main   /   '+key);d.lens=lens;d.clip_end=6200;d.clip_start=.07
    o=attach('Study   /   '+key,d,model,root);orient(o,pos,tgt)
    return o
cams={key:camera(key,pos,(0,-y,z),l) for key,pos,y,z,l in [
    ('Front',(0,-106,8.3),12,18.7,36),
    ('Steps',(0,-57,5.55),19,9.29,37),
    ('Doors',(0,-20.55,3.98),16,4.415,15.8),
    ('Tower',(0,-45,27.76),7.46,26.55,69),
    ('Roof',(0,-101,62),3,18.5,35),
    ('Court',(7.33,-55.81,3.72),42,2.9,22),
    ('Capital',(0,-29.3,12.88),21.03,14.17,35),
    ('Rear',(0,116,14),-7,19.74,41)]}
cams['Handles']=camera('Handles',(.359,-16.407,3.63),(0,-15.862,3.565),37)
cams['Armillary']=camera('Armillary',(1.16,-49.94,2.16),(-.376,-45.969,2.078),37.8)
cams['Turtle']=camera('Turtle',(.223,-47.07,1.546),(-.438,-46.015,1.303),46)
cams['Terrace']=camera('Terrace',(-1.34,-51.49,1.70),(-.376,-45.969,1.399),35)
cams['North']=camera('North',(0,29,3.9),(0,21.5,5.25),18)
cams['West']=camera('West',(-44.46,-7.22,2.6),(-36,-7.22,4.6),19)
cams['East']=camera('East',(45.8,-7.02,1.5),(36,-7.02,4),17)
for k in ['Handles','Armillary','Turtle']:
    cams[k].data.dof.use_dof=True
    cams[k].data.dof.focus_distance={'Handles':.656,'Armillary':4.15,'Turtle':1.273}[k]
    cams[k].data.dof.aperture_fstop={'Handles':13.,'Armillary':2.4,'Turtle':7.1}[k]
def config(sc):
    sc.camera=cams['Front'];sc.world=world
    sc.render.engine='CYCLES'
    sc.cycles.samples=6 if 'draft' not in args else 2
    sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=2;sc.cycles.use_denoising=True
    sc.render.resolution_percentage=100 if 'draft' not in args else 54
    sc.render.resolution_x=1600;sc.render.resolution_y=1000
    sc.render.image_settings.file_format='PNG'
    sc.render.image_settings.color_mode='RGB';sc.render.film_transparent=False
    sc.view_settings.view_transform='AgX'
    sc.view_settings.look='AgX - Medium High Contrast'
    sc.view_settings.exposure=-.21
    sc.render.threads_mode='FIXED';sc.render.threads=7
    sc.unit_settings.system='METRIC'
    sc.render.filepath='//Front.png'
config(detail)
campus_cams={}
if onmap:
    import schwab_blender
    config(campus)
    campus.render.resolution_y=900
    campus.render.pixel_aspect_x=campus.render.pixel_aspect_y=1.
    campus_cams['Halls']=schwab_blender.install(campus,base,orient)
    campus_cams['Mall']=schwab_blender.install(campus,base,orient,car=True)
    campus_cams['Botany']=schwab_blender.install(campus,base,orient,bot=True)
    for slug,(title,code,first) in schwab_blender.EXTRAS.items():
        if (base/(slug+'.json')).is_file() and (base/(slug+'.py')).is_file():
            campus_cams[title]=schwab_blender.install(campus,base,orient,extra=slug)
    campus.camera=campus_cams['Campus']=campus_cams['Pattee']
    campus.render.filepath='//Pattee.png'
    # Preserve the serif titles when the project moves to a different host.
    bpy.ops.file.pack_all()
if onmap or 'save' in args:
    bpy.context.window.scene=campus if onmap else detail
    bpy.context.view_layer.update()
    for ob in bpy.context.selected_objects:ob.select_set(False)
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                v=a.spaces.active;v.clip_end=7000;v.clip_start=.06
                v.overlay.show_overlays=False
                v.shading.type='SOLID';v.shading.color_type='MATERIAL'
                v.shading.show_cavity=True;v.shading.cavity_type='WORLD';v.shading.show_shadows=True
                rv=v.region_3d
                active=campus.camera if onmap else cams['Front']
                rv.view_location=active.parent.matrix_world @ Vector((0,-4.8,10.4) if onmap else (0,-12,18.7))
                rv.view_rotation=active.matrix_world.to_quaternion();rv.view_distance=20.27 if onmap else 94
                rv.view_perspective='CAMERA';rv.view_camera_zoom=10
    for sc in ([campus,detail] if onmap else [detail]):
        sc.render.resolution_percentage=100;sc.cycles.samples=16
    bpy.context.preferences.filepaths.save_version=0
    name='LibraryWalk.blend' if onmap else 'OldMainWindows.blend'
    bpy.ops.wm.save_as_mainfile(filepath=str(out/name),compress=True)
    config(detail)
for k in args:
    if k not in cams and k not in campus_cams:continue
    sc=campus if k in campus_cams else detail
    sc.camera=campus_cams[k] if k in campus_cams else cams[k]
    if k in campus_cams:
        sc.cycles.samples=2 if 'draft' in args else 5
        sc.render.resolution_percentage=54 if 'draft' in args else 85
    if k in ['Handles','Armillary','Turtle','Doors'] and 'draft' not in args:sc.cycles.samples=8
    sc.render.filepath=str(out/(k+('_test' if 'draft' in args else '')+'.png'))
    bpy.ops.render.render(write_still=True,scene=sc.name)
