"""Build the editable Old Main public hall from the same mesh as the walk.

First generate foyer.json and the three illustrations in Fresco/. If the
foyer includes an overlook, keep geometry.json beside it to supply the
original tower as detachable context. From this directory, with Blender
4.5, run

    blender --background --factory-startup --python-exit-code 1 --python foyer_blend.py

The output is ../OldMain-Foyer.blend. No external assets are needed to
open the saved file. Rebuilds replace that export, so keep manual revisions
in a separate file. A JSON position (x, depth, height) becomes Blender
(x, -depth, height). The author supplies indices in WebGL (x, height, depth)
order. The equivalent transform from WebGL to Blender preserves winding.
"""
import json
import math
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent / "OldMain-Foyer.blend"
MURALS = {"north", "east", "west", "portraits", "chintz", "damask"}
PLINTH = {"898078", "b2a797", "a79c90"}
HARDWARE = {"664322": "brass", "a37335": "brass", "d9a957": "brass",
            "382a24": "iron"}


def lin(code, k=1.0):
    """Convert source sRGB swatches to Blender's scene-linear values."""
    c = bytes.fromhex(str(code).lstrip("#"))[:3]
    if len(c) != 3:
        raise ValueError("Expected an RGB swatch: " + str(code))
    return tuple(k * (x / 12.92 if x <= .04045 else ((x + .055) / 1.055)**2.4)
                 for x in (u / 255 for u in c)) + (1.,)


def xyz(p):
    return (p[0], -p[1], p[2])


def collection(scene, name):
    root = bpy.data.collections.new(name)
    scene.collection.children.link(root)
    return root


def item(group, name, data=None, point=(0, 0, 0), parent=None):
    obj = bpy.data.objects.new(name, data)
    group.objects.link(obj)
    obj.parent = parent
    obj.location = point
    return obj


def look_at(obj, target):
    obj.rotation_euler = (Vector(xyz(target)) - obj.location).to_track_quat('-Z', 'Y').to_euler()


def texture_path(key):
    directory = HERE / "Fresco"
    for ext in (".png", ".jpg", ".jpeg"):
        path = directory / (key + ext)
        if path.is_file():
            return path
    raise FileNotFoundError(f"No illustration for {key} in {directory}")


