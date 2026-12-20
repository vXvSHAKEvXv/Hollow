# Hollow Crown - Aldric, Warden of the Last Wall: cartoon model.
# Celestial faction, Guardian class (human). Same techniques as grimble_cartoon.py:
# toon (cel) shading, ink outlines, tapered shapes, bright palette. Figure faces -Y.
# Builds in its own scene "Aldric"; run it in a session whose open file you do not need to keep unsaved.
import bpy, math
from mathutils import Vector

R = math.radians


def srgb(h):
    h = h.lstrip('#'); return [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]

def lin(c):
    return (*[x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c], 1.0)

def hexc(h): return lin(srgb(h))

def shade(h, kind):
    c = srgb(h)
    if kind == 'dark':   # cool, purple-leaning shadow
        t = (0.28, 0.16, 0.42); c = [(x * 0.62) * 0.75 + tt * 0.25 * 0.62 for x, tt in zip(c, t)]
    else:                # warm highlight
        t = (1.0, 0.95, 0.78); c = [min(1, x * 0.8 + tt * 0.2 + 0.04) for x, tt in zip(c, t)]
    return lin(c)

def ramp_node(nt, stops):
    r = nt.nodes.new('ShaderNodeValToRGB'); cr = r.color_ramp; cr.interpolation = 'CONSTANT'
    cr.elements[0].position, cr.elements[0].color = stops[0]
    cr.elements[1].position, cr.elements[1].color = stops[1]
    for p, c in stops[2:]:
        e = cr.elements.new(p); e.color = c
    return r

def glossy(nt):
    for idn in ('ShaderNodeBsdfGlossy', 'ShaderNodeBsdfAnisotropic'):
        try: return nt.nodes.new(idn)
        except Exception: pass

