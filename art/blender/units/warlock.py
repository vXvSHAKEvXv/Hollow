# Infernal Warlock (Infernal / Arcanist, demon, mage; ability Meteor). A crimson-robed demon sorcerer in a tall
# horned hood with gold trim, holding up a staff crowned with a burning meteor, embers drifting around him.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Warlock')
materials({
    'robe':    '#c42a35',
    'robe_dk': '#7a1a24',
    'char':    '#3a2034',
    'skin':    '#e0503a',
    'gold':    ('#f0b83c', 0.9),
    'ember':   ('#ff7a2f', 0.0, '#ff7a2f', 2.2),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 3.0),
    'rock':    ('#5a3a4a', 0.1),
    'bone':    ('#efe4c8', 0.3),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb03a', 0.6, '#ffb03a', 1.2),
    'pupil':   '#1c0f14',
}, 'WLK')

for s, sd in SIDES:
    sphere(f'Hoof_{sd}', 'char', (0.06 * s, -0.05, 0.09), (0.045, 0.07, 0.03))
robe('robe', 'gold', top=0.62, bottom=0.14, r_bot=0.2, r_top=0.12, rags=5)
cone('Robe_front', 'char', (0, -0.1, 0.37), 0.065, 0.035, 0.44, (R(-11), 0, 0), (1, 0.4, 1))
for i, z in enumerate((0.27, 0.38, 0.49)):
    sphere(f'Rune_{i}', 'ember', (0, -0.142 + (0.5 - z) * 0.09, z), (0.016, 0.008, 0.02), seg=10)
torus('Sash', 'gold', (0, 0.0, 0.44), 0.14, 0.016, scale=(1, 0.88, 1))
cone('Mantle', 'robe_dk', (0, 0.0, 0.6), 0.18, 0.09, 0.12)
torus('Mantle_trim', 'gold', (0, 0.0, 0.544), 0.178, 0.01)
for s, sd in SIDES:
    cone(f'Mantle_spike_{sd}', 'char', (0.15 * s, 0.0, 0.63), 0.025, 0.0, 0.08, (0, R(55 * s), 0))
arm('Arm_L', 'robe', (-0.13, 0.0, 0.58), (-0.19, -0.08, 0.52), (-0.2, -0.17, 0.56), 0.04, 0.045, 'skin', 0.03)
staff('Staff', 'char', (-0.2, -0.16, 0.12), (-0.2, -0.19, 0.92), r=0.014)
for i, a in enumerate((-35, 35, 145, 215)):
    curve(f'Staff_prong_{i}', 'gold', [(-0.2, -0.19, 0.9), (-0.2 + 0.05 * math.cos(R(a)), -0.19 + 0.02 * math.sin(R(a)), 0.95), (-0.2 + 0.035 * math.cos(R(a)), -0.19, 1.0)], 0.008)
sphere('Meteor', 'rock', (-0.2, -0.19, 1.0), (0.05, 0.05, 0.05), seg=20)
for i, (dx, dy, dz) in enumerate(((0.0, -0.04, 0.0), (0.03, -0.02, 0.03), (-0.03, -0.03, -0.02))):
    sphere(f'Meteor_crack_{i}', 'flame', (-0.2 + dx, -0.19 + dy, 1.0 + dz), (0.018, 0.012, 0.018), seg=10)
for i, (dx, dz) in enumerate(((-0.04, 0.06), (0.03, 0.08), (0.0, 0.1))):
    cone(f'Meteor_flame_{i}', 'ember', (-0.2 + dx, -0.19, 1.0 + dz), 0.03, 0.0, 0.09)
arm('Arm_R', 'robe', (0.13, 0.0, 0.58), (0.19, -0.06, 0.52), (0.19, -0.14, 0.6), 0.04, 0.045, 'skin', 0.03)
sphere('Hand_fire', 'flame', (0.19, -0.15, 0.66), (0.03, 0.03, 0.04), seg=16)
for i, (x, y, z) in enumerate(((0.26, -0.1, 0.8), (-0.3, -0.05, 0.7), (0.22, 0.05, 0.95))):
    sphere(f'Ember_{i}', 'ember', (x, y, z), (0.012, 0.012, 0.012), seg=8)

sphere('Head', 'skin', (0, -0.01, 0.78), (0.115, 0.11, 0.12))
eyes('iris', x=0.045, y=-0.1, z=0.79, w=0.03, h=0.026)
brows('char', x_in=0.016, x_out=0.08, y=-0.11, z_in=0.81, z_out=0.84, r=0.012)
taper('Goatee', 'char', (0, -0.1, 0.71), (0, -0.115, 0.65), 0.025, 0.006)
curve('Mouth', 'char', [(-0.03, -0.108, 0.738), (0.0, -0.116, 0.735), (0.035, -0.105, 0.748)], 0.006)
cone('Hood', 'robe_dk', (0, 0.07, 0.93), 0.13, 0.0, 0.34, (R(-18), 0, 0))
sphere('Hood_back', 'robe_dk', (0, 0.08, 0.8), (0.14, 0.11, 0.15))
horns('char', c=(0, 0.02, 0.9), spread=0.11, length=0.15, out=50, tilt=-20, r=0.03)

head_rig(('Head', 'Eye_', 'Brow_', 'Goatee', 'Mouth', 'Hood', 'Horn_'), scale=1.12)
finish('WLK', skip=('Rune_', 'Meteor_crack_', 'Meteor_flame_', 'Ember_', 'Mouth', 'Hand_fire', 'Staff_prong_'))
