# Hollow Crown - Grimble, Coin-Counter of the Crossroads: cartoon pass.
# Toon (cel) shading, ink outlines (inverted hull), tapered shapes, brighter palette.
# Builds into collection "Grimble_Cartoon" and hides "Grimble_Blockout". Figure faces -Y.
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
    m = bpy.data.materials.get('GRC_ink') or bpy.data.materials.new('GRC_ink')
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc('#1c0f14'); em.inputs[1].default_value = 1.0
    nt.links.new(em.outputs[0], out.inputs['Surface'])
    m.use_backface_culling = True
    try: m.use_backface_culling_shadow = True
    except Exception: pass
    m.diffuse_color = hexc('#1c0f14')
    return m

M = {
    'fur':    toon('GRC_fur_ginger', '#e8873a'),
    'fur_dk': toon('GRC_fur_stripe', '#b5521f'),
    'cream':  toon('GRC_fur_cream', '#f7e4bd'),
    'pink':   toon('GRC_pink', '#f2899e', 0.5),
    'coat':   toon('GRC_coat_teal', '#1aa391'),
    'plum':   toon('GRC_plum', '#5d3a9b'),
    'red':    toon('GRC_sash_red', '#e0443c'),
    'yellow': toon('GRC_scarf_yellow', '#f6c445'),
    'gold':   toon('GRC_gold', '#f0b83c', 0.9),
    'coin':   toon('GRC_gold_coin', '#ffd25e', 1.0, '#ffb35c', 0.6),
    'leather':toon('GRC_leather', '#8a4f2a', 0.35),
    'wood':   toon('GRC_wood', '#b56a32', 0.2),
    'white':  toon('GRC_white', '#fffaf0', 0.6),
    'eye':    toon('GRC_eye_amber', '#ffb933', 0.8, '#ffb35c', 1.2),
    'pupil':  toon('GRC_pupil', '#1c0f14'),
    'string': toon('GRC_string', '#f4ead2'),
    'grass':  toon('GRC_grass', '#6ccf4b'),
    'earth':  toon('GRC_base_earth', '#7a5232'),
    'stone':  toon('GRC_base_stone', '#8d8478'),
    'rim':    toon('GRC_base_rim_ally', '#59c46a', 0.3),
}
INK = ink()