def toon(name, col, spec=0.0, glow=None, gs=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    dif = nt.nodes.new('ShaderNodeBsdfDiffuse'); dif.inputs[0].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new('ShaderNodeShaderToRGB'); nt.links.new(dif.outputs[0], s2r.inputs[0])
    rmp = ramp_node(nt, [(0.0, shade(col, 'dark')), (0.14, hexc(col)), (0.8, shade(col, 'light'))])
    nt.links.new(s2r.outputs[0], rmp.inputs[0])
    em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(rmp.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.0
    sh = em.outputs[0]
    extras = []
    if spec:
        g = glossy(nt)
        if g:
            if 'Roughness' in g.inputs: g.inputs['Roughness'].default_value = 0.22
            s2 = nt.nodes.new('ShaderNodeShaderToRGB'); nt.links.new(g.outputs[0], s2.inputs[0])
            r2 = ramp_node(nt, [(0.0, (0, 0, 0, 1)), (0.55, (spec, spec, spec * 0.9, 1))])
            nt.links.new(s2.outputs[0], r2.inputs[0])
            e2 = nt.nodes.new('ShaderNodeEmission'); nt.links.new(r2.outputs[0], e2.inputs[0])
            extras.append(e2.outputs[0])
    if glow:
        e3 = nt.nodes.new('ShaderNodeEmission'); e3.inputs[0].default_value = hexc(glow); e3.inputs[1].default_value = gs
        extras.append(e3.outputs[0])
    for x in extras:
        add = nt.nodes.new('ShaderNodeAddShader'); nt.links.new(sh, add.inputs[0]); nt.links.new(x, add.inputs[1]); sh = add.outputs[0]
    nt.links.new(sh, out.inputs['Surface'])
    m.diffuse_color = hexc(col)
    return m

def ink():
    m = bpy.data.materials.get('ALD_ink') or bpy.data.materials.new('ALD_ink')
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc('#1c0f14'); em.inputs[1].default_value = 1.0
    nt.links.new(em.outputs[0], out.inputs['Surface'])
    m.use_backface_culling = True
    try: m.use_backface_culling_shadow = True
    except Exception: pass
    m.diffuse_color = hexc('#1c0f14')
    return m


# ---- own scene: Aldric is built in a fresh scene; the Grimble scene is dropped from this session (its .blend on disk is untouched)
old_scenes = list(bpy.data.scenes)
scn = bpy.data.scenes.get('Aldric') or bpy.data.scenes.new('Aldric')
bpy.context.window.scene = scn
for s in old_scenes:
    if s is not scn: bpy.data.scenes.remove(s, do_unlink=True)
try: bpy.data.orphans_purge(do_recursive=True)
except Exception: pass
old = bpy.data.collections.get('Aldric_Cartoon')
if old:
    for o in list(old.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(old)
col = bpy.data.collections.new('Aldric_Cartoon')
scn.collection.children.link(col)

M = {
    'armor':  toon('ALD_armor_white', '#e9edf5', 0.8),
    'steel':  toon('ALD_steel', '#a9b3c8', 0.9),
    'blade':  toon('ALD_blade', '#d6deee', 1.0),
    'gold':   toon('ALD_gold', '#f0b83c', 0.9),
    'blue':   toon('ALD_royal_blue', '#3d5ad6'),
    'red':    toon('ALD_plume_red', '#e0443c'),
    'skin':   toon('ALD_skin', '#f4c49c'),
    'hair':   toon('ALD_hair_chestnut', '#8a4b26'),
    'leather':toon('ALD_leather', '#7a4a2a', 0.3),
    'white':  toon('ALD_white', '#fffaf0', 0.6),
    'iris':   toon('ALD_iris_blue', '#3f8fff', 0.8, '#9fd0ff', 0.6),
    'pupil':  toon('ALD_pupil', '#1c0f14'),
    'halo':   toon('ALD_halo', '#fff4c2', 0.0, '#fff4c2', 3.0),
    'stone':  toon('ALD_base_flagstone', '#6f6a80'),
    'brick':  toon('ALD_wall_stone', '#b8ab98'),
    'grass':  toon('ALD_grass', '#6ccf4b'),
    'rim':    toon('ALD_base_rim_ally', '#59c46a', 0.3),
}
INK = ink()


def put(o, m, name):
    o.name = name
    for c in list(o.users_collection): c.objects.unlink(o)
    col.objects.link(o)
    o.data.materials.clear(); o.data.materials.append(M[m])
    if o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = True
    return o

def sphere(name, m, loc, scale, rot=(0, 0, 0), seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale
    return put(o, m, name)

def cyl(name, m, loc, r, depth, rot=(0, 0, 0), verts=40):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    return put(bpy.context.active_object, m, name)

def cone(name, m, loc, r1, r2, depth, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale
    return put(o, m, name)

def taper(name, m, a, b, r1, r2, cap=True):
    """Tapered limb from a (radius r1) to b (radius r2), with rounded ends."""
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r1, radius2=r2, depth=d.length, location=(a + b) / 2)
    o = bpy.context.active_object; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    put(o, m, name)
    if cap:
        sphere(name + '_capA', m, tuple(a), (r1, r1, r1), seg=20)
        sphere(name + '_capB', m, tuple(b), (r2, r2, r2), seg=20)
    return o

def torus(name, m, loc, Rm, r, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=Rm, minor_radius=r, major_segments=48, minor_segments=12, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale
    return put(o, m, name)

def curve(name, m, pts, bevel, radii=None, kind='NURBS'):
    cd = bpy.data.curves.new(name, 'CURVE'); cd.dimensions = '3D'
    cd.bevel_depth = bevel; cd.bevel_resolution = 6; cd.use_fill_caps = True
    sp = cd.splines.new(kind); sp.points.add(len(pts) - 1)
    for i, (p, c) in enumerate(zip(sp.points, pts)):
        p.co = (*c, 1); p.radius = radii[i] if radii else 1.0
    if kind == 'NURBS': sp.use_endpoint_u = True; sp.order_u = min(4, len(pts)); sp.resolution_u = 16
    o = bpy.data.objects.new(name, cd); col.objects.link(o); cd.materials.append(M[m])
    return o

def coin(name, loc, rot=(0, 0, 0), r=0.035):
    return cyl(name, 'coin', loc, r, r * 0.28, rot, 28)

def box(name, m, loc, size, rot=(0, 0, 0), bevel=0.01):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = size
    put(o, m, name)
    for p in o.data.polygons: p.use_smooth = False
    bv = o.modifiers.new('Bevel', 'BEVEL'); bv.width = bevel; bv.segments = 2
    return o

def parent_keep(child, par):
    mw = child.matrix_world.copy(); child.parent = par; child.matrix_world = mw

def sun_emblem(prefix, center, r, ray_len, mat='gold'):
    """A gold sun: disc + 8 rays, lying in the XZ plane (facing -Y) around `center`."""
    c = Vector(center)
    parts = [cyl(prefix + '_disc', mat, tuple(c), r, 0.012, (R(90), 0, 0), 32)]
    for i in range(8):
        a = i * math.pi / 4
        d = Vector((math.cos(a), 0, math.sin(a)))
        ray = cone(f'{prefix}_ray_{i}', mat, tuple(c + d * (r + ray_len * 0.5)), r * 0.35, 0.0, ray_len)
        ray.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); ray.scale = (1, 0.35, 1)
        parts.append(ray)
    return parts

# ================= BASE: flagstones and a broken stretch of the Last Wall =================
cyl('Base_rim', 'rim', (0, 0, 0.03), 0.425, 0.06, verts=96)
bpy.context.active_object.modifiers.new('Bevel', 'BEVEL').width = 0.012
cyl('Base_top', 'stone', (0, 0, 0.061), 0.405, 0.004, verts=96)
for i, (x, y, z, sx, sy, sz, rz) in enumerate([
        (-0.27, 0.16, 0.095, 0.15, 0.08, 0.065, 25), (-0.12, 0.27, 0.095, 0.15, 0.08, 0.065, 35),
        (-0.21, 0.22, 0.16, 0.14, 0.075, 0.06, 30), (0.03, 0.31, 0.09, 0.12, 0.07, 0.055, 40),
        (0.27, -0.18, 0.08, 0.07, 0.06, 0.035, 10)]):
    box(f'Wall_stone_{i}', 'brick', (x, y, z), (sx, sy, sz), (0, 0, R(rz)), 0.012)
for i, (x, y, rz) in enumerate([(0.3, 0.05, 0.4), (-0.3, -0.12, 1.4), (0.1, -0.33, 2.2)]):
    for k, (dx, dy, tilt) in enumerate([(0, 0, 0), (0.015, 0.01, 18), (-0.014, 0.008, -18)]):
        cone(f'Base_grass_{i}_{k}', 'grass', (x + dx, y + dy, 0.09), 0.012, 0.0, 0.06, (R(tilt), R(tilt * 0.6), rz))

# ================= LEGS =================
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Sabaton_{sd}', 'steel', (0.09 * s, -0.03, 0.1), (0.07, 0.105, 0.05))
    sphere(f'Sabaton_{sd}_toe', 'gold', (0.09 * s, -0.115, 0.1), (0.04, 0.03, 0.033))
    taper(f'Greave_{sd}', 'armor', (0.088 * s, 0.0, 0.15), (0.08 * s, 0.0, 0.31), 0.05, 0.06)
    sphere(f'Knee_{sd}', 'gold', (0.084 * s, -0.048, 0.25), (0.036, 0.03, 0.036))

# ================= BODY =================
cone('Tabard_skirt', 'blue', (0, 0, 0.34), 0.2, 0.15, 0.16)
torus('Tabard_hem', 'gold', (0, 0, 0.265), 0.198, 0.012)
sphere('Breastplate', 'armor', (0, 0, 0.53), (0.168, 0.135, 0.15))
sphere('Tabard_chest', 'blue', (0, -0.1, 0.515), (0.115, 0.045, 0.115))
sun_emblem('Chest_sun', (0, -0.148, 0.52), 0.03, 0.03)
torus('Belt', 'leather', (0, 0, 0.42), 0.158, 0.022, scale=(1, 0.86, 1))
box('Belt_buckle', 'gold', (0, -0.138, 0.42), (0.05, 0.02, 0.04), bevel=0.006)
torus('Gorget', 'armor', (0, -0.005, 0.645), 0.07, 0.032)
cone('Cape', 'blue', (0, 0.115, 0.4), 0.235, 0.15, 0.44, (R(8), 0, 0), (1, 0.42, 1))
torus('Cape_hem', 'gold', (0, 0.135, 0.18), 0.232, 0.01, (R(8), 0, 0), (1, 0.42, 1))
for s in (-1, 1):
    sphere(f'Cape_clasp_{s}', 'gold', (0.13 * s, -0.06, 0.625), (0.024, 0.02, 0.024), seg=16)
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Pauldron_{sd}', 'armor', (0.2 * s, 0.0, 0.605), (0.115, 0.108, 0.078), (0, R(15 * s), 0))
    sphere(f'Pauldron_{sd}_lower', 'armor', (0.215 * s, 0.0, 0.555), (0.1, 0.095, 0.05), (0, R(22 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.205 * s, 0.0, 0.578), 0.1, 0.012, (0, R(15 * s), 0), (1, 0.95, 1))

# ================= SHIELD ARM (his right, viewer's left) and the great shield =================
taper('Arm_L_upper', 'armor', (-0.2, 0.0, 0.57), (-0.235, -0.07, 0.46), 0.05, 0.045)
taper('Arm_L_lower', 'armor', (-0.235, -0.07, 0.46), (-0.17, -0.17, 0.46), 0.045, 0.04)
sphere('Elbow_L', 'gold', (-0.235, -0.07, 0.46), (0.034, 0.034, 0.034), seg=16)
sphere('Gauntlet_L', 'steel', (-0.16, -0.19, 0.46), (0.05, 0.05, 0.05))
outline = [(-0.17, 0.2), (0.17, 0.2), (0.17, 0.05), (0.15, -0.06), (0.1, -0.15), (0.04, -0.21), (0.0, -0.24),
           (-0.04, -0.21), (-0.1, -0.15), (-0.15, -0.06), (-0.17, 0.05)]
me = bpy.data.meshes.new('Shield')
me.from_pydata([(u, 0.0, v) for u, v in outline], [], [list(range(len(outline)))])
shield = bpy.data.objects.new('Shield', me); col.objects.link(shield); me.materials.append(M['blue'])
sol = shield.modifiers.new('Thickness', 'SOLIDIFY'); sol.thickness = 0.03; sol.offset = 0.0
rim = curve('Shield_rim', 'gold', [(u, 0.0, v) for u, v in outline] + [(outline[0][0], 0.0, outline[0][1])], 0.017, kind='POLY')
shield_parts = [shield, rim] + sun_emblem('Shield_sun', (0, -0.022, 0.0), 0.05, 0.05)
shield_parts.append(box('Shield_band', 'gold', (0, -0.019, 0.12), (0.3, 0.008, 0.03), bevel=0.004))
pivot = bpy.data.objects.new('Shield_pivot', None); col.objects.link(pivot)
for p in shield_parts: p.parent = pivot
pivot.location = (-0.2, -0.27, 0.43)
pivot.rotation_euler = (R(-6), 0, R(25))

# ================= SWORD ARM (his left, viewer's right), sword planted point-down =================
taper('Arm_R_upper', 'armor', (0.2, 0.0, 0.57), (0.24, -0.05, 0.46), 0.05, 0.045)
taper('Arm_R_lower', 'armor', (0.24, -0.05, 0.46), (0.2, -0.15, 0.42), 0.045, 0.04)
sphere('Elbow_R', 'gold', (0.24, -0.05, 0.46), (0.034, 0.034, 0.034), seg=16)
sphere('Gauntlet_R', 'steel', (0.2, -0.172, 0.405), (0.05, 0.05, 0.05))
sphere('Sword_pommel', 'gold', (0.2, -0.178, 0.462), (0.026, 0.026, 0.026), seg=20)
taper('Sword_grip', 'leather', (0.2, -0.178, 0.445), (0.2, -0.182, 0.37), 0.014, 0.014, cap=False)
taper('Sword_guard', 'gold', (0.13, -0.185, 0.36), (0.27, -0.185, 0.36), 0.016, 0.016)
blade = taper('Sword_blade', 'blade', (0.2, -0.186, 0.35), (0.205, -0.2, 0.075), 0.032, 0.006, cap=False)
blade.scale = (1, 0.3, 1)

# ================= BANNER: the Warden's Standard on his back =================
taper('Banner_pole', 'gold', (0.09, 0.17, 0.22), (0.13, 0.23, 1.12), 0.011, 0.011, cap=False)
sphere('Banner_finial', 'gold', (0.13, 0.23, 1.135), (0.022, 0.022, 0.022), seg=16)
flag = box('Banner_flag', 'blue', (0.21, 0.235, 1.02), (0.15, 0.008, 0.13), (0, 0, R(-8)), 0.004)
sun_emblem('Banner_sun', (0.21, 0.225, 1.02), 0.022, 0.022)

# ================= HEAD =================
sphere('Head', 'skin', (0, -0.01, 0.78), (0.125, 0.12, 0.135))
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Ear_{sd}', 'skin', (0.125 * s, 0.0, 0.775), (0.02, 0.03, 0.035), seg=16)
    sphere(f'Eye_{sd}_white', 'white', (0.048 * s, -0.112, 0.795), (0.034, 0.018, 0.04), (0, 0, R(-10 * s)))
    sphere(f'Eye_{sd}_iris', 'iris', (0.046 * s, -0.126, 0.79), (0.022, 0.008, 0.026))
    sphere(f'Eye_{sd}_pupil', 'pupil', (0.045 * s, -0.132, 0.79), (0.011, 0.005, 0.014), seg=12)
    sphere(f'Eye_{sd}_shine', 'white', (0.038 * s, -0.135, 0.803), (0.006, 0.004, 0.006), seg=12)
    cone(f'Brow_{sd}', 'hair', (0.05 * s, -0.12, 0.84), 0.017, 0.005, 0.066, (0, R(42 if s > 0 else -76), 0))
    sphere(f'Sideburn_{sd}', 'hair', (0.105 * s, -0.045, 0.735), (0.03, 0.04, 0.06), seg=16)
    taper(f'Moustache_{sd}', 'hair', (0.006 * s, -0.137, 0.745), (0.075 * s, -0.118, 0.728), 0.019, 0.008)
    sphere(f'Cheekguard_{sd}', 'armor', (0.122 * s, -0.03, 0.765), (0.028, 0.07, 0.075))
sphere('Nose', 'skin', (0, -0.136, 0.767), (0.022, 0.022, 0.026))
sphere('Beard', 'hair', (0, -0.1, 0.69), (0.075, 0.055, 0.055))
sphere('Helm', 'armor', (0, 0.012, 0.835), (0.142, 0.137, 0.105))
torus('Helm_band', 'gold', (0, 0.0, 0.843), 0.134, 0.014, (R(-8), 0, 0), (1, 1.03, 1))
curve('Helm_ridge', 'gold', [(0, -0.09, 0.9), (0, 0.0, 0.945), (0, 0.1, 0.925), (0, 0.15, 0.87)], 0.016)
curve('Helm_plume', 'red', [(0, -0.07, 0.93), (0, 0.01, 1.0), (0, 0.11, 1.0), (0, 0.2, 0.93), (0, 0.25, 0.84)], 0.04, [0.5, 1.0, 1.1, 0.9, 0.4])

# ================= HEAD RIG: bigger head, tilted up and turned toward the board camera =================
neck = bpy.data.objects.new('Head_pivot', None); col.objects.link(neck)
neck.location = (0, -0.01, 0.64)
bpy.context.view_layer.update()
HEAD_PARTS = ('Head', 'Ear_', 'Eye_', 'Brow_', 'Sideburn_', 'Moustache_', 'Cheekguard_', 'Nose', 'Beard', 'Helm')
for o in list(col.objects):
    if o is not neck and o.parent is None and o.name.startswith(HEAD_PARTS) and o.name != 'Head_pivot':
        o.parent = neck; o.matrix_parent_inverse = neck.matrix_world.inverted()
neck.scale = (1.15, 1.15, 1.15)
neck.rotation_euler = (R(-12), 0, R(20))
bpy.context.view_layer.update()

# ---- halo of the Celestial faction, behind the head and facing the board camera
view = Vector((1, -1, 1.15)).normalized()
halo = torus('Halo', 'halo', tuple(Vector((0.02, 0.02, 0.93)) - view * 0.22), 0.25, 0.012)
halo.rotation_euler = view.to_track_quat('Z', 'Y').to_euler()

# ================= INK OUTLINES (inverted hull) =================
SKIP = ('Eye_', 'Base_grass', 'Base_top', 'Halo', 'Chest_sun', 'Shield_sun', 'Banner_sun', 'Shield_band', 'Shield_rim', 'Belt_buckle')
for o in list(col.objects):
    if o.name.startswith(SKIP) or o.name.endswith(('_capA', '_capB')) or o.type not in ('MESH', 'CURVE'):
        continue
    size = max(o.dimensions)
    w = min(0.007, max(0.0025, size * 0.035))
    try:
        o.data.materials.append(INK)
        sol = o.modifiers.new('Ink', 'SOLIDIFY')
        sol.thickness = w; sol.offset = 1.0; sol.use_flip_normals = True
        sol.material_offset = 1; sol.use_rim = False
    except Exception as e:
        print('no outline for', o.name, e)

# ================= LIGHTS, WORLD, CAMERA, RENDER =================
for n in ('ALD_Key', 'ALD_Fill', 'ALD_Rim'):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)

def sun(name, colr, energy, direction, angle=0.1):
    ld = bpy.data.lights.new(name, 'SUN'); ld.color = hexc(colr)[:3]; ld.energy = energy; ld.angle = angle
    o = bpy.data.objects.new(name, ld); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Vector(direction).normalized().to_track_quat('-Z', 'Y').to_euler()
    return o

sun('ALD_Key', '#ffd9a0', 4.0, (0.6, 0.6, -1.0), 0.15)
sun('ALD_Fill', '#3a4a6a', 0.6, (-0.7, -0.5, -0.4), 1.0)
sun('ALD_Rim', '#ffc27a', 1.5, (0.1, -1.0, -0.35), 0.1)

sc = scn
w = sc.world or bpy.data.worlds.new('World'); sc.world = w
w.use_nodes = True
bg = w.node_tree.nodes.get('Background')
if bg: bg.inputs[0].default_value = hexc('#0c0a0e'); bg.inputs[1].default_value = 1.0

cam = bpy.data.objects.get('Camera')
if not cam:
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam)
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.45
target = Vector((0, 0, 0.52))
cam.location = target + Vector((1, -1, 1.15)).normalized() * 6
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
sc.camera = cam

for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: sc.render.engine = eng; break
    except Exception: pass
sc.render.resolution_x = sc.render.resolution_y = 1024
sc.render.film_transparent = True
try: sc.view_settings.view_transform = 'Standard'
except Exception: pass

for scr in bpy.data.screens:
    for a in scr.areas:
        if a.type == 'VIEW_3D':
            sp = a.spaces.active
            sp.shading.type = 'RENDERED'; sp.overlay.show_overlays = False
            sp.region_3d.view_perspective = 'CAMERA'

print('Aldric cartoon built:', len(col.all_objects), 'objects')
