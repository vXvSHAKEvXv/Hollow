# Thistle Sprite (Sylvan / Mystic, fae, support; ability Pollen Burst). A tiny hovering fae in a leaf-petal
# dress and a purple thistle-flower cap, with dragonfly wings, holding up a glowing puff of pollen.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Sprite')
materials({
    'leaf':    '#2f9e57',
    'lime':    '#9be35a',
    'skin':    '#ffd9b8',
    'thistle': '#b34fd8',
    'thistle_dk': '#7a2fa0',
    'wing':    ('#d9ffb0', 0.6, '#d9ffb0', 0.35),
    'pollen':  ('#f4ff8a', 0.0, '#f4ff8a', 3.0),
    'silver':  ('#eef2e6', 0.9),
    'blush':   '#ff8fa3',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#b34fd8', 0.7, '#e0a0ff', 0.5),
    'pupil':   '#1c0f14',
}, 'SPR')

LIFT = 0.07   # hovers a little above the tile
# legs and curled leaf shoes
for s, sd in SIDES:
    taper(f'Leg_{sd}', 'skin', (0.04 * s, 0.0, 0.28 + LIFT), (0.045 * s, -0.01, 0.15 + LIFT), 0.02, 0.016)
    sphere(f'Shoe_{sd}', 'leaf', (0.046 * s, -0.03, 0.13 + LIFT), (0.03, 0.05, 0.022), seg=16)
    curve(f'Shoe_{sd}_curl', 'leaf', [(0.046 * s, -0.07, 0.13 + LIFT), (0.046 * s, -0.1, 0.15 + LIFT), (0.046 * s, -0.09, 0.175 + LIFT)], 0.008, [1, 0.7, 0.3])
# petal skirt
for i in range(6):
    a = R(i * 60 + 30)
    sphere(f'Petal_{i}', 'leaf' if i % 2 else 'lime', (0.075 * math.cos(a), 0.075 * math.sin(a), 0.29 + LIFT), (0.07, 0.022, 0.1), (R(28), 0, a - R(90)))
sphere('Bodice', 'leaf', (0, 0, 0.42 + LIFT), (0.075, 0.062, 0.09))
torus('Sash', 'silver', (0, 0, 0.37 + LIFT), 0.072, 0.01, scale=(1, 0.85, 1))
for i in range(5):
    a = R(-80 + i * 40)
    cone(f'Collar_{i}', 'lime', (0.06 * math.sin(a), -0.06 * math.cos(a) * 0.8, 0.5 + LIFT), 0.022, 0.0, 0.05, (R(-35) * math.cos(a), R(35) * math.sin(a), 0))
# dragonfly wings
for s, sd in SIDES:
    sphere(f'Wing_{sd}_up', 'wing', (0.15 * s, 0.09, 0.56 + LIFT), (0.15, 0.01, 0.075), (R(-10), R(-28 * s), R(-12 * s)))
    sphere(f'Wing_{sd}_low', 'wing', (0.12 * s, 0.09, 0.43 + LIFT), (0.11, 0.01, 0.05), (R(-10), R(22 * s), R(-12 * s)))
# arms: viewer's left holds up the pollen, right holds a thistle wand
arm('Arm_L', 'skin', (-0.07, 0.0, 0.47 + LIFT), (-0.13, -0.07, 0.45 + LIFT), (-0.15, -0.15, 0.5 + LIFT), 0.018, 0.016, 'skin', 0.026)
sphere('Pollen', 'pollen', (-0.15, -0.17, 0.575 + LIFT), (0.045, 0.045, 0.045), seg=24)
for i, (dx, dz) in enumerate(((-0.07, 0.04), (0.05, 0.07), (-0.03, 0.11), (0.06, -0.01), (-0.08, -0.03))):
    sphere(f'Pollen_mote_{i}', 'pollen', (-0.15 + dx, -0.19, 0.575 + LIFT + dz), (0.011, 0.011, 0.011), seg=10)
arm('Arm_R', 'skin', (0.07, 0.0, 0.47 + LIFT), (0.12, -0.04, 0.4 + LIFT), (0.15, -0.09, 0.36 + LIFT), 0.018, 0.016, 'skin', 0.026)
taper('Wand', 'leaf', (0.15, -0.1, 0.28 + LIFT), (0.16, -0.11, 0.62 + LIFT), 0.008, 0.006, cap=False)
cone('Wand_cup', 'leaf', (0.16, -0.11, 0.64 + LIFT), 0.018, 0.034, 0.04)
sphere('Wand_flower', 'thistle', (0.16, -0.11, 0.68 + LIFT), (0.033, 0.033, 0.03), seg=20)

# head: big, round, pointed ears, thistle cap
HZ = 0.7 + LIFT
sphere('Head', 'skin', (0, -0.01, HZ), (0.11, 0.105, 0.112))
for s, sd in SIDES:
    cone(f'Ear_{sd}', 'skin', (0.13 * s, 0.0, HZ + 0.01), 0.025, 0.0, 0.09, (0, R(70 * s), R(10 * s)), (1, 0.55, 1))
    sphere(f'Cheek_{sd}', 'blush', (0.068 * s, -0.085, HZ - 0.035), (0.02, 0.008, 0.014), seg=12)
eyes('iris', x=0.045, y=-0.095, z=HZ + 0.01, w=0.032, h=0.042)
brows('thistle_dk', x_in=0.02, x_out=0.072, y=-0.104, z_in=HZ + 0.07, z_out=HZ + 0.062, r=0.008)
smile('pupil', (0, -0.112, HZ - 0.05), w=0.022, depth=0.01, r=0.005)
# hair tufts and the thistle cap
for i, a in enumerate((-60, -25, 25, 60)):
    sphere(f'Hair_{i}', 'lime', (0.08 * math.sin(R(a)), -0.06, HZ + 0.075), (0.035, 0.025, 0.03), seg=16)
sphere('Cap', 'thistle', (0, 0.0, HZ + 0.12), (0.095, 0.09, 0.07))
for i in range(8):
    a = R(i * 45)
    cone(f'Cap_spike_{i}', 'thistle_dk', (0.05 * math.cos(a), 0.05 * math.sin(a), HZ + 0.18), 0.012, 0.0, 0.06, (R(25) * math.sin(a), -R(25) * math.cos(a), 0))
for i in range(8):
    a = R(i * 45 + 22)
    cone(f'Cap_sepal_{i}', 'leaf', (0.09 * math.cos(a), 0.09 * math.sin(a), HZ + 0.08), 0.02, 0.0, 0.07, (R(110) * math.sin(a) * -1, R(110) * math.cos(a), 0), (1, 0.4, 1))

head_rig(('Head', 'Ear_', 'Cheek_', 'Eye_', 'Brow_', 'Mouth', 'Hair_', 'Cap'), pivot=(0, -0.01, 0.6 + LIFT), scale=1.15, rot=(-12, 0, 20))
finish('SPR', skip=('Pollen_mote_', 'Cheek_', 'Mouth', 'Cap_spike_', 'Sash', 'Wand'))
