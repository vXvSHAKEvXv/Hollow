# Ashfang Wolf (Beast / Berserker, wolf, bruiser; ability Pounce). A lean ash-grey wolf on all fours,
# crouched to pounce, with a horned bone war-helm, red war paint, ember stripes and a spiked collar.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Ashwolf')
materials({
    'fur':     '#9aa0b4',
    'fur_dk':  '#5b5f73',
    'cream':   '#f7e4bd',
    'ember':   ('#ff7a2f', 0.0, '#ff9a3c', 1.6),
    'red':     '#e0443c',
    'bone':    ('#efe4c8', 0.3),
    'leather': ('#7a4a2a', 0.3),
    'gold':    ('#f0b83c', 0.9),
    'plum':    '#5d3a9b',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb35c', 0.6, '#ffb35c', 0.8),
    'pupil':   '#1c0f14',
}, 'ASW')

# body: chest high at the front, haunches low at the back (crouched to pounce)
sphere('Body', 'fur', (0, 0.06, 0.34), (0.14, 0.24, 0.13), (R(-8), 0, 0))
sphere('Chest', 'fur', (0, -0.12, 0.4), (0.135, 0.13, 0.15))
sphere('Ruff', 'cream', (0, -0.205, 0.42), (0.1, 0.06, 0.12))
sphere('Belly', 'cream', (0, 0.02, 0.27), (0.1, 0.18, 0.06))
for s, sd in SIDES:
    sphere(f'Haunch_{sd}', 'fur', (0.095 * s, 0.2, 0.3), (0.075, 0.11, 0.11))
    # front legs
    taper(f'Fleg_{sd}', 'fur', (0.08 * s, -0.15, 0.36), (0.085 * s, -0.2, 0.11), 0.045, 0.034)
    sphere(f'Fpaw_{sd}', 'fur_dk', (0.085 * s, -0.235, 0.09), (0.045, 0.06, 0.03))
    # hind legs, bent
    taper(f'Hleg_{sd}_upper', 'fur', (0.105 * s, 0.22, 0.28), (0.1 * s, 0.3, 0.17), 0.05, 0.035)
    taper(f'Hleg_{sd}_lower', 'fur', (0.1 * s, 0.3, 0.17), (0.095 * s, 0.22, 0.1), 0.035, 0.03)
    sphere(f'Hpaw_{sd}', 'fur_dk', (0.095 * s, 0.19, 0.088), (0.043, 0.06, 0.028))
# ember stripes along the back
for i, (y, z) in enumerate(((-0.06, 0.47), (0.06, 0.45), (0.17, 0.42))):
    taper(f'Stripe_{i}', 'ember', (-0.07, y, z - 0.03), (0.07, y + 0.02, z - 0.03), 0.014, 0.014)
# bushy tail swept up behind
curve('Tail', 'fur', [(0, 0.27, 0.38), (0.02, 0.42, 0.37), (0.07, 0.55, 0.43), (0.1, 0.6, 0.55), (0.08, 0.55, 0.65)], 0.058, [0.55, 1.0, 1.05, 0.85, 0.5])
sphere('Tail_tip', 'cream', (0.075, 0.54, 0.67), (0.045, 0.045, 0.045), seg=16)
# spiked collar
torus('Collar', 'leather', (0, -0.16, 0.5), 0.1, 0.022, (R(55), 0, 0))
for i, a in enumerate((-50, -20, 20, 50)):
    x = 0.1 * math.sin(R(a)); y = -0.16 - 0.06 * math.cos(R(a))
    cone(f'Collar_spike_{i}', 'gold', (x, y - 0.02, 0.5 - 0.04 * math.cos(R(a))), 0.014, 0.0, 0.045, (R(-60), 0, R(-a)))

# head
sphere('Head', 'fur', (0, -0.22, 0.62), (0.12, 0.115, 0.11))
taper('Snout', 'fur', (0, -0.3, 0.605), (0, -0.405, 0.59), 0.066, 0.046)
sphere('Nose', 'pupil', (0, -0.45, 0.605), (0.03, 0.022, 0.024), seg=16)
for s, sd in SIDES:
    cone(f'Fang_{sd}', 'white', (0.03 * s, -0.39, 0.55), 0.009, 0.0, 0.03, (R(180), 0, 0))
    sphere(f'Cheek_{sd}', 'cream', (0.075 * s, -0.27, 0.575), (0.05, 0.05, 0.04), seg=16)
    cone(f'Ear_{sd}', 'fur', (0.075 * s, -0.17, 0.74), 0.045, 0.0, 0.11, (R(-10), R(22 * s), 0), (1, 0.6, 1))
    cone(f'Ear_{sd}_inner', 'plum', (0.075 * s, -0.19, 0.735), 0.027, 0.0, 0.08, (R(-10), R(22 * s), 0), (1, 0.3, 1))
    taper(f'Paint_{sd}', 'red', (0.035 * s, -0.31, 0.655), (0.085 * s, -0.27, 0.6), 0.011, 0.007)
eyes('iris', x=0.05, y=-0.3, z=0.665, w=0.032, h=0.034, toe_in=20)
brows('fur_dk', x_in=0.018, x_out=0.08, y=-0.31, z_in=0.682, z_out=0.705, r=0.012)
taper('Paint_nose', 'red', (0, -0.31, 0.665), (0, -0.37, 0.625), 0.011, 0.008)
# horned bone war-helm
sphere('Helm', 'bone', (0, -0.2, 0.7), (0.105, 0.1, 0.055))
for s, sd in SIDES:
    cone(f'Helm_horn_{sd}', 'bone', (0.1 * s, -0.19, 0.77), 0.03, 0.0, 0.13, (R(-12), R(38 * s), 0))
torus('Helm_band', 'red', (0, -0.2, 0.69), 0.1, 0.01, (R(-6), 0, 0))

head_rig(('Head', 'Snout', 'Snout_chin', 'Nose', 'Fang_', 'Cheek_', 'Ear_', 'Paint_', 'Eye_', 'Brow_', 'Helm'), pivot=(0, -0.17, 0.5), scale=1.28, rot=(-8, 0, 20))
finish('ASW', skip=('Stripe_', 'Collar_spike_', 'Paint_', 'Fang_', 'Helm_band'))
