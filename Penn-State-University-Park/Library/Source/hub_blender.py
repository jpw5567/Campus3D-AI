"""Export the HUB from the campus generator, using Blender 4.5 or later.

blender -b --factory-startup --python-exit-code 1 -P hub_blender.py -- --source hub-model.json --output HubBlender

Keep HUB_Assembly.blend and all HUB_*.blend files together.
The assembly links just the geometry collections in the adjacent files. Edit
these parts separately, then reopen the assembly. Manual edits do not update
the game. Use a fresh output folder if you need to keep existing Blender edits.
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



def setup(name):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version=0
    sc=bpy.context.scene
    sc.name='HUB · '+name
    sc.unit_settings.system='METRIC'
    sc.render.engine='CYCLES'
    sc.cycles.samples=16
    sc.cycles.use_denoising=True
    sc.render.resolution_x=1536
    sc.render.resolution_y=982
    sc.render.resolution_percentage=100
    sc.world=bpy.data.worlds.new('Diffuse daylight')
    sc.world.color=(.36,.42,.50)
    sc['Axes']='Room (x, z, y) to Blender (x, -z, y) in metres'
    sc['Origin']='Centre of the lowest stair nosing at floor height'
    sc['Purpose']='HUB public-space study. Scaled reconstruction with estimated widths, heights and finishes.'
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
        cam.display_size=.24
        ob=place(cameras,key,cam,point(x,z,level+1.576))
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
    for i,(x,z,h,energy,diam) in enumerate([(-4,-6,8.9,1130,6.5),(3,2,10.7,1980,8),(-2,10,10.6,1450,7),(-9,-9,7.8,720,5)]):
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
                space.shading.color_type='MATERIAL'
                space.shading.show_cavity=True
                space.overlay.show_overlays=False
                space.region_3d.view_perspective='CAMERA'
                space.region_3d.view_camera_zoom=4
    doc=bpy.data.texts.new('Editing the HUB')
    doc.write('All parts share one metric origin, the first stair nosing. The assembly links the geometry '
              'collection of each adjacent part. Open a single part to edit its geometry. Like blocks and rods '
              'share mesh data. Make single user copies to edit individual mesh vertices. Keep this set of files together. '
              'Browser lighting and Blender shading differ. Editing a Blender file leaves the game unchanged. '
              'Use a fresh output folder when regenerating the exports to preserve your edits.')

def get_material(mats,col):
    col=str(col)
    if len(col)<6 or not re.fullmatch('[A-Fa-f0-9]{6}',col[-6:]):
        raise ValueError('Unrecognized colour '+col)
    if col not in mats:mats[col]=material(col)
    return mats[col]

def make_part(g,k,start,end,folder,signs):
    sc=setup(k)
    root=collection(sc.collection,'HUB · '+k)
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
    for i in range(start[2],end[2]):
        vertices,c=g['faces'][i]
        pts=[]
        for v in vertices:
            w=point(*v)
            if not any((w-u).length<1e-7 for u in pts):pts.append(w)
        if len(pts)<3:
            skipped.append('face '+str(i))
            continue
        pivot=sum(pts,Vector())/len(pts)
        data=bpy.data.meshes.new(f'{k} · Panel {i:04}')
        # Same triangle diagonal as the WebGL surface, including warped roof pieces.
        data.from_pydata([v-pivot for v in pts],[],[(0,j,j+1)for j in range(1,len(pts)-1)])
        data.materials.append(get_material(mats,c))
        data.update()
        place(group('Surfaces'),f'{k} · F{i:05}',data,pivot)
    lettering=[]
    for i,(x,z,y,w,h,text,fg,bg,angle) in enumerate(signs):
        loc=point(x,z,y)
        panel=item(k+' · Sign '+str(i),loc,(w,.002,h),bg)
        panel.rotation_euler.z=angle
        if not text:continue
        data=bpy.data.curves.new(k+' · '+text[:22],'FONT')
        data.body=text
        data.align_x=data.align_y='CENTER'
        data.size=h*.76
        data.materials.append(get_material(mats,fg))
        ob=place(group('Lettering'),k+' · '+text[:30],data,loc+Vector((sin(angle),-cos(angle),0))*.002)
        ob.rotation_euler=(pi/2,0,angle)
        lettering.append((ob,w))
    bpy.context.view_layer.update()
    for ob,w in lettering:
        size=max(a[0]for a in ob.bound_box)-min(a[0]for a in ob.bound_box)
        if size>0:ob.scale.x=min(1,w*.93/size)
    objects=list(root.all_objects)
    assert len(objects)==sum(b-a for a,b in zip(start,end))-len(skipped)+len(signs)+len(lettering)
    coords=[ob.matrix_world@Vector(v) for ob in objects for v in ob.bound_box]
    bounds=tuple(Vector([func(v[i] for v in coords)for i in range(3)])for func in (min,max)) if coords else None
    rig(sc,g,bounds)
    safe=re.sub('[^A-Za-z0-9_-]+','_',k).strip('_') or 'Part'
    path=folder/f'HUB_{safe}.blend'
    title=root.name
    count=len(objects)
    if skipped:print(k,'skipped degenerate geometry',skipped[:12])
    check(path,count,0)
    return path,title,count

def check(path,count,linked):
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
    print('REOPENED',path.name,len(geo),'editable components,',len(bpy.data.libraries),'local links,',path.stat().st_size,'bytes',flush=True)

def trim(g):
    """Clip the roof beam centre lines and triangle surfaces to the outer ring.

    This atrium is star shaped around (0, 0). Fan triangles avoid treating its
    reentrant edges as global cutting planes. Every roof primitive keeps its
    original world coordinates, even where only part of the surface survives.
    """
    if not g.get('shell',{}).get('outer') or 'Roof' not in g.get('parts',{}):return
    ring=g['shell']['outer']
    def S(p,q,r):return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    def mix(a,b,t):return [u+(v-u)*t for u,v in zip(a,b)]
    def edges(p):return list(zip(p,p[1:]+p[:1]))
    origin=(0.,0.)
    fan=[[origin,b,a]for a,b in edges(ring)]
    if all(S(*t)<0 for t in fan):fan=[t[::-1]for t in fan]
    if not all(S(*t)>0 for t in fan):raise ValueError('HUB outline no longer star shaped about the origin')
    def inside(p):
        return any(all(S(u,v,p)>=-1e-8 for u,v in edges(t))for t in fan)
    def crossings(a,b):
        for u,v in edges(ring):
            m,n=S(u,v,a),S(u,v,b)
            s,t=S(a,b,u),S(a,b,v)
            if s*t<=1e-12 and m*n<0:yield m/(m-n)
    def rods(rod):
        a,b=rod[:3],rod[3:6]
        cuts=sorted({0.,1.,*crossings(a,b)})
        for i,j in zip(cuts,cuts[1:]):
            if j-i>1e-7 and inside(mix(a,b,(i+j)/2)):
                yield mix(a,b,i)+mix(a,b,j)+rod[6:]
    def clip(poly,u,v):
        result=[]
        for a,b in edges(poly):
            m,n=S(u,v,a),S(u,v,b)
            if m>=0:result.append(a)
            if m*n<0:result.append(mix(a,b,m/(m-n)))
        return result
    def faces(face):
        poly,colour=face
        if all(inside(p)for p in poly)and not any(any(crossings(a,b))for a,b in edges(poly)):
            yield face
            return
        for i in range(1,len(poly)-1):
            tri=[poly[0],poly[i],poly[i+1]]
            for wedge in fan:
                result=tri
                for u,v in edges(wedge):
                    result=clip(result,u,v)
                    if len(result)<3:break
                if len(result)>=3 and abs(sum(S(origin,p,q) for p,q in edges(result)))>1e-8:
                    yield [result,colour]
    names=list(g['parts'])
    start=names.index('Roof')
    for i,op,k in ((1,rods,'rods'),(2,faces,'faces')):
        a=g['parts'][names[start-1]][i] if start else 0
        b=g['parts']['Roof'][i]
        arr=[f for item in g[k][a:b] for f in op(item)]
        for row in arr:
            for p in (row[0] if k=='faces' else (row[:3],row[3:6])):
                assert inside(p),p
        print('Trimmed roof',k,b-a,'→',len(arr),flush=True)
        g[k][a:b]=arr
        for name in names[start:]:g['parts'][name][i]+=len(arr)-(b-a)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--source',type=Path,default=Path(__file__).resolve().parent/'hub-model.json')
    p.add_argument('--output',type=Path,default=Path(__file__).resolve().parent/'files')
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    g=json.loads(args.source.read_text(encoding='utf-8-sig'))
    trim(g)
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
    for i,(k,start,end) in enumerate(plan):
        parts.append(make_part(g,k,start,end,out,g.get('signs',[]) if i==len(plan)-1 else []))
    sc=setup('Assembly')
    rig(sc,g)
    bpy.ops.wm.save_as_mainfile(filepath=str(out/'HUB_Assembly.blend'),compress=True,check_existing=False)
    for file,title,count in parts:
        with bpy.data.libraries.load(str(file),link=True,relative=True) as (can,imports):
            assert title in can.collections
            imports.collections=[title]
        root=imports.collections[0]
        sc.collection.children.link(root)
    check(out/'HUB_Assembly.blend',sum(n for _,_,n in parts),len(parts))

if __name__=='__main__':main()
