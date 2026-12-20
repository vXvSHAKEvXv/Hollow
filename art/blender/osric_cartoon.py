# Hollow Crown unit model: Brother Osric, Pilgrim of the Dawn Road (Celestial / Mystic, human).
# Silhouette: a round, kindly monk in a cream robe and lavender tabard, a floating halo ring and an
# open hand of healing light (Mystic cue, Sanctuary), big Prayer Beads (his relic), a pilgrim's staff
# with a dawn-sun top and a water gourd, a travel satchel. Base: a dirt road, a milestone, flowers.
import bpy, math, os
from mathutils import Vector

KIT = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools', 'hollow_toon_kit.py')
exec(compile(open(KIT, encoding='utf-8').read(), KIT, 'exec'))

start_unit('Osric')

materials({
    'robe':    '#f3ead6',
    'tabard':  '#8a7fd0',
    'gold':    ('#f0b83c', 0.9),
    'dawn':    '#ff9f43',
    'rope':    '#c9a36a',
    'skin':    '#f4c49c',
    'cheek':   '#f2899e',
    'hair':    '#b8b2a8',
    'bead':    ('#8a4a2a', 0.5),
    'wood':    '#9a6a3e',
    'leather': ('#7a4a2a', 0.3),
    'halo':    ('#fff4c2', 0.0, '#fff4c2', 3.0),
    'heal':    ('#fff4c2', 0.0, '#ffe08a', 2.5),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#5a8fd8', 0.6),
    'pupil':   '#1c0f14',
    'road':    '#b89a72',
    'stone':   '#8d8478',
    'pink':    '#f2899e',
    'yellow':  '#f6c445',
    'grass':   '#6ccf4b',
    'rim':     ('#59c46a', 0.3),
}, 'OSR')

# ================= BASE: the Dawn Road =================
ally_base('road')
box('Milestone', 'stone', (-0.27, 0.17, 0.12), (0.08, 0.06, 0.12), (0, 0, R(25)), 0.012)
cyl('Milestone_top', 'stone', (-0.27, 0.17, 0.18), 0.04, 0.06, (R(90), 0, R(25)), 32)
for i, (x, y, m) in enumerate([(0.3, -0.08, 'pink'), (0.26, 0.12, 'yellow'), (-0.12, -0.32, 'yellow'), (0.08, -0.33, 'pink')]):
    taper(f'Flower_{i}_stem', 'grass', (x, y, 0.062), (x, y, 0.12), 0.005, 0.005, cap=False)
    sphere(f'Flower_{i}_bloom', m, (x, y, 0.125), (0.022, 0.022, 0.014), seg=14)
    sphere(f'Flower_{i}_heart', 'yellow' if m == 'pink' else 'dawn', (x, y - 0.012, 0.128), (0.008, 0.005, 0.008), seg=10)
grass_tufts([(0.33, 0.02, 0.5), (-0.33, -0.08, 1.6), (0.1, 0.3, 2.4)])

# ================= ROBE AND BODY =================
for s, sd in ((-1, 'L'), (1, 'R')):
    box(f'Sandal_{sd}', 'leather', (0.075 * s, -0.08, 0.07), (0.07, 0.12, 0.014), bevel=0.005)
    sphere(f'Foot_{sd}', 'skin', (0.075 * s, -0.09, 0.09), (0.04, 0.065, 0.026))
cone('Robe', 'robe', (0, 0.0, 0.33), 0.22, 0.14, 0.38)
torus('Robe_hem', 'gold', (0, 0, 0.142), 0.218, 0.01)
sphere('Belly', 'robe', (0, -0.01, 0.43), (0.17, 0.15, 0.15))
sphere('Tabard', 'tabard', (0, -0.12, 0.38), (0.1, 0.05, 0.18))
torus('Rope_belt', 'rope', (0, -0.005, 0.42), 0.168, 0.016, scale=(1, 0.92, 1))
sphere('Rope_knot', 'rope', (0.06, -0.15, 0.415), (0.022, 0.018, 0.022), seg=16)
taper('Rope_end_a', 'rope', (0.06, -0.155, 0.41), (0.07, -0.17, 0.3), 0.01, 0.01)
taper('Rope_end_b', 'rope', (0.065, -0.15, 0.41), (0.09, -0.16, 0.32), 0.01, 0.01)
torus('Dawn_sash', 'dawn', (0, 0, 0.5), 0.165, 0.02, (0, R(32), 0), (1, 0.9, 1))
sphere('Chest', 'robe', (0, 0.0, 0.56), (0.15, 0.125, 0.08))
torus('Cowl', 'robe', (0, 0.01, 0.62), 0.1, 0.045)
sphere('Cowl_back', 'robe', (0, 0.1, 0.62), (0.1, 0.06, 0.07))
# satchel on the hip
sphere('Satchel', 'leather', (0.19, 0.06, 0.36), (0.05, 0.065, 0.06))

