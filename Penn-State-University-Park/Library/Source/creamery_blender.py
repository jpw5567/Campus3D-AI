"""Export the Berkey Creamery from a room JSON file or a local Python generator.

Blender 4.5 LTS
blender -b --factory-startup --python-exit-code 1 -P creamery_blender.py -- --source creamery-model.json --output files

Keep Creamery_Assembly.blend next to all associated Creamery_*.blend files.
To rebuild from Python, pass the trusted generator --source creamery_shell.py
and, if interiors.py resides elsewhere, --modules /path/to/Library/Source.
Use a fresh output directory to preserve edits to the Blender scenes.
"""
import sys
sys.dont_write_bytecode=True
import argparse, json, re
from pathlib import Path
from math import sin, cos, pi, tau, radians, tan, isfinite
import bpy
from mathutils import Vector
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
    if kind in '*:?;':
        # Object scale and wall orientation vary. Project shared world
        # coordinates onto X/Z or Y/Z at the material, in real metres.
        geo=nt.nodes.new('ShaderNodeNewGeometry')
        geo.location=(-1170,320)
        def calc(mode,x,y):
            n=nt.nodes.new('ShaderNodeMath')
            n.operation=mode
            nt.links.new(x,n.inputs[0])
            if isinstance(y,(float,int)):n.inputs[1].default_value=y
            else:nt.links.new(y,n.inputs[1])
            return n.outputs[0]
        sep=nt.nodes.new('ShaderNodeSeparateXYZ')
        nt.links.new(geo.outputs['Position'],sep.inputs[0])
        n=nt.nodes.new('ShaderNodeSeparateXYZ')
        nt.links.new(geo.outputs['Normal'],n.inputs[0])
        vector=nt.nodes.new('ShaderNodeCombineXYZ')
        if kind in '*:':
            U=calc('ADD',calc('MULTIPLY',sep.outputs[0],n.outputs[1]),calc('MULTIPLY',sep.outputs[1],n.outputs[0]))
            V=sep.outputs[2]
        else:
            U,V=sep.outputs[0],sep.outputs[1]
        nt.links.new(U,vector.inputs[0])
        nt.links.new(V,vector.inputs[1])
        brick=nt.nodes.new('ShaderNodeTexBrick')
        brick.location=(-440,290)
        brick.offset=0 if kind==';' else .5
        brick.offset_frequency=2
        brick.inputs['Scale'].default_value=1.
        w,h={'*':(.217,.078),':':(.465,.226),'?':(.224,.112),';':(1.54,1.53)}[kind]
        brick.inputs['Brick Width'].default_value=w
        brick.inputs['Row Height'].default_value=h
        brick.inputs['Mortar Size'].default_value=.0039
        brick.inputs['Color1'].default_value=c
        brick.inputs['Color2'].default_value=tuple(b*.768 for b in c[:3])+(1.,)
        brick.inputs['Mortar'].default_value=rgb('bf9b82' if kind=='*' else '8b8170')
        nt.links.new(vector.outputs[0],brick.inputs['Vector'])
        nt.links.new(brick.outputs['Color'],shader.inputs['Base Color'])
        bump=nt.nodes.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value=.293
        bump.inputs['Distance'].default_value=.005
        bump.invert=True
        nt.links.new(brick.outputs['Fac'],bump.inputs['Height'])
        nt.links.new(bump.outputs['Normal'],shader.inputs['Normal'])
    if kind in '@~+$':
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