def finish_library(palette, origin):
    cache = {}

    def material(key, finish=None):
        token = (key, finish)
        if token in cache:
            return cache[token]
        typ = key.lower()
        swatch = palette.get(key, {
            "north": "957953", "east": "a57852", "west": "8d804a",
            "tile": "96523b", "plaster": "e6d5b7", "marble": "cf9e6b",
            "glow": "ffedc6", "brass": "bd8c41", "iron": "352e28",
            "runner": "392333", "glass": "aec6ca", "opal": "fff0cd",
            "wood": "6d3925", "bronze": "584936", "stone": "d4bca5",
        }.get(typ, key))
        typ = finish or {"oak":"wood", "carpet":"runner", "limestone":"stone",
                         **HARDWARE}.get(typ, typ)
        rgb = lin(swatch)
        mat = cache[token] = bpy.data.materials.new(("Cast bronze · " if finish=="bronze"
                                                     else "Hall · ") + key)
        mat.diffuse_color = rgb
        mat.use_nodes = True
        tree = mat.node_tree
        bs = tree.nodes.get("Principled BSDF")
        bs.inputs["Base Color"].default_value = rgb
        metallic = {"brass": .76, "iron": .58, "bronze": .54}.get(typ, 0.)
        rough = {"brass": .34, "iron": .36, "bronze": .42, "wood": .42,
                 "runner": .92, "plaster": .91, "tile": .33, "marble": .39}.get(typ, .7)
        mat.roughness = bs.inputs["Roughness"].default_value = rough
        mat.metallic = bs.inputs["Metallic"].default_value = metallic
        bs.location = (160, 240)
        tree.nodes.get("Material Output").location = (470, 240)
        link = tree.links.new

        def node(type_, x, y, label):
            n = tree.nodes.new("ShaderNode" + type_)
            n.location = (x, y)
            n.label = label
            return n

        def coordinates():
            coord = node("TexCoord", -1040, 180, "Room coordinates in metres")
            coord.object = origin
            return coord.outputs["Object"]

        def bump(pin, strength, depth, flip=False):
            relief = node("Bump", -115, -130, "Surface relief")
            relief.invert = flip
            relief.inputs["Strength"].default_value = strength
            relief.inputs["Distance"].default_value = depth
            link(pin, relief.inputs["Height"])
            link(relief.outputs["Normal"], bs.inputs["Normal"])

        if typ in MURALS:
            art = node("TexImage", -285, 240, "Original illustration · " + typ)
            im = bpy.data.images.load(str(texture_path(typ)), check_existing=True)
            if not all(im.size):
                raise ValueError(f"Unreadable mural: {im.filepath}")
            im.name = f"Old Main · {typ.title()} wall"
            im.pack()
            art.image = im
            art.extension = 'REPEAT' if typ in ('chintz','damask') else 'EXTEND'
            coord = node("TexCoord", -545, 240, "Fresco panel UV")
            link(coord.outputs["UV"], art.inputs["Vector"])
            link(art.outputs["Color"], bs.inputs["Base Color"])
            bs.inputs["Roughness"].default_value = .95
            for n in tree.nodes:
                n.select = False
            art.select = True
            tree.nodes.active = art
        elif typ in ("glow", "opal"):
            bs.inputs["Emission Color"].default_value = rgb
            bs.inputs["Emission Strength"].default_value = 4.25 if typ == "glow" else .57
            if typ == "opal":
                bs.inputs["Transmission Weight"].default_value = .23
                bs.inputs["Roughness"].default_value = .38
        elif typ == "crystal":
            bs.inputs["Alpha"].default_value = .205
            bs.inputs["Roughness"].default_value = .18
            mat.diffuse_color = (*rgb[:3],.205)
        elif "glass" in typ or typ == "glazing":
            bs.inputs["Roughness"].default_value = .18
            bs.inputs["Transmission Weight"].default_value = .70
            bs.inputs["IOR"].default_value = 1.46
            bs.inputs["Alpha"].default_value = .45
            bs.inputs["Emission Color"].default_value = rgb
            bs.inputs["Emission Strength"].default_value = .46
            mat.diffuse_color = (*rgb[:3], .45)
        elif typ == "tile":
            tex = node("TexBrick", -525, 240, "Foyer · 270 × 135 mm brick tile")
            tex.offset = .5
            tex.offset_frequency = 2
            for k, v in {"Scale": 1., "Mortar Size": .0021, "Mortar Smooth": .30,
                         "Brick Width": .27, "Row Height": .135,
                         "Color1": lin(swatch, .84), "Color2": lin(swatch, 1.075),
                         "Mortar": lin("816956")}.items():
                tex.inputs[k].default_value = v
            link(coordinates(), tex.inputs["Vector"])
            link(tex.outputs["Color"], bs.inputs["Base Color"])
            bump(tex.outputs["Fac"], .48, .0018, True)
        elif typ in ("marble", "plaster", "runner", "wood", "stone"):
            plas = typ == "plaster"
            scale = {"marble": 3., "plaster": 28., "runner": 205., "wood": 6., "stone": 9.}[typ]
            noise = node("TexNoise", -550, 210, "Grain")
            noise.inputs["Scale"].default_value = scale
            noise.inputs["Detail"].default_value = 3.5
            noise.inputs["Roughness"].default_value = .69
            noise.inputs["Distortion"].default_value = 1.38 if typ == "marble" else .08
            source = coordinates()
            if typ in ("marble", "wood"):
                stretch = node("VectorMath", -780, 190, "Vein direction")
                stretch.operation = 'MULTIPLY'
                stretch.inputs[1].default_value = (1., 1., .27 if typ == "marble" else .09)
                link(source, stretch.inputs[0])
                source = stretch.outputs[0]
            link(source, noise.inputs["Vector"])
            tone = node("ValToRGB", -260, 270, "Hand finish")
            first, last = tone.color_ramp.elements
            first.position, last.position = .23, .79
            first.color = lin(swatch, .955 if plas else .76)
            last.color = lin(swatch, 1.03 if plas else 1.14)
            if typ == "marble":
                tone.color_ramp.elements.new(.36).color = lin(swatch, .94)
                tone.color_ramp.elements.new(.39).color = lin(swatch, .81)
                tone.color_ramp.elements.new(.44).color = lin(swatch)
            link(noise.outputs["Fac"], tone.inputs[0])
            link(tone.outputs[0], bs.inputs["Base Color"])
            bump(noise.outputs["Fac"], .19, .00035 if typ == "runner" else .0007)
        return mat

    return material