# ---- collections: hide the blockout, rebuild the cartoon one
blk = bpy.data.collections.get('Grimble_Blockout')
if blk: blk.hide_viewport = True; blk.hide_render = True
old = bpy.data.collections.get('Grimble_Cartoon')
if old:
    for o in list(old.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(old)
col = bpy.data.collections.new('Grimble_Cartoon')
bpy.context.scene.collection.children.link(col)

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

# ================= BASE =================
cyl('Base_rim', 'rim', (0, 0, 0.03), 0.425, 0.06, verts=96)
bpy.context.active_object.modifiers.new('Bevel', 'BEVEL').width = 0.012
cyl('Base_top', 'earth', (0, 0, 0.061), 0.405, 0.004, verts=96)
sphere('Base_rock', 'stone', (-0.25, 0.15, 0.08), (0.075, 0.06, 0.045), seg=16)
for i, (x, y, h, rz) in enumerate([(-0.3, -0.05, 0.07, 0), (-0.2, 0.28, 0.06, 0.5), (0.05, 0.33, 0.05, 1.0), (0.3, 0.12, 0.065, 2.0), (-0.12, -0.3, 0.05, 2.5)]):
    for k, (dx, dy, tilt) in enumerate([(0, 0, 0), (0.015, 0.01, 18), (-0.014, 0.008, -18)]):
        cone(f'Base_grass_{i}_{k}', 'grass', (x + dx, y + dy, 0.062 + h / 2), 0.012, 0.0, h, (R(tilt), R(tilt * 0.6), rz))
for i in range(4):
    coin(f'Base_stack_{i}', (0.23, -0.15, 0.068 + i * 0.011), (0, 0, i * 0.7), 0.04)
for i, (x, y) in enumerate([(0.15, -0.27), (0.3, -0.05), (0.08, -0.33)]):
    coin(f'Base_coin_{i}', (x, y, 0.068), (R(6), 0, i))
coin('Base_coin_big', (0.31, -0.2, 0.115), (R(70), 0, R(-40)), 0.055)

# ================= LEGS / BOOTS =================
for s, sd in ((-1, 'L'), (1, 'R')):
    taper(f'Leg_{sd}', 'plum', (0.085 * s, 0.0, 0.17), (0.07 * s, 0.0, 0.31), 0.042, 0.058)
    sphere(f'Boot_{sd}', 'leather', (0.09 * s, -0.035, 0.105), (0.068, 0.105, 0.052))
    curve(f'Boot_{sd}_toe', 'leather', [(0.09 * s, -0.1, 0.1), (0.092 * s, -0.16, 0.11), (0.094 * s, -0.19, 0.14), (0.094 * s, -0.175, 0.17)], 0.03, [1.1, 0.8, 0.5, 0.25])
    torus(f'Boot_{sd}_cuff', 'yellow', (0.086 * s, -0.01, 0.16), 0.05, 0.016)

# ================= COAT / BODY =================
cone('Coat', 'coat', (0, 0.0, 0.43), 0.19, 0.115, 0.32)
sphere('Coat_shoulders', 'coat', (0, 0.0, 0.57), (0.15, 0.115, 0.06))
torus('Coat_hem', 'gold', (0, 0, 0.275), 0.188, 0.013)
for s, sd in ((-1, 'L'), (1, 'R')):
    taper(f'Coat_tail_{sd}', 'coat', (0.07 * s, 0.1, 0.38), (0.11 * s, 0.19, 0.2), 0.045, 0.06, cap=False)
    sphere(f'Coat_tail_{sd}_end', 'gold', (0.11 * s, 0.19, 0.2), (0.064, 0.064, 0.014), (R(-30), R(10 * s), 0))
sphere('Belly', 'cream', (0, -0.105, 0.44), (0.085, 0.05, 0.12))
cone('Chest_tuft', 'cream', (0, -0.11, 0.55), 0.05, 0.0, 0.07, (R(180), 0, 0))
for s in (-1, 1):
    for k, z in enumerate((0.38, 0.45, 0.52)):
        sphere(f'Button_{s}_{k}', 'gold', (0.085 * s, -0.115 + abs(z - 0.45) * 0.1, z), (0.014, 0.01, 0.014), seg=16)
torus('Sash', 'red', (0, 0, 0.335), 0.172, 0.03, (R(8), R(-6), 0), (1, 0.85, 1))
sphere('Sash_knot', 'red', (0.16, -0.08, 0.32), (0.04, 0.035, 0.035))
taper('Sash_end_a', 'red', (0.17, -0.09, 0.31), (0.2, -0.12, 0.2), 0.026, 0.012, cap=False)
taper('Sash_end_b', 'red', (0.16, -0.1, 0.31), (0.15, -0.15, 0.21), 0.024, 0.01, cap=False)
sphere('Purse', 'plum', (-0.17, -0.06, 0.29), (0.055, 0.05, 0.065))
torus('Purse_tie', 'gold', (-0.17, -0.06, 0.345), 0.028, 0.008)
for k, (dx, dz, rx) in enumerate([(0, 0, 25), (0.018, -0.005, 40), (-0.018, -0.006, 10)]):
    coin(f'Purse_coin_{k}', (-0.17 + dx, -0.075, 0.37 + dz), (R(rx), R(10 * k), 0), 0.026)
torus('Scarf', 'yellow', (0, -0.01, 0.615), 0.1, 0.042, (R(-8), 0, 0), (1, 0.95, 0.8))
taper('Scarf_tail', 'yellow', (-0.08, 0.06, 0.6), (-0.13, 0.14, 0.47), 0.035, 0.025)

# ================= ARMS =================
sphere('Shoulder_L', 'coat', (-0.165, 0.0, 0.56), (0.06, 0.06, 0.055))
sphere('Shoulder_R', 'coat', (0.165, 0.0, 0.56), (0.06, 0.06, 0.055))
taper('Arm_L_upper', 'coat', (-0.17, 0.0, 0.55), (-0.18, -0.12, 0.45), 0.048, 0.04)
taper('Arm_L_lower', 'coat', (-0.18, -0.12, 0.45), (-0.08, -0.25, 0.48), 0.04, 0.036)
torus('Cuff_L', 'gold', (-0.085, -0.245, 0.48), 0.038, 0.012, (R(90), 0, R(-50)))
sphere('Paw_L', 'fur', (-0.05, -0.29, 0.485), (0.058, 0.05, 0.055))
sphere('Paw_L_thumb', 'fur', (-0.03, -0.32, 0.51), (0.022, 0.02, 0.025))
taper('Arm_R_upper', 'coat', (0.17, 0.0, 0.55), (0.21, -0.07, 0.43), 0.048, 0.04)
taper('Arm_R_lower', 'coat', (0.21, -0.07, 0.43), (0.17, -0.18, 0.37), 0.04, 0.036)
torus('Cuff_R', 'gold', (0.165, -0.19, 0.365), 0.038, 0.012, (R(60), R(-20), 0))
sphere('Paw_R', 'fur', (0.155, -0.215, 0.355), (0.056, 0.052, 0.055))

# ================= BOW, ARROWS, QUIVER =================
bow = [(-0.37, -0.13, 0.1), (-0.31, -0.22, 0.17), (-0.2, -0.3, 0.32), (-0.05, -0.31, 0.485), (0.11, -0.3, 0.66), (0.23, -0.22, 0.82), (0.3, -0.13, 0.92)]
curve('Bow', 'wood', bow, 0.022, [0.45, 0.8, 1.0, 1.2, 1.0, 0.8, 0.45])
cyl('Bow_grip', 'gold', (-0.05, -0.31, 0.485), 0.03, 0.07, (R(90), R(-42), 0), 24)
for k, p in enumerate((bow[0], bow[-1])):
    sphere(f'Bow_nock_{k}', 'gold', p, (0.018, 0.018, 0.018), seg=16)
curve('Bowstring', 'string', [(-0.35, -0.17, 0.12), (0.28, -0.17, 0.9)], 0.003, kind='POLY')
a0, a1 = Vector((0.07, -0.33, 0.15)), Vector((0.21, -0.2, 0.57))
taper('Arrow_shaft', 'wood', tuple(a0), tuple(a1), 0.008, 0.008, cap=False)
d = (a0 - a1).normalized()
cone('Arrow_tip', 'coin', tuple(a0 + d * 0.035), 0.024, 0.0, 0.07).rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
for k, off in enumerate((-0.016, 0.016)):
    sphere(f'Arrow_fletch_{k}', 'red', tuple(a1 + Vector((off, 0.005, 0.0))), (0.006, 0.022, 0.045), (R(-35), 0, 0), seg=12)
cyl('Quiver', 'plum', (0.08, 0.16, 0.55), 0.055, 0.32, (R(-18), R(22), 0))
torus('Quiver_rim', 'gold', (0.115, 0.21, 0.7), 0.056, 0.012, (R(-18), R(22), 0))
for k, (dx, dy) in enumerate([(0, 0), (0.028, 0.012), (-0.02, 0.025)]):
    cone(f'Quiver_tip_{k}', 'coin', (0.125 + dx, 0.22 + dy, 0.76), 0.017, 0.0, 0.055, (R(-18), R(22), 0))
torus('Quiver_strap', 'leather', (0, 0.02, 0.5), 0.175, 0.011, (R(10), R(-38), 0), (1, 0.75, 1.2))

# ================= TAIL =================
tail = [(0.0, 0.13, 0.33), (0.05, 0.28, 0.24), (0.2, 0.32, 0.27), (0.29, 0.25, 0.4), (0.27, 0.17, 0.5), (0.2, 0.15, 0.53)]
curve('Tail', 'fur', tail, 0.03, [1.0, 0.95, 0.9, 0.8, 0.65, 0.4])
for k, t in enumerate((0.3, 0.55)):
    p = Vector(tail[2]).lerp(Vector(tail[3]), t) if k else Vector(tail[1]).lerp(Vector(tail[2]), 0.6)
    sphere(f'Tail_stripe_{k}', 'fur_dk', tuple(p), (0.033, 0.033, 0.012), (R(70), 0, R(40 + 30 * k)), seg=16)

# ================= HEAD =================
H = Vector((0, -0.01, 0.79))
sphere('Head', 'fur', tuple(H), (0.165, 0.14, 0.13))
for s, sd in ((-1, 'L'), (1, 'R')):
    for k, (z, ln) in enumerate(((0.765, 0.1), (0.715, 0.08))):
        cone(f'Cheek_tuft_{sd}_{k}', 'fur', (0.15 * s, -0.035, z), 0.045, 0.0, ln, (0, R(110 * s), 0))
    sphere(f'Muzzle_{sd}', 'cream', (0.036 * s, -0.13, 0.745), (0.046, 0.036, 0.034))
    # big cartoon eyes with a smug half-lid
    sphere(f'Eye_{sd}_white', 'white', (0.06 * s, -0.118, 0.81), (0.043, 0.022, 0.05), (0, 0, R(-12 * s)))
    sphere(f'Eye_{sd}_iris', 'eye', (0.057 * s, -0.135, 0.803), (0.027, 0.01, 0.033))
    sphere(f'Eye_{sd}_pupil', 'pupil', (0.056 * s, -0.142, 0.803), (0.008, 0.005, 0.025), seg=12)
    sphere(f'Eye_{sd}_shine', 'white', (0.048 * s, -0.146, 0.82), (0.008, 0.004, 0.008), seg=12)
    sphere(f'Eye_{sd}_lid', 'fur', (0.06 * s, -0.122, 0.853), (0.05, 0.03, 0.02), (R(-14), R(-10 * s), 0))
    cone(f'Brow_{sd}', 'fur_dk', (0.064 * s, -0.127, 0.866), 0.015, 0.004, 0.064, (0, R(42 if s > 0 else -76), 0))  # angled to read smug from the board camera
    # ears: big, pink inside, cream tufts
    cone(f'Ear_{sd}', 'fur', (0.112 * s, 0.0, 0.925), 0.068, 0.005, 0.17, (R(-6), R(24 * s), 0))
    cone(f'Ear_{sd}_inner', 'pink', (0.108 * s, -0.025, 0.92), 0.042, 0.003, 0.12, (R(-6), R(24 * s), 0))
    cone(f'Ear_{sd}_tuft', 'cream', (0.142 * s, -0.01, 0.99), 0.012, 0.0, 0.05, (R(-6), R(30 * s), 0))
sphere('Chin', 'cream', (0, -0.11, 0.708), (0.04, 0.03, 0.025))
sphere('Nose', 'pink', (0, -0.158, 0.772), (0.024, 0.016, 0.015))
curve('Mouth', 'pupil', [(-0.035, -0.166, 0.738), (0.0, -0.176, 0.733), (0.04, -0.172, 0.742), (0.07, -0.156, 0.768), (0.078, -0.148, 0.782)], 0.0065, [0.5, 1.0, 1.0, 0.85, 0.4])
sphere('Smirk_cheek', 'cream', (0.06, -0.133, 0.758), (0.03, 0.022, 0.022), seg=16)
cone('Fang', 'white', (0.03, -0.176, 0.73), 0.008, 0.0, 0.02, (R(180), 0, 0))
for k, x in enumerate((-0.035, 0.0, 0.035)):
    sphere(f'Head_stripe_{k}', 'fur_dk', (x, -0.105, 0.885 - abs(x) * 0.4), (0.011, 0.02, 0.032), (R(-40), 0, R(x * 300)), seg=16)
for s, sd in ((-1, 'L'), (1, 'R')):
    for k, dz in enumerate((0.012, -0.01)):
        curve(f'Whisker_{sd}_{k}', 'pupil', [(0.07 * s, -0.15, 0.75 + dz), (0.14 * s, -0.16, 0.755 + dz * 1.6), (0.2 * s, -0.15, 0.765 + dz * 2.2)], 0.0028, [1, 0.8, 0.3])

# ================= HAT =================
cyl('Hat_brim', 'plum', (0, 0.02, 0.92), 0.15, 0.018, (R(-10), R(4), 0), 64)
cone('Hat_crown', 'plum', (0, 0.025, 0.975), 0.1, 0.075, 0.11, (R(-12), R(4), 0))
sphere('Hat_top', 'plum', (0, 0.037, 1.03), (0.075, 0.075, 0.025))
torus('Hat_band', 'gold', (0, 0.017, 0.94), 0.098, 0.013, (R(-12), R(4), 0))
coin('Hat_badge', (0, -0.08, 0.955), (R(78), 0, 0), 0.032)
curve('Hat_feather', 'red', [(0.07, 0.05, 0.955), (0.11, 0.09, 1.0), (0.13, 0.14, 1.03), (0.14, 0.19, 1.04)], 0.02, [0.5, 1.0, 0.75, 0.2])

# ================= HEAD RIG: bigger head, tilted up and turned toward the board camera =================
neck = bpy.data.objects.new('Head_pivot', None); col.objects.link(neck)
neck.location = (0, -0.01, 0.64); neck.empty_display_size = 0.05
bpy.context.view_layer.update()
HEAD_PARTS = ('Head', 'Cheek_', 'Muzzle_', 'Eye_', 'Brow_', 'Ear_', 'Chin', 'Nose', 'Mouth', 'Fang', 'Whisker_', 'Hat_', 'Smirk_')
for o in list(col.objects):
    if o is not neck and o.name.startswith(HEAD_PARTS) and o.name != 'Head_pivot':
        o.parent = neck; o.matrix_parent_inverse = neck.matrix_world.inverted()
neck.scale = (1.18, 1.18, 1.18)
neck.rotation_euler = (R(-14), 0, R(22))

# ================= INK OUTLINES (inverted hull) =================
SKIP = ('Eye_', 'Whisker_', 'Bowstring', 'Mouth', 'Head_stripe', 'Tail_stripe', 'Base_grass', 'Button_', 'Base_top', 'Fang')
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
for n in ('GRB_Key', 'GRB_Fill', 'GRB_Rim'):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)

def sun(name, colr, energy, direction, angle=0.1):
    ld = bpy.data.lights.new(name, 'SUN'); ld.color = hexc(colr)[:3]; ld.energy = energy; ld.angle = angle
    o = bpy.data.objects.new(name, ld); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Vector(direction).normalized().to_track_quat('-Z', 'Y').to_euler()
    return o

sun('GRB_Key', '#ffd9a0', 4.0, (0.6, 0.6, -1.0), 0.15)
sun('GRB_Fill', '#3a4a6a', 0.6, (-0.7, -0.5, -0.4), 1.0)
sun('GRB_Rim', '#ffc27a', 1.5, (0.1, -1.0, -0.35), 0.1)

sc = bpy.context.scene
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

print('Grimble cartoon built:', len(col.all_objects), 'objects')
