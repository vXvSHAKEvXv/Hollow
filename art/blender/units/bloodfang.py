# Bloodfang Stalker (Beast / Assassin, werewolf, assassin; ability Rend). A hunched rust-red werewolf on two
# legs in a deep plum hood, glowing amber eyes in the shadow, long iron claws on both hands.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Bloodfang')
materials({
    'fur':     '#a8442e',
    'fur_dk':  '#6b2a20',
    'cream':   '#f7e4bd',
    'plum':    '#5d3a9b',
    'plum_dk': '#2e1a4a',
    'iron':    ('#c0c8d8', 0.9),
    'leather': ('#5a3a2a', 0.3),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb35c', 0.6, '#ffb35c', 1.4),
    'pupil':   '#1c0f14',
}, 'BLF')

for s, sd in SIDES:
    taper(f'Thigh_{sd}', 'fur', (0.08 * s, 0.02, 0.32), (0.1 * s, -0.06, 0.22), 0.055, 0.04)
    taper(f'Shin_{sd}', 'fur', (0.1 * s, -0.06, 0.22), (0.09 * s, 0.03, 0.12), 0.04, 0.03)
    sphere(f'Foot_{sd}', 'fur_dk', (0.09 * s, -0.02, 0.09), (0.045, 0.085, 0.03))
sphere('Body', 'fur', (0, 0.0, 0.45), (0.15, 0.13, 0.16), (R(15), 0, 0))
sphere('Chest', 'cream', (0, -0.1, 0.47), (0.09, 0.05, 0.1))
torus('Belt', 'leather', (0, 0.0, 0.34), 0.13, 0.018, scale=(1, 0.86, 1))
cone('Loin', 'plum', (0, -0.1, 0.27), 0.06, 0.04, 0.12, (R(180), 0, 0), (1, 0.4, 1))
curve('Tail', 'fur', [(0, 0.12, 0.33), (0.06, 0.24, 0.26), (0.14, 0.3, 0.3)], 0.04, [0.8, 1, 0.5])
cone('Cloak', 'plum', (0, 0.06, 0.48), 0.2, 0.12, 0.32, (R(12), 0, 0), (1, 0.6, 1))
for s, sd in SIDES:
    arm(f'Arm_{sd}', 'fur', (0.14 * s, -0.02, 0.56), (0.2 * s, -0.1, 0.44), (0.17 * s, -0.2, 0.38), 0.045, 0.038, 'fur_dk', 0.04)
    for i in range(3):
        cone(f'Claw_{sd}_{i}', 'iron', (0.17 * s + (i - 1) * 0.022, -0.27, 0.37 + (i - 1) * 0.008), 0.009, 0.0, 0.12, (R(80), 0, 0))
# head: wolf muzzle inside a deep hood
sphere('Head', 'fur', (0, -0.06, 0.72), (0.11, 0.1, 0.1))
taper('Snout', 'fur', (0, -0.13, 0.7), (0, -0.23, 0.68), 0.055, 0.04)
sphere('Nose', 'pupil', (0, -0.26, 0.69), (0.022, 0.016, 0.017), seg=12)
for s, sd in SIDES:
    cone(f'Fang_{sd}', 'white', (0.025 * s, -0.22, 0.645), 0.008, 0.0, 0.028, (R(180), 0, 0))
eyes('iris', x=0.045, y=-0.13, z=0.75, w=0.025, h=0.02, toe_in=18)
brows('fur_dk', x_in=0.016, x_out=0.075, y=-0.14, z_in=0.765, z_out=0.79, r=0.011)
hood('plum', 'plum_dk', c=(0, -0.03, 0.75), r=0.15)
for s, sd in SIDES:
    cone(f'Ear_{sd}', 'fur', (0.08 * s, 0.02, 0.88), 0.03, 0.0, 0.08, (R(-15), R(25 * s), 0), (1, 0.5, 1))

head_rig(('Head', 'Snout', 'Nose', 'Fang_', 'Eye_', 'Brow_', 'Hood', 'Ear_'), pivot=(0, -0.03, 0.58), scale=1.15, rot=(-8, 0, 20))
finish('BLF', skip=('Fang_', 'Eye_', 'Nose'))
