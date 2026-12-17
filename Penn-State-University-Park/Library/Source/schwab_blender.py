"""Editable campus sections. Native material graphs. Metres, X east, Y north."""
import bpy,math,json,importlib
from pathlib import Path
from mathutils import Vector
from finishes import rgb

EXTRAS={
    'sparks':('Sparks','SP',60),
    'burrowes':('Burrowes','BU',70),
    'mcallister':('McAllister','MC',80),
    'henderson':('Henderson','HE',90), 'hub':('HUB-Robeson','HU',100),
    'willard':('Willard','WI',110), 'chandlee':('Chandlee','CH',120),
    'library':('Pattee','PL',130), 'bbh':('BBH','BH',140),
    'davey':('Davey','DA',150), 'pond':('Pond','PO',160)
}

def install(scene,source,orient,car=False,bot=False,extra=None):
    if extra:
        title,code,first=EXTRAS[extra]
        spec=importlib.import_module(extra)
        spec.make()
        filename=extra+'.json'
        folder=f'{first//10:02}   {title.upper()}    /    Architecture'
        placement=(spec.X,-spec.Z,.3270807222)
        rotation=-spec.A
        reference=f'{extra}.py and {filename} in the shared campus frame.'
    elif bot:
        title,filename,code='Old Botany','botany.json','OB'
        folder='05   OLD BOTANY    /    Zoology'
        placement=(65.4233475,-117.5519775,.3270807222)
        rotation=.7745
        reference='OPP 909. June 1952 Zoology inventory, photographs, 2025 OPP aerial and laser profiles.'
    elif car:
        title,filename,code='Carnegie','carnegie.json','CB'
        folder='04   CARNEGIE    /    College'
        placement=(8.526932,-169.636105,.3270807222)
        rotation=.7745+math.pi/2
        reference='OPP 984. 1951 inventory, 1942 and 1952 exterior views, modern photographs and April 2025 survey.'
    else:
        title,filename,code='Schwab','schwab.json','SA'
        folder='03   SCHWAB    /    Auditorium'
        placement=(109.24,-158.23,.3270807222)
        rotation=-.793
        reference='OPP 319. Edited from 1902 drawing previews, later photos and April 2025 LiDAR.'
    led=bpy.data.collections.new(folder)
    scene.collection.children.link(led)
    def add(name,data,collection=led,parent=None):
        ob=bpy.data.objects.new(name,data)
        collection.objects.link(ob)
        if parent:ob.parent=parent
        return ob
    axis=add(title+'    •    Mall axis',None)
    axis.location=placement
    axis.rotation_euler.z=rotation
    axis['Source']=reference
    axis['Unconfirmed']='Secondary door and window details, fittings and sections of concealed masonry. Exterior study.'
    mats={}
    def finish(label):
        if label in mats:return mats[label]
        col,k=label.split(' ',1)
        if k=='BotBrick' and col.lower()=='ffffff':col='ab5643'
        m=bpy.data.materials.new(title+'  /  '+label)
        mats[label]=m;m.diffuse_color=rgb(col);m.use_nodes=True
        nodes=m.node_tree.nodes;link=m.node_tree.links.new
        bs=nodes.get('Principled BSDF')
        def node(name,x,y):
            o=nodes.new('ShaderNode'+name);o.location=(x,y)
            return o
        bs.inputs['Base Color'].default_value=rgb(col)
        bs.inputs['Roughness'].default_value=.75
        if k in ['Iron','Steel','Copper','Brass','Patina','Bronze','Zinc','Gutter']:
            bs.inputs['Metallic'].default_value=.71
            bs.inputs['Roughness'].default_value=.31
        if bot and k=='Copper' and col in {'a6503a','bd6348'}:
            # Old Botany uses a red ceramic ridge and metal gutters.
            bs.inputs['Metallic'].default_value=.0
            bs.inputs['Roughness'].default_value=.5
        if k in ['Lead','Glass','Globe','Enamel','DoorGlass']:
            bs.inputs['Roughness'].default_value=.21
        if k in ['Brick','Lead','Paving','Concrete','Quartz','Stone','PondStone','Granite','Slate',
                 'Fieldstone','BotBrick','HandBrick','Turf','Floor','Shingle']:
            coord=node('TexCoord',-1040,160)
            n=node('TexNoise',-775,-160)
            n.inputs['Scale'].default_value={'Fieldstone':14,'Turf':74,'HandBrick':43,'Floor':86}.get(
                k,104 if k in ('Paving','Granite','Concrete') else 33)
            n.inputs['Detail'].default_value=3.1
            link(coord.outputs['Object'],n.inputs[0])
            bump=node('Bump',-255,-190)
            bump.inputs['Strength'].default_value=.24
            bump.inputs['Distance'].default_value={'Fieldstone':.039,'HandBrick':.006,'Turf':.035,'Shingle':.003}.get(k,.012)
            link(n.outputs['Fac'],bump.inputs['Height'])
            link(bump.outputs[0],bs.inputs['Normal'])
            if k in ('Brick','Lead','BotBrick','Shingle'):
                brick=node('TexBrick',-768,290)
                brick.offset=0 if k=='Lead' else .5
                link(coord.outputs['UV'],brick.inputs['Vector'])
                w,h,joint,other,mortar={
                    'Brick':(.308,.065,.0036,'d2bd96','c1b398'),
                    'Lead':(.336,.465,.008,'283e4b','19242a'),
                    'BotBrick':(.213,.068,.0041,'904436','aa8e7c'),
                    'Shingle':(.268,.191,.0026,'526075','28323a')
                }[k]
                for arg,setting in [('Scale',1.),('Mortar Size',joint),
                        ('Mortar Smooth',.32),('Brick Width',w),('Row Height',h),
                        ('Color1',rgb(col)),('Color2',rgb(other)),('Mortar',rgb(mortar))]:
                    brick.inputs[arg].default_value=setting
                link(brick.outputs['Color'],bs.inputs['Base Color'])
                bump.invert=True
                link(brick.outputs['Fac'],bump.inputs['Height'])
            else:
                mix=node('MixRGB',-435,162)
                mix.inputs[1].default_value=rgb(col)
                mix.inputs[2].default_value=tuple(c*.73 for c in rgb(col)[:3])+(1.,)
                link(n.outputs[0],mix.inputs[0]);link(mix.outputs[0],bs.inputs['Base Color'])
        return m
    parts=json.loads((source/filename).read_text(encoding='utf8'))
    count=0
    for block,groups in parts.items():
        col=bpy.data.collections.new(title+'   /   '+block)
        led.children.link(col)
        for name,(verts,faces) in groups.items():
            label=code+'   '+block.split()[0]+' '+block[-1]+'   '+name
            data=bpy.data.meshes.new(label)
            data.from_pydata([(x,-y,z) for x,y,z in verts],[],[(c,b,a) for a,b,c in faces])
            data.update()
            data.materials.append(finish(name))
            ob=add(label,data,col,axis)
            ob['section']=block
            if name.endswith((' Brick',' Lead',' BotBrick',' Shingle')):
                layer=data.uv_layers.new(name='Metres')
                a=[]
                for p in data.polygons:
                    j=1 if abs(p.normal.x)>abs(p.normal.y) else 0
                    for i in p.vertices:
                        v=verts[i]
                        if name.endswith(' Shingle'):
                            # Align texture courses with the overlapping slate rows.
                            if not bot:
                                a.extend((v[j],v[2]*1.45))
                            elif block.startswith('47'):
                                a.extend((v[0],(3.585-abs(v[1]))*(.191*10/1.81)))
                            else:
                                run,span=(8.49,5.355) if j else (5.355,5.355)
                                a.extend((v[j],(run-abs(v[1-j]))*(.191*38/span)))
                        else:a.extend((v[j],v[2]))
                layer.data.foreach_set('uv',a)
            count+=len(data.polygons)
    def sign(name,x,y,z,w,turn,line='SCHWAB\nAUDITORIUM',stone=False,h=None,serif=False):
        data=bpy.data.curves.new(name,'FONT');data.body=line
        if serif:
            options=['C:/Windows/Fonts/georgia.ttf','C:/Windows/Fonts/times.ttf',
                     '/System/Library/Fonts/Supplemental/Georgia.ttf',
                     '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf']
            path=next((path for path in options if Path(path).is_file()),None)
            if path:data.font=bpy.data.fonts.load(path,check_existing=True)
        data.align_x='CENTER';data.align_y='CENTER';data.space_line=1.19
        data.extrude=.002
        data.materials.append(finish('3c3735 Lettering' if extra and stone else 'f8e7bd Lettering' if bot or extra else
                                     '927d65 Lettering' if stone else 'fdf8e9 Lettering'))
        ob=add(name,data,led,axis);ob.location=(x,-y,z)
        ob.rotation_euler=(math.pi/2,0,-turn)
        bpy.context.view_layer.update()
        lo,hi=ob.bound_box[0],ob.bound_box[6]
        sx=w/(hi[0]-lo[0])
        sy=h/(hi[1]-lo[1]) if h else sx
        if bot or extra:
            ob.location.x-=(lo[0]+hi[0])*.5*sx
            ob.location.z-=(lo[1]+hi[1])*.5*sy
        ob.scale=(sx,sy,sx)
    if not car and not bot and not extra:
        sign('Mall sign',12.467,20.295,6.56,1.45,0.)
        sign('Pollock sign',-14.182,13.353,6.551,1.47,math.pi/2)
    def camera(name,pos,target,fov):
        d=bpy.data.cameras.new(name)
        d.sensor_fit='VERTICAL';d.lens=d.sensor_height/(2*math.tan(math.radians(fov)*.5));d.clip_end=6200;d.clip_start=.045
        ob=add('Study   /   '+name,d,led,axis);orient(ob,pos,target)
        return ob
    if extra:
        for i,(x,y,h,w,d,line,*tint) in enumerate(getattr(spec,'TEXTS',[])):
            sign(f'{title} lettering {i+1}',x,y,h,w,tint[1] if len(tint)>1 else 0.,line,stone=extra=='sparks' or bool(tint and tint[0]),h=d,serif=True)
        key,label,x,y,eye,tx,ty,tz,fov=spec.SHOTS[0]
        if not eye:
            # Follow tour.js when a walking shot requests ground + 1.71 m.
            # Only evaluate the exported terrain, avoiding canopy geometry.
            bpy.context.view_layer.update()
            start=axis.matrix_world @ Vector((x,-y,150.))
            floor=[]
            for ob in scene.objects:
                if ob.type!='MESH' or not ob.data.materials:continue
                if ob.data.materials[0].name.split('.')[0] not in {
                    'grass','concrete','mallBrick','mallPaver','asphalt'}:continue
                inv=ob.matrix_world.inverted_safe()
                local=inv @ start
                if not all(ob.bound_box[0][i] <= local[i] <= ob.bound_box[6][i] for i in (0,1)):continue
                hit,point,normal,index=ob.ray_cast(local,inv.to_3x3() @ Vector((0,0,-1)))
                if hit:floor.append((ob.matrix_world @ point).z-placement[2])
            eye=(max(floor) if floor else getattr(spec,'GROUND',0))+1.71
        print(title,len(parts),'sections',count,'triangles',len(mats),'materials')
        view=camera(title,(x,-y,eye),(tx,-ty,tz),fov)
        view['shot']=key
        return view
    if bot:
        sign('Old Botany title',0,4.875,8.46,2.55,0.,'Old Botany Building',h=.229,serif=True)
        sign('Old Botany plaque',-2.08,5.237,6.225,.68,0.,'Department of Asian Studies',h=.052)
        camera('Botany crest',(-6.2,-14.95,15.6),(0,-1.7,15.02),33)
        camera('Botany end window',(18.7,-6.2,6.7),(8.08,-.1,8.42),54)
        print(title,len(parts),'sections',count,'triangles',len(mats),'materials')
        return camera('Old Botany',(1,-24.5,5.75),(0,-4.8,10.4),40)
    if car:
        sign('Lettering',.12,21.036,8.035,2.29,0.,'C A R N E G I E   B U I L D I N G')
        sign('Date',.12,21.207,9.588,2.21,0.,'•  A . D . M C M I I I  •',True)
        sign('Frieze',.12,22.206,14.727,7.1,0.,'C A R N E G I E    H A L L',True)
        sign('Pollock plate',-15.605,-13.548,5.287,1.446,math.pi/2,'CARNEGIE BUILDING')
        sign('Bridge plate',15.605,-3.062,8.555,1.446,-math.pi/2,'CARNEGIE BUILDING')
        camera('Carnegie steps',(.13,-32.67,5.63),(.12,-20.34,9.571),80)
        camera('Carnegie lantern',(.52,-23.28,8.14),(.12,-20.92,8.649),72)
        camera('Carnegie bridge',(26.18,4.34,6.95),(14.8,4.36,8.13),66)
        camera('Carnegie Pollock',(-31,-30,6.13),(-6.57,-11.25,8.63),54)
        print('Carnegie',len(parts),'sections',count,'triangles',len(mats),'materials')
        return camera('Central Mall',(37,-158,96),(-66,-69,7),56)
    both=camera('Both halls',(53,-82,60),(24,4,7),49)
    camera('Mall facade',(.47,-34.99,3.96),(0,-20.7,9.413),73)
    camera('Balconies',(3.21,-24.25,7.4),(0,-20.35,9.33),69)
    camera('Atherton',(-21.38,1.16,4.48),(-14,-.1,3.97),63)
    camera('Pollock',(-32,-32,6.25),(-6,-7,9.96),51)
    camera('Back',(-3.6,45,8.7),(0,20,9.62),55)
    print('Schwab',len(parts),'sections',count,'triangles',len(mats),'materials')
    return both
