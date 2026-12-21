# Ylvarra, Wild Huntress (Sylvan / Ranger, elf, marksman; legendary; ability Mark the Prey). A regal elf huntress
# with an antler headdress woven with leaves, silver-trimmed leaf armour, a flowing leaf cloak and a great
# living-wood bow with a glowing green arrow drawn.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Huntress')
materials({
    'leaf':    '#2f9e57',
    'leaf_dk': '#1f6e3c',
    'lime':    '#9be35a',
    'purple':  '#b34fd8',
    'silver':  ('#eef2e6', 0.9),
    'antler':  ('#e8d2a0', 0.3),
    'wood':    ('#8a5a3a', 0.2),
    'leather': ('#7a4a2a', 0.3),
    'glow':    ('#c6ff8a', 0.0, '#c6ff8a', 2.8),
    'skin':    '#e8b890',
    'hair':    '#e8e4ff',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#2fbf6a', 0.7, '#9be35a', 0.8),
    'pupil':   '#1c0f14',
    'string':  '#eef2e6',
    'red':     '#c0504a',
}, 'HNT')

legs('leaf_dk', 'leather', hip_x=0.065, hip_z=0.3, foot_z=0.095, toe='silver', r1=0.042, r2=0.036)
for s, sd in SIDES:
    torus(f'Boot_{sd}_cuff', 'silver', (0.068 * s, -0.005, 0.15), 0.042, 0.008)
cone('Tunic', 'leaf', (0, 0.0, 0.36), 0.16, 0.12, 0.18)
for i in range(7):
    a = R(-80 + i * 26)
    sphere(f'Tunic_leaf_{i}', 'lime' if i % 2 else 'leaf_dk', (0.155 * math.sin(a), -0.155 * math.cos(a), 0.27), (0.03, 0.012, 0.05), (0, 0, -a), seg=12)
sphere('Breastplate', 'silver', (0, 0.0, 0.52), (0.125, 0.1, 0.12))
sphere('Chest_leaf', 'leaf', (0, -0.1, 0.52), (0.05, 0.012, 0.07), seg=16)
torus('Belt', 'leather', (0, 0.0, 0.42), 0.125, 0.016, scale=(1, 0.86, 1))
cone('Cloak', 'leaf_dk', (0, 0.1, 0.42), 0.21, 0.11, 0.46, (R(8), 0, 0), (1, 0.45, 1))
for i in range(6):
    sphere(f'Cloak_leaf_{i}', 'lime' if i % 2 else 'leaf', (-0.15 + i * 0.06, 0.15, 0.2), (0.032, 0.012, 0.05), seg=12)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'silver', (0.135 * s, 0.0, 0.6), (0.065, 0.06, 0.04), (0, R(18 * s), 0))
    sphere(f'Pauldron_{sd}_leaf', 'leaf', (0.15 * s, -0.01, 0.625), (0.05, 0.03, 0.012), (0, R(25 * s), 0), seg=12)
quiver('Quiver', 'leather', (0.09, 0.15, 0.78), 'glow', (0.04, 0.1, 0.42))
arm('Arm_L', 'leaf', (-0.13, 0.0, 0.58), (-0.19, -0.1, 0.54), (-0.22, -0.26, 0.54), 0.03, 0.026, 'skin', 0.028, joint='silver')
bow('Bow', 'wood', 'string', (-0.22, -0.28, 0.54), half=0.4, bend=0.12, turn=25, tip='glow')
for i, z in enumerate((0.2, -0.2, 0.3, -0.3)):
    sphere(f'Bow_leaf_{i}', 'lime', (-0.215, -0.25, 0.54 + z), (0.025, 0.01, 0.04), seg=12)
arm('Arm_R', 'leaf', (0.13, 0.0, 0.58), (0.13, -0.1, 0.56), (-0.06, -0.25, 0.55), 0.03, 0.026, 'skin', 0.028, joint='silver')
taper('Arrow', 'glow', (-0.05, -0.255, 0.55), (-0.27, -0.34, 0.54), 0.008, 0.008, cap=False)
cone('Arrow_head', 'glow', (-0.285, -0.345, 0.54), 0.018, 0.0, 0.04, (0, R(-90), R(-22)))

human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='stern', ears=False)
pointed_ears('skin', c=(0, -0.01, 0.785), x=0.13, length=0.12, up=15)
curve('Mouth', 'red', [(-0.02, -0.125, 0.73), (0.022, -0.127, 0.735)], 0.005)
for s, sd in SIDES:
    curve(f'Hair_{sd}', 'hair', [(0.1 * s, -0.03, 0.85), (0.13 * s, 0.0, 0.72), (0.12 * s, 0.03, 0.58), (0.1 * s, 0.05, 0.48)], 0.04, [1, 0.9, 0.7, 0.3])
sphere('Hair_top', 'hair', (0, 0.02, 0.845), (0.125, 0.115, 0.075))
torus('Circlet', 'silver', (0, 0.0, 0.86), 0.12, 0.01, (R(-8), 0, 0))
for s, sd in SIDES:
    curve(f'Antler_{sd}', 'antler', [(0.07 * s, 0.0, 0.9), (0.12 * s, 0.01, 1.0), (0.2 * s, 0.03, 1.06), (0.25 * s, 0.05, 1.12)], 0.016, [1, 0.85, 0.6, 0.3])
    curve(f'Antler_{sd}_tine', 'antler', [(0.13 * s, 0.01, 1.01), (0.12 * s, -0.02, 1.08)], 0.011, [1, 0.3])
    curve(f'Antler_{sd}_tine2', 'antler', [(0.2 * s, 0.03, 1.06), (0.22 * s, 0.0, 1.13)], 0.01, [1, 0.3])
    sphere(f'Antler_{sd}_leaf', 'lime', (0.1 * s, -0.01, 0.96), (0.03, 0.012, 0.04), (0, R(30 * s), 0), seg=12)

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Hair', 'Circlet', 'Antler_'), scale=1.12)
finish('HNT', skip=('Bow_string', 'Bow_tip', 'Bow_leaf_', 'Arrow', 'Quiver_fletch', 'Mouth', 'Tunic_leaf_', 'Cloak_leaf_', 'Chest_leaf', 'Circlet'))
