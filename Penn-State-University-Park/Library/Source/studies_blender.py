"""Generate the three editable library/residence studies with Blender 4.5.

blender -b --factory-startup --python-exit-code 1 -P studies_blender.py
Optional arguments after -- : --source PATH --output PATH --only east garden cafe
Default input is the directory of this file. Default output is its parent.
Each saved scene is reopened and checked. No external textures are required.
"""
import sys
sys.dont_write_bytecode=True
import argparse
import importlib
from math import sin, cos, pi, tau, tan, radians
from pathlib import Path
import bpy
from mathutils import Vector

FILES={'east':'EastHalls','garden':'NittanyGarden','cafe':'PaternoCafe'}
FOV={'eastDouble':72,'eastBed':70,'eastDesk':69,'eastDoor':70,'garden':69,'paterno':65}
TYPES={'@':'Timber','^':'Metal','~':'Cloth','+':'Carpet','&':'Tile','!':'Lit','%':'Glass'}


def point(x,z,y):
    return Vector((x,-z,y))


def rgb(col):
    def channel(u):
        return u/12.92 if u<=.04045 else ((u+.055)/1.055)**2.4
    return tuple(channel(k/255) for k in bytes.fromhex(col[-6:]))+(1.,)


def material(col):
    c=rgb(col)
    kind=col[0]
    m=bpy.data.materials.new(TYPES.get(kind,'Finish')+' '+col[-6:])
    m.use_nodes=True
    m.diffuse_color=(*c[:3],.26 if kind=='%' else 1.)
    nt=m.node_tree
    shader=nt.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value=c
    shader.inputs['Roughness'].default_value={'^':.25,'~':.86,'+':.94,'%':.095,'@':.49}.get(kind,.58)
    if kind=='^': shader.inputs['Metallic'].default_value=.69
    if kind=='%':
        shader.inputs['Alpha'].default_value=.26
        m.surface_render_method='BLENDED'
    if kind=='!':
        shader.inputs['Emission Color'].default_value=c
        shader.inputs['Emission Strength'].default_value=1.6 if c[2]>c[0] else 3.
    if kind in '@~+':
        noise=nt.nodes.new('ShaderNodeTexNoise')
        noise.location=(-520,100)
        noise.inputs['Scale'].default_value=18 if kind=='@' else 85
        noise.inputs['Detail'].default_value=2.
        coord=nt.nodes.new('ShaderNodeTexCoord')
        coord.location=(-1020,100)
        mapping=nt.nodes.new('ShaderNodeVectorMath')
        mapping.location=(-766,100)
        mapping.operation='MULTIPLY'
        mapping.inputs[1].default_value=(.29,.52,7.) if kind=='@' else (1.,1.,1.)
        nt.links.new(coord.outputs['Generated'],mapping.inputs[0])
        nt.links.new(mapping.outputs[0],noise.inputs['Vector'])
        gradient=nt.nodes.new('ShaderNodeValToRGB')
        gradient.location=(-234,175)
        for stop,f in zip(gradient.color_ramp.elements,(.70,1.21)):
            stop.color=(*[min(1,v*f) for v in c[:3]],1)
        nt.links.new(noise.outputs['Fac'],gradient.inputs[0])
        nt.links.new(gradient.outputs['Color'],shader.inputs['Base Color'])
    return m


