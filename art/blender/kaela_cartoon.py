# Hollow Crown unit model: Kaela Swiftwind, Swiftwind Duelist (Sylvan / Assassin, elf).
# Silhouette: a crouched lunge, deep green hood with elf ears through it, a mask over the lower face,
# glowing green eyes and twin curved daggers (Assassin cue, Twin Fangs relic); a cloak and scarf
# streaming back and leaves whirling round her (Tempest, "Gone before the leaves fall").
# Base: mossy forest floor with a root, fallen leaves and a red mushroom.
import bpy, math, os
from mathutils import Vector

KIT = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools', 'hollow_toon_kit.py')
exec(compile(open(KIT, encoding='utf-8').read(), KIT, 'exec'))

start_unit('Kaela')

materials({
    'cloak':   '#2f9e57',
    'cloak_dk':'#1f5e3a',
    'lime':    ('#9be35a', 0.3),
    'leather': ('#7a4a2a', 0.3),
    'purple':  '#b34fd8',
    'skin':    '#f2c7a5',
    'hair':    '#eef2e6',
    'blade':   ('#d6deee', 1.0),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#7dff6a', 0.8, '#c6ff8a', 1.4),
    'pupil':   '#1c0f14',
    'moss':    '#4f7a3a',
    'leaf':    '#8fd44f',
    'leaf2':   '#f2a33a',
    'mush':    '#e0443c',
    'stem':    '#f4ead2',
    'grass':   '#6ccf4b',
    'rim':     ('#59c46a', 0.3),
}, 'KAE')

# ================= BASE: forest floor =================
ally_base('moss')
curve('Root', 'leather', [(-0.38, 0.1, 0.07), (-0.25, 0.2, 0.08), (-0.12, 0.25, 0.07), (0.0, 0.33, 0.066)], 0.022, [1.2, 1.0, 0.8, 0.4])
cyl('Mush_stem', 'stem', (0.3, 0.06, 0.09), 0.012, 0.055, verts=16)
sphere('Mush_cap', 'mush', (0.3, 0.06, 0.118), (0.04, 0.04, 0.025), seg=20)
for k, (dx, dy) in enumerate([(0.015, -0.02), (-0.018, -0.012), (0.0, 0.02)]):
    sphere(f'Mush_dot_{k}', 'stem', (0.3 + dx, 0.06 + dy, 0.138), (0.007, 0.007, 0.004), seg=10)
for i, (x, y, rz, m) in enumerate([(0.2, -0.27, 0.4, 'leaf'), (-0.28, -0.12, 1.3, 'leaf2'), (0.08, -0.34, 2.0, 'leaf2'), (-0.05, 0.22, 2.6, 'leaf')]):
    sphere(f'Ground_leaf_{i}', m, (x, y, 0.066), (0.032, 0.016, 0.004), (0, 0, rz), seg=12)
grass_tufts([(0.33, -0.1, 0.3), (-0.33, -0.02, 1.0), (0.18, 0.28, 2.0)])

# ================= LEGS: crouched lunge =================
taper('Thigh_L', 'cloak_dk', (-0.07, 0.0, 0.33), (-0.12, -0.11, 0.22), 0.05, 0.042)
taper('Shin_L', 'cloak_dk', (-0.12, -0.11, 0.22), (-0.11, -0.09, 0.11), 0.042, 0.035)
sphere('Boot_L', 'leather', (-0.11, -0.12, 0.095), (0.05, 0.085, 0.042))
torus('Knee_wrap_L', 'leather', (-0.12, -0.11, 0.22), 0.042, 0.01, (R(60), 0, 0))
taper('Thigh_R', 'cloak_dk', (0.07, 0.0, 0.33), (0.12, 0.08, 0.2), 0.05, 0.042)
taper('Shin_R', 'cloak_dk', (0.12, 0.08, 0.2), (0.15, 0.15, 0.1), 0.042, 0.035)
sphere('Boot_R', 'leather', (0.155, 0.14, 0.09), (0.048, 0.08, 0.04), (0, 0, R(20)))

# ================= BODY =================
sphere('Tunic', 'cloak_dk', (0, -0.02, 0.44), (0.12, 0.1, 0.13))
sphere('Vest', 'leather', (0, -0.025, 0.48), (0.126, 0.104, 0.085))
torus('Sash', 'purple', (0, -0.015, 0.37), 0.12, 0.02, (R(10), R(-8), 0), (1, 0.9, 1))
taper('Sash_tail_a', 'purple', (0.05, 0.07, 0.37), (0.13, 0.22, 0.32), 0.018, 0.01, cap=False)
taper('Sash_tail_b', 'purple', (0.03, 0.08, 0.36), (0.07, 0.23, 0.26), 0.016, 0.009, cap=False)
cone('Cloak', 'cloak', (0, 0.13, 0.43), 0.21, 0.1, 0.4, (R(28), 0, 0), (1, 0.4, 1))
torus('Cloak_hem', 'lime', (0, 0.2, 0.26), 0.205, 0.009, (R(28), 0, 0), (1, 0.4, 1))
torus('Scarf', 'lime', (0, -0.02, 0.61), 0.085, 0.03, (R(-5), 0, 0))
curve('Scarf_tail', 'lime', [(0.05, 0.06, 0.6), (0.11, 0.15, 0.56), (0.17, 0.22, 0.5), (0.23, 0.26, 0.47)], 0.026, [1.0, 0.9, 0.7, 0.3])

