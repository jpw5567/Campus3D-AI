"""Two individually editable files, common world axes. Run inside Blender.
No campus, photos, LiDAR tiles or other buildings are linked dependencies.
"""
import bpy,sys,json,math
from mathutils import Vector
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
import steidle,katz
def lin(h):
 return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1.,)
def build(module,filename):
 name=module.__name__
 module.make()
 geo=json.loads((here/(name+'.json')).read_bytes())
 bpy.ops.wm.read_factory_settings(use_empty=True)
 scene=bpy.context.scene
 scene.unit_settings.system='METRIC';scene.unit_settings.length_unit='METERS'
 scene.world=bpy.data.worlds.new('Open sky');scene.world.color=(.46,.557,.69)
 scene.render.engine='CYCLES';scene.cycles.samples=12
 scene.render.resolution_x=1440;scene.render.resolution_y=900
 scene.render.resolution_percentage=100
 mats={}
 def material(tag):
  if tag in mats:return mats[tag]
  color,role=tag.split()[:2]
  if role=='BotBrick':color='974a39'
  m=bpy.data.materials.new(role+'  '+tag[:6]);m.diffuse_color=lin(color);m.use_nodes=True
  m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=m.diffuse_color
  bs=m.node_tree.nodes['Principled BSDF']
  bs.inputs['Roughness'].default_value={'Glass':.16,'Iron':.32,'Trim':.42}.get(role,.77)
  bs.inputs['Metallic'].default_value={'Glass':.38,'Iron':.65}.get(role,.01)
  if role=='BotBrick':
   n=m.node_tree.nodes;l=m.node_tree.links.new
   tex=n.new('ShaderNodeTexBrick');tex.location=(-470,320)
   tex.offset=.5;tex.offset_frequency=2
   for k,v in [('Color1','ae5944'),('Color2','753828'),('Mortar','b8987d')]:tex.inputs[k].default_value=lin(v)
   for k,v in [('Scale',1),('Brick Width',.202),('Row Height',.073),('Mortar Size',.0045),('Mortar Smooth',.037)]:tex.inputs[k].default_value=v
   # Use the same local distance along each façade as in the game.
   uv=n.new('ShaderNodeUVMap');uv.location=(-740,320);l(uv.outputs[0],tex.inputs['Vector']);l(tex.outputs['Color'],bs.inputs['Base Color'])
  mats[tag]=m;return m
 def collection(name):
  coll=bpy.data.collections.new(name);scene.collection.children.link(coll);return coll
 controls=collection('00 • Placement, views and lighting')
 anchor=bpy.data.objects.new(filename+' • campus datum',None);controls.objects.link(anchor)
 anchor.location=(module.X,-module.Z,0);anchor.rotation_euler[2]=-module.A
 anchor['vertical_reference']='Y=0 in game and Z=0 in Blender equal NAVD88 1168.12 US survey feet'
 anchor['OPP_ID']=1147 if name=='steidle' else 781
 anchor['Scope']='Exterior only, approximated from 2025 laser heights, OPP and public views'
 anchor.empty_display_size=.5
 def parent(o,c):
  c.objects.link(o);o.parent=anchor
 for group,materials in geo.items():
  coll=collection(group)
  for tag,(pts,tris) in materials.items():
   mesh=bpy.data.meshes.new(group[:3]+' '+tag)
   mesh.from_pydata([(u,-v,h) for u,v,h in pts],[],[(i,k,j) for i,j,k in tris]);mesh.update()
   mesh.materials.append(material(tag))
   if tag.endswith('BotBrick'):
    layer=mesh.uv_layers.new(name='Courses in metres')
    for poly in mesh.polygons:
     k=int(abs(poly.normal.x)>abs(poly.normal.y))
     for li in poly.loop_indices:
      p=mesh.vertices[mesh.loops[li].vertex_index].co
      layer.data[li].uv=(p[k],p[2])
   o=bpy.data.objects.new(group[:3]+' • '+tag[7:]+' / '+tag[:6],mesh);parent(o,coll)
   o['game_tag']=tag;o['source']=name+'.py'
 signs=collection('90 • Editable lettering')
 for i,t in enumerate(module.TEXTS):
  u,v,h,w,d,s=t[:6];dark=t[6] if len(t)>6 else False;a=t[7] if len(t)>7 else 0
  font=bpy.data.curves.new('Type '+str(i),'FONT')
  font.body=s;font.align_x='CENTER';font.align_y='CENTER';font.size=d;font.extrude=.0012
  font.materials.append(material('4d4136 Trim' if dark else 'fff9df Trim'))
  o=bpy.data.objects.new(s,font);parent(o,signs);o.location=(u,-v,h);o.rotation_euler=(math.pi/2,0,-a)
  bpy.context.view_layer.update()
  if o.dimensions.x>w:o.scale.x=w/o.dimensions.x
 for i,(key,label,u,v,h,x,y,z,fov) in enumerate(module.SHOTS):
  eye=h if h else (3.65 if i==1 else 5.04 if i==2 else 1.06)
  cam=bpy.data.cameras.new(key);cam.lens=36/(3.2*math.tan(math.radians(fov)/2));cam.clip_end=800
  o=bpy.data.objects.new('View '+str(i+1)+' • '+label,cam);parent(o,controls)
  o.location=(u,-v,eye);o.rotation_euler=(Vector((x,-y,z))-o.location).to_track_quat('-Z','Y').to_euler()
  if not i:scene.camera=o
 sun=bpy.data.lights.new('Sun','SUN');sun.energy=3.1;sun.angle=.12;sun.color=(1,.91,.806)
 lamp=bpy.data.objects.new('Afternoon',sun);parent(lamp,controls);lamp.location=(11,16,40)
 lamp.rotation_euler=Vector((-.65,-.82 if name=='steidle' else 1,-1)).to_track_quat('-Z','Y').to_euler()
 bpy.context.view_layer.update()
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    v=area.spaces.active;v.overlay.show_overlays=False;v.shading.color_type='MATERIAL';v.shading.show_cavity=True
    v.clip_end=4200;v.region_3d.view_location=(module.X,-module.Z,10)
    v.region_3d.view_rotation=scene.camera.matrix_world.to_quaternion();v.region_3d.view_distance=76 if name=='steidle' else 122
 bpy.context.preferences.filepaths.save_version=0
 outfile=here.parent/(filename+'.blend')
 bpy.ops.wm.save_as_mainfile(filepath=str(outfile),compress=True)
 bpy.ops.wm.open_mainfile(filepath=str(outfile),load_ui=False,use_scripts=False)
 count=sum(len(o.data.polygons) for o in bpy.context.scene.objects if o.type=='MESH')
 assert count==sum(len(t)for p in geo.values()for v,t in p.values())
 assert len(bpy.data.cameras)==9 and not bpy.data.libraries
 print(filename,count,'faces in reopened file',flush=True)
for m,n in [(steidle,'Steidle'),(katz,'Lewis-Katz')]:build(m,n)
