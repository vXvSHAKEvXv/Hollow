# Hollow Crown unit model: Vexa, the Ember Witch (Infernal / Arcanist, human).
# Silhouette: tall bent witch hat, staff topped with a burning focus (Arcanist cue), a fireball in her
# open hand (Pyrestorm, Witch's Kindling), wild red hair, a smile ("She smiles at fire").
# Base: cracked basalt with glowing lava seams and ember rocks.
import bpy, math, os
from mathutils import Vector

KIT = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools', 'hollow_toon_kit.py')
exec(compile(open(KIT, encoding='utf-8').read(), KIT, 'exec'))

start_unit('Vexa')

materials({
    'robe':   '#c42a35',
    'dark':   '#3a2034',
    'ember':  ('#ff7a2f', 0.3),
    'flame':  ('#ffb03a', 0.0, '#ff8a2a', 2.5),
    'gold':   ('#f0b83c', 0.9),
    'skin':   '#f6caa8',
    'hair':   '#e8452c',
    'lips':   '#a8202e',
    'white':  ('#fffaf0', 0.6),
    'iris':   ('#ffb03a', 0.8, '#ffb03a', 1.0),
    'pupil':  '#1c0f14',
    'wood':   '#6b4030',
    'basalt': '#4a3438',
    'lava':   ('#ff6a3d', 0.0, '#ff8a2a', 3.0),
    'rock':   '#6b5a60',
    'grass':  '#6ccf4b',
    'rim':    ('#59c46a', 0.3),
}, 'VEX')

# ================= BASE: basalt, lava seams, ember rocks =================
ally_base('basalt')
for i, pts in enumerate([
        [(-0.3, -0.05, 0.066), (-0.18, -0.1, 0.066), (-0.1, -0.22, 0.066), (0.02, -0.28, 0.066)],
        [(0.12, 0.3, 0.066), (0.2, 0.18, 0.066), (0.33, 0.12, 0.066)],
        [(0.15, -0.2, 0.066), (0.26, -0.16, 0.066), (0.32, -0.22, 0.066)]]):
    curve(f'Lava_seam_{i}', 'lava', pts, 0.008, kind='POLY')
for i, (x, y, s) in enumerate([(-0.27, 0.17, 0.05), (-0.2, 0.26, 0.035), (0.3, 0.02, 0.04), (0.06, -0.33, 0.03)]):
    sphere(f'Ember_rock_{i}', 'rock', (x, y, 0.062 + s * 0.6), (s, s * 0.85, s * 0.7), seg=12)
    sphere(f'Ember_rock_{i}_glow', 'lava', (x, y - s * 0.6, 0.062 + s * 0.6), (s * 0.35, s * 0.2, s * 0.3), seg=10)

# ================= LEGS, DRESS, BODY =================
for s, sd in ((-1, 'L'), (1, 'R')):
    taper(f'Leg_{sd}', 'dark', (0.07 * s, 0.0, 0.15), (0.06 * s, 0.0, 0.3), 0.036, 0.044)
    sphere(f'Boot_{sd}', 'dark', (0.075 * s, -0.035, 0.1), (0.058, 0.1, 0.048))
    curve(f'Boot_{sd}_toe', 'dark', [(0.075 * s, -0.1, 0.1), (0.077 * s, -0.16, 0.11), (0.078 * s, -0.19, 0.14), (0.078 * s, -0.175, 0.17)], 0.028, [1.1, 0.8, 0.5, 0.25])
cone('Dress', 'robe', (0, 0.0, 0.33), 0.215, 0.11, 0.3)
torus('Dress_hem', 'ember', (0, 0, 0.183), 0.212, 0.014)
for i in range(10):
    a = i * math.tau / 10 + 0.3
    cone(f'Hem_flame_{i}', 'flame', (0.212 * math.cos(a), 0.212 * math.sin(a), 0.16), 0.024, 0.0, 0.06, (R(180), 0, 0))
sphere('Corset', 'dark', (0, 0, 0.5), (0.13, 0.11, 0.1))
torus('Corset_laces', 'ember', (0, -0.01, 0.5), 0.128, 0.01, scale=(1, 0.86, 1))
sphere('Bodice', 'robe', (0, 0, 0.565), (0.135, 0.11, 0.075))
torus('Belt', 'gold', (0, 0, 0.455), 0.122, 0.014, scale=(1, 0.88, 1))
sphere('Belt_gem', 'flame', (0, -0.11, 0.455), (0.02, 0.012, 0.02), seg=16)
cone('Shawl', 'dark', (0, 0.1, 0.4), 0.22, 0.13, 0.42, (R(8), 0, 0), (1, 0.4, 1))
for s, sd in ((-1, 'L'), (1, 'R')):
    cone(f'Collar_{sd}', 'dark', (0.09 * s, 0.05, 0.68), 0.05, 0.0, 0.16, (R(-15), R(22 * s), 0))
    sphere(f'Shoulder_{sd}', 'robe', (0.145 * s, 0.0, 0.585), (0.06, 0.06, 0.05))