def portrait(group, batches, material, coll, parent):
    """One editable casting with material slots and continuous normals.

    WebGL batches split a continuous forehead, chin or neck at its changes
    of patina. Match the source's exact coordinates, without proximity
    welding the separate ears, hair, eyes or clothing to the skin.
    """
    vertices, uv, indices, slots, swatches = [], [], [], [], []
    cache = {}
    for key, coords, tex, faces in batches:
        reindex = []
        for i in range(0, len(coords), 3):
            p = tuple(coords[i:i+3])
            u = tuple(tex[2*(i//3):2*(i//3)+2]) if tex else (0.,0.)
            token = p+u
            if token not in cache:
                cache[token] = len(cache)
                vertices.extend(p)
                uv.extend(u)
            reindex.append(cache[token])
        indices.extend(reindex[j] for j in faces)
        slots.extend([len(swatches)] * (len(faces)//3))
        swatches.append(key)
    return add_mesh(group, "cast bronze", vertices, uv, indices, material,
                    coll, parent, bronze=(swatches, slots))


def add_mesh(group, key, coords, uv, faces, material, coll, parent, bronze=None):
    pts = np.asarray(coords, dtype=np.float32).reshape(-1, 3)
    ids = np.asarray(faces, dtype=np.int32).reshape(-1)
    if not len(ids):
        return 0
    if len(ids) % 3 or np.min(ids) < 0 or np.max(ids) >= len(pts) or not np.isfinite(pts).all():
        raise ValueError(f"Invalid triangles in {group} / {key}")
    points = pts.copy()
    points[:, 1] *= -1
    center = (points.max(axis=0) + points.min(axis=0)) / 2
    nm = group + " · " + key
    mesh = bpy.data.meshes.new(nm)
    mesh.vertices.add(len(points))
    mesh.vertices.foreach_set("co", (points - center).ravel())
    mesh.loops.add(len(ids))
    mesh.loops.foreach_set("vertex_index", ids)
    mesh.polygons.add(len(ids) // 3)
    mesh.polygons.foreach_set("loop_start", np.arange(0, len(ids), 3, dtype=np.int32))
    mesh.update(calc_edges=True)
    if len(uv):
        uvs = np.asarray(uv, dtype=np.float32).reshape(-1, 2)
        if len(uvs) != len(pts) or not np.isfinite(uvs).all():
            raise ValueError(f"Invalid UV array in {nm}")
        tex = mesh.uv_layers.new(name="Panel UV")
        tex.data.foreach_set("uv", uvs[ids].ravel())
    elif key in MURALS:
        raise ValueError(f"Missing mural UV in {nm}")
    if bronze:
        swatches, slots = bronze
        for swatch in swatches:
            mesh.materials.append(material(swatch, "bronze"))
        mesh.polygons.foreach_set("material_index", np.asarray(slots, dtype=np.int32))
    else:
        mesh.materials.append(material(key))
    mesh.update()
    # Architecture, slabs and granite plinths keep flat face normals.
    # Limit interpolation to portrait surfaces and specific turned parts.
    limit = None
    if bronze:
        limit = 79
    elif group.startswith(("Round columns |", "Balustrade |", "Chandelier |",
                           "Pendant lanterns |")) or group.endswith(
                               (" | gallery balustrade", " | stair torch")):
        limit = 74 if key in ("iron", "brass", "oak", *HARDWARE) else 48
    elif group.startswith(("SlideL", "SlideR")) and key=="brass":
        limit = 55
    if limit is not None and len(mesh.polygons) >= 6:
        mesh.shade_smooth()
        mesh.set_sharp_from_angle(angle=math.radians(limit))
    else:
        mesh.shade_flat()
    obj = item(coll, nm, mesh, Vector(center) - parent.location, parent)
    obj["source_group"] = group
    obj["source_material"] = key
    return len(mesh.polygons)


def lettering(scene, labels, material, origin):
    if not labels:
        return
    coll = collection(scene, "80 · Inscriptions")
    text = []
    for x, d, y, w, h, line, col, yaw in labels:
        font = bpy.data.curves.new(str(line), 'FONT')
        font.body = str(line)
        font.align_x = font.align_y = 'CENTER'
        font.size = h
        font.extrude = .00065
        font.materials.append(material(col))
        obj = item(coll, str(line), font, xyz((x, d, y)), origin)
        obj.rotation_euler = (math.pi / 2, 0., yaw)
        text.append((obj, w, h))
    bpy.context.view_layer.update()
    for obj, w, h in text:
        # Local bounds keep width independent of the inscription's yaw.
        bb = np.array([tuple(corner) for corner in obj.bound_box])
        widths = np.ptp(bb, axis=0)
        size = min(w / max(widths[0], .0001), h / max(widths[1], .0001))
        obj.scale = (size, size, 1.)


def tower_context(scene, data, material, origin):
    """Place the original upper shell around the new decks, if present.

    Exterior arrays still have the original winding, unlike the foyer's
    WebGL indices. Mirror Y and reverse each exterior triangle once.
    """
    path = HERE / "geometry.json"
    if not path.is_file():
        print("No geometry.json, exporting only the new deck and rail components")
        return 0
    model = json.loads(path.read_text(encoding="utf-8-sig"))
    coll = collection(scene, "Tower | exterior context (optional)")
    coll["Scope"] = "Existing exterior around the two studies. Hide when assembling with the complete Old Main shell."
    count = 0
    for side in "ABC":
        skip = set(data["remove"][side])
        offset = 0
        for label, (coords, indices) in model[side].items():
            start = offset
            offset += len(indices)
            if not label.startswith("Tower • "):
                continue
            pts = np.asarray(coords, dtype=np.float64)
            faces = np.asarray([f for i, f in enumerate(indices, start) if i not in skip],
                               dtype=np.int32)
            if not len(faces):
                continue
            parts = {"limestone": faces}
            if "Cast clock" in label:
                # Match the exterior walk's dial/recess classification.
                p = pts[faces].mean(axis=1)
                dial = np.maximum(np.abs(p[:,0]), np.abs(p[:,1]-7.46)) <= 3.703
                parts = {"iron": faces[dial], "limestone": faces[~dial]}
            pts -= (0., data["origin"], 2.424)
            for finish, segment in parts.items():
                if not len(segment):
                    continue
                used, reverse = np.unique(segment[:,(0,2,1)].ravel(), return_inverse=True)
                count += add_mesh(label+" · "+side, finish, pts[used], [], reverse,
                                  material, coll, origin)
    return count


def preview(scene, rig, origin):
    def area(title, p, target, size, energy, color):
        lamp = bpy.data.lights.new(title, 'AREA')
        lamp.energy, lamp.color = energy, color
        lamp.shape = "DISK"
        lamp.size = size
        light = item(rig, title, lamp, xyz(p), origin)
        look_at(light, target)

    warm, daylight = (1., .837, .646), (.81, .89, 1.)
    area("Front vestibule · daylight", (.2, 7.05, 2.8), (.2, -2., 1.45), 4.0, 560, daylight)
    area("Chandelier · broad light", (0., .2, 5.95), (0., -.85, .1), 2.8, 590, warm)
    area("North wall · artwork wash", (0., -3.4, 8.25), (0., -7.5, 4.9), 4.35, 520, warm)
    area("Ceiling · reflected light", (0., 1.5, 5.9), (0., -.15, 9.2), 3.8, 255, warm)
    for side, x in (("West", -1.), ("East", 1.)):
        area(side + " wall · artwork wash", (4.85*x, .5, 7.71), (7.6*x, -.1, 5.5), 3.3, 295, warm)
        area(side + " aisle · soft fill", (5.12*x, .8, 3.54), (4.2*x, -.85, .55), 2.4, 128, warm)

    camera = bpy.data.cameras.new("From the foyer")
    camera.lens = 21.0
    camera.clip_start = .035
    camera.clip_end = 110.
    scene.camera = item(rig, "01 · Grand stair", camera, xyz((0., 6.45, 1.64)), origin)
    look_at(scene.camera, (0., -5.3, 3.96))
    scene.world = bpy.data.worlds.new("Outside · cool sky")
    scene.world.use_nodes = True
    bg = scene.world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (.71, .835, 1., 1.)
    bg.inputs["Strength"].default_value = .36
    scene.render.engine = 'CYCLES'
    scene.cycles.samples = 20
    scene.cycles.preview_samples = 6
    scene.cycles.max_bounces = 4
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = 1440, 1050
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.filepath = "//OldMain-Foyer.png"
    bpy.context.view_layer.update()
    for screen in bpy.data.screens:
        for area3d in screen.areas:
            if area3d.type != "VIEW_3D":
                continue
            v = area3d.spaces.active
            v.shading.type = 'SOLID'
            v.shading.light = 'STUDIO'
            v.shading.color_type = 'TEXTURE'
            v.shading.show_cavity = True
            v.shading.cavity_type = "WORLD"
            v.overlay.show_overlays = False
            v.clip_start, v.clip_end = camera.clip_start, camera.clip_end
            v.region_3d.view_rotation = scene.camera.matrix_world.to_quaternion()
            v.region_3d.view_location = xyz((0, -5.3, 3.96))
            v.region_3d.view_distance = 12.
            v.region_3d.view_perspective = "CAMERA"
            v.region_3d.view_camera_zoom = 7


def build():
    data = json.loads((HERE / 'foyer.json').read_text(encoding='utf-8-sig'))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.name = "Penn State · Old Main stair hall"
    scene.unit_settings.system = 'METRIC'
    scene.unit_settings.scale_length = 1.0
    rig = collection(scene, "00 · Origin, camera and light studies")
    origin = item(rig, "Old Main · foyer local origin")
    origin.empty_display_size = .24
    origin["OPP feature"] = 318
    origin["Units"] = "Metres. Floor level at Z 0. Face +Y toward the grand stair."
    origin["Source"] = "Source/foyer.json and Source/Fresco"
    material = finish_library(data.get('colors', {}), origin)
    groups, movers, castings = {}, {}, {}
    count = 0
    for group, key, coords, uv, indices in data['meshes']:
        if group not in groups:
            groups[group] = collection(scene, group)
        coll = groups[group]
        if group.endswith(" | bronze and plinth") and key not in PLINTH:
            castings.setdefault(group, []).append((key, coords, uv, indices))
            continue
        parent = origin
        if group in data.get('hinges',{}):
            if group not in movers:
                x,z,direction,kind,*info=data['hinges'][group]
                handle=movers[group]=item(coll, group+' · hinge', point=xyz((x,z,0.)),parent=origin)
                handle.empty_display_size=.15
                handle.lock_rotation=(True,True,False)
                handle['Edit']='Rotate local Z about this hinge. Closed in the saved model.'
                handle['Open degrees']=direction*89.6
            parent=movers[group]
        for prefix in ('SlideL', 'SlideR','InnerL','InnerR'):
            if group.startswith(prefix):
                if prefix not in movers:
                    hinge = xyz((-.955 if prefix == 'InnerL' else .955,7.794,0.)) if prefix.startswith('Inner') else xyz((-.928 if prefix == 'SlideL' else .928, 10.96, 0.))
                    movers[prefix] = item(coll, prefix + " · door hinge", point=hinge, parent=origin)
                    movers[prefix].empty_display_size = .18
                    movers[prefix].lock_rotation = (True, True, False)
                    movers[prefix]["Edit"] = "Rotate around local Z to adjust the leaf."
                parent = movers[prefix]
                break
        count += add_mesh(group, key, coords, uv, indices, material, coll, parent)
    for group, batches in castings.items():
        count += portrait(group, batches, material, groups[group], origin)
    if not count:
        raise ValueError("No geometry in foyer.json")
    if any(k.startswith("Tower |") for k in groups):
        context = tower_context(scene, data, material, origin)
        scene["Tower context triangles"] = context
        count += context
    lettering(scene, data.get('labels', []), material, origin)
    preview(scene, rig, origin)
    scene["Scope"] = "Basement to level 4, grand stair and tower studies. White finishes show uncertain interiors. The final tower connection is a game shortcut."
    scene["Mesh triangles"] = count
    scene["Source groups"] = len(groups)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(TARGET), compress=True)
    bpy.ops.wm.open_mainfile(filepath=str(TARGET), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    if sum(len(o.data.polygons) for o in scene.objects if o.type == 'MESH') != count:
        raise RuntimeError("Saved triangle count mismatch")
    if bpy.data.libraries or any(not im.packed_file for im in bpy.data.images if im.source == 'FILE'):
        raise RuntimeError("Missing external asset after reopen")
    print(f"Verified {TARGET.name} · {len(groups)} groups · {count:,} triangles · "
          f"{sum(1 for i in bpy.data.images if i.packed_file)} packed illustrations", flush=True)


if __name__ == '__main__':
    build()
