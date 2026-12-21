# Thornback Boar (Beast / Guardian, boar, tank; ability Gore Charge). A burly boar with thorny spines down its
# back, big curved tusks, a teal barding blanket with gold trim, and an iron brow plate with a red crest.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Boar')
materials({
    'fur':     '#6b4423',
    'fur_lt':  '#c98a46',
    'snout':   '#e8a08a',
    'tusk':    ('#f7e4bd', 0.4),
    'teal':    '#1aa391',
    'gold':    ('#f0b83c', 0.9),
    'iron':    ('#a9b3c8', 0.9),
    'red':     '#e0443c',
    'thorn':   '#3d6b2a',
    'hoof':    '#2a2630',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb35c', 0.6, '#ffb35c', 0.6),
    'pupil':   '#1c0f14',
}, 'BOR')

quad('fur', 'fur_lt', 'hoof', length=0.26, height=0.33, width=0.17, leg_x=0.095, front_y=-0.15, back_y=0.2, leg_r=0.05)
# barding blanket and girth strap
sphere('Barding', 'teal', (0, 0.03, 0.4), (0.18, 0.2, 0.11))
torus('Barding_trim', 'gold', (0, 0.03, 0.37), 0.175, 0.012, scale=(1, 1.12, 1))
for s, sd in SIDES:
    sphere(f'Barding_disc_{sd}', 'gold', (0.18 * s, 0.03, 0.38), (0.012, 0.04, 0.04), seg=16)
# thorny spines down the back
for i, y in enumerate((-0.12, -0.04, 0.04, 0.12, 0.2)):
    cone(f'Thorn_{i}', 'thorn', (0, y, 0.5 - abs(y) * 0.2), 0.03, 0.0, 0.1, (R(20), 0, 0))
curve('Tail', 'fur', [(0, 0.29, 0.38), (0.04, 0.34, 0.42), (0.02, 0.36, 0.46)], 0.012)
# head low and forward
sphere('Head', 'fur', (0, -0.27, 0.42), (0.13, 0.13, 0.12))
taper('Snout', 'fur', (0, -0.34, 0.4), (0, -0.42, 0.37), 0.07, 0.06)
cyl('Snout_tip', 'snout', (0, -0.445, 0.37), 0.055, 0.03, (R(90), 0, 0))
for s, sd in SIDES:
    sphere(f'Nostril_{sd}', 'pupil', (0.02 * s, -0.462, 0.375), (0.01, 0.005, 0.014), seg=10)
    curve(f'Tusk_{sd}', 'tusk', [(0.05 * s, -0.4, 0.35), (0.08 * s, -0.44, 0.38), (0.085 * s, -0.43, 0.45)], 0.016, [1, 0.7, 0.2])
    cone(f'Ear_{sd}', 'fur', (0.09 * s, -0.22, 0.53), 0.04, 0.0, 0.08, (R(-30), R(30 * s), 0), (1, 0.5, 1))
eyes('iris', x=0.06, y=-0.37, z=0.47, w=0.024, h=0.026, toe_in=20)
brows('fur', x_in=0.025, x_out=0.09, y=-0.37, z_in=0.488, z_out=0.508, r=0.012)
# iron brow plate and crest
sphere('Plate', 'iron', (0, -0.29, 0.52), (0.11, 0.1, 0.05), (R(-20), 0, 0))
torus('Plate_rim', 'gold', (0, -0.29, 0.51), 0.1, 0.01, (R(-20), 0, 0))
curve('Crest', 'red', [(0, -0.33, 0.56), (0, -0.27, 0.62), (0, -0.19, 0.62), (0, -0.12, 0.56)], 0.035, [0.5, 1.0, 1.0, 0.5])

head_rig(('Head', 'Snout', 'Nostril_', 'Tusk_', 'Ear_', 'Eye_', 'Brow_', 'Plate', 'Crest'), pivot=(0, -0.2, 0.4), scale=1.2, rot=(-6, 0, 20))
finish('BOR', skip=('Nostril_', 'Barding_disc_', 'Eye_'))