def setup(name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version=0
    sc=bpy.context.scene
    sc.name='Creamery · '+name
    sc.unit_settings.system='METRIC'
    sc.render.engine='CYCLES'
    sc.cycles.samples=16
    sc.cycles.use_denoising=True
    sc.render.resolution_x=1536
    sc.render.resolution_y=982
    sc.render.resolution_percentage=100
    sc.render.filepath='//renders/'
    sc.world=bpy.data.worlds.new('Diffuse daylight')
    sc.world.color=(.36,.42,.50)
    sc['Axes']='Room (x, z, y) to Blender (x, -z, y) in metres'
    sc['Origin']='Centre of the public entrance sill. Room +z points into the store.'
    sc['Purpose']='Berkey Creamery salesroom study. Scaled reconstruction with estimated widths, heights and finishes.'
    return sc

def collection(parent,name):
    c=bpy.data.collections.new(name)
    parent.children.link(c)
    return c

def place(col,name,data,loc):
    ob=bpy.data.objects.new(name,data)
    ob.location=loc
    col.objects.link(ob)
    return ob

def rig(sc,g,overview=None):
    cameras=collection(sc.collection,'Viewpoints')
    lights=collection(sc.collection,'Daylight')
    for key,v in g.get('views',{}).items():
        x,z,yaw,pitch,level=v[:5]
        cam=bpy.data.cameras.new(key)
        cam.sensor_fit='VERTICAL'
        cam.lens=cam.sensor_height/(2*tan(radians(g.get('lenses',{}).get(key,68))*.5))
        cam.clip_start=.017
        cam.clip_end=820.
        if key in ("creamFlagsOut","creamFlagsFront"):level+=3.322
        if key=="creamBrewers":level+=.042
        if key=="creamReturn":level-=.32
        if x< -58:level+=g.get("walkGround",{}).get(key,0)
        cam.display_size=.24
        if 'grade' in g and z<0:
            U,V,H=g['grade']
            i=sum(u<=x for u in U)-1
            j=max(0,sum(v<=z for v in V)-1)
            if 0<=i<len(U)-1:
                u=(x-U[i])/(U[i+1]-U[i])
                v=max(0,(z-V[j])/(V[j+1]-V[j]))
                level+=((1-v)*((1-u)*H[j][i]+u*H[j][i+1])+v*((1-u)*H[j+1][i]+u*H[j+1][i+1]))
        ob=place(cameras,key,cam,point(x,z,level+1.61))
        ob.rotation_euler=point(cos(yaw)*cos(pitch),sin(yaw)*cos(pitch),sin(pitch)).to_track_quat('-Z','Y').to_euler()
        if sc.camera is None:sc.camera=ob
    if overview is not None or sc.camera is None:
        cam=bpy.data.cameras.new('Overall view')
        cam.type='ORTHO'
        lo,hi=overview or (Vector((-20,-20,0)),Vector((20,20,12)))
        centre=(lo+hi)*.5
        vec=Vector((.74,-1.55,1.14)).normalized()
        span=max(2.,(hi-lo).length)
        ob=place(cameras,'Overall view',cam,centre+vec*(span*1.4))
        ob.rotation_euler=(-vec).to_track_quat('-Z','Y').to_euler()
        cam.ortho_scale=span*1.32
        cam.clip_end=1000.
        sc.camera=ob
    lights_local=g.get('softboxes')
    if not lights_local:
        x0,x1,z0,z1=g['bounds']
        fixtures=[b for b in g['boxes'] if str(b[6]).startswith('!') and 2.65<b[2]<4.45]
        ceiling=min((b[2] for b in fixtures),default=3.2)
        lights_local=[(x0+(x1-x0)*i,z0+(z1-z0)*j,ceiling-.15,175,3.4)
                      for i in (.2,.5,.8) for j in (.21,.53,.81)]
    for i,(x,z,h,energy,diam) in enumerate(lights_local):
        light=bpy.data.lights.new('Soft light %d'%i,'AREA')
        light.energy=energy
        light.size=diam
        light.color=(1.,.93,.84)
        place(lights,light.name,light,point(x,z,h))
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active
                space.clip_start=.01
                space.clip_end=1250.
                space.shading.color_type='MATERIAL'
                space.shading.show_cavity=True
                space.overlay.show_overlays=False
                space.region_3d.view_perspective='CAMERA'
                space.region_3d.view_camera_zoom=4
    doc=bpy.data.texts.new('Editing the Creamery')
    doc.write('One unit equals one metre. The origin is at the public entrance sill. '
              'Open a linked part to edit it, save it, then reopen the assembly. '
              'Text remains editable in the Lettering collection. '
              'Like blocks and rods share mesh data. Make single user copies before editing individual vertices. '
              'Browser lighting and Blender shading differ. Blender edits leave the web scene unchanged. '
              'Keep the whole folder together and preserve your edits when regenerating these files.')

def get_material(mats,col):
    col=str(col)
    if len(col)<6 or not re.fullmatch('[A-Fa-f0-9]{6}',col[-6:]):
        raise ValueError('Unrecognized colour '+col)
    if col not in mats:mats[col]=material(col)
    return mats[col]

def add_roundels(g,coll):
    """The game badge is a replaceable packed texture. Use one shared disc."""
    if not g.get('brewSeals'):return 0
    f=Path(__file__).resolve().with_name('public-seal.png')
    tex=bpy.data.images.load(str(f))
    assert tuple(tex.size)==(334,236)
    tex.pack()
    tex.filepath='//public-seal.png'
    surface=bpy.data.materials.new('Creamery · game graphic')
    surface.use_nodes=True
    surface.diffuse_color=(.12,.16,.28,1)
    surface['Source']='Campus3D-AI original game graphic'
    nt=surface.node_tree
    png=nt.nodes.new('ShaderNodeTexImage');png.image=tex;png.location=(-400,220)
    principled=nt.nodes['Principled BSDF']
    nt.links.new(png.outputs['Color'],principled.inputs['Base Color'])
    principled.inputs['Roughness'].default_value=.46
    n=48
    p=[(0,0,0)]+[(cos(tau*j/n),0,sin(tau*j/n)) for j in range(n)]
    mesh=bpy.data.meshes.new('Packaging seal · shared UV')
    mesh.from_pydata(p,[],[(0,j+1,1+(j+1)%n) for j in range(n)])
    mesh.materials.append(surface)
    uv=mesh.uv_layers.new(name='Seal')
    for loop in mesh.loops:
        x,_,z=p[loop.vertex_index]
        uv.data[loop.index].uv=(.5+x*117/334,.5+z*117/236)
    mesh.update()
    for j,(x,z,y,r) in enumerate(g['brewSeals']):
        ob=place(coll,'Brewer seal %02d'%(j+1),mesh,point(x,z,y))
        ob.scale=(r,1,r)
    return len(g['brewSeals'])



def make_part(g,k,start,end,folder,signs):
    sc=setup(k)
    root=collection(sc.collection,'Creamery · '+k)
    caches,mats,groups={},{},{}
    def group(label):
        if label not in groups:groups[label]=collection(root,k+' · '+label)
        return groups[label]
    def item(name,loc,scale,col,n=0):
        ck=(col,n)
        if ck not in caches:caches[ck]=primitive(n,get_material(mats,col))
        obj=place(group('Rods' if n else 'Blocks'),name,caches[ck],loc)
        obj.scale=scale
        return obj
    for i in range(start[0],end[0]):
        x,z,y,w,d,h,c,*rotation=g['boxes'][i]
        ob=item(f'{k} · B{i:05}',point(x,z,y),(w,d,h),c)
        if rotation:ob.rotation_euler.z=rotation[0]
    skipped=[]
    for i in range(start[1],end[1]):
        x,z,y,x1,z1,y1,r,c,*sides=g['rods'][i]
        p,q=point(x,z,y),point(x1,z1,y1)
        axis=q-p
        if axis.length<.00001:
            skipped.append('rod '+str(i))
            continue
        ob=item(f'{k} · R{i:05}',(p+q)*.5,(r,r,axis.length),c,max(3,int(sides[0] if sides else 10)))
        ob.rotation_mode='QUATERNION'
        ob.rotation_quaternion=Vector((0,0,1)).rotation_difference(axis.normalized())
    # Keep each material in local, editable patches. The individual panels
    # have separate vertices so a linked selection can still isolate each one.
    layers={}
    panel_count=0
    triangle_count=0
    for i in range(start[2],end[2]):
        vertices,c=g['faces'][i]
        pts=[]
        for v in vertices:
            w=point(*v)
            if not any((w-u).length<1e-7 for u in pts):pts.append(w)
        if len(pts)<3:
            skipped.append('face '+str(i))
            continue
        mid=sum(pts,Vector())/len(pts)
        span=12 if k in ('Curtin ground','Curtin Road') else 4
        tile=(c,int(mid.x//span),int(mid.y//span))
        verts,tris=layers.setdefault(tile,([],[]))
        n=len(verts)
        verts.extend(pts)
        tris.extend((n,n+j,n+j+1) for j in range(1,len(pts)-1))
        panel_count+=1
        triangle_count+=len(pts)-2
    assert triangle_count==sum(len(row[1]) for row in layers.values())
    for (c,u,v),(verts,tris) in layers.items():
        name=f'{k} · {c} [{u},{v}]'
        pivot=sum(verts,Vector())/len(verts)
        data=bpy.data.meshes.new(name)
        data.from_pydata([v-pivot for v in verts],[],tris)
        data.materials.append(get_material(mats,c))
        data.update()
        assert len(data.polygons)==len(tris)
        place(group('Surfaces'),name,data,pivot)
    seals=add_roundels(g,group('Coffee graphics')) if signs else 0
    lettering=[]
    for i,(x,z,y,w,h,text,fg,bg,angle) in enumerate(signs):
        # Rotation is about the vertical axis. The sign face in the browser
        # has +Z normal, mapping to -Y in Blender when the angle is zero.
        origin=point(x,z,y)
        normal=Vector((sin(angle),-cos(angle),0))
        panel=item(f'{k} · Board {i:03}',origin,(w,.001,h),bg)
        slope=0.309702945 if text=='HOT LIQUID' else 0.
        panel.rotation_euler=(slope,0,angle)
        if slope:normal=normal*cos(slope)-Vector((0,0,sin(slope)))
        if not text:continue
        data=bpy.data.curves.new(f'Text {i:03}','FONT')
        data.body=text
        data.align_x=data.align_y='CENTER'
        data.size=1.
        data.extrude=.00012
        data.resolution_u=6
        data.materials.append(get_material(mats,fg))
        ob=place(group('Lettering'),f'{k} · {i:03} · '+text[:24],data,origin+normal*.0017)
        ob.rotation_euler=(pi/2+slope,0,angle)
        ob['sign_index']=i
        lettering.append((ob,w,h))
    bpy.context.view_layer.update()
    for ob,w,h in lettering:
        x0,y0=(min(v[q] for v in ob.bound_box) for q in (0,1))
        x1,y1=(max(v[q] for v in ob.bound_box) for q in (0,1))
        assert x1>x0 and y1>y0,ob.name
        sy=h*.53/(y1-y0)
        sx=min(sy,w*.93/(x1-x0))
        ob.scale=(sx,sy,1)
        # Center the actual glyph outlines, including ascenders and descenders.
        ob.location-=ob.rotation_euler.to_matrix()@Vector(((x0+x1)*sx/2,(y0+y1)*sy/2,0))
    bpy.context.view_layer.update()
    objects=list(root.all_objects)
    assert len(objects)==sum(b-a for a,b in zip(start,end))-len(skipped)+len(signs)+len(lettering)-panel_count+len(layers)+seals
    coords=[ob.matrix_world@Vector(v) for ob in objects for v in ob.bound_box]
    bounds=tuple(Vector([func(v[i] for v in coords)for i in range(3)])for func in (min,max)) if coords else None
    rig(sc,g,bounds)
    safe=re.sub('[^A-Za-z0-9_-]+','_',k).strip('_') or 'Part'
    path=folder/f'Creamery_{safe}.blend'
    title=root.name
    count=len(objects)
    if skipped:print(k,'skipped degenerate geometry',skipped[:12])
    check(path,count,0,signs)
    return path,title,count

def check(path,count,linked,signs):
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(path),compress=True,check_existing=False,relative_remap=False)
    bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False)
    sc=bpy.context.scene
    geo=[o for o in sc.objects if o.type in ('MESH','CURVE','FONT')]
    assert len(geo)==count,(path,len(geo),count)
    assert sc.camera and sc.camera.type=='CAMERA'
    assert len(bpy.data.libraries)==linked
    for lib in bpy.data.libraries:
        assert lib.filepath.startswith('//') and Path(bpy.path.abspath(lib.filepath)).exists(),lib.filepath
    for ob in geo:
        assert not ob.is_missing and ob.active_material and not ob.data.is_missing,ob.name
        assert all(isfinite(q)for q in (*ob.location,*ob.scale)),ob.name
    if signs and any(ob.name.startswith('Brewer seal ')for ob in geo):
        assert len([ob for ob in geo if ob.name.startswith('Brewer seal ')])==12
        assert any(img.packed_file for img in bpy.data.images if 'public-seal' in img.name)
        print('Verified 12 seals with embedded PNG')
    texts={o['sign_index']:o for o in geo if o.type=='FONT'}
    assert len(texts)==sum(bool(row[5]) for row in signs)
    for i,o in texts.items():
        x,z,y,w,h,s,fg,bg,a=signs[i]
        assert o.data.body==s and o.data.font.filepath in ('<builtin>','')
        n=Vector((sin(a),-cos(a),0))
        if s=='HOT LIQUID':
            slope=.309702945
            n=n*cos(slope)-Vector((0,0,sin(slope)))
        v=Vector((cos(a),sin(a),0))
        assert (o.matrix_world.to_quaternion()@Vector((0,0,1))).dot(n)>.99999
        assert len(o.to_mesh().polygons)>0
        o.to_mesh_clear()
        for corner in o.bound_box:
            rel=o.matrix_world@Vector(corner)-point(x,z,y)
            assert abs(rel.dot(v))<.475*w and abs(rel.z)<.41*h and .00055<rel.dot(n)<.003, (s,rel)
    print('Checked lettering',len(texts),flush=True)
    print('REOPENED',path.name,len(geo),'editable components,',len(bpy.data.libraries),'local links,',path.stat().st_size,'bytes',flush=True)

def read_model(source,modules):
    if source.suffix.lower()=='.json':
        return json.loads(source.read_text(encoding='utf-8-sig'))
    if source.suffix.lower()!='.py':raise ValueError('Expected JSON or local .py model generator.')
    # Loading an existing model generator executes trusted local Python code.
    if modules:sys.path.insert(0,str(modules.resolve()))
    sys.path.insert(0,str(source.resolve().parent))
    import runpy
    return runpy.run_path(str(source))['make']()

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,default=Path(__file__).resolve().parent/'creamery-model.json')
    p.add_argument('--modules',type=Path)
    p.add_argument('--json',type=Path,help='Also save the input data to this file')
    p.add_argument('--preview',type=Path,help='Optionally render an inspection image')
    p.add_argument('--view',help='Camera key for inspection image')
    p.add_argument('--output',type=Path,default=Path(__file__).resolve().parent/'files')
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    g=read_model(args.source,args.modules)
    # Browser-only approach bookmarks get matching Blender cameras.
    if 'grade' in g:
        for key,u,v,p,F in [('creamOutside',-.92,-9.67,.134,74),('creamThreshold',-.92,-3.13,.022,75)]:
            g['views'][key]=[u,v,1.570796327,p,0]
            g['lenses'][key]=F
    depths=args.source.with_name('view-heights.json')
    if depths.exists():g['walkGround']=json.loads(depths.read_text(encoding='utf8'))
    tile=args.source.with_name('context.json')
    if tile.exists():
        g['faces'].extend(json.loads(tile.read_text(encoding='utf8'))['faces'])
        g['parts']['Curtin ground']=[len(g[k]) for k in ('boxes','rods','faces')]
    if args.json:args.json.write_text(json.dumps(g,ensure_ascii=False,allow_nan=False),encoding='utf-8')
    g.setdefault('faces',[])
    out=args.output.resolve()
    out.mkdir(parents=True,exist_ok=True)
    counts=[len(g.get(t,[]))for t in ['boxes','rods','faces']]
    groups=g.get('parts') or {'Interior':counts}
    low=[0,0,0]
    seen=set()
    plan=[]
    for key,high in groups.items():
        high=list(high)
        if len(high)==2:high.append(0)
        assert len(high)==3 and all(lo<=hi<=n for lo,hi,n in zip(low,high,counts)),(key,low,high,counts)
        keyfile=re.sub('[^A-Za-z0-9_-]+','_',key).strip('_').lower() or 'part'
        assert keyfile not in seen and keyfile!='assembly',key
        seen.add(keyfile)
        plan.append((key,low,high))
        low=high
    assert low==counts,('Incomplete part boundaries',low,counts)
    parts=[]
    for k,start,end in plan:
        if start!=end:parts.append(make_part(g,k,start,end,out,[]))
    if g.get('signs'):
        parts.append(make_part(g,'Signage' if 'signage' not in seen else 'DisplayText',counts,counts,out,g['signs']))
    sc=setup('Assembly')
    rig(sc,g)
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'Creamery_Assembly.blend'),compress=True,check_existing=False)
    for file,title,count in parts:
        with bpy.data.libraries.load(str(file),link=True,relative=True) as (can,imports):
            assert title in can.collections
            imports.collections=[title]
        root=imports.collections[0]
        sc.collection.children.link(root)
    check(out/'Creamery_Assembly.blend',sum(n for _,_,n in parts),len(parts),g.get('signs',[]))
    if args.preview:
        sc=bpy.context.scene
        if args.view:sc.camera=sc.objects[args.view]
        sc.render.resolution_percentage=67
        sc.cycles.samples=4
        sc.cycles.max_bounces=5
        sc.render.filepath=str(args.preview.resolve())
        bpy.ops.render.render(write_still=True)

if __name__=='__main__':main()
