# Hollow Crown - Phase 2 rig test: a simple Iron Vanguard stand-in on the shared biped_large rig with
# all seven clips, exported as a GLB for the game's loader. Not final art: it proves the pipeline.
# Run in Blender's Python console:
#   import os;D=os.path.join(os.path.expanduser('~'),'Documents','Hollow Assets');A=os.path.join(D,'rigtest_build.py');exec(compile(open(A,encoding='utf-8').read(),A,'exec'))
import bpy, math, os
from mathutils import Vector

TOOLS = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for f in ('hollow_toon_kit.py', 'biped_rig.py'):
    p = os.path.join(TOOLS, f); exec(compile(open(p, encoding='utf-8').read(), p, 'exec'))
OUT = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'exports')

start_unit('RigTest')
scn.render.fps = 30
materials({
    'armor':  ('#e9edf5', 0.8),
    'steel':  ('#5f7fc0', 0.8),
    'gold':   ('#f0b83c', 0.9),
    'blue':   '#3d5ad6',
    'red':    '#e0443c',
    'skin':   '#f4c49c',
    'hair':   '#8a4b26',
    'white':  ('#fffaf0', 0.6),
    'iris':   ('#3f8fff', 0.8, '#9fd0ff', 0.6),
    'pupil':  '#1c0f14',
    'blade':  ('#d6deee', 1.0),
    'stone':  '#6f6a80',
    'grass':  '#6ccf4b',
    'rim':    ('#59c46a', 0.3),
}, 'RIG')

ally_base('stone')
arm = build_rig()
B = BONE_AT

