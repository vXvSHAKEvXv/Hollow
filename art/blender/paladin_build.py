# Hollow Crown - Iron Vanguard, the Phase 3 prototype (art for Ironbound Paladin, unit id `paladin`).
# Bright cartoon knight in blue-steel plate with gold trim, a tower shield with a glowing oath sun, a
# great helm with a lit visor and a red crest. Built on the shared biped_large rig with all seven clips,
# merged per bone and exported under the 6,000-triangle budget.
# Run in Blender's Python console:
#   import os;D=os.path.join(os.path.expanduser('~'),'Documents','Hollow Assets');A=os.path.join(D,'paladin_build.py');exec(compile(open(A,encoding='utf-8').read(),A,'exec'))
import bpy, math, os
from mathutils import Vector

HA = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets')
for f in ('hollow_toon_kit.py', 'biped_rig.py'):
    p = os.path.join(HA, 'tools', f); exec(compile(open(p, encoding='utf-8').read(), p, 'exec'))
OUT = os.path.join(HA, 'exports')
DETAIL = 0.3                       # game resolution (see the kit); 1.0 would be portrait quality

start_unit('Paladin')
scn.render.fps = 30
materials({
    'steel':    ('#5f7fc0', 0.8),
    'steel_dk': ('#3d4f80', 0.7),
    'white':    ('#e9edf5', 0.6),
    'royal':    '#3d5ad6',
    'gold':     ('#f0b83c', 0.9),
    'red':      '#e0443c',
    'visor':    '#1c0f14',
    'oath':     ('#fff4c2', 0.0, '#ffe08a', 2.5),
    'leather':  ('#7a4a2a', 0.3),
    'blade':    ('#d6deee', 1.0),
    'stone':    '#6f6a80',
    'brick':    '#b8ab98',
    'grass':    '#6ccf4b',
    'rim':      ('#59c46a', 0.3),
}, 'PAL')

# ---- base (render only: the game draws its own team base)
DETAIL, _keep = 1.0, DETAIL
ally_base('stone')
for i, (x, y, z, sx, sy, sz, rz) in enumerate([(-0.27, 0.17, 0.09, 0.13, 0.07, 0.055, 25), (0.25, 0.22, 0.085, 0.11, 0.065, 0.05, -30)]):
    box(f'Base_stone_{i}', 'brick', (x, y, z), (sx, sy, sz), (0, 0, R(rz)), 0.012)
grass_tufts([(0.32, -0.1, 0.4), (-0.3, -0.12, 1.4)])
DETAIL = _keep

arm = build_rig()
B = BONE_AT
V = Vector

# ================= BODY =================
sphere('Pelvis', 'steel_dk', (0, 0, 0.36), (0.13, 0.11, 0.08))
cone('Tabard', 'white', (0, 0, 0.31), 0.19, 0.13, 0.14)
torus('Tabard_hem', 'gold', (0, 0, 0.245), 0.188, 0.01)
torus('Belt', 'leather', (0, 0, 0.405), 0.14, 0.02, scale=(1, 0.86, 1))
box('Belt_buckle', 'gold', (0, -0.122, 0.405), (0.045, 0.018, 0.036), bevel=0.005)
sphere('Breastplate', 'steel', (0, 0, 0.5), (0.165, 0.135, 0.14))
torus('Ab_plate', 'steel_dk', (0, 0, 0.44), 0.13, 0.018, scale=(1, 0.88, 1))
sphere('Chest', 'steel', (0, 0, 0.575), (0.17, 0.138, 0.085))
sun_emblem('Chest_sun', (0, -0.142, 0.54), 0.026, 0.024, mat='oath')
torus('Gorget', 'steel_dk', (0, -0.005, 0.635), 0.07, 0.03)

