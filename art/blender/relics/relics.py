# Hollow Crown relic models: one small cartoon object per relic, in the same toon style as the units.
# Run in Blender's Python console (Hollow Assets\relics\relics.py):
#   RELICS = ['warbanner', ...]   (optional; default: every relic below)
#   exec(compile(open(P, encoding='utf-8').read(), P, 'exec'))
# Each relic renders to relics\<id>_render.png (512 px, transparent). Results go to relics\build_log.txt.
import bpy, math, os, time, traceback
from mathutils import Vector, Matrix

HA = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets')
OUT = os.path.join(HA, 'relics')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(HA, 'tools', _f), encoding='utf-8').read(), _f, 'exec'))

MATS = {
    'gold': ('#f2c04a', 0.5), 'gold_dk': ('#c08a2a', 0.3), 'coin': ('#f5c94e', 0.6), 'silver': ('#dfe6f0', 0.7),
    'steel': ('#c9d3e0', 0.6), 'iron': ('#5d6478', 0.3), 'black': ('#2a2230', 0.2),
    'wood': ('#a2673a',), 'wood_dk': ('#6b3f22',), 'leather': ('#8a5a3a', 0.1), 'leather_dk': ('#5e3a26',),
    'red': ('#d8453a',), 'crimson': ('#a3203a', 0.2), 'blue': ('#3b6fd6',), 'navy': ('#27407e',),
    'purple': ('#7b4fc8',), 'green': ('#4fae4a',), 'leaf': ('#7bd36a',), 'orange': ('#f08a2a',),
    'parch': ('#f0dfb4',), 'parch_dk': ('#cdb17a',), 'bone': ('#efe6cf',), 'white': ('#f6f2ea',),
    'stone': ('#8f8a98',), 'stone_dk': ('#5f5a68',), 'fur': ('#9aa0aa',), 'pink': ('#ff8fa6',),
    'blood': ('#c21f3a', 0.4, '#ff3a4a', 0.4), 'glass': ('#bdf0ff', 0.8, '#7fdcff', 0.35),
    'mana': ('#5fa8ff', 0.5, '#4f9bff', 1.2), 'fire': ('#ff7a2f', 0.0, '#ff8a3a', 1.6),
    'ember': ('#ffd25a', 0.0, '#ffc23a', 2.2), 'soul': ('#9cffd8', 0.0, '#6dffc4', 1.4),
    'rune': ('#c77bff', 0.0, '#b25bff', 1.8), 'holy': ('#fff1b0', 0.0, '#ffe27a', 1.6),
    'void': ('#140c1e', 0.0, '#6a2cc2', 0.5), 'magma': ('#d8342a', 0.2, '#ff3a1a', 0.35), 'egg': ('#d9c2ff', 0.2),
    'r_red': ('#ff4a4a', 0, '#ff4a4a', 1.2), 'r_orange': ('#ff9a3a', 0, '#ff9a3a', 1.2), 'r_yellow': ('#ffe14a', 0, '#ffe14a', 1.2),
    'r_green': ('#5aff7a', 0, '#5aff7a', 1.2), 'r_blue': ('#4aa8ff', 0, '#4aa8ff', 1.2), 'r_violet': ('#b05aff', 0, '#b05aff', 1.2),
}
SKIP = ('Tiny_', 'Pip_', 'Line_', 'Spark_', 'Glow_', 'Eye_', 'Rune_')   # small details: no ink outline


