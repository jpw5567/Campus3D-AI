"""Create an editable Penn State University Park scene in Blender 4.5.
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P to_blender.py -- EXPORT_DIRECTORY
The directory must contain the output of export.cjs. Images are packed.
"""
import bpy,sys,json,math
from pathlib import Path
from array import array
from mathutils import Vector
src=Path(sys.argv[sys.argv.index('--')+1]).resolve()
out=src/'PennState.blend'
if out.exists(): raise FileExistsError(out)
meta=json.loads((src/'scene.json').read_text(encoding='utf8'))
if meta['format']!=1: raise ValueError('Unknown mesh format')
info={v['kind']:v for v in meta['materials']}
if not meta['objects'] or not meta['views']:raise ValueError('Empty campus')
if sum(a[2] for a in meta['chunks'])!=(src/'geometry.bin').stat().st_size:
 raise ValueError('Incomplete geometry')
bpy.ops.wm.read_factory_settings(use_empty=True)
scene=bpy.context.scene
scene.render.engine='CYCLES'
scene.cycles.samples=12
scene.cycles.use_denoising=True
scene.render.resolution_x=1280
scene.render.resolution_y=760
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.world=bpy.data.worlds.new('Summer haze')
scene.world.use_nodes=True
bg=scene.world.node_tree.nodes.get('Background')
bg.inputs[0].default_value=(.617,.792,1,1)
bg.inputs[1].default_value=.76
materials={};groups={}
def collection(label):
 if label not in groups:
  c=bpy.data.collections.new(label);scene.collection.children.link(c);groups[label]=c
 return groups[label]
def material(key):
 if key in materials:return materials[key]
 m=bpy.data.materials.new(key)
 m.use_nodes=True
 m.use_backface_culling=False
 tree=m.node_tree
 bs=tree.nodes['Principled BSDF']
 def add(kind,x,y):
  node=tree.nodes.new(kind);node.location=(x,y);return node
 links=tree.links.new
 col=add('ShaderNodeVertexColor',-748,85);col.layer_name='Pigment'
 result=col.outputs[0]
 settings=info[key]
 alpha=None
 if settings.get('file'):
  file=src/Path(settings['file']).name
  tex=add('ShaderNodeTexImage',-772,-161)
  tex.image=bpy.data.images.load(str(file),check_existing=True)
  tex.image.pack()
  tex.extension='REPEAT'
  mix=add('ShaderNodeMixRGB',-357,48);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=1
  links(tex.outputs[0],mix.inputs[1]);links(result,mix.inputs[2]);result=mix.outputs[0]
  if settings['cutoff']>0:
   test=add('ShaderNodeMath',-311,-246);test.operation='GREATER_THAN'
   test.inputs[1].default_value=settings['cutoff']
   links(tex.outputs['Alpha'],test.inputs[0]);alpha=test.outputs[0]
 links(result,bs.inputs['Base Color'])
 bs.inputs['Roughness'].default_value=.28 if key in ('glass','blueglass') else .76
 if alpha is not None:links(alpha,bs.inputs['Alpha'])
 else:bs.inputs['Alpha'].default_value=settings['opacity']
 if max(settings['emission'])>0:
  bs.inputs['Emission Color'].default_value=(*settings['emission'],1.0)
  bs.inputs['Emission Strength'].default_value=settings['strength']
 materials[key]=m
 return m

def read(f,t,n):
 data=array(t)
 if data.itemsize!=4: raise RuntimeError('Expected 32-bit binary arrays')
 data.fromfile(f,n)
 if sys.byteorder!='little':data.byteswap()
 return data

