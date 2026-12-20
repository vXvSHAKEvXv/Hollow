# Hollow Crown - Grimble, Coin-Counter of the Crossroads: miniature blockout.
# Beast faction, Ranger class (cat-folk). See ART_DIRECTION.md.
# Units: 1 Blender unit = 1 board tile. Figure faces -Y.
import bpy, math
from mathutils import Vector

def hexc(h, a=1.0):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*lin, a)

def mat(name, col, rough=0.6, metal=0.0, glow=None, strength=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = hexc(col)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if glow:
        for k in ('Emission Color', 'Emission'):
            if k in b.inputs: b.inputs[k].default_value = hexc(glow); break
        if 'Emission Strength' in b.inputs: b.inputs['Emission Strength'].default_value = strength
    m.diffuse_color = hexc(col)
    return m

# Palette (ART_DIRECTION.md, Beast faction + core gold)
M = {
    'fur':     mat('GRB_fur', '#6b4423', 0.8),
    'furlite': mat('GRB_fur_light', '#c98a46', 0.8),
    'leather': mat('GRB_leather', '#3a2412', 0.5),
    'cloth':   mat('GRB_cloth', '#c98a46', 0.85),
    'gold':    mat('GRB_gold', '#d9a94a', 0.35, 0.45),
    'goldglow':mat('GRB_gold_glow', '#f3d48a', 0.3, 0.45, '#ffb35c', 1.5),
    'eye':     mat('GRB_eye', '#ffb35c', 0.3, 0.0, '#ffb35c', 6.0),
    'dark':    mat('GRB_dark', '#1a120c', 0.6),
    'wood':    mat('GRB_wood', '#5a3a1e', 0.7),
    'string':  mat('GRB_string', '#e6dcc4', 0.7),
    'rim':     mat('GRB_base_rim_ally', '#59c46a', 0.45),
    'earth':   mat('GRB_base_earth', '#3a2412', 0.95),
    'stone':   mat('GRB_base_stone', '#5c5148', 0.9),
}

# Clean start: remove the startup cube and light, keep nothing from a previous run
for n in ('Cube', 'Light'):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
old = bpy.data.collections.get('Grimble_Blockout')
if old:
    for o in list(old.all_objects): bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.collections.remove(old)
col = bpy.data.collections.new('Grimble_Blockout')
bpy.context.scene.collection.children.link(col)

def put(o, m, name, smooth=True):
    o.name = name
    for c in list(o.users_collection): c.objects.unlink(o)
    col.objects.link(o)
    if o.data and hasattr(o.data, 'materials'):
        o.data.materials.clear(); o.data.materials.append(M[m])
    if smooth and o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = True
    return o

def sphere(name, m, loc, scale, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=loc)
    o = bpy.context.active_object; o.scale = scale
    return put(o, m, name)

def cyl(name, m, loc, r, depth, rot=(0, 0, 0), verts=24, smooth=True):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    return put(bpy.context.active_object, m, name, smooth)

def cone(name, m, loc, r1, r2, depth, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    return put(bpy.context.active_object, m, name)

def torus(name, m, loc, R, r, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale
    return put(o, m, name)

def limb(name, m, a, b, r):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=r, depth=d.length, location=(a + b) / 2)
    o = bpy.context.active_object
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    put(o, m, name)
    sphere(name + '_joint', m, tuple(a), (r, r, r), 16)
    return o

def curve(name, m, pts, bevel, kind='NURBS', taper=None):
    cd = bpy.data.curves.new(name, 'CURVE'); cd.dimensions = '3D'
    cd.bevel_depth = bevel; cd.bevel_resolution = 4; cd.use_fill_caps = True
    sp = cd.splines.new(kind); sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts): p.co = (*c, 1)
    if kind == 'NURBS': sp.use_endpoint_u = True; sp.order_u = min(4, len(pts))
    o = bpy.data.objects.new(name, cd); col.objects.link(o)
    cd.materials.append(M[m])
    return o

def coin(name, loc, rot=(0, 0, 0), r=0.035, glow=False):
    return cyl(name, 'goldglow' if glow else 'gold', loc, r, r * 0.25, rot, 20, False)

# ---- Base: 85% of a tile, ally rim, Beast earth top
base = cyl('Base_rim', 'rim', (0, 0, 0.03), 0.425, 0.06, verts=64, smooth=False)
bv = base.modifiers.new('Bevel', 'BEVEL'); bv.width = 0.012; bv.segments = 3
cyl('Base_top', 'earth', (0, 0, 0.061), 0.405, 0.004, verts=64, smooth=False)
sphere('Base_rock_a', 'stone', (-0.24, 0.16, 0.075), (0.07, 0.055, 0.04), 12)
sphere('Base_rock_b', 'stone', (-0.17, 0.25, 0.07), (0.04, 0.035, 0.03), 12)
# coin spill on the base (his story: the coin-counter)
for i, (x, y, rz) in enumerate([(0.2, -0.17, 0.2), (0.25, -0.1, 0.9), (0.17, -0.26, 1.7), (0.28, -0.2, 2.4), (0.22, -0.13, 0.5)]):
    coin(f'Base_coin_{i}', (x, y, 0.066 + 0.008 * (i % 2)), (0, 0, rz))
coin('Base_coin_big', (0.29, -0.02, 0.11), (math.radians(70), 0, math.radians(-30)), 0.055, True)

# ---- Legs and boots
for s, side in ((-1, 'L'), (1, 'R')):
    sphere(f'Boot_{side}', 'leather', (0.075 * s, -0.02, 0.1), (0.065, 0.1, 0.05), 16)
    limb(f'Leg_{side}', 'cloth', (0.075 * s, 0.0, 0.12), (0.07 * s, 0.0, 0.33), 0.05)

# ---- Torso: tunic, belt, coin purses
sphere('Torso', 'cloth', (0, 0, 0.45), (0.16, 0.125, 0.17))
sphere('Vest', 'leather', (0, 0.01, 0.49), (0.165, 0.13, 0.12))
torus('Belt', 'leather', (0, 0, 0.355), 0.155, 0.022, scale=(1, 0.8, 1))
cyl('Belt_buckle', 'gold', (0, -0.128, 0.355), 0.03, 0.012, (math.radians(90), 0, 0))
for s, side in ((-1, 'L'), (1, 'R')):
    sphere(f'Purse_{side}', 'leather', (0.15 * s, -0.06, 0.31), (0.055, 0.05, 0.065), 16)
    coin(f'Purse_{side}_coin', (0.15 * s, -0.07, 0.375), (math.radians(20), math.radians(15 * s), 0), 0.03, True)
torus('Scarf', 'furlite', (0, 0, 0.62), 0.1, 0.035, scale=(1, 0.9, 0.8))

# ---- Arms: left grips the bow across the body, right holds a gilded arrow
sphere('Shoulder_L', 'leather', (-0.16, 0.0, 0.58), (0.06, 0.06, 0.05), 16)
sphere('Shoulder_R', 'leather', (0.16, 0.0, 0.58), (0.06, 0.06, 0.05), 16)
limb('Arm_L_upper', 'fur', (-0.17, 0.0, 0.56), (-0.16, -0.12, 0.45), 0.04)
limb('Arm_L_lower', 'fur', (-0.16, -0.12, 0.45), (-0.05, -0.21, 0.48), 0.036)
sphere('Hand_L', 'fur', (-0.04, -0.22, 0.48), (0.05, 0.05, 0.05), 16)
limb('Arm_R_upper', 'fur', (0.17, 0.0, 0.56), (0.19, -0.08, 0.43), 0.04)
limb('Arm_R_lower', 'fur', (0.19, -0.08, 0.43), (0.14, -0.18, 0.36), 0.036)
sphere('Hand_R', 'fur', (0.135, -0.19, 0.35), (0.05, 0.05, 0.05), 16)

# ---- Longbow held across the body (Ranger silhouette), diagonal lower-left to upper-right
bow_lo, bow_hi = (-0.3, -0.17, 0.14), (0.26, -0.17, 0.92)
curve('Bow', 'wood', [bow_lo, (-0.2, -0.28, 0.34), (-0.04, -0.27, 0.49), (0.12, -0.28, 0.68), bow_hi], 0.021)
cyl('Bow_grip', 'gold', (-0.04, -0.24, 0.485), 0.022, 0.06, (math.radians(90), math.radians(-35), 0))
curve('Bowstring', 'string', [bow_lo, bow_hi], 0.003, 'POLY')
# gilded arrow in the right hand, pointing down at a lazy angle
a0, a1 = Vector((0.06, -0.24, 0.16)), Vector((0.2, -0.15, 0.56))
limb('Arrow_shaft', 'wood', tuple(a0), tuple(a1), 0.008)
d = (a0 - a1).normalized()
tip = cone('Arrow_tip', 'goldglow', tuple(a0 + d * 0.03), 0.02, 0.0, 0.06)
tip.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
for i, off in enumerate((-0.012, 0.012)):
    f = sphere(f'Arrow_fletch_{i}', 'furlite', tuple(a1 + Vector((off, 0, -0.02))), (0.006, 0.02, 0.04), 8)

# ---- Quiver on the back with gold-tipped arrows
q = cyl('Quiver', 'leather', (0.07, 0.14, 0.52), 0.05, 0.3, (math.radians(-15), math.radians(20), 0))
torus('Quiver_strap', 'leather', (0, 0.02, 0.52), 0.17, 0.012, (math.radians(10), math.radians(-35), 0), (1, 0.75, 1.2))
for i, (dx, dy) in enumerate([(0, 0), (0.025, 0.015), (-0.02, 0.02)]):
    cone(f'Quiver_arrow_{i}', 'goldglow', (0.12 + dx, 0.18 + dy, 0.72), 0.014, 0.0, 0.05, (math.radians(-15), math.radians(20), 0))

# ---- Tail, curling up behind
curve('Tail', 'fur', [(0.0, 0.12, 0.34), (0.06, 0.27, 0.24), (0.2, 0.3, 0.3), (0.26, 0.24, 0.45), (0.21, 0.19, 0.52)], 0.024)
sphere('Tail_tip', 'furlite', (0.21, 0.19, 0.52), (0.03, 0.03, 0.03), 12)

# ---- Head: big cat head (heroic miniature proportions)
sphere('Head', 'fur', (0, -0.01, 0.77), (0.13, 0.115, 0.11))
sphere('Cheek_L', 'fur', (-0.085, -0.04, 0.73), (0.06, 0.05, 0.045), 16)
sphere('Cheek_R', 'fur', (0.085, -0.04, 0.73), (0.06, 0.05, 0.045), 16)
sphere('Muzzle', 'furlite', (0, -0.105, 0.735), (0.06, 0.035, 0.035), 16)
sphere('Nose', 'dark', (0, -0.135, 0.755), (0.016, 0.012, 0.01), 12)
for s, side in ((-1, 'L'), (1, 'R')):
    sphere(f'Eye_{side}', 'eye', (0.048 * s, -0.098, 0.785), (0.026, 0.016, 0.022), 16)
    ear = cone(f'Ear_{side}', 'fur', (0.095 * s, 0.0, 0.88), 0.05, 0.004, 0.12, (0, math.radians(28 * s), 0))
    cone(f'Ear_{side}_inner', 'furlite', (0.093 * s, -0.018, 0.875), 0.03, 0.002, 0.08, (0, math.radians(28 * s), 0))
    for k, (dz, ang) in enumerate(((0.0, 8), (-0.02, -6))):
        w = limb(f'Whisker_{side}_{k}', 'string', (0.05 * s, -0.12, 0.735 + dz), (0.15 * s, -0.135, 0.745 + dz + math.radians(ang) * 0.1), 0.003)

# ---- Merchant's cap (Ranger "hood or cap"), ears poking through, gold coin badge
sphere('Cap', 'leather', (0, 0.0, 0.85), (0.125, 0.12, 0.06))
torus('Cap_brim', 'leather', (0, -0.01, 0.83), 0.12, 0.02, (math.radians(-12), 0, 0), (1.05, 1, 1))
sphere('Cap_flop', 'leather', (-0.03, 0.08, 0.89), (0.08, 0.07, 0.045), 16)
coin('Cap_badge', (0, -0.12, 0.86), (math.radians(80), 0, 0), 0.03, True)
curve('Cap_feather', 'cloth', [(0.06, 0.06, 0.88), (0.11, 0.1, 0.94), (0.12, 0.16, 0.98)], 0.014)

# ---- Lighting per ART_DIRECTION.md
for n in ('GRB_Key', 'GRB_Fill', 'GRB_Rim'):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)

