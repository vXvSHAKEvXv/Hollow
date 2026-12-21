# Ironhide Badger (Beast / Berserker, badger, bruiser; ability Frenzy). A stout upright badger in riveted iron
# plates, with a striped face, a horned iron helm, big claws and an oversized war axe over its shoulder.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Badger')
materials({
    'fur':     '#7d7f8c',
    'black':   '#2a2630',
    'cream':   '#f7e4bd',
    'iron':    ('#a9b3c8', 0.9),
    'iron_dk': ('#5d6478', 0.8),
    'teal':    '#1aa391',
    'red':     '#e0443c',
    'gold':    ('#f0b83c', 0.9),
    'wood':    ('#7a4a2a', 0.2),
    'blade':   ('#d6deee', 1.0),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb35c', 0.6, '#ffb35c', 0.7),
    'pupil':   '#1c0f14',
}, 'BDG')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'black', (0.09 * s, 0.0, 0.28), (0.1 * s, -0.01, 0.12), 0.06, 0.055)
    sphere(f'Foot_{sd}', 'black', (0.1 * s, -0.05, 0.09), (0.06, 0.085, 0.04))
    for i in range(3):
        cone(f'Toe_claw_{sd}_{i}', 'cream', (0.1 * s + (i - 1) * 0.025, -0.13, 0.085), 0.01, 0.0, 0.03, (R(90), 0, 0))
sphere('Body', 'fur', (0, 0.0, 0.43), (0.19, 0.16, 0.19))
sphere('Belly', 'cream', (0, -0.11, 0.4), (0.12, 0.06, 0.12))
sphere('Plate_chest', 'iron', (0, -0.06, 0.52), (0.16, 0.11, 0.1))
for i, x in enumerate((-0.1, 0.0, 0.1)):
    sphere(f'Rivet_{i}', 'gold', (x, -0.165, 0.54), (0.012, 0.008, 0.012), seg=10)
torus('Belt', 'teal', (0, 0.0, 0.34), 0.17, 0.024, scale=(1, 0.85, 1))
box('Belt_buckle', 'gold', (0, -0.145, 0.34), (0.05, 0.018, 0.04), bevel=0.005)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'iron', (0.19 * s, 0.0, 0.6), (0.09, 0.09, 0.06), (0, R(18 * s), 0))
    cone(f'Pauldron_{sd}_spike', 'iron_dk', (0.23 * s, 0.0, 0.66), 0.025, 0.0, 0.06, (0, R(40 * s), 0))
arm('Arm_L', 'black', (-0.2, 0.0, 0.56), (-0.24, -0.08, 0.45), (-0.19, -0.17, 0.4), 0.05, 0.045, 'black', 0.05)
for i in range(3):
    cone(f'Claw_L_{i}', 'cream', (-0.19 + (i - 1) * 0.025, -0.21, 0.38), 0.011, 0.0, 0.05, (R(120), 0, 0))
arm('Arm_R', 'black', (0.2, 0.0, 0.56), (0.28, -0.03, 0.48), (0.29, -0.06, 0.56), 0.05, 0.045, 'black', 0.05)
axe('Axe', 'wood', 'blade', (0.3, -0.04, 0.3), (0.29, -0.08, 1.0), size=0.2, edge='white', turn=20)
taper('Axe_band', 'red', (0.294, -0.062, 0.62), (0.293, -0.064, 0.66), 0.019, 0.019, cap=False)

# head: striped badger face, round ears, horned iron helm
sphere('Head', 'cream', (0, -0.03, 0.77), (0.13, 0.12, 0.115))
for s, sd in SIDES:
    sphere(f'Stripe_{sd}', 'black', (0.06 * s, -0.08, 0.78), (0.035, 0.07, 0.1), (R(-25), 0, R(10 * s)))
    sphere(f'Ear_{sd}', 'black', (0.12 * s, 0.0, 0.83), (0.035, 0.02, 0.035), seg=16)
taper('Snout', 'cream', (0, -0.11, 0.75), (0, -0.17, 0.73), 0.05, 0.035)
sphere('Nose', 'black', (0, -0.205, 0.74), (0.025, 0.018, 0.02), seg=16)
eyes('iris', x=0.055, y=-0.115, z=0.79, w=0.026, h=0.028, toe_in=15)
brows('black', x_in=0.022, x_out=0.085, y=-0.125, z_in=0.81, z_out=0.835, r=0.012)
curve('Mouth', 'black', [(-0.035, -0.16, 0.705), (0, -0.168, 0.712), (0.035, -0.16, 0.705)], 0.006)
sphere('Helm', 'iron', (0, 0.01, 0.87), (0.11, 0.105, 0.05))
torus('Helm_rim', 'gold', (0, 0.01, 0.86), 0.105, 0.011)
horns('cream', c=(0, 0.01, 0.89), spread=0.1, length=0.12, out=50, tilt=-10, r=0.03, prefix='Helm_horn')

head_rig(('Head', 'Stripe_', 'Ear_', 'Snout', 'Nose', 'Eye_', 'Brow_', 'Mouth', 'Helm'), scale=1.15)
finish('BDG', skip=('Rivet_', 'Belt_buckle', 'Toe_claw_', 'Mouth', 'Axe_band', 'Axe_edge'))