def build(f,obj):
 label=obj['label'];tag=obj['kind'];n=obj['vertices']
 p=read(f,'f',n*3);c=read(f,'f',n*3);uv=read(f,'f',n*2);indices=read(f,'I',obj['indices'])
 # Preserve handedness. East is Blender X, north is Y, height is Z.
 verts=[];ib=[];lookup={}
 for x,y,z in zip(p[::3],p[1::3],p[2::3]):
  co=(x,-z,y)
  if co not in lookup:lookup[co]=len(verts);verts.append(co)
  ib.append(lookup[co])
 faces=[];loops=[]
 for i in range(0,len(indices),3):
  tri=indices[i:i+3];a,b,d=[ib[v]for v in tri]
  if a==b or b==d or a==d:continue
  faces.append((a,b,d));loops.extend(tri)
 if not faces:return
 # Per-object origins at local bounds centres make moving pieces practical.
 lower=[min(v[i]for v in verts)for i in range(3)]
 upper=[max(v[i]for v in verts)for i in range(3)]
 x,y,z=[(a+b)*.5 for a,b in zip(lower,upper)]
 verts=[(u-x,v-y,w-z) for u,v,w in verts]
 geo=bpy.data.meshes.new(label+' · '+tag)
 geo.from_pydata(verts,[],faces);geo.update()
 pigment=geo.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='CORNER')
 channels=[t for k in loops for t in (c[k*3],c[k*3+1],c[k*3+2],1.0)]
 pigment.data.foreach_set('color',channels)
 layer=geo.uv_layers.new(name='UVMap')
 layer.data.foreach_set('uv',[t for k in loops for t in (uv[2*k],uv[2*k+1])])
 geo.materials.append(material(tag))
 ob=bpy.data.objects.new(label+' · '+tag,geo)
 ob.location=(x,y,z)
 collection(label).objects.link(ob)
 return ob
with (src/'geometry.bin').open('rb') as f:
 for j,record in enumerate(meta['objects']):
  build(f,record)
  if (j+1)%500==0:print('Imported',j+1,'meshes',flush=True)
 if f.read(1):raise ValueError('Unused geometry data')

def focus(o,target):
 o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()

for j,record in enumerate(meta['views']):
 name=record['name']
 lens=bpy.data.cameras.new(name)
 lens.sensor_fit='VERTICAL'
 lens.angle_y=math.radians(record['fov'])
 lens.clip_start=.065
 lens.clip_end=6000
 view=bpy.data.objects.new(name,lens)
 collection('00 • Campus viewpoints').objects.link(view)
 x,y,z=record['position']
 dx,dy,dz=record['direction']
 view.location=(x,-z,y)
 focus(view,(x+dx,-z-dz,y+dy))
 if j==0:scene.camera=view
light=bpy.data.lights.new('Warm daylight','SUN')
light.energy=3.12;light.angle=math.radians(5);light.color=(1,.898,.755)
sun=bpy.data.objects.new('Warm daylight',light)
collection('00 • Campus viewpoints').objects.link(sun)
sun.location=(85,-103,160);focus(sun,(0,0,0))
for screen in bpy.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   v=area.spaces.active
   v.shading.type='SOLID';v.shading.color_type='VERTEX'
   v.clip_end=6500;v.overlay.show_overlays=False
   v.region_3d.view_perspective='CAMERA'
scene.unit_settings.system='METRIC'
scene['Map attribution']='Penn State Office of Physical Plant and Arboretum, PASDA, © OpenStreetMap contributors (ODbL), USGS 3DEP.'
scene['Coordinates']='Metres. East +X, north +Y, Z above 356 m. Origin 40.798 N, 77.865 W.'
scene['About']='RetroCart • University Park. Original browser world geometry, UVs and face-corner Pigment. Press F12 to see packed textures. The browser game is maintained separately in Source.'
if any(im.source=='FILE' and not im.packed_file for im in bpy.data.images):
 raise RuntimeError('Unpacked scene texture')
bpy.context.preferences.filepaths.save_version=0
print('COLLECTIONS',len(groups),'MESHES',len(bpy.data.meshes),'CAMERAS',len(bpy.data.cameras),'IMAGES',len(bpy.data.images))
bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True)
