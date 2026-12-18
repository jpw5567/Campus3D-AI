"""Materials for the editable Old Main model. All texture scales are per metre.
No image files are required. Faces are classified from the geometry groups.
"""
import bpy

def rgb(code):
    def channel(i):
        v=int(code[i:i+2],16)/255.
        return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    return (channel(0),channel(2),channel(4),1.)

class Graph:
    def __init__(self,owner):
        owner.use_nodes=True
        self.nt=owner.node_tree
        self.nt.nodes.clear()
    def node(self,t,x,y,label):
        n=self.nt.nodes.new('ShaderNode'+t)
        n.location=(x,y)
        n.label=label
        return n
    def put(self,node,socket,val):
        if isinstance(val,(float,int,list,tuple)):
            node.inputs[socket].default_value=val
        else:
            self.nt.links.new(val,node.inputs[socket])
    def ramp(self,x,y,label,value,colors):
        n=self.node('ValToRGB',x,y,label)
        self.put(n,0,value)
        r=n.color_ramp
        r.interpolation='EASE'
        for i,(position,color) in enumerate(colors):
            el=r.elements[i] if i<2 else r.elements.new(position)
            el.position=position
            el.color=rgb(color) if isinstance(color,str) else color
        return n.outputs[0]
    def noise(self,x,y,label,p,scale,detail=4,rough=.59):
        n=self.node('TexNoise',x,y,label)
        for k,v in [('Vector',p),('Scale',scale),('Detail',detail),('Roughness',rough)]:
            self.put(n,k,v)
        return n.outputs['Fac']
    def op(self,x,y,kind,a,b):
        n=self.node('Math',x,y,kind.title())
        n.operation=kind
        self.put(n,0,a)
        self.put(n,1,b)
        return n.outputs[0]
    def mix(self,x,y,label,f,a,b,kind='MIX'):
        n=self.node('MixRGB',x,y,label)
        n.blend_type=kind
        self.put(n,0,f)
        self.put(n,1,a)
        self.put(n,2,b)
        return n.outputs[0]

# Colors in sRGB. Columns after the three color stops are surface roughness,
# metal fraction, weather pattern scale, grain scale, bump depth in metres.
recipes={
 'Ashlar':('Dressed limestone','807863','b4ac99','d9ceb9',.81,0,1.6,96,.004),
 'Return':('Limestone courses','827963','b4ac99','d9ceb9',.78,0,1.8,85,.004),
 'Trim':('Ivory wood trim','beb9aa','edeade','fffdf2',.39,0,3.,125,.00056),
 'Column':('Pale cut stone','b2ad9d','dfdacb','ece8dc',.71,0,1.6,103,.0027),
 'Tower':('Tower limestone','a29a81','cac4b0','e9e3d2',.77,0,1.3,94,.003),
 'Slate':('Blue slate shingles','313940','56616d','87939d',.58,.12,3.4,78,.005),
 'Copper':('Weathered copper','343e31','43776c','85b8a8',.48,.46,8.,71,.0013),
 'Bronze':('Verdigris bronze','332c20','3d8074','7eb5a1',.45,.47,6.4,129,.00055),
 'Letter':('Antique bronze','281e14','44352c','84735e',.47,.38,6.,107,.00029),
 'Brass':('Rubbed brass','6e451c','cf9046','ffdf86',.295,.9,8.,232,.000082),
 'Iron':('Painted iron','12171a','303740','565955',.45,.57,6.,80,.0004),
 'Dial':('Clock dial','15181b','252e36','404747',.51,.17,2.,130,.0003),
 'Clock':('Raised clockwork','aaa389','ded4ae','f7f3da',.36,.39,7.,120,.00045),
 'Chimney':('Fired brick','713d2a','945742','b48069',.88,0,5.,61,.005),
 'Glass':('Glazing','152331','29445b','45596e',.094,.19,.49,0,0),
 'Opal':('Lantern opal','c0b7a2','e7dfc2','fffce9',.29,.05,11.,0,0),
 'Pavement':('Walkway joints','948d7e','bcb7aa','d5d4cf',.83,0,1.2,53,.004),
 'Tread':('Stair stone','908a7a','b8b5a7','dfdfd6',.79,0,2.,60,.004),
 'Drum':('Granite','504c46','8e8a80','d7d4c7',.63,.03,87.,177,.0011),
 'Door':('Painted oak','b8ae98','e4dfcd','f5f2e7',.43,0,2.2,156,.00058),
 'Lawn':('Summer grasses','2f471c','638034','a5b753',.84,0,.38,49,.016)
}