# ================= ARMS AND THE TWIN FANGS =================
sphere('Shoulder_L', 'cloak', (-0.13, 0.0, 0.56), (0.055, 0.055, 0.05))
sphere('Shoulder_R', 'cloak', (0.13, 0.0, 0.56), (0.055, 0.055, 0.05))
# viewer's right: low forward thrust
taper('Arm_R_upper', 'cloak_dk', (0.13, 0.0, 0.55), (0.2, -0.1, 0.45), 0.036, 0.032)
taper('Arm_R_lower', 'cloak_dk', (0.2, -0.1, 0.45), (0.17, -0.22, 0.38), 0.032, 0.03)
sphere('Glove_R', 'leather', (0.165, -0.24, 0.37), (0.036, 0.036, 0.036))
torus('Fang_R_guard', 'lime', (0.165, -0.258, 0.37), 0.026, 0.008, (R(80), 0, 0))
curve('Fang_R', 'blade', [(0.165, -0.265, 0.365), (0.18, -0.33, 0.33), (0.2, -0.38, 0.35), (0.215, -0.4, 0.38)], 0.02, [1.0, 0.9, 0.5, 0.1])
# viewer's left: raised high behind, reverse grip
taper('Arm_L_upper', 'cloak_dk', (-0.13, 0.0, 0.55), (-0.21, 0.02, 0.63), 0.036, 0.032)
taper('Arm_L_lower', 'cloak_dk', (-0.21, 0.02, 0.63), (-0.24, -0.04, 0.72), 0.032, 0.03)
sphere('Glove_L', 'leather', (-0.245, -0.05, 0.735), (0.036, 0.036, 0.036))
torus('Fang_L_guard', 'lime', (-0.25, -0.055, 0.755), 0.026, 0.008, (R(10), R(-30), 0))
curve('Fang_L', 'blade', [(-0.25, -0.055, 0.76), (-0.3, -0.06, 0.84), (-0.36, -0.04, 0.89), (-0.4, -0.02, 0.89)], 0.02, [1.0, 0.9, 0.5, 0.1])

# ================= WHIRLING LEAVES (Tempest) =================
for i, (x, y, z, rx, rz, m) in enumerate([(-0.3, -0.25, 0.42, 30, 20, 'leaf'), (0.3, -0.18, 0.62, -20, 70, 'leaf2'),
                                           (0.33, 0.05, 0.4, 40, 130, 'leaf'), (-0.32, 0.12, 0.3, -35, 200, 'leaf2'),
                                           (0.22, -0.3, 0.2, 15, 260, 'leaf'), (-0.15, -0.34, 0.6, -30, 300, 'leaf')]):
    sphere(f'Leaf_{i}', m, (x, y, z), (0.03, 0.014, 0.005), (R(rx), R(25), R(rz)), seg=12)

# ================= HEAD: hood, mask, elf ears =================
sphere('Head', 'skin', (0, -0.02, 0.76), (0.12, 0.115, 0.128))
for s, sd in ((-1, 'L'), (1, 'R')):
    cone(f'Ear_{sd}', 'skin', (0.135 * s, -0.01, 0.79), 0.026, 0.002, 0.13, (0, R(66 * s), 0))
    sphere(f'Eye_{sd}_white', 'white', (0.046 * s, -0.12, 0.775), (0.034, 0.017, 0.036), (0, 0, R(-14 * s)))
    sphere(f'Eye_{sd}_iris', 'iris', (0.044 * s, -0.133, 0.771), (0.022, 0.008, 0.024))
    sphere(f'Eye_{sd}_pupil', 'pupil', (0.043 * s, -0.139, 0.771), (0.007, 0.005, 0.018), seg=12)
    sphere(f'Eye_{sd}_shine', 'white', (0.036 * s, -0.142, 0.783), (0.006, 0.004, 0.006), seg=12)
    cone(f'Brow_{sd}', 'cloak_dk', (0.048 * s, -0.126, 0.812), 0.012, 0.004, 0.06, (0, R(42 if s > 0 else -76), 0))
    taper(f'Hair_strand_{sd}', 'hair', (0.04 * s, -0.11, 0.86), (0.075 * s, -0.12, 0.8), 0.018, 0.006)
sphere('Mask', 'cloak_dk', (0, -0.07, 0.715), (0.105, 0.08, 0.05))
sphere('Hood', 'cloak', (0, 0.04, 0.79), (0.155, 0.15, 0.15))
torus('Hood_rim', 'lime', (0, -0.075, 0.785), 0.118, 0.013, (R(80), 0, 0), (1.0, 1.15, 1.0))
cone('Hood_peak', 'cloak', (0, 0.12, 0.92), 0.06, 0.0, 0.13, (R(-40), 0, 0))
curve('Hair_braid', 'hair', [(0.0, 0.14, 0.76), (0.04, 0.2, 0.66), (0.07, 0.22, 0.56), (0.08, 0.2, 0.47)], 0.024, [1.0, 0.9, 0.7, 0.3])

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Hair_', 'Mask', 'Hood'), pivot=(0, -0.02, 0.62), rot=(-10, 0, 20))

finish('KAE', skip=('Mush_dot', 'Ground_leaf', 'Fang_R_guard', 'Fang_L_guard', 'Hair_strand'))
