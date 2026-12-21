# Azkar the Pyrelord (boss, act II; Infernal / Arcanist, demon). A towering demon lord of black char and molten
# cracks, with huge curling horns crowned in fire, tattered bat wings, a sneering fanged face with blazing eyes,
# a spiked crimson mantle, and a staff that holds a burning meteor.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Azkar')
materials({
    'char':    ('#2a1420', 0.3),
    'char_lt': '#4a2430',
    'skin':    '#a8202e',
    'crimson': '#c42a35',
    'gold':    ('#f0b83c', 0.9),
    'lava':    ('#ff6a1f', 0.0, '#ff7a2f', 2.6),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 3.2),
    'horn':    ('#3a2a2a', 0.4),
    'membrane':'#6a1420',
    'rock':    ('#4a3036', 0.1),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffd27a', 0.0, '#ffd27a', 3.0),
    'pupil':   '#1c0f14',
    'ember': ('#ff9a3c', 0.0, '#ff9a3c', 2.0),
}, 'AZK')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'char', (0.1 * s, 0.0, 0.32), (0.12 * s, -0.01, 0.13), 0.065, 0.05)
    sphere(f'Hoof_{sd}', 'char_lt', (0.12 * s, -0.03, 0.095), (0.06, 0.08, 0.04))
robe('crimson', 'char', top=0.5, bottom=0.16, r_bot=0.23, r_top=0.15, rags=7, name='Robe')
sphere('Body', 'char', (0, 0.0, 0.6), (0.2, 0.15, 0.18))
for i, pts in enumerate(([(-0.13, -0.12, 0.66), (-0.04, -0.15, 0.6), (0.05, -0.15, 0.66), (0.14, -0.11, 0.56)], [(-0.08, -0.14, 0.52), (0.0, -0.15, 0.56), (0.08, -0.14, 0.5)])):
    curve(f'Crack_{i}', 'lava', pts, 0.01)
sphere('Heart', 'flame', (0, -0.15, 0.6), (0.03, 0.012, 0.03), seg=12)
# spiked mantle and huge wings
cone('Mantle', 'crimson', (0, 0.02, 0.74), 0.27, 0.12, 0.14)
for s, sd in SIDES:
    for k, a in enumerate((20, 45, 70)):
        cone(f'Mantle_spike_{sd}_{k}', 'horn', (0.22 * s * math.cos(R(a - 45)), 0.03 + 0.05 * math.sin(R(a - 45)), 0.78), 0.022, 0.0, 0.1, (0, R(a * s), 0))
    curve(f'Wing_{sd}_bone', 'char', [(0.1 * s, 0.1, 0.72), (0.3 * s, 0.22, 0.92), (0.46 * s, 0.24, 0.96), (0.52 * s, 0.26, 0.78)], 0.016)
    sphere(f'Wing_{sd}', 'membrane', (0.32 * s, 0.22, 0.78), (0.2, 0.012, 0.16), (R(-12), R(-20 * s), R(-14 * s)))
    for k, (x, z) in enumerate(((0.3, 0.64), (0.44, 0.66))):
        cone(f'Wing_{sd}_tear_{k}', 'membrane', (x * s, 0.23, z), 0.04, 0.0, 0.08, (R(180), 0, 0), (1, 0.2, 1))
# arms: viewer's left holds the meteor staff, right hand burns
arm('Arm_L', 'char', (-0.24, 0.0, 0.68), (-0.3, -0.08, 0.58), (-0.28, -0.2, 0.62), 0.055, 0.045, 'char_lt', 0.045)
staff('Staff', 'horn', (-0.28, -0.19, 0.12), (-0.28, -0.22, 1.08), r=0.018)
for i, a in enumerate((-40, 40, 140, 220)):
    curve(f'Staff_claw_{i}', 'gold', [(-0.28, -0.22, 1.06), (-0.28 + 0.07 * math.cos(R(a)), -0.22 + 0.025 * math.sin(R(a)), 1.12), (-0.28 + 0.045 * math.cos(R(a)), -0.22, 1.19)], 0.01)
sphere('Meteor', 'rock', (-0.28, -0.22, 1.15), (0.065, 0.065, 0.065), seg=20)
for i, (dx, dy, dz) in enumerate(((0.0, -0.055, 0.0), (0.04, -0.03, 0.035), (-0.04, -0.04, -0.03))):
    sphere(f'Meteor_crack_{i}', 'flame', (-0.28 + dx, -0.22 + dy, 1.15 + dz), (0.02, 0.012, 0.02), seg=10)
for i, (dx, dz, hh) in enumerate(((-0.04, 0.07, 0.1), (0.03, 0.09, 0.13), (0.0, 0.12, 0.15))):
    cone(f'Meteor_flame_{i}', 'lava', (-0.28 + dx, -0.22, 1.15 + dz), 0.035, 0.0, hh)
arm('Arm_R', 'char', (0.24, 0.0, 0.68), (0.32, -0.05, 0.58), (0.32, -0.14, 0.66), 0.055, 0.045, 'char_lt', 0.045)
for k in range(4):
    cone(f'Claw_R_{k}', 'horn', (0.32 + (k - 1.5) * 0.022, -0.18, 0.69), 0.009, 0.0, 0.05, (R(-30), 0, 0))
for i, (dx, dz, hh) in enumerate(((0.0, 0.06, 0.12), (-0.03, 0.04, 0.08), (0.03, 0.04, 0.09))):
    cone(f'Hand_fire_{i}', 'flame' if i == 0 else 'lava', (0.32 + dx, -0.15, 0.7 + dz), 0.03, 0.0, hh)