def make_material(key):
    label,lo,mid,hi,rough,metal,scale,grain,depth=recipes[key]
    m=bpy.data.materials.new('OM  /  '+label)
    m.diffuse_color=rgb(mid)
    m.metallic=metal
    m.roughness=rough
    tree=Graph(m)
    n,put=tree.node,tree.put
    coord=n('TexCoord',-1580,50,'Building axes, metres').outputs['Object']
    broad=tree.noise(-1260,400,'Weather',coord,scale,5)
    if key in ('Ashlar','Tread'):
        geo=n('NewGeometry',-1220,760,'Individual stones')
        island=geo.outputs.get('Random Per Island')
        if island is not None:
            broad=tree.mix(-955,625,'Block variation',.24,broad,island)
    color=tree.ramp(-694,620,'Base tones',broad,[(.245,lo),(.5,mid),(.785,hi)])
    if grain:
        fine=tree.noise(-1180,10,'Surface grain',coord,grain,3,.63)
        flecks=tree.ramp(-806,155,'Grain and inclusions',fine,[(.29,'595751'),(.51,'f6f6f6'),(.59,'ffffff')])
        color=tree.mix(-300,455,'Mineral flecks',.29 if key!='Lawn' else .63,color,flecks,'MULTIPLY')
        rough=tree.op(-256,15,'ADD',rough-.11,tree.op(-486,44,'MULTIPLY',fine,.22))
        bump=n('Bump',-195,-253,'Pores')
        put(bump,'Strength',.41)
        put(bump,'Distance',depth)
        put(bump,'Height',fine)
        normal=bump.outputs[0]
    if key in ('Slate','Return','Chimney','Pavement'):
        length,height,joint,shift={
            'Slate':(.345,.143,.004,.5),'Return':(.86,.32,.009,.42),
            'Chimney':(.245,.089,.005,.5),'Pavement':(1.55,1.55,.006,0.)}[key]
        vec=coord
        if key!='Pavement':
            sep=n('SeparateXYZ',-1280,-457,'Building coordinates')
            put(sep,0,coord)
            comb=n('CombineXYZ',-858,-512,'Courses')
            put(comb,0,tree.op(-1089,-534,'ADD',sep.outputs[0],sep.outputs[1]))
            put(comb,1,sep.outputs[2])
            vec=comb.outputs[0]
        b=n('TexBrick',-639,-433,'Joint spacing')
        b.offset=shift
        b.offset_frequency=2
        for k,v in [('Vector',vec),('Scale',1.),('Color1',rgb('ffffff')),('Color2',rgb('dddddd')),
                    ('Mortar',rgb('88827a') if key!='Slate' else rgb('34373f')),
                    ('Brick Width',length),('Row Height',height),('Mortar Size',joint),
                    ('Mortar Smooth',.63)]:
            if k in b.inputs:put(b,k,v)
        color=tree.mix(-28,487,'Courses',.83,color,b.outputs['Color'],'MULTIPLY')
        joint_bump=n('Bump',45,-310,'Recessed joints')
        joint_bump.invert=True
        put(joint_bump,'Height',b.outputs['Fac'])
        put(joint_bump,'Distance',.009)
        put(joint_bump,'Strength',.6)
        put(joint_bump,'Normal',normal)
        normal=joint_bump.outputs[0]
    bs=n('BsdfPrincipled',350,417,label)
    put(bs,'Base Color',color)
    put(bs,'Roughness',rough)
    put(bs,'Metallic',metal)
    if grain:put(bs,'Normal',normal)
    if key=='Glass':
        put(bs,'IOR',1.58)
        put(bs,'Coat Weight',.76)
        put(bs,'Coat Roughness',.052)
    if key=='Opal':
        put(bs,'Emission Color',rgb('fff0c2'))
        put(bs,'Emission Strength',.34)
    put(n('OutputMaterial',691,419,'Surface'),'Surface',bs.outputs[0])
    return m

def daylight():
    world=bpy.data.worlds.new('Lawn  /  daylight')
    tree=Graph(world)
    n,put=tree.node,tree.put
    p=n('TexCoord',-1440,0,'Sky').outputs['Normal']
    z=n('SeparateXYZ',-1210,506,'Direction')
    put(z,0,p)
    h=tree.op(-951,431,'ABSOLUTE',z.outputs[2],0.)
    sky=tree.ramp(-613,516,'Atmosphere',h,[(0.,'e1e8ea'),(.28,'82b5e3'),(.76,'4380bc'),(1.,'3869ac')])
    # Project rolling clouds onto a horizontal layer, keeping the horizon soft.
    plane=n('VectorMath',-655,-68,'Cloud layer')
    plane.operation='SCALE'
    put(plane,0,p)
    put(plane,'Scale',tree.op(-901,-65,'DIVIDE',1.,tree.op(-1075,-40,'ADD',.08,h)))
    cloud=tree.noise(-428,5,'Soft cumulus',plane.outputs[0],1.37,6,.61)
    density=tree.ramp(-163,49,'Cloud density',cloud,[(.482,'000000'),(.594,'ffffff')])
    combined=tree.mix(92,441,'Daylight',density,sky,(1.12,1.11,1.075,1.))
    bg=n('Background',322,439,'Skylight')
    put(bg,0,combined)
    put(bg,1,.86)
    put(n('OutputWorld',562,440,'Sky'),'Surface',bg.outputs[0])
    return world


