# Ember Imp (Infernal / Arcanist, demon, mage; ability Fireball). A tiny grinning red imp in a tall pointed
# char hat, with bat wings, a spade-tipped tail, and a fireball held up in one open hand.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Imp')
materials({
    'skin':    '#e0503a',
    'belly':   '#ff9a6a',
    'char':    '#3a2034',
    'ember':   ('#ff7a2f', 0.0, '#ff7a2f', 1.8),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 3.0),
    'gold':    ('#f0b83c', 0.9),
    'membrane':'#c42a35',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb03a', 0.6, '#ffb03a', 0.9),
    'pupil':   '#1c0f14',
}, 'IMP')

for s, sd in SIDES:
    taper(f'Leg_{sd}_upper', 'skin', (0.06 * s, 0.0, 0.32), (0.08 * s, -0.04, 0.22), 0.04, 0.03)
    taper(f'Leg_{sd}_lower', 'skin', (0.08 * s, -0.04, 0.22), (0.07 * s, 0.01, 0.12), 0.03, 0.022)
    sphere(f'Hoof_{sd}', 'char', (0.07 * s, -0.01, 0.095), (0.035, 0.05, 0.03), seg=16)
sphere('Body', 'skin', (0, 0.0, 0.42), (0.12, 0.1, 0.13))
sphere('Belly', 'belly', (0, -0.07, 0.4), (0.08, 0.04, 0.09))
torus('Belt', 'char', (0, 0.0, 0.34), 0.105, 0.016, scale=(1, 0.9, 1))
box('Belt_buckle', 'gold', (0, -0.092, 0.34), (0.035, 0.014, 0.028), bevel=0.004)
curve('Tail', 'skin', [(0, 0.08, 0.34), (0.06, 0.2, 0.28), (0.14, 0.26, 0.36), (0.16, 0.22, 0.46)], 0.016, [1, 0.8, 0.6, 0.5])
cone('Tail_tip', 'char', (0.165, 0.21, 0.49), 0.035, 0.0, 0.06, (R(-20), R(15), 0), (1, 0.35, 1))
# bat wings
for s, sd in SIDES:
    curve(f'Wing_{sd}_bone', 'char', [(0.06 * s, 0.07, 0.5), (0.18 * s, 0.14, 0.62), (0.3 * s, 0.16, 0.58)], 0.012)
    sphere(f'Wing_{sd}', 'membrane', (0.19 * s, 0.14, 0.5), (0.12, 0.012, 0.1), (R(-15), R(-25 * s), R(-12 * s)))
# arms: viewer's left holds up the fireball
arm('Arm_L', 'skin', (-0.1, 0.0, 0.48), (-0.16, -0.06, 0.52), (-0.17, -0.12, 0.6), 0.03, 0.026, 'skin', 0.032)
sphere('Fireball', 'flame', (-0.17, -0.13, 0.69), (0.07, 0.07, 0.07), seg=24)
for i, (dx, dz, r) in enumerate(((-0.05, 0.05, 0.035), (0.04, 0.06, 0.03), (0.0, 0.09, 0.03))):
    cone(f'Fire_lick_{i}', 'ember', (-0.17 + dx, -0.13, 0.69 + dz), r, 0.0, 0.08)
arm('Arm_R', 'skin', (0.1, 0.0, 0.48), (0.15, -0.03, 0.4), (0.13, -0.09, 0.34), 0.03, 0.026, 'skin', 0.032)

# head: big grinning head, pointed ears, horns, tall pointed hat
HC = (0, -0.01, 0.71)
sphere('Head', 'skin', HC, (0.13, 0.12, 0.12))
for s, sd in SIDES:
    cone(f'Ear_{sd}', 'skin', (0.13 * s, 0.0, 0.72), 0.03, 0.0, 0.09, (0, R(78 * s), 0), (1, 0.5, 1))
eyes('iris', x=0.048, y=-0.1, z=0.73, w=0.034, h=0.036)
brows('char', x_in=0.02, x_out=0.085, y=-0.11, z_in=0.765, z_out=0.795, r=0.011)
curve('Mouth', 'char', [(-0.06, -0.105, 0.67), (0, -0.122, 0.645), (0.06, -0.105, 0.67)], 0.009)
for s, sd in SIDES:
    cone(f'Fang_{sd}', 'white', (0.03 * s, -0.12, 0.655), 0.008, 0.0, 0.022, (R(180), 0, 0))
sphere('Nose', 'skin', (0, -0.125, 0.7), (0.02, 0.018, 0.018), seg=16)
horns('char', c=(0, -0.02, 0.8), spread=0.075, length=0.08, out=40, r=0.02)
cone('Hat', 'char', (0, 0.02, 0.94), 0.11, 0.0, 0.26, (R(-14), 0, 0))
torus('Hat_band', 'ember', (0, -0.005, 0.85), 0.1, 0.014, (R(-14), 0, 0))
cone('Hat_brim', 'char', (0, 0.0, 0.83), 0.16, 0.11, 0.02, (R(-14), 0, 0))
sphere('Hat_tip', 'flame', (0, 0.07, 1.06), (0.02, 0.02, 0.02), seg=12)

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Mouth', 'Fang_', 'Nose', 'Horn_', 'Hat'), pivot=(0, -0.01, 0.56), scale=1.15)
finish('IMP', skip=('Fire_lick_', 'Belt_buckle', 'Mouth', 'Fang_', 'Hat_band', 'Hat_tip', 'Eye_'))