for s, sd in ((1, 'L'), (-1, 'R')):
    sphere(f'Pauldron_{sd}', 'steel', (0.185 * s, 0, 0.61), (0.11, 0.1, 0.078), (0, R(15 * s), 0))
    sphere(f'Pauldron_{sd}_lower', 'steel_dk', (0.2 * s, 0, 0.565), (0.095, 0.09, 0.045), (0, R(22 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.19 * s, 0, 0.585), 0.095, 0.011, (0, R(15 * s), 0))
    ua, fa, hd = B[f'upper_arm_{sd}'], B[f'forearm_{sd}'], B[f'hand_{sd}']
    taper(f'UpperArm_{sd}', 'steel_dk', tuple(ua[0]), tuple(ua[1]), 0.045, 0.04, cap=False)
    sphere(f'Elbow_{sd}', 'gold', tuple(ua[1]), (0.036, 0.036, 0.036))
    taper(f'Forearm_{sd}', 'steel', tuple(fa[0]), tuple(fa[1]), 0.042, 0.038, cap=False)
    sphere(f'Gauntlet_{sd}', 'steel_dk', tuple(hd[0]), (0.046, 0.046, 0.044))
    th, sh = B[f'thigh_{sd}'], B[f'shin_{sd}']
    taper(f'Thigh_{sd}', 'steel_dk', tuple(th[0]), tuple(th[1]), 0.052, 0.046, cap=False)
    sphere(f'Knee_{sd}', 'gold', tuple(th[1] + V((0, -0.03, 0))), (0.035, 0.03, 0.035))
    taper(f'Shin_{sd}', 'steel', tuple(sh[0]), tuple(sh[1]), 0.046, 0.054, cap=False)
    sphere(f'Sabaton_{sd}', 'steel', (0.085 * s, -0.035, 0.09), (0.062, 0.098, 0.046))
    sphere(f'Sabaton_{sd}_toe', 'gold', (0.085 * s, -0.115, 0.09), (0.035, 0.026, 0.03))

# ================= HEAD: great helm, lit visor, red crest =================
sphere('Helm', 'steel', (0, -0.005, 0.775), (0.135, 0.13, 0.145))
sphere('Helm_visor', 'visor', (0, -0.112, 0.79), (0.1, 0.03, 0.022))
for s, sd in ((1, 'L'), (-1, 'R')):
    sphere(f'Eye_{sd}_glow', 'oath', (0.035 * s, -0.138, 0.79), (0.018, 0.008, 0.012))
torus('Helm_band', 'gold', (0, -0.005, 0.735), 0.133, 0.012, scale=(1, 0.98, 1))
box('Helm_strip', 'gold', (0, -0.133, 0.752), (0.02, 0.012, 0.05), bevel=0.004)
curve('Helm_crest_base', 'gold', [(0, -0.09, 0.885), (0, 0.02, 0.925), (0, 0.12, 0.915)], 0.012)
curve('Helm_crest', 'red', [(0, -0.07, 0.9), (0, 0.02, 0.96), (0, 0.12, 0.95), (0, 0.2, 0.87), (0, 0.23, 0.78)], 0.035, [0.5, 1.0, 1.1, 0.9, 0.4])

# ================= SHIELD (left hand) and SWORD (right hand) =================
def group_at(parts, loc, rot):
    """Build parts around the origin, then move them all into place together."""
    piv = bpy.data.objects.new('pivot', None); col.objects.link(piv)
    for p in parts: p.parent = piv
    piv.location = loc; piv.rotation_euler = rot
    bpy.context.view_layer.update()
    for p in parts:
        mw = p.matrix_world.copy(); p.parent = None; p.matrix_world = mw
    bpy.data.objects.remove(piv, do_unlink=True)

shield = [box('Shield_back', 'gold', (0, 0.006, 0), (0.36, 0.03, 0.48), bevel=0.02),
          box('Shield_face', 'royal', (0, 0, 0), (0.32, 0.034, 0.44), bevel=0.02)]
shield += sun_emblem('Shield_sun', (0, -0.02, 0.02), 0.055, 0.05, mat='oath')
group_at(shield, (0.19, -0.19, 0.40), (0, 0, R(20)))

hand_r = B['hand_R'][0]
d = (B['forearm_R'][1] - B['forearm_R'][0]).normalized()       # the sword continues the forearm line
taper('Sword_grip', 'leather', tuple(hand_r - d * 0.05), tuple(hand_r + d * 0.03), 0.012, 0.012, cap=False)
sphere('Sword_pommel', 'gold', tuple(hand_r - d * 0.06), (0.02, 0.02, 0.02))
taper('Sword_guard', 'gold', tuple(hand_r + d * 0.04 + V((-0.06, 0, 0))), tuple(hand_r + d * 0.04 + V((0.06, 0, 0))), 0.013, 0.013)
blade = taper('Sword_blade', 'blade', tuple(hand_r + d * 0.045), tuple(hand_r + d * 0.40), 0.028, 0.006, cap=False)
blade.scale = (1, 0.3, 1)

# ================= RIG: curves to meshes, parts to bones, merge per bone =================
curves_to_meshes()
attach_all([
    ('Pelvis', 'hips'), ('Tabard', 'hips'), ('Belt', 'hips'),
    ('Breastplate', 'spine1'), ('Ab_plate', 'spine1'), ('Chest', 'spine2'), ('Gorget', 'neck'),
    ('Pauldron_L', 'shoulder_L'), ('Pauldron_R', 'shoulder_R'),
    ('UpperArm_L', 'upper_arm_L'), ('UpperArm_R', 'upper_arm_R'), ('Elbow_L', 'upper_arm_L'), ('Elbow_R', 'upper_arm_R'),
    ('Forearm_L', 'forearm_L'), ('Forearm_R', 'forearm_R'), ('Gauntlet_L', 'hand_L'), ('Gauntlet_R', 'hand_R'),
    ('Thigh_L', 'thigh_L'), ('Thigh_R', 'thigh_R'), ('Knee_L', 'thigh_L'), ('Knee_R', 'thigh_R'),
    ('Shin_L', 'shin_L'), ('Shin_R', 'shin_R'), ('Sabaton_L', 'foot_L'), ('Sabaton_R', 'foot_R'),
    ('Helm', 'head'), ('Eye_', 'head'),
    ('Shield', 'prop_L'), ('Sword_', 'prop_R'),
])
DETAILS = ('Eye_', 'Chest_sun', 'Shield_sun', 'Belt_buckle', 'Helm_strip', 'Sabaton_L_toe', 'Sabaton_R_toe')
merge_by_bone(DETAILS)

# ================= CLIPS: arms aimed in world directions, so the sword always reads =================
stride = {'spine1': 6}
clip('Idle', [(1, {}), (31, {'hips_up': 0.008, 'spine1': 2, 'head': -3}), (61, {})])
a = {**stride, 'thigh_L': -28, 'thigh_R': 25, 'shin_R': 20, 'upper_arm_L': 12, 'upper_arm_R': -12}
b = {**stride, 'thigh_L': 25, 'shin_L': 20, 'thigh_R': -28, 'upper_arm_L': -12, 'upper_arm_R': 12}
clip('Move', [(1, a), (4, {**stride, 'hips_up': 0.02}), (8, b), (11, {**stride, 'hips_up': 0.02}), (15, a)])
clip('Attack', [
    (1, {}),
    (4, {'spine1': (-6, 0, -18), 'upper_arm_R': aim((-0.45, 0.35, 0.8)), 'forearm_R': aim((-0.1, 0.3, 1.0)), 'upper_arm_L': aim((0.25, -0.5, -0.8))}),
    (8, {'spine1': (14, 0, 18), 'upper_arm_R': aim((-0.15, -0.95, 0.1)), 'forearm_R': aim((0.35, -0.8, -0.45)), 'upper_arm_L': aim((0.3, -0.3, -0.9))}),
    (13, {})])
raise_sword = {'upper_arm_R': aim((-0.25, 0.05, 1)), 'forearm_R': aim((-0.1, 0, 1)), 'upper_arm_L': aim((0.3, -0.4, -0.85)), 'head': -10, 'spine1': -6}
clip('Special', [
    (1, {}), (10, raise_sword), (16, {**raise_sword, 'spine1': -9}),
    (20, {'spine1': 22, 'thigh_L': -30, 'shin_L': 40, 'hips_up': -0.04, 'upper_arm_L': aim((0.15, -0.8, -0.6)), 'forearm_L': aim((0.05, -0.3, -0.95)),
          'upper_arm_R': aim((-0.3, -0.4, 0.85)), 'forearm_R': aim((-0.1, -0.2, 1))}),
    (29, {})])
clip('Hit', [(1, {}), (3, {'spine1': (-14, 0, 6), 'head': -12, 'hips_up': -0.01, 'upper_arm_L': aim((0.3, -0.7, -0.5))}), (7, {})])
clip('Death', [(1, {}), (8, {'thigh_L': -50, 'shin_L': 90, 'thigh_R': -50, 'shin_R': 90, 'hips_up': -0.12, 'spine1': 20}),
               (21, {'hips': -75, 'hips_up': -0.22, 'thigh_L': -80, 'shin_L': 60, 'thigh_R': -70, 'shin_R': 50,
                     'upper_arm_L': (-40, 0, 30), 'upper_arm_R': (-40, 0, -30)})])
cheer = {'upper_arm_R': aim((-0.2, 0, 1)), 'forearm_R': aim((-0.05, 0, 1)), 'head': -12, 'spine1': -6}
clip('Victory', [(1, {}), (10, {**cheer, 'hips_up': 0.03}), (20, cheer), (30, {**cheer, 'hips_up': 0.03}), (46, cheer)])

finish('PAL', skip=('Detail_',))

tris = triangle_count()
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, 'paladin_stats.txt'), 'w') as fh:
    parts = sorted((o.name, sum(len(p.vertices) - 2 for p in o.data.polygons)) for o in col.objects if o.parent is arm and o.type == 'MESH')
    fh.write(f'triangles {tris}\nmeshes {len(parts)}\n' + '\n'.join(f'{n} {t}' for n, t in parts))
print('PALADIN TRIANGLES', tris)
export_glb(os.path.join(OUT, 'unit_paladin.glb'))
render_clip_stills(OUT, 'paladin')
scn.frame_set(1)
scn.render.filepath = os.path.join(OUT, 'paladin_render.png')
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HA, 'paladin.blend'))
print('PALADIN DONE')