def group_material(label):
    if label=='Access • Ivory guard':return 'Trim'
    if label.startswith('South • '):
        return {'Glazing':'Glass','Painted sash':'Trim','Glazing bars':'Column',
                'Cut stone':'Ashlar','Pale sill':'Column'}[label.split(' • ')[1]]
    if 'Fanlight glass' in label:return 'Glass'
    if 'Brick arch' in label:return 'Chimney'
    if 'Pilasters' in label:return 'Column'
    for k,id in [('Drum','Stone drum'),('Brass','Dial •'),('Brass','Cast terminal'),('Brass','Polar axis'),
                 ('Brass','Shaft collars'),('Brass','Bowed pulls'),('Brass','hinge barrels'),
                 ('Letter','Inscription'),('Bronze','Armillary'),('Bronze','Turtle'),('Bronze','Pedestal'),
                 ('Opal','Frosted'),('Iron','Handrails'),('Iron','Lanterns'),
                 ('Door','Panelled'),('Door','Rebated'),('Slate','hips'),('Tread','Treads'),
                 ('Pavement','Terrace • Landing'),('Tread','stringers'),('Tower','Tower'),
                 ('Ashlar','Halls'),('Ashlar','Terrace')]:
        if id in label:return k
    return 'Column'

def material_for(label,verts,default):
    x,y,z=[sum(t)/3 for t in zip(*verts)]
    u=abs(x)
    if 'Inscription' in label and u<3.39 and z<15.31 and max(v[1] for v in verts)<22.111:
        return 'Column'
    if 'windows' in label or 'dormers' in label:
        dx,dy,dz=[max(t)-min(t) for t in zip(*verts)]
        # Dormer cheek walls have 1.907 m heights. Only the pane backing
        # matches the frame's nominal height plus its 22 mm overlap.
        if min(abs(dz-h) for h in (1.449,2.362,1.852,2.172))<.0005 and max(dx,dy)>.45 and min(dx,dy)<.06:return 'Glass'
        if 'dormers' in label and z>17.68 and max(dx,dy)>2.9:return 'Slate'
        return 'Trim'
    if 'Double doors' in label:
        return 'Door'
    if 'Flues' in label:return 'Chimney' if z>15.1 and (8<y<11 or -16<y<-13) else 'Iron'
    if 'Cast clock' in label:return 'Dial' if max(u,abs(y-7.46))<=3.699 else 'Clock'
    (du,dv)=(min(u,abs(y-7.46)),max(u,abs(y-7.46)))
    if 'Clock stage' in label and 23.76<z<26.29 and du<.765 and 3.<dv<3.271:return 'Iron'
    if 'ventilation' in label:
        if 21.328<y<21.58 and 1.7<z<2.22 and abs((u-16.2+1.74)%3.48-1.74)<.394:return 'Iron'
    if 'Recessed arcades' in label:
        if all(6.55<p[2]<7.40 for p in verts) and ((y<-20.9 and min(u,abs(u-4.36))<.902) or (abs(y+1.1)<.45 and abs(u-16.475)<.902) or min(abs(u-v) for v in (12.6,15.93,19.21,22.45,30.15))<.902):return 'Column'
    if 'Masonry' in label or 'Recessed arcades' in label:
        if 2.42<z<14.8 and not (abs(y-16)<.16 or abs(y-20)<.16 or abs(u-24.3)<.07 and y>16):
            return 'Return'
    if 'Parapets' in label and z>3.348:return 'Tread'
    return default

def coat(mesh,label,pts,faces,paints):
    default=group_material(label)
    def ensure(key):
        if key not in paints:paints[key]=make_material(key)
        mesh.materials.append(paints[key])
    ensure(default)
    multiple=('Masonry','windows','dormers','Double doors','Flues','Cast clock','Clock stage','ventilation','Recessed arcades','Parapets','Inscription')
    if not any(s in label for s in multiple):return
    slots={default:0}
    for poly in mesh.polygons:
        key=material_for(label,[pts[i] for i in poly.vertices],default)
        if key not in slots:
            slots[key]=len(slots)
            ensure(key)
        poly.material_index=slots[key]
