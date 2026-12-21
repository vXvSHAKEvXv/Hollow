# Brimstone Golem (Infernal / Guardian, golem, tank; ability Molten Skin). A hulking boulder of char-dark
# rock split by glowing lava seams, with crimson iron pauldrons, a basalt slab shield and a crest of flame.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Golem')
materials({
    'rock':    ('#5a3a4a', 0.1),
    'rock_dk': ('#3a2034', 0.1),
    'crimson': ('#c42a35', 0.7),
    'lava':    ('#ff7a2f', 0.0, '#ff7a2f', 2.2),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 2.6),
    'gold':    ('#f0b83c', 0.9),
    'pupil':   '#1c0f14',
}, 'GOL')

# legs and feet
for s, sd in SIDES:
    taper(f'Leg_{sd}', 'rock', (0.115 * s, 0.0, 0.33), (0.125 * s, -0.02, 0.13), 0.085, 0.075)
    box(f'Foot_{sd}', 'rock_dk', (0.125 * s, -0.05, 0.095), (0.14, 0.18, 0.075), bevel=0.03)
sphere('Pelvis', 'rock', (0, 0.0, 0.37), (0.17, 0.13, 0.09))
# torso and lava seams
sphere('Torso', 'rock', (0, 0.0, 0.56), (0.24, 0.18, 0.2))
curve('Seam_a', 'lava', [(-0.17, -0.13, 0.63), (-0.07, -0.175, 0.56), (0.02, -0.175, 0.61), (0.15, -0.13, 0.5)], 0.011)
curve('Seam_b', 'lava', [(-0.12, -0.15, 0.45), (-0.02, -0.17, 0.5), (0.08, -0.16, 0.44)], 0.009)
sphere('Core', 'flame', (0, -0.172, 0.57), (0.045, 0.02, 0.045))
torus('Core_ring', 'crimson', (0, -0.168, 0.57), 0.055, 0.012, (R(90), 0, 0))
torus('Belt', 'crimson', (0, 0.0, 0.42), 0.18, 0.024, scale=(1, 0.8, 1))
box('Belt_buckle', 'gold', (0, -0.145, 0.42), (0.06, 0.02, 0.045), bevel=0.006)
# shoulders: boulders capped with crimson iron pauldrons
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'rock_dk', (0.26 * s, 0.0, 0.66), (0.13, 0.12, 0.11))
    sphere(f'Pauldron_{sd}', 'crimson', (0.27 * s, 0.0, 0.715), (0.125, 0.115, 0.065), (0, R(16 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.27 * s, 0.0, 0.695), 0.112, 0.011, (0, R(16 * s), 0))
    cone(f'Pauldron_{sd}_spike', 'rock_dk', (0.32 * s, 0.0, 0.79), 0.035, 0.0, 0.09, (0, R(35 * s), 0))
# arms: viewer's left holds the shield, right is a big fist
arm('Arm_L', 'rock', (-0.29, 0.0, 0.62), (-0.33, -0.08, 0.47), (-0.28, -0.2, 0.43), 0.075, 0.07, 'rock_dk', 0.075)
arm('Arm_R', 'rock', (0.29, 0.0, 0.62), (0.33, -0.05, 0.45), (0.3, -0.1, 0.32), 0.075, 0.07, 'rock_dk', 0.085)
curve('Arm_R_seam', 'lava', [(0.33, -0.09, 0.5), (0.34, -0.12, 0.42), (0.32, -0.16, 0.34)], 0.008)
# basalt slab shield with a lava rune
sh = [box('Shield', 'rock_dk', (0, 0, 0), (0.32, 0.05, 0.42), bevel=0.03)]
sh.append(curve('Shield_rim', 'crimson', [(-0.16, -0.028, 0.21), (0.16, -0.028, 0.21), (0.16, -0.028, -0.21), (-0.16, -0.028, -0.21), (-0.16, -0.028, 0.21)], 0.016, kind='POLY'))
sh.append(box('Shield_rune', 'lava', (0, -0.03, 0.02), (0.09, 0.01, 0.09), (0, R(45), 0), bevel=0.004))
sh.append(box('Shield_rune_core', 'flame', (0, -0.036, 0.02), (0.04, 0.01, 0.04), (0, R(45), 0), bevel=0.003))
for i, (u, v) in enumerate(((-0.11, 0.15), (0.11, 0.15), (-0.11, -0.15), (0.11, -0.15))):
    sh.append(sphere(f'Shield_stud_{i}', 'gold', (u, -0.03, v), (0.018, 0.012, 0.018), seg=12))
piv = bpy.data.objects.new('Shield_pivot', None); col.objects.link(piv)
for p in sh: p.parent = piv
piv.location = (-0.27, -0.3, 0.42)
piv.rotation_euler = (R(-6), 0, R(25))

# head: a small boulder sunk between the shoulders
sphere('Head', 'rock', (0, -0.05, 0.8), (0.12, 0.11, 0.1))
sphere('Jaw', 'rock_dk', (0, -0.09, 0.735), (0.1, 0.07, 0.045))
box('Mouth', 'lava', (0, -0.152, 0.745), (0.07, 0.01, 0.012), bevel=0.004)
glow_eyes('flame', x=0.045, y=-0.15, z=0.8, w=0.028, h=0.016, socket='pupil')
box('Brow', 'rock_dk', (0, -0.14, 0.838), (0.17, 0.045, 0.035), (R(10), 0, 0), bevel=0.012)
for s, sd in SIDES:
    cone(f'Horn_{sd}', 'crimson', (0.1 * s, -0.04, 0.86), 0.025, 0.0, 0.08, (0, R(-30 * s), 0))
# crest of flame (the Guardian crest)
for i, (y, hgt) in enumerate(((-0.08, 0.11), (-0.02, 0.15), (0.04, 0.12), (0.09, 0.08))):
    cone(f'Crest_{i}', 'flame' if i % 2 else 'lava', (0, y, 0.88 + hgt / 2), 0.035, 0.0, hgt, (R(-12), 0, 0), (0.6, 1, 1))

head_rig(('Head', 'Jaw', 'Mouth', 'Eye_', 'Brow', 'Horn_', 'Crest_'), pivot=(0, -0.03, 0.7), scale=1.1, rot=(-10, 0, 20))
finish('GOL', skip=('Seam_', 'Arm_R_seam', 'Core', 'Shield_rune', 'Shield_stud_', 'Belt_buckle', 'Mouth', 'Eye_'))
