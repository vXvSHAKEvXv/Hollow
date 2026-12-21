# Barrow Ghoul (Undead / Berserker, ghoul, bruiser; ability Devour). A hunched grey-green ghoul with a huge
# toothy jaw, long clawed arms, a horned skull helm, a ragged loincloth and a rusty cleaver.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Ghoul')
materials({
    'skin':    '#8a9a7a',
    'skin_dk': '#5a6a52',
    'bone':    ('#efe4c8', 0.3),
    'rag':     '#5a4a3a',
    'purple':  '#7a4fd0',
    'rust':    ('#a0603a', 0.6),
    'iron':    ('#7d7f8c', 0.7),
    'wood':    ('#5a3a2a', 0.2),
    'glow':    ('#9dff7a', 0.0, '#9dff7a', 2.4),
    'gum':     '#8a2a3a',
    'pupil':   '#1c0f14',
    'white':   ('#fffaf0', 0.6),
}, 'GHL')

for s, sd in SIDES:
    taper(f'Thigh_{sd}', 'skin', (0.08 * s, 0.03, 0.3), (0.11 * s, -0.04, 0.2), 0.05, 0.038)
    taper(f'Shin_{sd}', 'skin', (0.11 * s, -0.04, 0.2), (0.1 * s, 0.02, 0.11), 0.038, 0.03)
    sphere(f'Foot_{sd}', 'skin_dk', (0.1 * s, -0.03, 0.09), (0.05, 0.08, 0.03))
sphere('Body', 'skin', (0, 0.03, 0.44), (0.16, 0.14, 0.15), (R(25), 0, 0))
for i, z in enumerate((0.42, 0.47)):
    torus(f'Rib_{i}', 'skin_dk', (0, -0.09, z), 0.07, 0.008, (R(80), 0, 0), (1, 1, 0.35))
torus('Belt', 'rag', (0, 0.02, 0.32), 0.13, 0.02, scale=(1, 0.86, 1))
cone('Loin', 'rag', (0, -0.1, 0.26), 0.07, 0.05, 0.12, (R(180), 0, 0), (1, 0.4, 1))
sphere('Hump', 'skin', (0, 0.1, 0.55), (0.12, 0.1, 0.09))
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'skin', (0.15 * s, -0.02, 0.53), (0.07, 0.07, 0.06))
    sphere(f'Pauldron_{sd}', 'bone', (0.16 * s, -0.02, 0.57), (0.055, 0.05, 0.03), (0, R(20 * s), 0))
arm('Arm_L', 'skin', (-0.16, -0.03, 0.51), (-0.24, -0.1, 0.38), (-0.22, -0.2, 0.24), 0.04, 0.032, 'skin_dk', 0.042)
for i in range(3):
    cone(f'Claw_L_{i}', 'bone', (-0.22 + (i - 1) * 0.025, -0.24, 0.2), 0.009, 0.0, 0.06, (R(150), 0, 0))
arm('Arm_R', 'skin', (0.16, -0.03, 0.51), (0.25, -0.06, 0.42), (0.27, -0.1, 0.5), 0.04, 0.032, 'skin_dk', 0.042)
taper('Cleaver_grip', 'wood', (0.27, -0.1, 0.44), (0.27, -0.1, 0.58), 0.014, 0.014)
box('Cleaver', 'rust', (0.29, -0.11, 0.7), (0.13, 0.02, 0.2), (0, R(-8), R(25)), bevel=0.01)
box('Cleaver_edge', 'iron', (0.35, -0.08, 0.7), (0.02, 0.022, 0.2), (0, R(-8), R(25)), bevel=0.005)
# head: low and forward, big jaw
sphere('Head', 'skin', (0, -0.1, 0.66), (0.11, 0.1, 0.095))
sphere('Jaw', 'skin_dk', (0, -0.16, 0.6), (0.1, 0.07, 0.05))
sphere('Mouth', 'gum', (0, -0.21, 0.61), (0.07, 0.02, 0.03))
for i in range(5):
    cone(f'Tooth_{i}', 'white', (-0.05 + i * 0.025, -0.225, 0.63), 0.009, 0.0, 0.025, (R(180), 0, 0))
glow_eyes('glow', x=0.04, y=-0.19, z=0.69, w=0.02, h=0.016, socket='pupil')
brows('skin_dk', x_in=0.015, x_out=0.07, y=-0.2, z_in=0.705, z_out=0.73, r=0.012)
sphere('Helm', 'bone', (0, -0.07, 0.73), (0.1, 0.095, 0.05))
horns('bone', c=(0, -0.07, 0.75), spread=0.085, length=0.12, out=50, tilt=-15, r=0.025, prefix='Helm_horn')

head_rig(('Head', 'Jaw', 'Mouth', 'Tooth_', 'Eye_', 'Brow_', 'Helm'), pivot=(0, -0.06, 0.55), scale=1.15, rot=(-8, 0, 20))
finish('GHL', skip=('Rib_', 'Tooth_', 'Eye_', 'Mouth', 'Cleaver_edge'))