# head: sneering demon face, huge curling horns, crown of fire
# ---- epic detail: char chest armour with gold spikes, burning hem, wing finger-bones, drifting embers ----
sphere('Chestplate', 'char_lt', (0, -0.05, 0.66), (0.17, 0.11, 0.1))
for s in (-1, 1):
    cone(f'Chest_spike_{s}', 'gold', (0.1 * s, -0.13, 0.7), 0.016, 0.0, 0.06, (R(70), 0, R(-20 * s)))
for i in range(9):
    a = R(-80 + i * 20)
    cone(f'Hem_flame_{i}', 'lava', (0.225 * math.sin(a), -0.225 * math.cos(a), 0.18), 0.025, 0.0, 0.05 + 0.03 * (i % 3))
for s, sd in SIDES:
    for k, (x, y, z) in enumerate(((0.36, 0.25, 0.95), (0.44, 0.26, 0.88), (0.5, 0.27, 0.8))):
        curve(f'Wing_{sd}_finger_{k}', 'char', [(0.3 * s, 0.22, 0.92), (x * s, y, z), (x * s + 0.02 * s, y + 0.01, z - 0.18)], 0.009)

HZ = 0.92
sphere('Head', 'skin', (0, -0.03, HZ), (0.12, 0.115, 0.125))
sphere('Jaw', 'skin', (0, -0.09, HZ - 0.08), (0.085, 0.06, 0.05))
eyes('iris', x=0.045, y=-0.125, z=HZ + 0.01, w=0.03, h=0.016, pupil=False, toe_in=15)
for s, sd in SIDES:
    box(f'Brow_{sd}', 'char', (0.045 * s, -0.13, HZ + 0.04), (0.07, 0.025, 0.02), (0, R(32 * s), 0), bevel=0.007)
curve('Mouth', 'pupil', [(-0.045, -0.13, HZ - 0.06), (0.0, -0.142, HZ - 0.075), (0.05, -0.128, HZ - 0.05)], 0.008)
for s, sd in SIDES:
    cone(f'Fang_{sd}', 'white', (0.025 * s, -0.14, HZ - 0.075), 0.009, 0.0, 0.035, (R(180), 0, 0))
taper('Goatee', 'char', (0, -0.11, HZ - 0.12), (0, -0.13, HZ - 0.2), 0.03, 0.006)
for s, sd in SIDES:
    curve(f'Horn_{sd}', 'horn', [(0.08 * s, -0.02, HZ + 0.09), (0.18 * s, 0.0, HZ + 0.13), (0.26 * s, 0.02, HZ + 0.24), (0.23 * s, -0.02, HZ + 0.34), (0.16 * s, -0.06, HZ + 0.34)], 0.042, [1, 0.85, 0.65, 0.4, 0.1])
torus('Crown', 'gold', (0, -0.02, HZ + 0.1), 0.1, 0.016, (R(-8), 0, 0))
for i in range(5):
    a = R(-60 + i * 30)
    cone(f'Crown_spike_{i}', 'gold', (0.1 * math.sin(a), -0.02 - 0.1 * math.cos(a), HZ + 0.14), 0.016, 0.0, 0.07 if i % 2 else 0.1)
for i, (x, hh) in enumerate(((-0.05, 0.14), (0.0, 0.2), (0.05, 0.15))):
    cone(f'Crown_fire_{i}', 'flame' if i == 1 else 'lava', (x, -0.02, HZ + 0.2 + hh / 2), 0.03, 0.0, hh)

# ---- epic detail: a mane of fire, a second pair of horns, molten cracks across the face, a wide fanged snarl ----
for i, (x, y, z, hh, a) in enumerate(((-0.1, 0.06, HZ + 0.03, 0.18, 30), (-0.05, 0.08, HZ + 0.08, 0.2, 15), (0.0, 0.09, HZ + 0.1, 0.22, 0), (0.05, 0.08, HZ + 0.08, 0.2, -15), (0.1, 0.06, HZ + 0.03, 0.18, -30))):
    cone(f'Head_mane_{i}', 'lava' if i % 2 else 'flame', (x, y, z + hh / 2), 0.04, 0.0, hh, (R(-25), R(a), 0))
for s, sd in SIDES:
    cone(f'Horn_{sd}_small', 'horn', (0.1 * s, -0.07, HZ + 0.06), 0.02, 0.0, 0.08, (R(-35), R(30 * s), 0))
    curve(f'Head_crack_{sd}', 'lava', [(0.06 * s, -0.115, HZ + 0.06), (0.08 * s, -0.11, HZ + 0.0), (0.06 * s, -0.12, HZ - 0.05)], 0.005)
for i in range(4):
    cone(f'Fang_row_{i}', 'white', (-0.03 + i * 0.02, -0.142, HZ - 0.07), 0.006, 0.0, 0.018, (R(180), 0, 0))

head_rig(('Head', 'Jaw', 'Eye_', 'Brow_', 'Mouth', 'Fang_', 'Goatee', 'Horn_', 'Crown'), pivot=(0, -0.02, 0.78), scale=1.1, rot=(-8, 0, 20))
finish('AZK', skip=('Crack_', 'Heart', 'Meteor_crack_', 'Meteor_flame_', 'Hand_fire_', 'Crown_fire_', 'Fang_', 'Eye_', 'Mouth', 'Staff_claw_', 'Wing_L_tear', 'Wing_R_tear', 'Claw_R_', 'Chest_spike_', 'Hem_flame_', 'Wing_L_finger', 'Wing_R_finger', 'Ember_', 'Head_mane_', 'Head_crack_', 'Fang_row_'))
