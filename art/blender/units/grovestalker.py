# Grove Stalker (Sylvan / Ranger, elf, marksman; ability Volley). A lean wood-elf in a leaf-trimmed green hood
# and cloak, long ears poking out, drawing on a living-wood bow, with a quiver of purple-fletched arrows.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Grovestalker')
materials({
    'leaf':    '#2f9e57',
    'leaf_dk': '#1f6e3c',
    'lime':    '#9be35a',
    'purple':  '#b34fd8',
    'leather': ('#7a4a2a', 0.3),
    'wood':    ('#8a5a3a', 0.2),
    'silver':  ('#eef2e6', 0.9),
    'skin':    '#f0c8a0',
    'hair':    '#e8d27a',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#2fbf6a', 0.7, '#9be35a', 0.5),
    'pupil':   '#1c0f14',
    'string':  '#eef2e6',
    'red':     '#c0504a',
}, 'GRV')

legs('leaf_dk', 'leather', hip_x=0.065, hip_z=0.3, foot_z=0.095, r1=0.042, r2=0.036)
cone('Tunic', 'leaf', (0, 0.0, 0.36), 0.15, 0.12, 0.18)
for i in range(6):
    a = R(-75 + i * 30)
    sphere(f'Tunic_leaf_{i}', 'lime', (0.145 * math.sin(a), -0.145 * math.cos(a), 0.27), (0.03, 0.012, 0.045), (0, 0, -a), seg=12)
sphere('Chest', 'leaf', (0, 0.0, 0.52), (0.12, 0.1, 0.12))
torus('Belt', 'leather', (0, 0.0, 0.42), 0.125, 0.016, scale=(1, 0.86, 1))
taper('Strap', 'leather', (-0.1, -0.08, 0.62), (0.1, -0.095, 0.43), 0.012, 0.012, cap=False)
cone('Cape', 'leaf_dk', (0, 0.09, 0.43), 0.17, 0.1, 0.4, (R(8), 0, 0), (1, 0.42, 1))
for i in range(5):
    sphere(f'Cape_leaf_{i}', 'lime', (-0.12 + i * 0.06, 0.135, 0.23), (0.03, 0.012, 0.045), seg=12)
quiver('Quiver', 'leather', (0.09, 0.15, 0.76), 'purple', (0.04, 0.1, 0.42))
arm('Arm_L', 'leaf', (-0.13, 0.0, 0.58), (-0.19, -0.1, 0.53), (-0.21, -0.25, 0.52), 0.03, 0.026, 'skin', 0.028)
bow('Bow', 'wood', 'string', (-0.21, -0.27, 0.52), half=0.33, bend=0.1, turn=25, tip='lime')
for i, z in enumerate((0.15, -0.15)):
    sphere(f'Bow_leaf_{i}', 'lime', (-0.205, -0.24, 0.52 + z), (0.025, 0.01, 0.04), seg=12)
arm('Arm_R', 'leaf', (0.13, 0.0, 0.58), (0.13, -0.1, 0.55), (-0.06, -0.24, 0.53), 0.03, 0.026, 'skin', 0.028)
taper('Arrow', 'wood', (-0.05, -0.245, 0.53), (-0.26, -0.33, 0.52), 0.006, 0.006, cap=False)
cone('Arrow_head', 'silver', (-0.275, -0.335, 0.52), 0.014, 0.0, 0.035, (0, R(-90), R(-22)))

human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='stern', ears=False)
pointed_ears('skin', c=(0, -0.01, 0.785), x=0.13, length=0.11, up=18)
curve('Mouth', 'red', [(-0.02, -0.124, 0.73), (0.02, -0.127, 0.735)], 0.005)
sphere('Hood', 'leaf', (0, 0.04, 0.82), (0.15, 0.14, 0.15))
cone('Hood_tip', 'leaf', (0, 0.15, 0.85), 0.06, 0.0, 0.14, (R(-65), 0, 0))
for i, x in enumerate((-0.07, -0.02, 0.04)):
    sphere(f'Fringe_{i}', 'hair', (x, -0.085, 0.87), (0.04, 0.03, 0.03), seg=16)

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Hood', 'Fringe_'), scale=1.15)
finish('GRV', skip=('Bow_string', 'Bow_tip', 'Bow_leaf_', 'Arrow', 'Quiver_fletch', 'Mouth', 'Tunic_leaf_', 'Cape_leaf_'))
