# Ursoth, Mountain's Wrath (Beast / Berserker, bear, tank; legendary; ability Earthshatter). A colossal brown
# bear warlord with granite pauldrons, a horned iron helm, a teal war-sash, and a huge stone maul bound in gold.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Ursoth')
materials({
    'fur':     '#8a5a32',
    'fur_dk':  '#5a3a22',
    'cream':   '#f7e4bd',
    'stone':   ('#8a8a9a', 0.2),
    'stone_dk':('#5a5a6a', 0.2),
    'iron':    ('#a9b3c8', 0.9),
    'teal':    '#1aa391',
    'gold':    ('#f0b83c', 0.9),
    'wood':    ('#5a3a2a', 0.2),
    'crack':   ('#ffb35c', 0.0, '#ffb35c', 1.8),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb35c', 0.6, '#ffb35c', 0.9),
    'pupil':   '#1c0f14',
}, 'URS')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'fur', (0.12 * s, 0.0, 0.3), (0.13 * s, -0.01, 0.13), 0.08, 0.07)
    sphere(f'Foot_{sd}', 'fur_dk', (0.13 * s, -0.05, 0.095), (0.07, 0.1, 0.045))
    for i in range(3):
        cone(f'Toe_claw_{sd}_{i}', 'cream', (0.13 * s + (i - 1) * 0.03, -0.15, 0.09), 0.012, 0.0, 0.035, (R(90), 0, 0))
sphere('Body', 'fur', (0, 0.0, 0.52), (0.25, 0.2, 0.24))
sphere('Belly', 'cream', (0, -0.13, 0.48), (0.15, 0.08, 0.15))
taper('Sash', 'teal', (-0.2, -0.12, 0.7), (0.18, -0.15, 0.38), 0.03, 0.03, cap=False)
torus('Belt', 'teal', (0, 0.0, 0.36), 0.2, 0.028, scale=(1, 0.85, 1))
box('Belt_buckle', 'gold', (0, -0.175, 0.36), (0.07, 0.02, 0.055), bevel=0.008)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'stone', (0.26 * s, 0.0, 0.74), (0.13, 0.12, 0.09), (0, R(16 * s), 0))
    sphere(f'Pauldron_{sd}_rock', 'stone_dk', (0.3 * s, 0.03, 0.8), (0.06, 0.06, 0.05), seg=16)
    torus(f'Pauldron_{sd}_rim', 'gold', (0.265 * s, 0.0, 0.715), 0.12, 0.012, (0, R(16 * s), 0))
    curve(f'Pauldron_{sd}_crack', 'crack', [(0.2 * s, -0.08, 0.76), (0.25 * s, -0.1, 0.74), (0.3 * s, -0.08, 0.72)], 0.007)
arm('Arm_L', 'fur', (-0.28, 0.0, 0.66), (-0.33, -0.08, 0.5), (-0.26, -0.18, 0.44), 0.075, 0.065, 'fur_dk', 0.065)
for i in range(3):
    cone(f'Claw_L_{i}', 'cream', (-0.26 + (i - 1) * 0.03, -0.24, 0.42), 0.012, 0.0, 0.05, (R(115), 0, 0))
arm('Arm_R', 'fur', (0.28, 0.0, 0.66), (0.35, -0.04, 0.55), (0.37, -0.06, 0.64), 0.075, 0.065, 'fur_dk', 0.065)
taper('Maul_haft', 'wood', (0.38, -0.04, 0.3), (0.36, -0.08, 1.02), 0.02, 0.018)
box('Maul_head', 'stone', (0.36, -0.08, 1.06), (0.26, 0.16, 0.15), (0, 0, R(20)), bevel=0.03)
for s in (-1, 1):
    box(f'Maul_band_{s}', 'gold', (0.36 + 0.09 * s * math.cos(R(20)), -0.08 + 0.09 * s * math.sin(R(20)), 1.06), (0.025, 0.17, 0.16), (0, 0, R(20)), bevel=0.006)
curve('Maul_crack', 'crack', [(0.3, -0.16, 1.1), (0.34, -0.165, 1.06), (0.4, -0.15, 1.04)], 0.008)

sphere('Head', 'fur', (0, -0.04, 0.9), (0.14, 0.13, 0.13))
taper('Snout', 'cream', (0, -0.13, 0.86), (0, -0.21, 0.84), 0.07, 0.055)
sphere('Nose', 'pupil', (0, -0.26, 0.86), (0.03, 0.022, 0.024), seg=16)
curve('Mouth', 'fur_dk', [(-0.035, -0.22, 0.81), (0, -0.23, 0.805), (0.035, -0.22, 0.81)], 0.007)
eyes('iris', x=0.06, y=-0.14, z=0.93, w=0.026, h=0.025, toe_in=18)
brows('fur_dk', x_in=0.022, x_out=0.095, y=-0.15, z_in=0.948, z_out=0.975, r=0.016)
for s, sd in SIDES:
    sphere(f'Ear_{sd}', 'fur', (0.12 * s, 0.0, 0.99), (0.045, 0.025, 0.045), seg=16)
sphere('Helm', 'iron', (0, 0.0, 1.0), (0.125, 0.12, 0.055))
torus('Helm_rim', 'gold', (0, 0.0, 0.99), 0.12, 0.012)
horns('cream', c=(0, 0.0, 1.02), spread=0.11, length=0.15, out=55, tilt=-15, r=0.035, prefix='Helm_horn')

head_rig(('Head', 'Snout', 'Nose', 'Mouth', 'Eye_', 'Brow_', 'Ear_', 'Helm'), pivot=(0, -0.03, 0.78), scale=1.1)
finish('URS', skip=('Belt_buckle', 'Toe_claw_', 'Claw_L_', 'Pauldron_L_crack', 'Pauldron_R_crack', 'Maul_band_', 'Maul_crack', 'Mouth'))