# ---- body parts, each later parented to one bone
sphere('Pelvis', 'steel', (0, 0, 0.36), (0.13, 0.11, 0.08))
cone('Skirt', 'blue', (0, 0, 0.33), 0.19, 0.13, 0.12)
torus('Belt', 'gold', (0, 0, 0.4), 0.14, 0.016, scale=(1, 0.86, 1))
sphere('Torso', 'armor', (0, 0, 0.52), (0.155, 0.125, 0.14))
sphere('Chest_badge', 'gold', (0, -0.125, 0.54), (0.035, 0.012, 0.035), seg=20)
torus('Gorget', 'steel', (0, -0.005, 0.635), 0.065, 0.028)
for s, sd in ((1, 'L'), (-1, 'R')):
    sphere(f'Pauldron_{sd}', 'armor', (0.18 * s, 0, 0.6), (0.1, 0.095, 0.07), (0, R(15 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.185 * s, 0, 0.575), 0.09, 0.011, (0, R(15 * s), 0))
    ua, fa, hd = B[f'upper_arm_{sd}'], B[f'forearm_{sd}'], B[f'hand_{sd}']
    taper(f'UpperArm_{sd}', 'steel', tuple(ua[0]), tuple(ua[1]), 0.045, 0.04)
    taper(f'Forearm_{sd}', 'armor', tuple(fa[0]), tuple(fa[1]), 0.04, 0.036)
    sphere(f'Gauntlet_{sd}', 'steel', tuple(hd[0]), (0.045, 0.045, 0.045))
    th, sh, ft = B[f'thigh_{sd}'], B[f'shin_{sd}'], B[f'foot_{sd}']
    taper(f'Thigh_{sd}', 'steel', tuple(th[0]), tuple(th[1]), 0.05, 0.045)
    taper(f'Shin_{sd}', 'armor', tuple(sh[0]), tuple(sh[1]), 0.045, 0.05)
    sphere(f'Boot_{sd}', 'steel', (0.085 * s, -0.035, 0.09), (0.06, 0.095, 0.045))
# head
sphere('Head', 'skin', (0, -0.01, 0.77), (0.12, 0.115, 0.13))
for s, sd in ((1, 'L'), (-1, 'R')):
    sphere(f'Eye_{sd}_white', 'white', (0.046 * s, -0.108, 0.785), (0.032, 0.017, 0.038))
    sphere(f'Eye_{sd}_iris', 'iris', (0.044 * s, -0.121, 0.78), (0.021, 0.008, 0.025))
    sphere(f'Eye_{sd}_pupil', 'pupil', (0.043 * s, -0.127, 0.78), (0.01, 0.005, 0.013), seg=12)
    cone(f'Brow_{sd}', 'hair', (0.048 * s, -0.115, 0.83), 0.015, 0.005, 0.06, (0, R(42 if s > 0 else -76), 0))
    taper(f'Moustache_{sd}', 'hair', (0.006 * s, -0.13, 0.738), (0.07 * s, -0.112, 0.722), 0.018, 0.007)
sphere('Nose', 'skin', (0, -0.13, 0.758), (0.02, 0.02, 0.024))
sphere('Helm', 'armor', (0, 0.012, 0.825), (0.138, 0.133, 0.1))
torus('Helm_band', 'gold', (0, 0, 0.832), 0.13, 0.013, (R(-8), 0, 0))
curve('Helm_plume', 'red', [(0, -0.06, 0.91), (0, 0.02, 0.98), (0, 0.11, 0.98), (0, 0.19, 0.9), (0, 0.23, 0.82)], 0.035, [0.5, 1.0, 1.1, 0.9, 0.4])
# shield on the left hand, sword in the right
pl = B['prop_L'][0]
box('Shield', 'blue', tuple(pl + Vector((0.04, -0.05, 0.02))), (0.05, 0.3, 0.38), (0, 0, R(-20)), 0.012)
sphere('Shield_boss', 'gold', tuple(pl + Vector((0.07, -0.06, 0.03))), (0.02, 0.05, 0.05), (0, 0, R(-20)), seg=20)
pr = B['prop_R'][0]
taper('Sword_grip', 'hair', tuple(pr + Vector((0, 0, -0.03))), tuple(pr + Vector((0, 0, 0.04))), 0.012, 0.012, cap=False)
taper('Sword_guard', 'gold', tuple(pr + Vector((-0.06, 0, 0.045))), tuple(pr + Vector((0.06, 0, 0.045))), 0.014, 0.014)
blade = taper('Sword_blade', 'blade', tuple(pr + Vector((0, 0, 0.05))), tuple(pr + Vector((0, 0, 0.36))), 0.028, 0.006, cap=False)
blade.scale = (1, 0.3, 1)

attach_all([
    ('Pelvis', 'hips'), ('Skirt', 'hips'), ('Belt', 'hips'),
    ('Torso', 'spine1'), ('Chest_', 'spine2'), ('Gorget', 'neck'),
    ('Pauldron_L', 'shoulder_L'), ('Pauldron_R', 'shoulder_R'),
    ('UpperArm_L', 'upper_arm_L'), ('UpperArm_R', 'upper_arm_R'),
    ('Forearm_L', 'forearm_L'), ('Forearm_R', 'forearm_R'),
    ('Gauntlet_L', 'hand_L'), ('Gauntlet_R', 'hand_R'),
    ('Thigh_L', 'thigh_L'), ('Thigh_R', 'thigh_R'), ('Shin_L', 'shin_L'), ('Shin_R', 'shin_R'),
    ('Boot_L', 'foot_L'), ('Boot_R', 'foot_R'),
    ('Head', 'head'), ('Eye_', 'head'), ('Brow_', 'head'), ('Moustache_', 'head'), ('Nose', 'head'), ('Helm', 'head'),
    ('Shield', 'prop_L'), ('Sword_', 'prop_R'),
])

standard_clips(prop_arm='R')
finish('RIG', skip=('Chest_badge', 'Shield_boss', 'Belt'))

export_glb(os.path.join(OUT, 'unit_rigtest.glb'))
render_clip_stills(OUT, 'rigtest')
print('RIGTEST DONE')
