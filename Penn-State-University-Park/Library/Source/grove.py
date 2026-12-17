"""Optional foreground planting for the independent Blender study.
Positions, heights and crown radii come from the shared campus tree layer.
Branch shapes, leaves and colors are procedural, not a species inventory.
"""
from math import cos,sin,sqrt,pi
from mathutils import Vector
from random import Random
from pathlib import Path
import json,bpy
from finishes import Graph,rgb

def leaf_material():
    m=bpy.data.materials.new('OM  /  Summer leaf clusters')
    m.diffuse_color=rgb('688a38')
    g=Graph(m)
    p=g.node('TexCoord',-1100,160,'Crown').outputs['Object']
    islands=g.node('NewGeometry',-880,598,'Leaf variations')
    n=g.noise(-890,145,'Leaf tones',p,2.84,2)
    if islands.outputs.get('Random Per Island') is not None:
        n=g.mix(-660,345,'Leaf variation',.47,n,islands.outputs['Random Per Island'])
    color=g.ramp(-433,373,'Summer leaves',n,[(.18,'23451f'),(.48,'507a30'),(.81,'99b749')])
    a=g.node('BsdfPrincipled',-94,674,'Leaf wax')
    g.put(a,'Base Color',color)
    g.put(a,'Roughness',.54)
    b=g.node('BsdfTranslucent',-87,892,'Veins')
    g.put(b,'Color',color)
    mix=g.node('MixShader',225,660,'Backlight')
    g.put(mix,0,.28);g.put(mix,1,a.outputs[0]);g.put(mix,2,b.outputs[0])
    g.put(g.node('OutputMaterial',478,650,'Leaf'),0,mix.outputs[0])
    return m

def plant(scene,root):
    campus=Path(__file__).resolve().parents[2]/'Source'/'campus.json'
    trees=json.loads(campus.read_text(encoding='utf-8-sig'))['trees']
    col=bpy.data.collections.new('03   CANOPY    /    Trees from campus survey')
    scene.collection.children.link(col)
    bark=bpy.data.materials.new('OM  /  Bark')
    bark.diffuse_color=rgb('524235')
    bark.roughness=.96
    foliage=leaf_material()
    c,s=cos(.7745),sin(.7745)
    axis=Vector((0,0,1))
    total=0
    for u,v,H,r,conifer in trees:
        x=c*(u-179.96)-s*(v-166.44)
        y=s*(u-179.96)+c*(v-166.44)
        # Only the front lawn and bordering grove enter the detail scene.
        if abs(x)>53 or y< -9 or y>42:continue
        rng=Random(round(u*33281+v*431))
        ran=rng.uniform
        R=min(r,H*.51)
        verts=[];faces=[]
        def rod(a,b,w,t):
            d=(b-a).normalized()
            e=d.orthogonal().normalized()
            f=d.cross(e)
            N=8 if w>.084 else 4
            j=len(verts)
            for p,radius in ((a,w),(b,t)):
                for i in range(N):
                    theta=2*pi*i/N
                    verts.append(p+(e*cos(theta)+f*sin(theta))*radius)
            for i in range(N):
                k=(i+1)%N
                faces.append((j+i,j+k,j+k+N,j+i+N))
        def spray(p,width,ang,tilt):
            # Two planes meet at a bent central vein for natural highlights.
            d=Vector((cos(ang)*cos(tilt),sin(ang)*cos(tilt),sin(tilt)))
            n=Vector((-sin(ang),cos(ang),ran(-.64,.64)))
            w=.55*width*n;d*=width
            j=len(verts)
            verts.extend([p-d,p-w,p+d,p+w,p+axis*ran(.04,.37)*width])
            faces.extend([(j,j+1,j+4),(j+1,j+2,j+4),(j+2,j+3,j+4),(j+3,j,j+4)])
        near=abs(x)<37 and y>=12
        branches=21 if near else 10
        clusters=12 if near else 7
        if R>5:branches=26;clusters=15
        stem=min(.48,.068+H*.0135)
        lean=Vector((ran(-.16,.16),ran(-.13,.13),0))*R
        trunk=lambda h:axis*h*H+lean*(h**1.5)
        rod(trunk(-.0)-axis*.7,trunk(.063),stem*1.43,stem)
        rod(trunk(.063),trunk(.296),stem,stem*.83)
        rod(trunk(.296),trunk(.56),stem*.83,stem*.52)
        rod(trunk(.56),trunk(.9),stem*.52,.015)
        leaves=[]
        for i in range(branches):
            f=i/(branches-1)
            ang=i*2.399963+ran(-.37,.37)
            ht=(.31 if conifer else .433)+(.591 if conifer else .46)*f
            radius=R*ran(.49,.82)*(1-f**(1.17 if conifer else 3.5))**.54
            d=Vector((cos(ang),sin(ang),0))
            side=axis.cross(d)
            a=trunk(ht*ran(.54,.72))
            b=trunk(ht*.824)+d*radius*.54+side*R*ran(-.113,.113)
            tip=trunk(ht)+d*radius
            rod(a,b,stem*(.435-.133*f),stem*.19)
            rod(b,tip,stem*.224,.017)
            for j in range(clusters):
                phi=j*2.39996+ran(-.57,.57)
                offset=R*ran(.08,.324)
                p=tip+offset*(cos(phi)*d+sin(phi)*side)+axis*H*ran(-.087,.065)
                if j%3==0:rod(.22*b+.78*tip,p,stem*.08,.008)
                leaves.append(p)
        wood=len(faces)
        for p in leaves:
            for i in range(21 if near else 14):
                a=ran(0,2*pi)
                t=ran(-.95,.95)
                scale=ran(.03,.24)*R
                vtx=p+Vector((cos(a),sin(a),t*1.12))*scale
                size=R*ran(.065,.148)*(.79 if R>5 else 1 if near else 1.46)
                spray(vtx,size,a+ran(-2.,2.),ran(-.88,.92))
        name='Lawn tree   /   %.1f, %.1f m'%(x,y)
        mesh=bpy.data.meshes.new(name)
        mesh.from_pydata(verts,[],faces)
        mesh.materials.append(bark)
        mesh.materials.append(foliage)
        mesh.polygons.foreach_set('material_index',[0]*wood+[1]*(len(faces)-wood))
        mesh.update()
        tree=bpy.data.objects.new(name,mesh)
        col.objects.link(tree)
        tree.parent=root
        tree.location=(x,-y,-.04-max(0.,y-30.)*.044)
        tree['Survey height (m)']=H
        tree['Survey radius (m)']=r
        total+=len(faces)
    print('Survey trees:',len(col.objects),'faces:',total,flush=True)