# ================= PRAYER BEADS (his relic) =================
for k in range(15):
    a = math.radians(200 + k * (140 / 14))
    x, z = 0.115 * math.cos(a), 0.61 + 0.13 * math.sin(a)
    y = -0.115 - 0.05 * (-math.sin(a))
    sphere(f'Bead_{k}', 'gold' if k % 4 == 0 else 'bead', (x, y, z), (0.017, 0.017, 0.017), seg=14)
sun_emblem('Bead_sun', (0.0, -0.172, 0.455), 0.022, 0.02)

# ================= STAFF ARM (viewer's left): pilgrim's staff with the dawn sun and a gourd =================
taper('Arm_L_upper', 'robe', (-0.16, 0.0, 0.56), (-0.22, -0.07, 0.47), 0.045, 0.042)
taper('Arm_L_sleeve', 'robe', (-0.22, -0.07, 0.47), (-0.19, -0.16, 0.5), 0.042, 0.058, cap=False)
sphere('Hand_L', 'skin', (-0.188, -0.18, 0.5), (0.038, 0.038, 0.038))
taper('Staff', 'wood', (-0.21, -0.21, 0.08), (-0.18, -0.17, 1.0), 0.015, 0.016)
torus('Staff_wrap', 'dawn', (-0.183, -0.174, 0.9), 0.02, 0.007)
sun_emblem('Staff_sun', (-0.178, -0.178, 1.05), 0.04, 0.04)
taper('Gourd_cord', 'rope', (-0.185, -0.18, 0.88), (-0.205, -0.21, 0.8), 0.004, 0.004, cap=False)
sphere('Gourd', 'dawn', (-0.21, -0.215, 0.76), (0.035, 0.035, 0.045))
sphere('Gourd_neck', 'dawn', (-0.207, -0.212, 0.81), (0.018, 0.018, 0.02), seg=16)

# ================= HEALING HAND (viewer's right) =================
taper('Arm_R_upper', 'robe', (0.16, 0.0, 0.56), (0.23, -0.06, 0.48), 0.045, 0.042)
taper('Arm_R_sleeve', 'robe', (0.23, -0.06, 0.48), (0.21, -0.15, 0.52), 0.042, 0.058, cap=False)
sphere('Hand_R', 'skin', (0.21, -0.175, 0.53), (0.042, 0.04, 0.026))
sphere('Heal_light', 'heal', (0.21, -0.18, 0.6), (0.036, 0.036, 0.036))
for k, (dx, dz) in enumerate([(-0.05, 0.03), (0.05, 0.05), (0.0, 0.1), (0.035, -0.01)]):
    cone(f'Heal_spark_{k}', 'heal', (0.21 + dx, -0.18, 0.6 + dz), 0.009, 0.0, 0.03)

# ================= HEAD: kind round face, tonsure, floating halo =================
sphere('Head', 'skin', (0, -0.01, 0.78), (0.13, 0.125, 0.135))
sphere('Head_chin', 'skin', (0, -0.06, 0.7), (0.07, 0.06, 0.04))
torus('Hair_ring', 'hair', (0, 0.02, 0.835), 0.118, 0.028, (R(-20), 0, 0), (1, 1.04, 1))
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Ear_{sd}', 'skin', (0.13 * s, 0.0, 0.775), (0.022, 0.03, 0.036), seg=16)
    sphere(f'Eye_{sd}_white', 'white', (0.048 * s, -0.115, 0.795), (0.033, 0.017, 0.038), (0, 0, R(-8 * s)))
    sphere(f'Eye_{sd}_iris', 'iris', (0.046 * s, -0.128, 0.79), (0.021, 0.008, 0.024))
    sphere(f'Eye_{sd}_pupil', 'pupil', (0.045 * s, -0.134, 0.79), (0.01, 0.005, 0.013), seg=12)
    sphere(f'Eye_{sd}_shine', 'white', (0.038 * s, -0.137, 0.802), (0.006, 0.004, 0.006), seg=12)
    cone(f'Brow_{sd}', 'hair', (0.05 * s, -0.12, 0.842), 0.013, 0.005, 0.06, (0, R(80 if s > 0 else -40), 0))
    sphere(f'Cheek_{sd}', 'cheek', (0.075 * s, -0.103, 0.752), (0.026, 0.01, 0.017), seg=14)
sphere('Nose', 'skin', (0, -0.14, 0.768), (0.03, 0.026, 0.03))
curve('Mouth', 'pupil', [(-0.042, -0.118, 0.742), (-0.015, -0.13, 0.73), (0.015, -0.13, 0.73), (0.042, -0.118, 0.742)], 0.0055, [0.5, 1.0, 1.0, 0.5])
torus('Halo', 'halo', (0, 0.01, 0.97), 0.11, 0.011, (R(12), 0, 0))

head_rig(('Head', 'Hair_', 'Ear_', 'Eye_', 'Brow_', 'Cheek_', 'Nose', 'Mouth', 'Halo'))

finish('OSR', skip=('Halo', 'Bead_', 'Heal_spark', 'Flower_', 'Cheek_', 'Staff_wrap', 'Rope_end', 'Staff_sun'))