def primitive(n,mat):
    # Local origin at centre. Unit cube or radius 1, length 1 cylinder.
    if not n:
        ring=[(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]
    else:
        ring=[(sin(tau*i/n),-cos(tau*i/n)) for i in range(n)]
    m=len(ring)
    v=[(x,y,z) for z in (-.5,.5) for x,y in ring]
    f=[tuple(reversed(range(m))),tuple(range(m,2*m))]
    f.extend((i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m))
    mesh=bpy.data.meshes.new(('Block' if not n else 'Round %02d'%n)+' · '+mat.name)
    mesh.from_pydata(v,[],f)
    mesh.materials.append(mat)
    if n>=12:
        for poly in list(mesh.polygons)[2:]:poly.use_smooth=True
    mesh.update()
    return mesh


def export(key,g,path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version=0
    sc=bpy.context.scene
    sc.name=g['name']
    sc.unit_settings.system='METRIC'
    sc.render.engine='CYCLES'
    sc.cycles.samples=20
    sc.cycles.use_denoising=True
    sc.render.resolution_x=1536
    sc.render.resolution_y=1024
    sc.render.resolution_percentage=100
    sc.world=bpy.data.worlds.new('Day')
    sc.world.color=(.25,.28,.31)
    sc['Source']='study_'+key+'.py'
    sc['Axes']='Room(x,z,y) → Blender(x,-z,y) in metres'
    sc['Purpose']='Visual interpretation for exploration. Furniture placements and finishes are approximate.'
    collections={}
    meshes={}
    mats={}
    def place(group,name,data,loc):
        if group not in collections:
            c=bpy.data.collections.new(group)
            sc.collection.children.link(c)
            collections[group]=c
        obj=bpy.data.objects.new(name,data)
        obj.location=loc
        collections[group].objects.link(obj)
        return obj
    def mat(col):
        if col not in mats:mats[col]=material(col)
        return mats[col]
    def instance(group,name,loc,scale,col,n=0):
        tag=(n,col)
        if tag not in meshes:meshes[tag]=primitive(n,mat(col))
        obj=place(group,name,meshes[tag],loc)
        obj.scale=scale
        return obj
    def zone(x,z):
        if key=='east':
            if z>1.24:return 'Wardrobes and entry'
            if abs(x)<.82:return 'Window and appliances'
            return ('West' if x<0 else 'East')+(' bed' if z<0 else ' desk')
        if key=='cafe':
            if x<-5.85 and 1.29<height<3:return 'Mural'
            if z<-6.3 and x>2.8:return 'Retail'
            if x>1.12 and z< -5.20:return 'Pastry and chilled drinks'
            if x>1.1 and 4.91<z<5.6:return 'Counter stools'
            if x>1.1:return 'Coffee bar'
            if x<-3.1:return 'Tables and banquette'
            return 'Columns and queue'
        if z<5.26:return 'Bedroom A' if x<3.56 else 'Bedroom B'
        if z<9.35 and x>=3.65:return 'Vanity and bath'
        if z<8.8:return 'Hall and storage'
        if x<=3.65:return 'Living area'
        return 'Kitchen and dining'
    def group(x,z,y,c):
        if c[0]=='!':return '04  Light fixtures and windows'
        if y>={'east':2.045,'garden':2.29,'cafe':2.89}[key]:return '03  Ceiling'
        return '10  '+zone(x,z)
    for i,(x,z,height,w,d,h,col,*a) in enumerate(g['boxes']):
        cat=group(x,z,height,col)
        if height<=.017:cat='01  Flooring'
        elif h>=1.87 and max(w,d)>.8 and min(w,d)<.2:cat='02  Walls and openings'
        ob=instance(cat,'Box %04d · '%i+cat[4:],point(x,z,height),(w,d,h),col)
        if a:ob.rotation_euler.z=a[0]
    for i,(x,z,height,u,v,k,r,col,n) in enumerate(g['rods']):
        p=point(x,z,height)
        q=point(u,v,k)
        axis=q-p
        cat=group(x,z,height,col)
        ob=instance(cat,'Rod %04d · '%i+cat[4:],(p+q)*.5,(r,r,axis.length),col,n)
        ob.rotation_mode='QUATERNION'
        ob.rotation_quaternion=Vector((0,0,1)).rotation_difference(axis.normalized())

    letters=[]
    for i,(x,z,y,w,h,text,fg,bg,a) in enumerate(g['signs']):
        loc=point(x,z,y)
        normal=Vector((sin(a),-cos(a),0))
        wave=text=='~waves~'
        label='Mural' if wave else text
        panel=instance('20  Sign panels',label+' · surface',loc,(w,.0012,h),'dfc680' if wave else bg)
        panel.rotation_euler.z=a
        if wave:
            # Same original abstract waves as public.js, saved as editable paths.
            for j in range(30):
                curve=bpy.data.curves.new('Swell %02d'%j,'CURVE')
                curve.dimensions='3D'
                curve.bevel_depth=.013
                curve.bevel_resolution=0
                s=curve.splines.new('POLY')
                s.points.add(191)
                for k,p in enumerate(s.points):
                    u=k*8
                    v=66+j*4.45+26*sin(.015*u+.098*j)+11*cos(.037*u-.11*j)+19*sin(.008*u)
                    p.co=(.003+.00022*j,w*(u/1536-.5),max(-h*.49,h*.5-w*v/1536),1)
                curve.materials.append(mat(['264d50','896936','5f7964','ebcd83','387172'][j//5%5]))
                place('10  Mural','Wave %02d'%j,curve,loc)
            ob=instance('10  Mural','Sun',loc+Vector((.002,w*(440/1536-.5),h*.5-w*62/1536)),(.314,.314,.002),'a84121',36)
            ob.rotation_euler.y=pi/2
            continue
        data=bpy.data.curves.new(text,'FONT')
        data.body=text
        data.align_x='CENTER'
        data.align_y='CENTER'
        data.size=h*.80
        data.materials.append(mat(fg))
        ob=place('21  Editable lettering',text,data,loc+normal*.0011)
        ob.rotation_euler=(pi/2,0,a)
        letters.append((ob,w))
    bpy.context.view_layer.update()
    for ob,w in letters:
        width=max(t[0] for t in ob.bound_box)-min(t[0] for t in ob.bound_box)
        if width>0:ob.scale.x=min(1,w*.94/width)

    def light(name,loc,direction,energy,size,tone):
        data=bpy.data.lights.new(name,'AREA')
        data.energy=energy
        data.size=size
        data.color=tone
        ob=place('30  Lighting',name,data,loc)
        ob.rotation_euler=Vector(direction).to_track_quat('-Z','Y').to_euler()
    lights={'east':[(0,.16,2.057,91)],
            'garden':[(1.69,3.36,2.25,114),(5.42,2.97,2.25,138),(3.08,7,2.27,64),
                      (5.99,7.48,2.27,76),(1.9,10.44,2.27,100),(5.31,11.1,2.27,108)],
            'cafe':[(x,z,2.87,186) for x in (-4.06,.2,4.21) for z in (-9.2,-4.7,.1,5.3)]}
    for x,z,y,power in lights[key]:
        light('Ceiling',point(x,z,y),(0,0,-1),power,2.75 if key=='cafe' else 1.34,(1.,.89,.76))
    for x,z,y,power in g.get('daylights',[]):
        direction=(0,1 if z>5 else -1,-.25)
        light('Window',point(x,z,y),direction,185*power,1.03,(.76,.87,1.))

    for i,(view,(x,z,yaw,pitch,level)) in enumerate(g['views'].items()):
        cam=bpy.data.cameras.new(view)
        cam.sensor_fit='VERTICAL'
        fov=g.get('lenses',{}).get(view,FOV.get(view,68))
        cam.lens=cam.sensor_height/(2*tan(radians(fov)*.5))
        cam.clip_start=.014
        cam.display_size=.12
        loc=point(x,z,level+1.576)
        ob=place('31  Game viewpoints',g['labels'][view]+' · '+view,cam,loc)
        ob.rotation_euler=point(cos(yaw)*cos(pitch),sin(yaw)*cos(pitch),sin(pitch)).to_track_quat('-Z','Y').to_euler()
        if i==0:sc.camera=ob
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type!='VIEW_3D':continue
            space=area.spaces.active
            space.clip_start=.008
            space.shading.color_type='MATERIAL'
            space.shading.show_cavity=True
            space.overlay.show_overlays=False
            space.region_3d.view_perspective='CAMERA'
            space.region_3d.view_camera_zoom=5
    guide=bpy.data.texts.new('How to edit')
    guide.write(sc.name+'\n\nUnits are metres. The camera at file open corresponds to the first game view. '
                'Choose a camera in Game viewpoints and press Ctrl+Numpad 0 to change views. '
                'Each block and rod has its own transform. Like primitives share mesh data by shape and finish. '
                'Before changing individual vertices use Object > Relations > Make Single User > Object & Data. '
                'To change the browser version, edit study_'+key+'.py and regenerate. Blender edits stay in this file.')
    bpy.context.view_layer.update()
    num=len(sc.objects)
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,check_existing=False)
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    check=bpy.context.scene
    assert len(check.objects)==num and check.camera and check.camera.data.name==next(iter(g['views']))
    assert sum(ob.type=='CAMERA' for ob in check.objects)==len(g['views'])
    assert sum(ob.name.startswith(('Box ','Rod ')) for ob in check.objects)==len(g['boxes'])+len(g['rods'])
    assert all(ob.active_material for ob in check.objects if ob.type in ('MESH','FONT','CURVE'))
    print('REOPENED',path.name,num,'objects,',len(bpy.data.meshes),'meshes,',len(mats),'materials,',len(g['views']),'cameras',flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--output',type=Path)
    p.add_argument('--only',choices=list(FILES),nargs='+',default=list(FILES))
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    src=args.source.resolve()
    output=(args.output or src.parent).resolve()
    output.mkdir(parents=True,exist_ok=True)
    sys.path.insert(0,str(src))
    for key in args.only:
        g=importlib.import_module('study_'+key).make()
        export(key,g,output/(FILES[key]+'.blend'))


if __name__=='__main__':main()