# ---------- small shape helpers ----------
def ncyl(name, m, loc, r, depth, verts, rot=(0, 0, 0), scale=(1, 1, 1)):
    """Cylinder with an exact vertex count (3 = triangular prism, 6 = hex crystal)."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale; put(o, m, name)
    for p in o.data.polygons: p.use_smooth = False
    return o

def ncone(name, m, loc, r1, r2, depth, verts, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale; put(o, m, name)
    for p in o.data.polygons: p.use_smooth = False
    return o

def gem(name, m, c, r, verts=6, rot=(0, 0, 0)):
    """Faceted gem: a short crown cone over a deep pavilion cone."""
    x, y, z = c
    a = ncone(name, m, (x, y, z + r * 0.25), r, r * 0.55, r * 0.5, verts)
    b = ncone(name + '_pav', m, (x, y, z - r * 0.5), r * 0.02, r, r * 1.0, verts)
    for o in (a, b):
        if rot != (0, 0, 0):
            o.rotation_euler = rot
    return a

def front_disc(name, m, c, r, t=0.02, y_sign=-1):
    """Disc whose flat face points at -Y (toward the viewer after the relic is turned)."""
    return cyl(name, m, c, r, t, (R(90), 0, 0), 40)

def slab(name, m, pts, t, y=0.0, bevel=0.012):
    """Flat shape from a 2D outline in the XZ plane (x, z), `t` thick along Y and centred on y."""
    n = len(pts)
    verts = [(x, y - t / 2, z) for x, z in pts] + [(x, y + t / 2, z) for x, z in pts]
    faces = [list(range(n))[::-1], list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    o = bpy.data.objects.new(name, me); col.objects.link(o)
    put(o, m, name)
    for p in o.data.polygons: p.use_smooth = False
    if bevel:
        bv = o.modifiers.new('Bevel', 'BEVEL'); bv.width = bevel; bv.segments = 2; bv.limit_method = 'ANGLE'
    return o

def group(parts, pivot, rot):
    piv = bpy.data.objects.new(parts[0].name + '_grp', None); col.objects.link(piv); piv.location = pivot
    bpy.context.view_layer.update()
    for o in parts: parent_keep(o, piv)
    piv.rotation_euler = rot
    bpy.context.view_layer.update()
    return piv

def feather_pts(length, width, lean=0.8, steps=10, t0=0.12):
    left, right = [], []
    for k in range(steps + 1):
        t = t0 + (1 - t0) * k / steps
        w = width * math.sin(math.pi * min(1.0, t * 1.05)) ** 0.7
        right.append((w, t * length)); left.append((-w * lean, t * length))
    return right + left[::-1]

def axe_blade(prefix, c, size=1.0, rot=(0, 0, 0), haft_len=0.92):
    x, y, z = c
    S = size
    parts = [taper(prefix + '_haft', 'wood_dk', (x, y, z), (x, y, z + haft_len), 0.022, 0.018, cap=False)]
    blade = [(0.02, 0.88), (0.14, 0.9), (0.3, 0.99), (0.37, 0.8), (0.38, 0.62), (0.3, 0.43), (0.14, 0.52), (0.02, 0.55)]
    parts.append(slab(prefix + '_blade', 'steel', [(x + bx * S, z + (bz - 0.5) * S + haft_len * 0.5 + 0.12) for bx, bz in blade], 0.035, y))
    edge = [(0.3, 0.99), (0.37, 0.8), (0.38, 0.62), (0.3, 0.43), (0.33, 0.5), (0.345, 0.62), (0.34, 0.8), (0.31, 0.92)]
    parts.append(slab(prefix + '_edge', 'white', [(x + bx * S, z + (bz - 0.5) * S + haft_len * 0.5 + 0.12) for bx, bz in edge], 0.04, y, bevel=0.004))
    parts.append(box(prefix + '_collar', 'iron', (x, y, z + haft_len * 0.5 + 0.12 + 0.2 * S), (0.06, 0.05, 0.36 * S), bevel=0.012))
    parts.append(cone(prefix + '_spike', 'iron', (x - 0.07, y, z + haft_len * 0.5 + 0.12 + 0.22 * S), 0.035, 0.0, 0.11, (0, R(-90), 0), (1, 0.5, 1)))
    if rot != (0, 0, 0):
        group(parts, c, rot)
    return parts

def rotate_group(prefix, pivot, rot):
    piv = bpy.data.objects.new(prefix + 'pivot', None); col.objects.link(piv); piv.location = pivot
    bpy.context.view_layer.update()
    for o in [o for o in col.objects if o.name.startswith(prefix) and o is not piv and o.parent is None]:
        parent_keep(o, piv)
    piv.rotation_euler = rot
    bpy.context.view_layer.update()

def flame(prefix, m, c, s, inner=None):
    x, y, z = c
    sphere(prefix, m, (x, y, z), (s, s, s), seg=20)
    cone(prefix + '_tip', m, (x, y, z + s * 1.3), s * 0.95, 0.0, s * 2.2)
    if inner:
        sphere('Glow_' + prefix, inner, (x, y - s * 0.5, z - s * 0.1), (s * 0.55, s * 0.55, s * 0.55), seg=16)
        cone('Glow_' + prefix + '_t', inner, (x, y - s * 0.5, z + s * 0.7), s * 0.5, 0.0, s * 1.2)

def heart(prefix, m, c, s):
    x, y, z = c
    sphere(prefix + '_L', m, (x - s * 0.5, y, z), (s * 0.62, s * 0.5, s * 0.62), seg=24)
    sphere(prefix + '_R', m, (x + s * 0.5, y, z), (s * 0.62, s * 0.5, s * 0.62), seg=24)
    cone(prefix + '_pt', m, (x, y, z - s * 0.75), s * 1.05, 0.0, s * 1.3, (R(180), 0, 0), (1, 0.48, 1))

def book(prefix, cover, pages, c, w=0.34, h=0.44, t=0.11):
    x, y, z = c
    box(prefix + '_cover', cover, (x, y, z), (w, t, h), bevel=0.012)
    box(prefix + '_pages', pages, (x + 0.012, y, z), (w - 0.01, t * 0.78, h * 0.93), bevel=0.004)
    cyl(prefix + '_spine', cover, (x - w / 2, y, z), t * 0.55, h, (0, 0, 0), 24)
    for sx in (-1, 1):
        for sz in (-1, 1):
            box(f'{prefix}_corner_{sx}_{sz}', 'gold', (x + sx * (w / 2 - 0.025), y - t / 2 - 0.002, z + sz * (h / 2 - 0.025)), (0.05, 0.012, 0.05), bevel=0.006)
    return y - t / 2 - 0.006   # y of the front cover surface

def scroll(prefix, paper, roll, c, w=0.36, h=0.46):
    x, y, z = c
    box(prefix + '_paper', paper, (x, y, z), (w, 0.012, h), bevel=0.003)
    for k, zz in enumerate((z + h / 2, z - h / 2)):
        cyl(f'{prefix}_roll_{k}', roll, (x, y + 0.01, zz), 0.035, w + 0.06, (0, R(90), 0), 24)
        for sx in (-1, 1):
            sphere(f'{prefix}_knob_{k}_{sx}', 'gold', (x + sx * (w / 2 + 0.04), y + 0.01, zz), (0.022, 0.022, 0.022), seg=12)
    for i in range(5):
        box(f'Line_{prefix}_{i}', 'black', (x - 0.02, y - 0.008, z + h * 0.3 - i * 0.065), (w * (0.7 if i % 2 else 0.78), 0.003, 0.012), bevel=0.001)

def sword(prefix, blade, c, length=0.62, w=0.055, rot=(0, 0, 0), guard='gold', grip='leather'):
    """Upright sword centred on c, pointing +Z, built then rotated about c."""
    x, y, z = c
    parts = []
    parts.append(box(prefix + '_blade', blade, (x, y, z + length * 0.12), (w, 0.016, length * 0.62), bevel=0.004))
    parts.append(cone(prefix + '_tip', blade, (x, y, z + length * 0.43 + 0.04), w * 0.72, 0.0, 0.08, (0, 0, R(45)), (1, 0.3, 1)))
    parts.append(box(prefix + '_guard', guard, (x, y, z - length * 0.2), (w * 3.0, 0.04, 0.035), bevel=0.01))
    parts.append(cyl(prefix + '_grip', grip, (x, y, z - length * 0.3), 0.02, length * 0.18))
    parts.append(sphere(prefix + '_pommel', guard, (x, y, z - length * 0.4), (0.032, 0.032, 0.032), seg=16))
    if rot != (0, 0, 0):
        piv = bpy.data.objects.new(prefix + '_pivot', None); col.objects.link(piv); piv.location = c
        bpy.context.view_layer.update()
        for o in parts: parent_keep(o, piv)
        piv.rotation_euler = rot
        bpy.context.view_layer.update()
    return parts

def bag(prefix, m, tie, c, r=0.18):
    x, y, z = c
    sphere(prefix, m, (x, y, z), (r, r * 0.9, r * 0.95), seg=32)
    cone(prefix + '_neck', m, (x, y, z + r * 1.05), r * 0.45, r * 0.25, r * 0.5)
    cone(prefix + '_lip', m, (x, y, z + r * 1.4), r * 0.2, r * 0.45, r * 0.3)
    cyl(prefix + '_tie', tie, (x, y, z + r * 1.2), r * 0.3, r * 0.12)

def skull_icon(prefix, c, s, eye='black'):
    x, y, z = c
    sphere(prefix, 'bone', (x, y, z), (s, s * 0.9, s * 0.95), seg=24)
    box(prefix + '_jaw', 'bone', (x, y - s * 0.15, z - s * 0.8), (s * 1.1, s * 0.9, s * 0.55), bevel=s * 0.15)
    for sx in (-1, 1):
        sphere(f'Eye_{prefix}_{sx}', eye, (x + sx * s * 0.38, y - s * 0.78, z - s * 0.05), (s * 0.26, s * 0.12, s * 0.3), seg=12)
    cone(f'Eye_{prefix}_nose', 'black', (x, y - s * 0.85, z - s * 0.42), s * 0.12, 0.0, s * 0.2, (R(180), 0, 0), (1, 0.5, 1))

def coin_face(name, c, r=0.12, m='coin'):
    return cyl(name, m, c, r, r * 0.22, (R(90), 0, 0), 40)

def pole(prefix, base, top, r=0.018, m='wood_dk', finial='gold'):
    taper(prefix, m, base, top, r, r * 0.85)
    cone(prefix + '_finial', finial, (top[0], top[1], top[2] + 0.05), r * 2.2, 0.0, 0.1)

def cloth(name, m, c, w, h, sway=0.0):
    o = box(name, m, c, (w, 0.014, h), (0, R(sway), 0), bevel=0.004)
    return o

def lantern(prefix, glow, c, s=1.0, frame='iron', roof='iron'):
    x, y, z = c
    cyl(prefix + '_glass', glow, (x, y, z), 0.105 * s, 0.24 * s, verts=12)
    sphere('Glow_' + prefix + '_flame', 'white', (x, y - 0.1 * s, z - 0.02 * s), (0.025 * s, 0.01 * s, 0.04 * s), seg=12)
    for i in range(4):
        a = R(45 + i * 90)
        cyl(f'{prefix}_post_{i}', frame, (x + math.cos(a) * 0.115 * s, y + math.sin(a) * 0.115 * s, z), 0.012 * s, 0.26 * s, verts=8)
    cyl(prefix + '_base', frame, (x, y, z - 0.14 * s), 0.14 * s, 0.04 * s)
    cyl(prefix + '_cap', frame, (x, y, z + 0.14 * s), 0.13 * s, 0.03 * s)
    cone(prefix + '_roof', roof, (x, y, z + 0.2 * s), 0.13 * s, 0.03 * s, 0.1 * s)
    taper(prefix + '_hook', frame, (x, y, z + 0.25 * s), (x, y, z + 0.34 * s), 0.014 * s, 0.014 * s)


# ---------- the relics ----------
# Every builder works in a ~0.9 unit box, facing -Y. It may return (tilt_deg, turn_deg) for the final turn
# toward the camera (default: tilt back 15 degrees, turn 45 degrees so the front faces the viewer).
def b_warbanner():
    pole('Pole', (0, 0, 0.0), (0, 0, 0.92))
    cyl('Crossbar', 'wood_dk', (0.17, 0, 0.82), 0.014, 0.4, (0, R(90), 0))
    cloth('Banner', 'red', (0.17, 0, 0.56), 0.32, 0.46)
    cone('Banner_tail_L', 'red', (0.09, 0, 0.29), 0.08, 0.0, 0.12, (R(180), 0, 0), (1, 0.15, 1))
    cone('Banner_tail_R', 'red', (0.25, 0, 0.29), 0.08, 0.0, 0.12, (R(180), 0, 0), (1, 0.15, 1))
    box('Banner_trim', 'gold', (0.17, -0.009, 0.77), (0.32, 0.01, 0.03), bevel=0.003)
    sun_emblem('Banner_sun', (0.17, -0.012, 0.58), 0.045, 0.04)
    return (8, 45)

def crown_ring(prefix, metal, inner, c, r, h, n, spike_h, gem_m=None, tip=None):
    x, y, z = c
    cyl(prefix + '_band', metal, (x, y, z), r, h, verts=48)
    cyl(prefix + '_inner', inner, (x, y, z + 0.004), r * 0.88, h, verts=48)
    for i in range(n):
        a = R(i * 360 / n - 90)
        px, py = x + math.cos(a) * r * 0.94, y + math.sin(a) * r * 0.94
        cone(f'{prefix}_spike_{i}', metal, (px, py, z + h / 2 + spike_h / 2), r * 0.24, 0.0, spike_h, scale=(1, 0.55, 1))
        if tip: sphere(f'{prefix}_tip_{i}', tip, (px, py, z + h / 2 + spike_h + 0.01), (0.022, 0.022, 0.022), seg=12)
        if gem_m:
            ga = R(i * 360 / n - 90 + 180 / n)
            sphere(f'{prefix}_gem_{i}', gem_m, (x + math.cos(ga) * r * 1.0, y + math.sin(ga) * r * 1.0, z), (0.03, 0.03, 0.035), seg=16)

def b_goldcrown():
    crown_ring('Crown', 'gold', 'crimson', (0, 0, 0.3), 0.26, 0.14, 6, 0.16, gem_m='blood', tip='gold')
    for i, (x, z) in enumerate(((-0.33, 0.12), (0.34, 0.1), (0.25, 0.04))):
        coin('Coin_' + str(i), (x, -0.2, z), (R(70), 0, R(20 * i)), 0.05)
    return (30, 45)

def b_chalice():
    cone('Cup', 'gold', (0, 0, 0.62), 0.07, 0.22, 0.26)
    cyl('Glow_Blood', 'blood', (0, 0, 0.745), 0.2, 0.012)
    sphere('Cup_base', 'gold', (0, 0, 0.5), (0.08, 0.08, 0.05), seg=20)
    cyl('Stem', 'gold', (0, 0, 0.36), 0.03, 0.24)
    sphere('Knob', 'gold', (0, 0, 0.38), (0.055, 0.055, 0.04), seg=20)
    cone('Foot', 'gold', (0, 0, 0.22), 0.16, 0.05, 0.06)
    for i in range(3):
        a = R(-90 + (i - 1) * 50)
        sphere(f'Gem_{i}', 'blood', (math.cos(a) * 0.17, math.sin(a) * 0.17, 0.64), (0.03, 0.02, 0.03), seg=12)
    taper('Drip', 'blood', (0.16, -0.12, 0.74), (0.12, -0.1, 0.58), 0.022, 0.012)
    sphere('Drip_drop', 'blood', (0.12, -0.1, 0.56), (0.025, 0.025, 0.032), seg=12)
    return (20, 45)

def b_contract():
    scroll('Scroll', 'parch', 'parch_dk', (0, 0, 0.45))
    cyl('Seal', 'crimson', (0.1, -0.02, 0.28), 0.055, 0.02, (R(90), 0, 0))
    sphere('Seal_blob', 'crimson', (0.1, -0.025, 0.28), (0.04, 0.012, 0.04), seg=12)
    box('Seal_ribbon', 'crimson', (0.13, -0.012, 0.21), (0.02, 0.006, 0.1), (0, R(-20), 0), bevel=0.002)
    q = [slab('Quill', 'white', feather_pts(0.36, 0.05), 0.012, 0.0, bevel=0.003), taper('Quill_shaft', 'parch_dk', (0, 0, -0.06), (0, 0, 0.34), 0.006, 0.003, cap=False)]
    for o in q: o.location = (o.location.x - 0.2, o.location.y - 0.06, o.location.z + 0.3)
    group(q, (-0.2, -0.06, 0.3), (0, R(35), 0))
    return (25, 45)

def b_phoenix():
    L, W = 0.86, 0.17
    parts = [slab('Vane', 'red', [(x, z) for x, z in feather_pts(L, W)], 0.02, 0.0, bevel=0.006),
             slab('Vane_mid', 'fire', [(x * 0.68, z * 0.94 + 0.04) for x, z in feather_pts(L, W)], 0.02, -0.012, bevel=0.005),
             slab('Glow_Vane_core', 'ember', [(x * 0.32, z * 0.85 + 0.08) for x, z in feather_pts(L, W)], 0.02, -0.022, bevel=0.004),
             taper('Quill', 'gold', (0, -0.03, -0.08), (0, -0.03, L * 0.96), 0.013, 0.004, cap=False)]
    for i, zz in enumerate((0.3, 0.5, 0.66)):
        parts.append(slab(f'Notch_{i}', 'black', [(W * 0.95, zz), (W * 0.6, zz - 0.03), (W * 1.1, zz - 0.05)], 0.03, 0.0, bevel=0))
    group(parts, (0, 0, 0.4), (0, R(-28), 0))
    for i, (x, z, s2) in enumerate(((-0.25, 0.62, 0.04), (0.24, 0.3, 0.035), (0.3, 0.72, 0.03))):
        flame(f'Spark_{i}', 'fire', (x, -0.03, z), s2)
    return (8, 45)

def b_aegis():
    sphere('Shield', 'steel', (0, 0, 0.55), (0.3, 0.07, 0.3), seg=40)
    cone('Shield_point', 'steel', (0, 0, 0.27), 0.3, 0.0, 0.3, (R(180), 0, 0), (1, 0.22, 1))
    sphere('Shield_face', 'navy', (0, -0.02, 0.55), (0.25, 0.06, 0.25), seg=40)
    cone('Shield_face_pt', 'navy', (0, -0.02, 0.3), 0.25, 0.0, 0.25, (R(180), 0, 0), (1, 0.2, 1))
    box('Cross_v', 'gold', (0, -0.08, 0.47), (0.06, 0.02, 0.46), bevel=0.008)
    box('Cross_h', 'gold', (0, -0.08, 0.58), (0.38, 0.02, 0.06), bevel=0.008)
    sphere('Boss', 'gold', (0, -0.09, 0.58), (0.07, 0.04, 0.07), seg=24)
    for i in range(6):
        a = R(i * 60 + 30)
        sphere(f'Tiny_Rivet_{i}', 'gold', (math.cos(a) * 0.255, -0.06, 0.55 + math.sin(a) * 0.255), (0.018, 0.012, 0.018), seg=10)
    return (12, 45)

def b_prism():
    ncyl('Crystal', 'mana', (0, 0, 0.5), 0.12, 0.38, 6)
    ncone('Crystal_top', 'mana', (0, 0, 0.77), 0.12, 0.0, 0.16, 6)
    ncone('Crystal_bot', 'mana', (0, 0, 0.25), 0.0, 0.12, 0.12, 6)
    for i in range(3):
        a = R(i * 120 + 30)
        taper(f'Prong_{i}', 'gold', (math.cos(a) * 0.08, math.sin(a) * 0.08, 0.12), (math.cos(a) * 0.14, math.sin(a) * 0.14, 0.4), 0.018, 0.012)
    cyl('Cradle', 'gold', (0, 0, 0.12), 0.12, 0.05)
    for i, (x, z, s) in enumerate(((-0.24, 0.6, 0.05), (0.24, 0.72, 0.04), (0.22, 0.35, 0.035))):
        ncyl(f'Shard_{i}', 'mana', (x, -0.04, z), s, s * 2.2, 6, (0, R(20 * i), R(30)))
    return (10, 45)

def b_fang():
    curve('Fang', 'bone', [(-0.12, 0, 0.82), (-0.02, 0, 0.62), (0.08, 0, 0.38), (0.06, 0, 0.16)], 0.12, radii=[1.0, 0.85, 0.5, 0.06])
    cyl('Fang_cap', 'gold', (-0.12, 0, 0.84), 0.12, 0.06, (0, R(-25), 0))
    sphere('Glow_Blood_tip', 'blood', (0.065, -0.01, 0.2), (0.03, 0.03, 0.045), seg=14)
    sphere('Blood_drop', 'blood', (0.07, -0.01, 0.06), (0.03, 0.03, 0.042), seg=14)
    cone('Blood_drop_t', 'blood', (0.07, -0.01, 0.1), 0.026, 0.0, 0.05)
    return (12, 45)

def b_ledger():
    fy = book('Book', 'leather', 'parch', (0, 0, 0.45), 0.36, 0.46, 0.12)
    coin_face('Emblem', (0.0, fy, 0.47), 0.08)
    box('Clasp', 'gold', (0.17, fy, 0.45), (0.05, 0.014, 0.08), bevel=0.006)
    for i in range(3):
        coin(f'Coin_{i}', (0.27, -0.05, 0.25 + i * 0.022), (0, 0, 0), 0.06)
    return (12, 45)

def b_edge():
    axe_blade('Axe', (0, 0, 0.0), 1.0)
    skull_icon('Skull', (0.0, -0.05, 0.7), 0.04)
    sphere('Glow_Blood', 'blood', (0.36, -0.03, 0.58), (0.03, 0.02, 0.05), seg=12)
    taper('Blood_run', 'blood', (0.36, -0.03, 0.58), (0.35, -0.03, 0.45), 0.014, 0.007)
    return (8, 45)

def b_thorns():
    tunic = [(-0.12, 0.8), (-0.3, 0.74), (-0.44, 0.56), (-0.35, 0.48), (-0.24, 0.58), (-0.23, 0.1), (0.23, 0.1), (0.24, 0.58), (0.35, 0.48), (0.44, 0.56), (0.3, 0.74), (0.12, 0.8), (0, 0.7)]
    slab('Mail', 'iron', tunic, 0.16, 0.0, bevel=0.04)
    for r in range(5):
        for c in range(6):
            x = -0.15 + c * 0.06 + (r % 2) * 0.03
            if abs(x) < 0.2:
                sphere(f'Tiny_link_{r}_{c}', 'steel', (x, -0.085, 0.2 + r * 0.09), (0.022, 0.01, 0.018), seg=10)
    box('Belt', 'leather', (0, -0.005, 0.2), (0.48, 0.18, 0.05), bevel=0.012)
    pts = [(-0.32, -0.09, 0.62), (-0.1, -0.1, 0.5), (0.08, -0.1, 0.42), (0.2, -0.1, 0.3), (0.3, -0.09, 0.14)]
    curve('Vine', 'green', pts, 0.018)
    for i, (x, yy, z) in enumerate(pts[:-1]):
        o = cone(f'Thorn_{i}', 'wood_dk', (x + 0.02, yy - 0.03, z + 0.03), 0.022, 0.0, 0.08)
        o.rotation_euler = Vector((0.4, -1, 0.6)).normalized().to_track_quat('Z', 'Y').to_euler()
        sphere(f'Leaf_{i}', 'leaf', (x - 0.03, yy - 0.02, z - 0.03), (0.04, 0.012, 0.02), (0, R(30 + i * 20), 0), seg=12)
    return (10, 45)

def hourglass(prefix, frame, sand, c, h=0.6, r=0.16):
    x, y, z = c
    cyl(prefix + '_top', frame, (x, y, z + h / 2), r * 1.3, 0.05)
    cyl(prefix + '_bot', frame, (x, y, z - h / 2), r * 1.3, 0.05)
    for i in range(3):
        a = R(i * 120 - 60)
        cyl(f'{prefix}_post_{i}', frame, (x + math.cos(a) * r * 1.1, y + math.sin(a) * r * 1.1, z), 0.016, h, verts=12)
    cone(prefix + '_glass_t', 'glass', (x, y, z + h * 0.22), 0.02, r, h * 0.44)
    cone(prefix + '_glass_b', 'glass', (x, y, z - h * 0.22), r, 0.02, h * 0.44)
    cone('Glow_' + prefix + '_sand_t', sand, (x, y, z + h * 0.12), 0.015, r * 0.6, h * 0.2)
    cone('Glow_' + prefix + '_sand_b', sand, (x, y, z - h * 0.33), r * 0.85, 0.02, h * 0.18)
    cyl('Glow_' + prefix + '_stream', sand, (x, y, z - h * 0.1), 0.006, h * 0.3, verts=8)

def b_hourglass():
    hourglass('Glass', 'wood', 'mana', (0, 0, 0.45))
    for i, (x, z) in enumerate(((-0.27, 0.7), (0.27, 0.3))):
        sphere(f'Spark_{i}', 'mana', (x, -0.05, z), (0.03, 0.03, 0.03), seg=12)
    return (8, 45)

def b_tome():
    fy = book('Book', 'blue', 'parch', (0, 0, 0.45), 0.36, 0.48, 0.13)
    sphere('Eye_white', 'white', (0, fy, 0.47), (0.09, 0.02, 0.055), seg=24)
    sphere('Eye_iris', 'mana', (0, fy - 0.012, 0.47), (0.04, 0.012, 0.04), seg=16)
    sphere('Eye_pupil', 'black', (0, fy - 0.02, 0.47), (0.018, 0.008, 0.018), seg=12)
    for i, a in enumerate((50, 90, 130)):
        box(f'Rune_ray_{i}', 'gold', (math.cos(R(a)) * 0.12, fy, 0.47 + math.sin(R(a)) * 0.1), (0.012, 0.008, 0.05), (0, R(90 - a), 0), bevel=0.002)
    return (12, 45)

def b_belt():
    torus('Belt', 'leather', (0, 0, 0.35), 0.26, 0.03, scale=(1, 0.7, 2.6))
    box('Buckle', 'gold', (0, -0.19, 0.35), (0.16, 0.04, 0.17), bevel=0.02)
    box('Buckle_hole', 'leather_dk', (0, -0.21, 0.35), (0.09, 0.02, 0.1), bevel=0.01)
    cyl('Buckle_pin', 'steel', (0, -0.22, 0.35), 0.01, 0.12, (0, R(90), 0))
    for i in range(3):
        a = R(-30 + i * 25)
        sphere(f'Tiny_stud_{i}', 'steel', (math.sin(a) * 0.26, -math.cos(a) * 0.18, 0.35), (0.018, 0.018, 0.018), seg=10)
    return (25, 20)

def b_coin():
    coin_face('Coin', (0, 0, 0.45), 0.26)
    for i in range(4):
        a = R(45 + i * 90)
        sphere(f'Clover_{i}', 'green', (math.cos(a) * 0.06, -0.035, 0.45 + math.sin(a) * 0.06), (0.06, 0.018, 0.06), seg=20)
    taper('Clover_stem', 'green', (0, -0.035, 0.45), (0.04, -0.035, 0.32), 0.01, 0.008)
    for i, (x, z) in enumerate(((-0.3, 0.72), (0.3, 0.2), (0.32, 0.66))):
        ncone(f'Spark_{i}', 'ember', (x, -0.05, z), 0.03, 0.0, 0.08, 4, scale=(1, 0.3, 1))
    return (8, 45)

def b_horn():
    curve('Horn', 'bone', [(-0.3, 0, 0.3), (-0.12, 0, 0.18), (0.12, 0, 0.26), (0.26, 0, 0.5), (0.24, 0, 0.72)], 0.13, radii=[0.12, 0.3, 0.55, 0.8, 1.0])
    cyl('Bell_rim', 'gold', (0.24, 0, 0.74), 0.13, 0.05)
    cyl('Glow_Bell_in', 'black', (0.24, 0, 0.765), 0.11, 0.01)
    for i, (x, z, r) in enumerate(((-0.12, 0.18, 0.045), (0.12, 0.26, 0.075))):
        torus(f'Band_{i}', 'gold', (x, 0, z), r, 0.014, (0, R(80 if i else 95), 0))
    sphere('Mouthpiece', 'gold', (-0.31, 0, 0.31), (0.03, 0.03, 0.03), seg=12)
    curve('Strap', 'leather', [(-0.12, 0, 0.18), (-0.05, -0.04, 0.0), (0.12, -0.04, 0.02), (0.15, 0, 0.27)], 0.012)
    return (12, 45)

def b_motley():
    cols = ('red', 'blue', 'leaf', 'purple')
    for i, m in enumerate(cols):
        x = -0.27 + i * 0.18; tilt = (i - 1.5) * 9
        piv = bpy.data.objects.new(f'B{i}_pivot', None); col.objects.link(piv); piv.location = (x, 0, 0.05)
        parts = [taper(f'B{i}_pole', 'wood_dk', (x, 0, 0.05), (x, 0, 0.8), 0.012, 0.01)]
        parts.append(cone(f'B{i}_tip', 'gold', (x, 0, 0.84), 0.025, 0.0, 0.06))
        parts.append(box(f'B{i}_flag', m, (x + 0.075, 0, 0.66), (0.14, 0.012, 0.2), bevel=0.003))
        parts.append(cone(f'B{i}_tail', m, (x + 0.075, 0, 0.53), 0.07, 0.0, 0.08, (R(180), 0, 0), (1, 0.15, 1)))
        bpy.context.view_layer.update()
        for o in parts: parent_keep(o, piv)
        piv.rotation_euler = (0, R(tilt), 0)
    return (8, 45)

def b_prismmany():
    ncyl('Prism', 'glass', (-0.12, 0, 0.45), 0.17, 0.16, 3, (R(90), R(-90), 0))
    beams = ('r_red', 'r_orange', 'r_yellow', 'r_green', 'r_blue', 'r_violet')
    for i, m in enumerate(beams):
        a = R(26 - i * 10)
        L = 0.42
        c = Vector((-0.04, 0, 0.45)) + Vector((math.cos(a), 0, math.sin(a))) * (L / 2 + 0.05)
        box(f'Beam_{i}', m, tuple(c), (L, 0.02, 0.028), (0, -a, 0), bevel=0.004)
    box('Beam_in', 'white', (-0.42, 0, 0.42), (0.28, 0.02, 0.03), (0, R(-12), 0), bevel=0.004)
    return (10, 45)

def b_bloodline():
    sphere('Vial', 'glass', (0, 0, 0.36), (0.16, 0.16, 0.18), seg=32)
    sphere('Glow_Blood', 'blood', (0, 0, 0.32), (0.13, 0.13, 0.12), seg=28)
    cyl('Neck', 'glass', (0, 0, 0.58), 0.06, 0.12)
    cyl('Collar', 'gold', (0, 0, 0.64), 0.075, 0.03)
    crown_ring('Crown', 'gold', 'crimson', (0, 0, 0.7), 0.085, 0.05, 5, 0.07, tip='blood')
    heart('Glow_Heart', 'holy', (0, -0.165, 0.33), 0.035)
    return (12, 45)

def b_bloodcodex():
    fy = book('Book', 'crimson', 'parch', (0, 0, 0.45), 0.36, 0.48, 0.13)
    sphere('Drop', 'blood', (0, fy, 0.44), (0.07, 0.02, 0.08), seg=20)
    cone('Drop_t', 'blood', (0, fy, 0.53), 0.06, 0.0, 0.1, scale=(1, 0.3, 1))
    for i in range(4):
        a = R(i * 90 + 45)
        box(f'Rune_{i}', 'rune', (math.cos(a) * 0.12, fy, 0.45 + math.sin(a) * 0.15), (0.03, 0.006, 0.03), (0, R(45), 0), bevel=0.002)
    taper('Drip', 'blood', (0.1, fy, 0.22), (0.1, fy, 0.12), 0.014, 0.01)
    sphere('Drip_d', 'blood', (0.1, fy, 0.11), (0.022, 0.02, 0.03), seg=12)
    return (12, 45)

def b_feraltotem():
    for i, (z, m) in enumerate(((0.18, 'wood_dk'), (0.42, 'wood'), (0.66, 'wood_dk'))):
        cyl(f'Seg_{i}', m, (0, 0, z), 0.13, 0.22, verts=24)
        for sx in (-1, 1):
            box(f'Eye_{i}_{sx}', 'ember' if i == 2 else 'black', (sx * 0.05, -0.128, z + 0.03), (0.045, 0.02, 0.025 if i != 2 else 0.035), bevel=0.004)
        box(f'Mouth_{i}', 'black', (0, -0.128, z - 0.06), (0.09, 0.02, 0.02), bevel=0.004)
    for sx in (-1, 1):
        cone(f'Ear_{sx}', 'wood_dk', (sx * 0.08, 0, 0.84), 0.06, 0.0, 0.14, (0, R(sx * 15), 0), (1, 0.5, 1))
        sphere(f'Leaf_{sx}', 'leaf', (sx * 0.17, -0.02, 0.42), (0.1, 0.02, 0.045), (0, R(-sx * 25), 0), seg=16)
        sphere(f'Feather_{sx}', 'red', (sx * 0.17, 0.0, 0.62), (0.03, 0.012, 0.09), (0, R(sx * 30), 0), seg=12)
    box('Snout', 'wood_dk', (0, -0.15, 0.66), (0.08, 0.06, 0.05), bevel=0.015)
    return (8, 45)

def b_gravelantern():
    lantern('Lantern', 'soul', (0, 0, 0.42), 1.5)
    for i in range(3):
        sphere(f'Spark_{i}', 'soul', (-0.25 + i * 0.25, -0.1, 0.8 - (i % 2) * 0.1), (0.025, 0.025, 0.025), seg=10)
    return (10, 45)

def b_lonewolf():
    curve('Cord', 'leather', [(-0.25, 0, 0.85), (-0.2, 0, 0.55), (0, 0, 0.42), (0.2, 0, 0.55), (0.25, 0, 0.85)], 0.012)
    cone('Fang', 'bone', (0, 0, 0.27), 0.06, 0.0, 0.26, (R(180), 0, 0), (1, 0.7, 1))
    cyl('Fang_cap', 'silver', (0, 0, 0.42), 0.065, 0.04)
    for sx in (-1, 1):
        sphere(f'Bead_{sx}', 'mana', (sx * 0.08, 0, 0.45), (0.03, 0.03, 0.03), seg=14)
        sphere(f'Fur_{sx}', 'fur', (sx * 0.15, -0.01, 0.5), (0.04, 0.03, 0.06), (0, R(sx * 30), 0), seg=14)
    return (8, 45)

def b_compound():
    for s, n in enumerate((2, 4, 6)):
        for k in range(n):
            coin(f'Stack_{s}_{k}', (-0.2 + s * 0.2, 0, 0.1 + k * 0.045), (0, 0, R(k * 17)), 0.07)
    box('Arrow', 'leaf', (0.0, -0.13, 0.5), (0.42, 0.03, 0.05), (0, R(-30), 0), bevel=0.01)
    cone('Arrow_head', 'leaf', (0.22, -0.13, 0.63), 0.07, 0.0, 0.12, (0, R(60), 0), (1, 0.4, 1))
    return (18, 45)

def b_princeseal():
    taper('Handle', 'wood_dk', (-0.1, 0.05, 0.4), (-0.1, 0.05, 0.82), 0.045, 0.06)
    sphere('Handle_top', 'gold', (-0.1, 0.05, 0.86), (0.05, 0.05, 0.05), seg=16)
    cyl('Stamp', 'gold', (-0.1, 0.05, 0.37), 0.08, 0.06)
    cyl('Wax', 'purple', (0.12, -0.02, 0.2), 0.14, 0.04, (R(60), 0, 0))
    sphere('Wax_blob', 'purple', (0.0, -0.02, 0.17), (0.06, 0.04, 0.03), seg=12)
    crown_ring('Mark', 'gold', 'purple', (0.12, -0.05, 0.23), 0.05, 0.02, 3, 0.03)
    rotate_group('Mark_', (0.12, -0.05, 0.23), (R(60), 0, 0))
    return (12, 45)

def b_satchel():
    box('Bag', 'leather', (0, 0, 0.35), (0.42, 0.18, 0.32), bevel=0.06)
    box('Flap', 'leather_dk', (0, -0.06, 0.45), (0.43, 0.08, 0.16), (R(-20), 0, 0), bevel=0.04)
    box('Buckle', 'gold', (0, -0.11, 0.38), (0.06, 0.02, 0.06), bevel=0.006)
    curve('Strap', 'leather_dk', [(-0.2, 0, 0.45), (-0.16, 0, 0.8), (0.16, 0, 0.8), (0.2, 0, 0.45)], 0.018)
    taper('Hilt', 'leather', (0.12, 0.02, 0.5), (0.18, 0.02, 0.7), 0.016, 0.016)
    box('Hilt_guard', 'gold', (0.13, 0.02, 0.53), (0.1, 0.025, 0.02), (0, R(-15), 0), bevel=0.005)
    taper('Bone', 'bone', (-0.14, 0.02, 0.5), (-0.2, 0.02, 0.68), 0.016, 0.016)
    sphere('Bone_k', 'bone', (-0.2, 0.02, 0.7), (0.03, 0.025, 0.025), seg=12)
    sphere('Gear', 'iron', (0.0, 0.03, 0.55), (0.06, 0.02, 0.06), (R(80), 0, 0), seg=10)
    return (12, 45)

def b_goose():
    sphere('Body', 'gold', (0, 0.05, 0.32), (0.22, 0.17, 0.16), seg=32)
    sphere('Tail', 'gold', (0, 0.22, 0.38), (0.08, 0.06, 0.08), (R(-30), 0, 0), seg=16)
    sphere('Wing', 'gold_dk', (0.16, 0.06, 0.35), (0.06, 0.13, 0.08), seg=20)
    taper('Neck', 'gold', (0, -0.08, 0.38), (0, -0.12, 0.62), 0.05, 0.04)
    sphere('Head', 'gold', (0, -0.13, 0.66), (0.065, 0.075, 0.06), seg=24)
    cone('Beak', 'orange', (0, -0.22, 0.65), 0.025, 0.005, 0.08, (R(90), 0, 0))
    for sx in (-1, 1):
        sphere(f'Eye_{sx}', 'black', (sx * 0.04, -0.18, 0.68), (0.012, 0.012, 0.014), seg=10)
        taper(f'Leg_{sx}', 'orange', (sx * 0.06, 0.03, 0.2), (sx * 0.06, 0.0, 0.08), 0.014, 0.012)
    sphere('Egg', 'coin', (0.26, -0.12, 0.14), (0.08, 0.08, 0.1), seg=24)
    return (8, 30)

def b_loadeddice():
    for i, (c, m, rot) in enumerate((((-0.12, 0, 0.18), 'white', (0, 0, R(15))), ((0.14, -0.06, 0.15), 'red', (0, 0, R(-20))))):
        s = 0.22 if i == 0 else 0.18
        box(f'Die_{i}', m, c, (s, s, s), rot, bevel=0.03)
        o = col.objects[f'Die_{i}']
        pip = 'black' if m == 'white' else 'white'
        mw = Matrix.Translation(c) @ Matrix.Rotation(rot[2], 4, 'Z')
        faces = {'top': [(0, 0, 1)], 'front': [(-1, -1), (1, 1), (0, 0), (-1, 1), (1, -1)], 'side': [(-1, -1), (1, 1)]}
        for k, (u, v) in enumerate(((-0.25, -0.25), (0.25, 0.25), (0, 0), (-0.25, 0.25), (0.25, -0.25))):
            p = mw @ Vector((u * s, -s / 2 - 0.002, v * s))
            sphere(f'Pip_f{i}_{k}', pip, tuple(p), (0.022, 0.008, 0.022), (0, 0, rot[2]), seg=10)
        for k, (u, v) in enumerate(((-0.25, 0.25), (0.25, -0.25), (0, 0))[: 3 - i]):
            p = mw @ Vector((u * s, v * s, s / 2 + 0.002))
            sphere(f'Pip_t{i}_{k}', pip, tuple(p), (0.022, 0.022, 0.008), (0, 0, rot[2]), seg=10)
        for k, (u, v) in enumerate(((-0.25, -0.25), (0.25, 0.25))):
            p = mw @ Vector((s / 2 + 0.002, u * s, v * s))
            sphere(f'Pip_s{i}_{k}', pip, tuple(p), (0.008, 0.022, 0.022), (0, 0, rot[2]), seg=10)
    sphere('Glow_Load', 'rune', (-0.12, -0.115, 0.29), (0.03, 0.01, 0.03), seg=10)
    return (0, 0)

def b_favor():
    for sx in (-1, 1):
        box(f'Ribbon_{sx}', 'blue', (sx * 0.06, 0.01, 0.68), (0.08, 0.01, 0.34), (0, R(sx * 12), 0), bevel=0.003)
        cone(f'Ribbon_tail_{sx}', 'blue', (sx * 0.06, 0.01, 0.84), 0.04, 0.0, 0.05, (0, 0, 0), (1, 0.2, 1))
    coin_face('Medal', (0, 0, 0.38), 0.2, 'gold')
    coin_face('Medal_face', (0, -0.012, 0.38), 0.15, 'navy')
    sun_emblem('Star', (0, -0.04, 0.38), 0.045, 0.05)
    return (10, 45)

def b_streaker():
    box('Plank', 'wood', (0, 0, 0.42), (0.5, 0.06, 0.32), bevel=0.02)
    for i in range(4):
        box(f'Line_tally_{i}', 'black', (-0.15 + i * 0.07, -0.032, 0.4), (0.018, 0.006, 0.2), bevel=0.002)
    box('Line_slash', 'black', (-0.045, -0.034, 0.4), (0.3, 0.006, 0.018), (0, R(-35), 0), bevel=0.002)
    for i in range(3):
        box(f'Line_tally2_{i}', 'black', (0.14 + i * 0.05, -0.032, 0.4), (0.016, 0.006, 0.18), bevel=0.002)
    dagger('Dagger', 'steel', 'leather', (0.18, -0.08, 0.72), (0.1, 0.4, -1.0), 0.2)
    box('Dagger_guard', 'gold', (0.18, -0.08, 0.7), (0.09, 0.03, 0.02), bevel=0.006)
    sphere('Dagger_pommel', 'gold', (0.19, -0.09, 0.76), (0.022, 0.022, 0.022), seg=12)
    return (12, 45)

def arcs(prefix, m, c, n=3, start=0.12, step=0.08, span=70):
    x, y, z = c
    for i in range(n):
        r = start + i * step
        pts = [(x + r * math.cos(R(a)), y, z + r * math.sin(R(a))) for a in (-span / 2, -span / 4, 0, span / 4, span / 2)]
        curve(f'{prefix}_{i}', m, pts, 0.012, radii=[0.4, 1, 1, 1, 0.4])

def b_echostone():
    sphere('Stone', 'stone', (-0.08, 0, 0.36), (0.2, 0.15, 0.27), (0, R(8), 0), seg=10)
    for i, (x, z, w, hh, a) in enumerate(((-0.08, 0.48, 0.02, 0.14, 0), (-0.08, 0.36, 0.12, 0.02, 0), (-0.12, 0.27, 0.02, 0.1, 30), (-0.04, 0.27, 0.02, 0.1, -30))):
        box(f'Rune_{i}', 'rune', (x, -0.15, z), (w, 0.01, hh), (0, R(a), 0), bevel=0.003)
    arcs('Echo', 'rune', (0.08, -0.02, 0.38), 3, 0.12, 0.08, 80)
    return (8, 45)

def b_siphon():
    torus('Ring', 'gold', (0, 0, 0.32), 0.2, 0.045, (R(70), 0, 0))
    cyl('Setting', 'gold', (0, -0.07, 0.52), 0.07, 0.06, (R(-20), 0, 0))
    gem('Gem', 'mana', (0, -0.08, 0.6), 0.09, 8)
    for i in range(4):
        a = i * 0.9
        sphere(f'Spark_{i}', 'mana', (math.cos(a) * 0.18, -0.08, 0.68 + i * 0.04), (0.022, 0.022, 0.022), seg=10)
    return (10, 45)

def b_spellblade():
    sword('Sword', 'steel', (0, 0, 0.45), 0.86, 0.065, (0, R(-12), 0))
    for i in range(4):
        box(f'Rune_{i}', 'rune', (0.012 + i * 0.012, -0.012, 0.46 + i * 0.09), (0.03, 0.004, 0.03), (0, R(33), 0), bevel=0.002)
    sphere('Glow_gem', 'rune', (0.08, -0.03, 0.27), (0.03, 0.02, 0.03), seg=14)
    for i in range(3):
        sphere(f'Spark_{i}', 'rune', (0.17 + i * 0.05, -0.03, 0.55 + i * 0.12), (0.02, 0.02, 0.02), seg=10)
    return (5, 45)

def b_phylactery():
    cone('Base', 'gold', (0, 0, 0.12), 0.18, 0.08, 0.1)
    cyl('Stem', 'gold', (0, 0, 0.22), 0.05, 0.12)
    ncyl('Crystal', 'soul', (0, 0, 0.45), 0.1, 0.3, 6)
    ncone('Crystal_top', 'soul', (0, 0, 0.66), 0.1, 0.0, 0.12, 6)
    for i in range(4):
        a = R(i * 90 + 45)
        curve(f'Cage_{i}', 'gold', [(math.cos(a) * 0.07, math.sin(a) * 0.07, 0.26), (math.cos(a) * 0.15, math.sin(a) * 0.15, 0.45), (0, 0, 0.78)], 0.012)
    skull_icon('Skull', (0, -0.17, 0.2), 0.055, eye='soul')
    return (10, 45)

def b_grimoire():
    fy = book('Book', 'glass', 'white', (0, 0, 0.45), 0.36, 0.48, 0.13)
    for i, (x, z, a, L) in enumerate(((-0.05, 0.55, 30, 0.2), (0.06, 0.42, -40, 0.18), (-0.02, 0.33, 70, 0.12))):
        box(f'Line_crack_{i}', 'white', (x, fy, z), (L, 0.004, 0.008), (0, R(a), 0), bevel=0.001)
    sphere('Glow_Core', 'mana', (0, fy - 0.005, 0.46), (0.06, 0.015, 0.06), seg=20)
    for i, (x, z) in enumerate(((-0.27, 0.72), (0.28, 0.2))):
        ncone(f'Shard_{i}', 'glass', (x, -0.06, z), 0.04, 0.0, 0.1, 3, (0, R(30 * i), R(40)))
    return (12, 45)

def b_bell():
    cone('Bell', 'iron', (0, 0, 0.42), 0.24, 0.11, 0.36)
    sphere('Bell_top', 'iron', (0, 0, 0.6), (0.11, 0.11, 0.07), seg=24)
    cyl('Bell_lip', 'iron', (0, 0, 0.24), 0.25, 0.04)
    cyl('Glow_Bell_in', 'soul', (0, 0, 0.215), 0.21, 0.01)
    taper('Handle', 'bone', (0, 0, 0.64), (0, 0, 0.86), 0.03, 0.025)
    skull_icon('Knob', (0, 0, 0.9), 0.05)
    sphere('Glow_Clapper', 'soul', (0, 0, 0.18), (0.05, 0.05, 0.05), seg=16)
    skull_icon('Skull', (0, -0.18, 0.42), 0.06, eye='soul')
    return (10, 45)

def b_circle():
    cyl('Disc', 'stone_dk', (0, 0, 0.05), 0.42, 0.05, verts=48)
    pts = [(math.cos(R(90 + k * 144)) * 0.33, math.sin(R(90 + k * 144)) * 0.33) for k in range(6)]
    for k in range(5):
        (x1, y1), (x2, y2) = pts[k], pts[k + 1]
        L = math.hypot(x2 - x1, y2 - y1)
        box(f'Rune_star_{k}', 'rune', ((x1 + x2) / 2, (y1 + y2) / 2, 0.08), (L, 0.02, 0.012), (0, 0, math.atan2(y2 - y1, x2 - x1)), bevel=0.003)
    for k in range(5):
        a = R(90 + k * 72)
        x, y = math.cos(a) * 0.36, math.sin(a) * 0.36
        cyl(f'Candle_{k}', 'white', (x, y, 0.14), 0.025, 0.13)
        flame(f'Glow_Flame_{k}', 'fire', (x, y, 0.23), 0.018)
    sphere('Glow_Spirit', 'rune', (0, 0, 0.3), (0.1, 0.08, 0.1), seg=20)
    for sx in (-1, 1):
        cone(f'Spirit_ear_{sx}', 'rune', (sx * 0.05, 0, 0.42), 0.035, 0.0, 0.08)
        sphere(f'Eye_sp_{sx}', 'white', (sx * 0.035, -0.08, 0.32), (0.015, 0.008, 0.018), seg=10)
    return (25, 45)

def b_broodegg():
    sphere('Egg', 'egg', (0, 0, 0.42), (0.21, 0.21, 0.29), seg=36)
    for i, (x, z, s) in enumerate(((-0.1, 0.55, 0.04), (0.08, 0.36, 0.05), (0.12, 0.6, 0.03), (-0.06, 0.3, 0.035))):
        sphere(f'Spot_{i}', 'purple', (x, -0.195, z), (s, 0.012, s), seg=12)
    for i, (x, z, a) in enumerate(((0.0, 0.5, 60), (0.04, 0.44, -50), (0.0, 0.38, 50))):
        box(f'Glow_Crack_{i}', 'soul', (x - 0.02, -0.205, z), (0.08, 0.006, 0.012), (0, R(a), 0), bevel=0.002)
    for i in range(9):
        a = R(i * 40)
        curve(f'Twig_{i}', 'wood_dk', [(math.cos(a) * 0.12, math.sin(a) * 0.12, 0.08), (math.cos(a + 0.6) * 0.26, math.sin(a + 0.6) * 0.26, 0.14), (math.cos(a + 1.1) * 0.3, math.sin(a + 1.1) * 0.3, 0.2)], 0.016)
    return (12, 45)

def b_worldseed():
    sphere('Nut', 'wood', (0, 0, 0.3), (0.17, 0.17, 0.2), seg=32)
    sphere('Cap', 'wood_dk', (0, 0, 0.44), (0.2, 0.2, 0.1), seg=28)
    taper('Stem', 'leaf', (0.02, 0, 0.52), (0.06, 0, 0.78), 0.018, 0.012)
    for sx, a in ((-1, 35), (1, -30)):
        sphere(f'Leaf_{sx}', 'leaf', (0.06 + sx * 0.1, 0, 0.74), (0.11, 0.025, 0.05), (0, R(a), 0), seg=20)
    for i in range(4):
        sphere(f'Spark_{i}', 'soul', (math.cos(i * 1.6) * 0.28, -0.05, 0.25 + i * 0.13), (0.02, 0.02, 0.02), seg=10)
    for i in range(3):
        a = R(200 + i * 70)
        curve(f'Root_{i}', 'wood_dk', [(0, 0, 0.12), (math.cos(a) * 0.12, math.sin(a) * 0.12, 0.05), (math.cos(a) * 0.24, math.sin(a) * 0.24, 0.02)], 0.014, radii=[1, 0.7, 0.3])
    return (10, 45)

def b_souljar():
    cyl('Jar', 'glass', (0, 0, 0.38), 0.19, 0.42, verts=32)
    for i in range(5):
        a = i * 1.3
        sphere(f'Glow_Soul_{i}', 'soul', (math.cos(a) * 0.08, math.sin(a) * 0.08, 0.24 + i * 0.06), (0.05, 0.05, 0.05), seg=14)
    cyl('Neck', 'glass', (0, 0, 0.63), 0.12, 0.08)
    cyl('Cork', 'wood', (0, 0, 0.7), 0.11, 0.09)
    box('Label', 'parch', (0, -0.19, 0.38), (0.2, 0.01, 0.16), bevel=0.003)
    skull_icon('Skull', (0, -0.205, 0.39), 0.045)
    return (12, 45)

def b_bloodoath():
    axe_blade('AxeA', (-0.24, 0, 0.0), 0.75, (0, R(28), 0))
    axe_blade('AxeB', (0.24, 0.04, 0.0), 0.75, (0, R(28), R(180)))
    box('Wrap', 'crimson', (0, -0.03, 0.36), (0.1, 0.1, 0.1), (0, R(45), 0), bevel=0.02)
    for i, (x, z) in enumerate(((0.38, 0.6), (-0.38, 0.6))):
        sphere(f'Glow_Blood_{i}', 'blood', (x, -0.06, z), (0.03, 0.015, 0.045), seg=10)
    return (6, 45)

def b_doomclock():
    coin_face('Case', (0, 0, 0.45), 0.28, 'gold')
    coin_face('Face', (0, -0.035, 0.45), 0.23, 'white')
    for i in range(12):
        a = R(90 - i * 30)
        box(f'Tiny_tick_{i}', 'black', (math.cos(a) * 0.19, -0.065, 0.45 + math.sin(a) * 0.19), (0.012, 0.004, 0.035 if i % 3 else 0.05), (0, R(i * 30), 0), bevel=0.001)
    box('Hand_h', 'black', (0.04, -0.07, 0.48), (0.02, 0.006, 0.12), (0, R(-50), 0), bevel=0.002)
    box('Hand_m', 'crimson', (0.0, -0.07, 0.53), (0.015, 0.006, 0.17), (0, R(-8), 0), bevel=0.002)
    sphere('Hub', 'gold', (0, -0.075, 0.45), (0.025, 0.012, 0.025), seg=12)
    skull_icon('Skull', (0, -0.06, 0.8), 0.085, eye='fire')
    cyl('Crown', 'gold', (0, 0, 0.72), 0.04, 0.05)
    for i in range(8):
        a = R(i * 45 + 22.5)
        o = cone(f'Spike_{i}', 'iron', (math.cos(a) * 0.32, 0, 0.45 + math.sin(a) * 0.32), 0.035, 0.0, 0.09)
        o.rotation_euler = Vector((math.cos(a), 0, math.sin(a))).to_track_quat('Z', 'Y').to_euler()
    return (8, 45)

def b_stakes():
    coin_face('Gold', (-0.14, 0, 0.42), 0.2)
    crown_ring('Mark', 'gold_dk', 'gold', (-0.14, -0.05, 0.42), 0.05, 0.02, 3, 0.03)
    rotate_group('Mark_', (-0.14, -0.05, 0.42), (R(90), 0, 0))
    cyl('Black', 'black', (0.15, 0.08, 0.36), 0.2, 0.044, (R(90), 0, R(-20)))
    skull_icon('Skull', (0.17, 0.01, 0.37), 0.06, eye='fire')
    for i, (x, z) in enumerate(((-0.4, 0.2), (0.4, 0.7))):
        ncone(f'Spark_{i}', 'ember', (x, -0.05, z), 0.03, 0.0, 0.08, 4, scale=(1, 0.3, 1))
    return (10, 45)

def b_laststand():
    for i, (x, y, s) in enumerate(((-0.12, 0.05, 0.11), (0.12, 0.0, 0.09), (0.0, 0.1, 0.08))):
        sphere(f'Rock_{i}', 'stone', (x, y, 0.05), (s, s, s * 0.7), seg=8)
    pole('Pole', (0, 0, 0.05), (0.04, 0, 0.88), m='wood')
    box('Banner', 'crimson', (0.17, 0, 0.62), (0.26, 0.014, 0.38), (0, R(6), 0), bevel=0.004)
    for i, (x, z, s) in enumerate(((0.2, 0.7, 0.05), (0.12, 0.52, 0.04))):
        sphere(f'Hole_{i}', 'black', (x, -0.01, z), (s, 0.012, s * 0.8), seg=10)
    for i in range(3):
        cone(f'Rag_{i}', 'crimson', (0.08 + i * 0.08, 0, 0.4), 0.04, 0.0, 0.1, (R(180), 0, 0), (1, 0.2, 1))
    flame('Glow_Fire', 'fire', (0.22, -0.02, 0.84), 0.045, inner='ember')
    box('Trim', 'gold', (0.17, -0.01, 0.8), (0.26, 0.01, 0.025), bevel=0.003)
    return (8, 45)

def b_martyr():
    box('Tablet', 'stone', (0, 0, 0.35), (0.38, 0.08, 0.46), bevel=0.02)
    cyl('Tablet_top', 'stone', (0, 0, 0.58), 0.19, 0.08, (R(90), 0, 0), 40)
    heart('Glow_Heart', 'holy', (0, -0.06, 0.42), 0.08)
    for sx in (-1, 1):
        for k in range(3):
            sphere(f'Wing_{sx}_{k}', 'white', (sx * (0.15 + k * 0.05), -0.05, 0.47 - k * 0.04), (0.06, 0.015, 0.025), (0, R(sx * (-20 - k * 15)), 0), seg=14)
    for i in range(3):
        box(f'Line_{i}', 'stone_dk', (0, -0.042, 0.24 - i * 0.04), (0.24, 0.004, 0.012), bevel=0.001)
    return (12, 45)

def b_solitary():
    crown_ring('Crown', 'iron', 'black', (0, 0, 0.32), 0.24, 0.12, 5, 0.08)
    cone('Spike_tall', 'silver', (0, -0.22, 0.56), 0.06, 0.0, 0.38, scale=(1, 0.55, 1))
    gem('Gem', 'r_violet', (0, -0.245, 0.34), 0.05, 6, (R(90), 0, 0))
    return (25, 45)

def b_chr_aldric():
    for i, (x, y, s) in enumerate(((-0.14, 0.0, 0.12), (0.13, 0.04, 0.1), (0.0, 0.12, 0.11), (0.05, -0.1, 0.08))):
        box(f'Stone_{i}', 'stone', (x, y, 0.05), (s * 1.6, s * 1.2, s), (0, 0, R(i * 23)), bevel=0.02)
    pole('Pole', (0, 0, 0.0), (0, 0, 0.92))
    cyl('Crossbar', 'gold', (0, 0, 0.8), 0.014, 0.4, (0, R(90), 0))
    cloth('Banner', 'blue', (0, 0, 0.56), 0.36, 0.44)
    cone('Banner_pt', 'blue', (0, 0, 0.3), 0.18, 0.0, 0.1, (R(180), 0, 0), (1, 0.08, 1))
    sun_emblem('Sun', (0, -0.012, 0.58), 0.055, 0.045)
    return (8, 45)

def b_chr_vexa():
    for i in range(7):
        a = (i - 3) * 6
        taper(f'Stick_{i}', 'wood_dk' if i % 2 else 'wood', (math.sin(R(a)) * -0.15 + (i - 3) * 0.02, (i % 3 - 1) * 0.02, 0.05), (math.sin(R(a)) * 0.2 + (i - 3) * 0.025, (i % 3 - 1) * 0.02, 0.6), 0.02, 0.014)
    torus('Tie', 'purple', (0, 0, 0.3), 0.08, 0.018)
    box('Tie_bow', 'purple', (0, -0.085, 0.3), (0.08, 0.02, 0.04), bevel=0.01)
    flame('Glow_F0', 'rune', (0, 0, 0.7), 0.08, inner='white')
    flame('Glow_F1', 'rune', (-0.1, 0.02, 0.64), 0.05)
    flame('Glow_F2', 'rune', (0.11, 0.0, 0.64), 0.05)
    return (8, 45)

def b_chr_grimble():
    coin_face('Coin', (0, 0, 0.45), 0.25, 'silver')
    for sx in (-1, 1):
        sphere(f'Eye_{sx}', 'black', (sx * 0.08, -0.05, 0.52), (0.035, 0.012, 0.045), seg=12)
        sphere(f'Eye_shine_{sx}', 'white', (sx * 0.08 + 0.012, -0.058, 0.535), (0.01, 0.004, 0.01), seg=8)
    sphere('Mouth', 'black', (0, -0.05, 0.38), (0.12, 0.012, 0.05), seg=20)
    sphere('Tongue', 'silver', (0.04, -0.1, 0.33), (0.06, 0.05, 0.1), (R(-40), 0, R(15)), seg=20)
    for i, (x, z) in enumerate(((-0.3, 0.7), (0.3, 0.68), (0.32, 0.22))):
        ncone(f'Spark_{i}', 'white', (x, -0.05, z), 0.03, 0.0, 0.08, 4, scale=(1, 0.3, 1))
    return (8, 45)

def b_chr_morrow():
    curve('Staff', 'wood_dk', [(-0.15, 0, 0.0), (-0.12, 0, 0.5), (-0.1, 0, 0.9), (0.08, 0, 0.98), (0.14, 0, 0.84)], 0.02)
    curve('Chain', 'iron', [(0.14, 0, 0.84), (0.14, 0, 0.74)], 0.008)
    lantern('Lantern', 'rune', (0.14, 0, 0.52), 1.15)
    skull_icon('Skull', (0.14, -0.02, 0.33), 0.05, eye='rune')
    return (8, 45)

def b_chr_kaela():
    for i, s in enumerate((-1, 1)):
        piv = bpy.data.objects.new(f'D{i}_pivot', None); col.objects.link(piv); piv.location = (0, 0, 0.45)
        parts = [curve(f'D{i}_blade', 'bone', [(0, 0, 0.45), (0.03 * s, 0, 0.65), (-0.01 * s, 0, 0.88)], 0.045, radii=[1, 0.7, 0.05]),
                 box(f'D{i}_guard', 'gold', (0, 0, 0.43), (0.14, 0.03, 0.03), bevel=0.008),
                 cyl(f'D{i}_grip', 'leather_dk', (0, 0, 0.33), 0.022, 0.18),
                 sphere(f'D{i}_pommel', 'gold', (0, 0, 0.23), (0.03, 0.03, 0.03), seg=12)]
        bpy.context.view_layer.update()
        for o in parts: parent_keep(o, piv)
        piv.rotation_euler = (0, R(s * 32), 0)
        piv.location = (s * 0.02, i * 0.03, 0.45)
    return (6, 45)

def b_chr_osric():
    n = 13
    for k in range(n):
        t = k / (n - 1)
        a = R(200 + t * 140)
        sphere(f'Bead_{k}', 'wood' if k % 4 else 'mana', (math.cos(a) * 0.22, 0, 0.62 + math.sin(a) * 0.32), (0.035, 0.035, 0.035), seg=14)
    curve('String', 'parch_dk', [(math.cos(R(200)) * 0.22, 0, 0.62 + math.sin(R(200)) * 0.32), (0, 0, 0.18), (math.cos(R(340)) * 0.22, 0, 0.62 + math.sin(R(340)) * 0.32)], 0.006)
    sphere('Knot', 'gold', (0, 0, 0.26), (0.03, 0.03, 0.03), seg=12)
    sun_emblem('Pendant', (0, -0.01, 0.15), 0.045, 0.04)
    for i in range(3):
        taper(f'Tassel_{i}', 'red', (0, 0, 0.1), ((i - 1) * 0.03, 0, -0.02), 0.008, 0.005)
    return (8, 45)

def b_tyrant():
    crown_ring('Crown', 'iron', 'crimson', (0, 0, 0.3), 0.27, 0.16, 7, 0.26, gem_m='blood')
    for i in range(7):
        a = R(i * 360 / 7 - 90)
        sphere(f'Glow_Drip_{i}', 'blood', (math.cos(a) * 0.255, math.sin(a) * 0.255, 0.48), (0.016, 0.016, 0.03), seg=8)
    return (30, 45)

def b_emberheart():
    heart('Heart', 'magma', (0, 0, 0.42), 0.2)
    for i, (x, z, a) in enumerate(((-0.08, 0.46, 40), (0.07, 0.4, -30), (0.0, 0.3, 80))):
        box(f'Glow_Crack_{i}', 'ember', (x, -0.1, z), (0.1, 0.008, 0.016), (0, R(a), 0), bevel=0.002)
    for i, (x, s) in enumerate(((-0.1, 0.06), (0.1, 0.07), (0.0, 0.05))):
        flame(f'Glow_Flame_{i}', 'fire', (x, 0.0, 0.62 + (i == 2) * 0.05), s, inner='ember')
    return (10, 45)

def b_agesglass():
    hourglass('Glass', 'gold', 'rune', (0, 0, 0.48), h=0.8, r=0.2)
    for z in (0.08, 0.88):
        for i in range(6):
            a = R(i * 60)
            sphere(f'Tiny_orb_{z}_{i}', 'gold', (math.cos(a) * 0.26, math.sin(a) * 0.26, z), (0.022, 0.022, 0.022), seg=10)
    for i in range(4):
        ncone(f'Spark_{i}', 'holy', (math.cos(i * 1.7) * 0.36, -0.05, 0.3 + i * 0.14), 0.03, 0.0, 0.08, 4, scale=(1, 0.3, 1))
    return (8, 45)

def b_purse():
    bag('Bag', 'purple', 'gold', (0, 0, 0.36), 0.22)
    cyl('Glow_Void', 'void', (0, 0, 0.7), 0.09, 0.012)
    for i in range(6):
        a = i * 1.1
        coin(f'Coin_{i}', (math.cos(a) * 0.26, -0.12 + math.sin(a) * 0.08, 0.05 + (i % 3) * 0.02), (R(15 * i), R(10), 0), 0.055)
    for i in range(3):
        coin(f'Fly_{i}', (-0.05 + i * 0.06, -0.02, 0.8 + i * 0.07), (R(60 + i * 30), 0, 0), 0.04)
    return (12, 45)

def b_warhost():
    pole('Pole', (0, 0, 0.0), (0, 0, 0.95), m='wood_dk')
    crown_ring('Top', 'gold', 'purple', (0, 0, 0.98), 0.06, 0.04, 4, 0.05)
    cyl('Crossbar', 'gold', (0, 0, 0.84), 0.014, 0.5, (0, R(90), 0))
    cloth('Banner', 'purple', (0, 0, 0.6), 0.4, 0.44)
    sun_emblem('Sun', (0, -0.012, 0.62), 0.05, 0.04)
    for i, m in enumerate(('red', 'blue', 'leaf', 'gold', 'red')):
        x = -0.18 + i * 0.09
        cone(f'Streamer_{i}', m, (x, 0, 0.3), 0.035, 0.0, 0.16 + (i % 2) * 0.06, (R(180), 0, 0), (1, 0.2, 1))
    return (8, 45)

BUILDERS = {k[2:]: v for k, v in globals().items() if k.startswith('b_') and callable(v)}


def frame_camera(sc, pad=1.12):
    cam = sc.camera
    bpy.context.view_layer.update()
    m = cam.matrix_world.to_3x3()
    right, up = m @ Vector((1, 0, 0)), m @ Vector((0, 1, 0))
    pts = []
    for o in col.all_objects:
        if o.type in ('MESH', 'CURVE'):
            pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    xs = [p.dot(right) for p in pts]; ys = [p.dot(up) for p in pts]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    cam.data.ortho_scale = span * pad
    cur = cam.location
    cam.location = cur + right * (cx - cur.dot(right)) + up * (cy - cur.dot(up))


def build_relic(rid):
    start_unit('Relic_' + rid)
    materials({k: v for k, v in MATS.items()}, 'RL')
    res = BUILDERS[rid]() or (15, 45)
    tilt, turn = res
    root = bpy.data.objects.new('Relic_root', None); col.objects.link(root)
    bpy.context.view_layer.update()
    for o in list(col.objects):
        if o is not root and o.parent is None:
            parent_keep(o, root)
    root.rotation_euler = (R(-tilt), 0, R(turn))
    bpy.context.view_layer.update()
    finish('RL', skip=SKIP)
    sc = bpy.context.scene
    sc.render.resolution_x = sc.render.resolution_y = 512
    frame_camera(sc)
    return sc


ALL = list(BUILDERS)
log = []
for rid in globals().get('RELICS') or ALL:
    t = time.time()
    try:
        sc = build_relic(rid)
        sc.render.filepath = os.path.join(OUT, f'{rid}_render.png')
        bpy.ops.render.render(write_still=True)
        log.append(f'{rid}: ok {time.time() - t:.1f}s, {len(col.all_objects)} objects')
    except Exception:
        log.append(f'{rid}: FAILED\n' + traceback.format_exc())
with open(os.path.join(OUT, 'build_log.txt'), 'a', encoding='utf-8') as f:
    f.write('\n'.join(log) + '\n')
print('\n'.join(l.split('\n')[0] for l in log)); print('FAILED:', [l.split(':')[0] for l in log if 'FAILED' in l]); print('DONE')
