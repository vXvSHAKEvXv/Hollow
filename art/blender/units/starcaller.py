# Starcaller Ilun (Celestial / Arcanist, angel, mage; ability Arcane Barrage). An angelic star-mage in royal
# blue and white robes and a tall star-spangled pointed hat, white wings, a star-crowned staff and three
# violet arcane bolts circling one raised hand.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Starcaller')
materials({
    'robe':    '#e9edf5',
    'blue':    '#3d5ad6',
    'blue_dk': '#2a3a9a',
    'gold':    ('#f0b83c', 0.9),
    'star':    ('#fff4c2', 0.0, '#fff4c2', 3.0),
    'arcane':  ('#b06bff', 0.0, '#c58aff', 2.8),
    'feather': ('#f7f4ff', 0.3),
    'skin':    '#c08a6a',
    'hair':    '#f4f0ff',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#b06bff', 0.7, '#c58aff', 0.8),
    'pupil':   '#1c0f14',
    'red':     '#c0504a',
}, 'STC')

for s, sd in SIDES:
    sphere(f'Slipper_{sd}', 'blue', (0.06 * s, -0.05, 0.09), (0.042, 0.07, 0.028))
robe('robe', 'gold', top=0.62, bottom=0.14, r_bot=0.2, r_top=0.12)
cone('Robe_front', 'blue', (0, -0.1, 0.37), 0.07, 0.035, 0.44, (R(-11), 0, 0), (1, 0.4, 1))
for i, (x, z) in enumerate(((-0.12, 0.3), (0.1, 0.22), (0.13, 0.42), (-0.08, 0.5))):
    sphere(f'Robe_star_{i}', 'star', (x, -0.14 - z * 0.0, z), (0.01, 0.006, 0.01), seg=8)
torus('Sash', 'gold', (0, 0.0, 0.44), 0.14, 0.014, scale=(1, 0.88, 1))
wings('feather', root=(0, 0.08, 0.58), span=0.32, n=4, up=42, fan=20, back=0.5)
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'blue', (0.13 * s, 0.0, 0.6), (0.07, 0.07, 0.05))
arm('Arm_L', 'robe', (-0.13, 0.0, 0.58), (-0.19, -0.08, 0.5), (-0.2, -0.17, 0.53), 0.04, 0.045, 'skin', 0.03)
staff('Staff', 'gold', (-0.2, -0.16, 0.12), (-0.2, -0.19, 0.95), r=0.012)
for i in range(5):
    a = R(90 + i * 72)
    cone(f'Staff_star_{i}', 'star', (-0.2 + 0.04 * math.cos(a), -0.195, 1.0 + 0.04 * math.sin(a)), 0.024, 0.0, 0.065, (0, -a + R(90), 0), (1, 0.4, 1))
sphere('Staff_star', 'star', (-0.2, -0.195, 1.0), (0.032, 0.02, 0.032), seg=20)
arm('Arm_R', 'robe', (0.13, 0.0, 0.58), (0.2, -0.06, 0.6), (0.21, -0.12, 0.7), 0.04, 0.045, 'skin', 0.03)
for i, a in enumerate((0, 120, 240)):
    sphere(f'Bolt_{i}', 'arcane', (0.21 + 0.07 * math.cos(R(a)), -0.14 + 0.03 * math.sin(R(a)), 0.78 + 0.04 * math.sin(R(a))), (0.025, 0.025, 0.025), seg=16)

human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='kind')
smile('red', (0, -0.128, 0.728), w=0.022, depth=0.009, r=0.005)
for s, sd in SIDES:
    curve(f'Hair_{sd}', 'hair', [(0.1 * s, -0.05, 0.84), (0.13 * s, -0.03, 0.72), (0.12 * s, -0.01, 0.62)], 0.035, [1, 0.8, 0.5])
cone('Hat_brim', 'blue_dk', (0, 0.0, 0.875), 0.17, 0.12, 0.022, (R(-10), 0, 0))
curve('Hat', 'blue', [(0, 0.0, 0.87), (0, 0.02, 0.98), (0.0, 0.06, 1.1), (-0.05, 0.1, 1.16)], 0.11, [1.0, 0.7, 0.35, 0.08])
for i, (x, y, z) in enumerate(((-0.05, -0.08, 0.93), (0.06, -0.07, 0.96), (0.0, -0.04, 1.04))):
    sphere(f'Hat_star_{i}', 'star', (x, y, z), (0.012, 0.008, 0.012), seg=8)

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Hair_', 'Hat'), scale=1.12)
finish('STC', skip=('Robe_star_', 'Staff_star', 'Bolt_', 'Hat_star_', 'Mouth'))