def sun(name, colr, energy, direction, angle=0.2):
    ld = bpy.data.lights.new(name, 'SUN'); ld.color = hexc(colr)[:3]; ld.energy = energy; ld.angle = angle
    o = bpy.data.objects.new(name, ld); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Vector(direction).normalized().to_track_quat('-Z', 'Y').to_euler()
    return o

# camera looks from (+x, -y); screen-right is (1,1,0). Key from upper-left of screen, warm 3200K-ish
sun('GRB_Key', '#ffd9a0', 5.0, (0.6, 0.6, -1.0), 0.35)
sun('GRB_Fill', '#3a4a6a', 0.8, (-0.7, -0.5, -0.4), 1.0)
sun('GRB_Rim', '#ffc27a', 2.0, (0.1, -1.0, -0.35), 0.1)

w = bpy.context.scene.world or bpy.data.worlds.new('World'); bpy.context.scene.world = w
w.use_nodes = True
bg = w.node_tree.nodes.get('Background')
if bg: bg.inputs[0].default_value = hexc('#0c0a0e'); bg.inputs[1].default_value = 1.0

# ---- Isometric-style camera framing the miniature
cam = bpy.data.objects.get('Camera')
if not cam:
    cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); bpy.context.scene.collection.objects.link(cam)
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.35
target = Vector((0, 0, 0.47))
cam.location = target + Vector((1, -1, 1.15)).normalized() * 6
cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
bpy.context.scene.camera = cam

sc = bpy.context.scene
for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try: sc.render.engine = eng; break
    except Exception: pass
sc.render.resolution_x = sc.render.resolution_y = 1024
sc.render.film_transparent = True
try: sc.view_settings.view_transform = 'AgX'
except Exception: pass

for scr in bpy.data.screens:
    for a in scr.areas:
        if a.type == 'VIEW_3D':
            sp = a.spaces.active
            sp.shading.type = 'RENDERED'; sp.overlay.show_overlays = False
            sp.region_3d.view_perspective = 'CAMERA'
print('Grimble blockout built:', len(col.all_objects), 'objects')
