# Starlit Oracle (Celestial / Arcanist, angel, controller; ability Starfall). A serene angelic seer in a tall
# lavender hood and cream robes, eyes covered by a gold star-band, small white wings, holding a star-topped staff.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Oracle')
materials({
    'robe':    '#f3ead6',
    'lavender':'#8a7fd0',
    'lav_dk':  '#5e54a8',
    'gold':    ('#f0b83c', 0.9),
    'star':    ('#fff4c2', 0.0, '#fff4c2', 3.0),
    'feather': ('#f7f4ff', 0.3),
    'skin':    '#f2d2c0',
    'hair':    '#e8e4ff',
    'white':   ('#fffaf0', 0.6),
    'pupil':   '#1c0f14',
    'red':     '#e0443c',
}, 'ORC')

for s, sd in SIDES:
    sphere(f'Slipper_{sd}', 'lavender', (0.06 * s, -0.05, 0.09), (0.042, 0.07, 0.028))
robe('robe', 'gold', top=0.62, bottom=0.15, r_bot=0.2, r_top=0.12)
cone('Robe_front', 'lavender', (0, -0.1, 0.35), 0.07, 0.035, 0.46, (R(-11), 0, 0), (1, 0.4, 1))
torus('Sash', 'gold', (0, 0.0, 0.43), 0.145, 0.014, scale=(1, 0.88, 1))
for i, (x, z) in enumerate(((-0.05, 0.3), (0.04, 0.22), (0.07, 0.36), (-0.08, 0.18))):
    sphere(f'Robe_star_{i}', 'star', (x, -0.155 + abs(z - 0.3) * 0.08, z), (0.012, 0.006, 0.012), seg=8)
wings('feather', root=(0, 0.08, 0.58), span=0.28, n=4, up=40, fan=20, back=0.5)
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'lavender', (0.13 * s, 0.0, 0.6), (0.07, 0.07, 0.05))
arm('Arm_L', 'robe', (-0.14, 0.0, 0.58), (-0.2, -0.08, 0.5), (-0.2, -0.17, 0.53), 0.04, 0.045, 'skin', 0.03)
staff('Staff', 'gold', (-0.2, -0.16, 0.1), (-0.2, -0.19, 0.94), r=0.012)
for i in range(5):
    a = R(90 + i * 72)
    cone(f'Staff_star_{i}', 'star', (-0.2 + 0.035 * math.cos(a), -0.195, 0.99 + 0.035 * math.sin(a)), 0.022, 0.0, 0.06, (0, -a + R(90), 0), (1, 0.4, 1))
sphere('Staff_star', 'star', (-0.2, -0.195, 0.99), (0.03, 0.02, 0.03), seg=20)
arm('Arm_R', 'robe', (0.14, 0.0, 0.58), (0.18, -0.05, 0.47), (0.14, -0.13, 0.46), 0.04, 0.045, 'skin', 0.03)

sphere('Head', 'skin', (0, -0.01, 0.78), (0.122, 0.118, 0.132))
box('Blindfold', 'gold', (0, -0.1, 0.8), (0.24, 0.05, 0.04), (0, 0, 0), bevel=0.015)
sphere('Blindfold_star', 'star', (0, -0.128, 0.8), (0.02, 0.008, 0.02), seg=12)
sphere('Nose', 'skin', (0, -0.126, 0.765), (0.02, 0.02, 0.024))
smile('red', (0, -0.126, 0.728), w=0.022, depth=0.008, r=0.005)
for s, sd in SIDES:
    curve(f'Hair_{sd}', 'hair', [(0.1 * s, -0.04, 0.82), (0.13 * s, -0.02, 0.7), (0.12 * s, 0.0, 0.6)], 0.035, [1, 0.8, 0.5])
cone('Hood', 'lavender', (0, 0.03, 0.9), 0.15, 0.0, 0.34, (R(-12), 0, 0))
sphere('Hood_back', 'lavender', (0, 0.04, 0.8), (0.145, 0.13, 0.15))
cone('Hood_tip_star', 'star', (0, 0.07, 1.08), 0.02, 0.0, 0.04)

head_rig(('Head', 'Blindfold', 'Nose', 'Mouth', 'Hair_', 'Hood'), scale=1.12)
finish('ORC', skip=('Robe_star_', 'Blindfold_star', 'Staff_star', 'Mouth', 'Hood_tip_star'))