# ================= STAFF ARM (viewer's left) and the burning staff =================
taper('Arm_L_upper', 'robe', (-0.145, 0.0, 0.57), (-0.2, -0.06, 0.47), 0.036, 0.032)
taper('Arm_L_sleeve', 'robe', (-0.2, -0.06, 0.47), (-0.183, -0.16, 0.5), 0.032, 0.05, cap=False)
torus('Cuff_L', 'ember', (-0.183, -0.16, 0.5), 0.047, 0.01, (R(80), 0, R(-15)))
sphere('Hand_L', 'skin', (-0.182, -0.185, 0.5), (0.036, 0.036, 0.036))
taper('Staff', 'wood', (-0.2, -0.2, 0.08), (-0.16, -0.16, 1.0), 0.013, 0.018)
curve('Staff_claw_a', 'gold', [(-0.16, -0.16, 0.98), (-0.2, -0.17, 1.04), (-0.19, -0.18, 1.1)], 0.01, [1, 0.8, 0.3])
curve('Staff_claw_b', 'gold', [(-0.16, -0.16, 0.98), (-0.12, -0.15, 1.04), (-0.13, -0.14, 1.1)], 0.01, [1, 0.8, 0.3])
sphere('Staff_focus', 'flame', (-0.16, -0.16, 1.055), (0.042, 0.042, 0.05))
cone('Staff_flame', 'flame', (-0.16, -0.16, 1.12), 0.032, 0.0, 0.1)

# ================= FIRE HAND (viewer's right) =================
taper('Arm_R_upper', 'robe', (0.145, 0.0, 0.57), (0.21, -0.04, 0.47), 0.036, 0.032)
taper('Arm_R_sleeve', 'robe', (0.21, -0.04, 0.47), (0.2, -0.14, 0.52), 0.032, 0.05, cap=False)
torus('Cuff_R', 'ember', (0.2, -0.14, 0.52), 0.047, 0.01, (R(70), 0, R(10)))
sphere('Hand_R', 'skin', (0.2, -0.165, 0.53), (0.038, 0.036, 0.026))
sphere('Fireball', 'flame', (0.2, -0.17, 0.6), (0.048, 0.048, 0.048))
for k, (dx, dy, tilt) in enumerate([(0, 0, 0), (0.025, 0.0, 25), (-0.025, 0.005, -25)]):
    cone(f'Fireball_lick_{k}', 'flame', (0.2 + dx, -0.17 + dy, 0.66), 0.022, 0.0, 0.08, (0, R(tilt), 0))

# ================= HEAD =================
sphere('Head', 'skin', (0, -0.01, 0.78), (0.122, 0.118, 0.132))
sphere('Hair_back', 'hair', (0, 0.035, 0.8), (0.15, 0.13, 0.145))
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Hair_bang_{sd}', 'hair', (0.05 * s, -0.085, 0.86), (0.07, 0.04, 0.035), (0, R(-20 * s), 0))
    curve(f'Hair_lock_{sd}', 'hair', [(0.1 * s, -0.02, 0.82), (0.14 * s, 0.0, 0.7), (0.15 * s, 0.05, 0.6), (0.2 * s, 0.08, 0.55)], 0.04, [1.0, 1.0, 0.8, 0.3])
    curve(f'Hair_flick_{sd}', 'hair', [(0.08 * s, 0.1, 0.84), (0.16 * s, 0.14, 0.78), (0.24 * s, 0.12, 0.72)], 0.03, [1.0, 0.7, 0.2])
    sphere(f'Eye_{sd}_white', 'white', (0.048 * s, -0.11, 0.795), (0.035, 0.018, 0.042), (0, 0, R(-12 * s)))
    sphere(f'Eye_{sd}_iris', 'iris', (0.046 * s, -0.124, 0.79), (0.023, 0.008, 0.027))
    sphere(f'Eye_{sd}_pupil', 'pupil', (0.045 * s, -0.13, 0.79), (0.008, 0.005, 0.02), seg=12)
    sphere(f'Eye_{sd}_shine', 'white', (0.038 * s, -0.133, 0.803), (0.006, 0.004, 0.006), seg=12)
    sphere(f'Lid_{sd}', 'dark', (0.048 * s, -0.112, 0.828), (0.038, 0.02, 0.011), (0, 0, R(-12 * s)))
    cone(f'Brow_{sd}', 'hair', (0.05 * s, -0.118, 0.845), 0.012, 0.004, 0.062, (0, R(42 if s > 0 else -76), 0))
sphere('Nose', 'skin', (0, -0.132, 0.765), (0.016, 0.016, 0.02))
curve('Mouth', 'lips', [(-0.042, -0.112, 0.744), (-0.01, -0.124, 0.731), (0.025, -0.122, 0.734), (0.05, -0.11, 0.75)], 0.0065, [0.5, 1.0, 1.0, 0.5])
# hat: wide brim, tall bent crown, ember band with a gold buckle
cyl('Hat_brim', 'dark', (0, 0.02, 0.9), 0.19, 0.016, (R(-12), R(4), 0), 64)
cone('Hat_crown', 'dark', (0, 0.04, 1.02), 0.11, 0.03, 0.25, (R(-10), R(8), 0))
curve('Hat_tip', 'dark', [(0.02, 0.06, 1.13), (0.07, 0.1, 1.18), (0.13, 0.1, 1.17)], 0.03, [1.0, 0.6, 0.2])
torus('Hat_band', 'ember', (0, 0.025, 0.925), 0.106, 0.016, (R(-10), R(8), 0))
box('Hat_buckle', 'gold', (0.0, -0.083, 0.93), (0.04, 0.012, 0.035), (R(-10), 0, 0), 0.004)

head_rig(('Head', 'Hair_', 'Eye_', 'Lid_', 'Brow_', 'Nose', 'Mouth', 'Hat_'))

finish('VEX', skip=('Lid_', 'Lava_', 'Hem_flame', 'Belt_gem', 'Hat_buckle', 'Corset_laces', 'Fireball_lick', 'Ember_rock_0_glow', 'Ember_rock_1_glow', 'Ember_rock_2_glow', 'Ember_rock_3_glow'))
