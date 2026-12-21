# Gorehorn the Untamed (Infernal / Guardian, minotaur, bruiser; legendary; ability Stampede). A massive bull-headed
# minotaur with huge curved horns, a gold nose ring, red war paint, a shaggy fur mantle and kilt, and a giant
# double-bitted war axe.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Gorehorn')
materials({
    'hide':    '#7a4a2a',
    'hide_dk': '#4a2a1a',
    'muzzle':  '#d8a27a',
    'horn':    ('#f7e4bd', 0.4),
    'fur':     '#c98a46',
    'teal':    '#1aa391',
    'red':     '#e0443c',
    'gold':    ('#f0b83c', 0.9),
    'iron':    ('#a9b3c8', 0.9),
    'wood':    ('#5a3a2a', 0.2),
    'hoof':    '#2a2630',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#e0443c', 0.6, '#ff5a4a', 1.0),
    'pupil':   '#1c0f14',
}, 'GOR')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'hide', (0.11 * s, 0.0, 0.3), (0.12 * s, -0.01, 0.13), 0.07, 0.055)
    sphere(f'Hoof_{sd}', 'hoof', (0.12 * s, -0.03, 0.095), (0.065, 0.08, 0.04))
for i in range(9):
    a = R(i * 40)
    cone(f'Kilt_{i}', 'fur', (0.16 * math.sin(a), -0.16 * math.cos(a), 0.3), 0.055, 0.0, 0.15, (R(180) + R(12) * math.cos(a), R(12) * math.sin(a), 0), (1, 0.5, 1))
torus('Belt', 'gold', (0, 0.0, 0.37), 0.17, 0.026)
box('Belt_buckle', 'gold', (0, -0.17, 0.37), (0.07, 0.02, 0.055), bevel=0.008)
sphere('Body', 'hide', (0, 0.0, 0.56), (0.23, 0.17, 0.21))
sphere('Chest', 'muzzle', (0, -0.11, 0.6), (0.14, 0.06, 0.1))
for s, sd in SIDES:
    taper(f'Paint_{sd}', 'red', (0.04 * s, -0.17, 0.66), (0.12 * s, -0.14, 0.54), 0.012, 0.008)
cone('Mantle', 'fur', (0, 0.02, 0.72), 0.26, 0.12, 0.14)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'iron', (0.25 * s, 0.0, 0.72), (0.1, 0.09, 0.06), (0, R(18 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.255 * s, 0.0, 0.705), 0.09, 0.01, (0, R(18 * s), 0))
arm('Arm_L', 'hide', (-0.26, 0.0, 0.66), (-0.31, -0.07, 0.52), (-0.25, -0.17, 0.46), 0.07, 0.06, 'hide_dk', 0.06)
torus('Cuff_L', 'gold', (-0.3, -0.1, 0.5), 0.06, 0.014, (R(60), 0, R(-30)))
arm('Arm_R', 'hide', (0.26, 0.0, 0.66), (0.34, -0.03, 0.55), (0.36, -0.06, 0.64), 0.07, 0.06, 'hide_dk', 0.06)
torus('Cuff_R', 'gold', (0.345, -0.04, 0.58), 0.06, 0.014, (R(60), 0, R(30)))
axe('Axe', 'wood', 'iron', (0.37, -0.03, 0.28), (0.36, -0.08, 1.12), size=0.26, edge='white', turn=20)
axe('Axe_back', 'wood', 'iron', (0.37, -0.03, 0.28), (0.36, -0.08, 1.12), size=0.2, edge='white', turn=200)
taper('Axe_wrap', 'red', (0.362, -0.065, 0.78), (0.36, -0.067, 0.84), 0.02, 0.02, cap=False)

sphere('Head', 'hide', (0, -0.04, 0.88), (0.13, 0.12, 0.12))
taper('Snout', 'muzzle', (0, -0.13, 0.84), (0, -0.2, 0.81), 0.085, 0.07)
for s, sd in SIDES:
    sphere(f'Nostril_{sd}', 'pupil', (0.028 * s, -0.27, 0.815), (0.012, 0.006, 0.014), seg=10)
    cone(f'Ear_{sd}', 'hide', (0.14 * s, -0.02, 0.9), 0.035, 0.0, 0.08, (0, R(80 * s), 0), (1, 0.5, 1))
torus('Nose_ring', 'gold', (0, -0.27, 0.77), 0.03, 0.008, (R(80), 0, 0))
eyes('iris', x=0.06, y=-0.13, z=0.9, w=0.026, h=0.022, toe_in=18)
brows('hide_dk', x_in=0.02, x_out=0.095, y=-0.14, z_in=0.912, z_out=0.94, r=0.016)
sphere('Forelock', 'hide_dk', (0, -0.08, 0.98), (0.07, 0.05, 0.04))
for s, sd in SIDES:
    curve(f'Horn_{sd}', 'horn', [(0.11 * s, -0.03, 0.95), (0.22 * s, -0.04, 0.98), (0.3 * s, -0.08, 1.06), (0.29 * s, -0.14, 1.14)], 0.04, [1, 0.8, 0.55, 0.15])

head_rig(('Head', 'Snout', 'Nostril_', 'Ear_', 'Nose_ring', 'Eye_', 'Brow_', 'Forelock', 'Horn_'), pivot=(0, -0.03, 0.76), scale=1.1)
finish('GOR', skip=('Paint_', 'Belt_buckle', 'Nostril_', 'Axe_edge', 'Axe_back_edge', 'Axe_wrap'))
