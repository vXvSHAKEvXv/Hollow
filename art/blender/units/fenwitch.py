# Fen Witch (Sylvan / Mystic, elf, support; ability Bog Mend). A swamp witch with green-tinged skin, a wide
# drooping mossy hat with a toadstool, a purple shawl over a reed-green dress, holding up a glowing marsh lantern.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Fenwitch')
materials({
    'dress':   '#2f9e57',
    'moss':    '#6a8a2a',
    'lime':    '#9be35a',
    'purple':  '#b34fd8',
    'purple_dk':'#7a2fa0',
    'skin':    '#bfe0a0',
    'hair':    '#3a5a6a',
    'wood':    ('#5e3a24', 0.2),
    'glow':    ('#c6ff8a', 0.0, '#c6ff8a', 3.0),
    'cap':     '#e0443c',
    'silver':  ('#eef2e6', 0.9),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb03a', 0.6, '#ffd27a', 0.5),
    'pupil':   '#1c0f14',
}, 'FEN')

for s, sd in SIDES:
    sphere(f'Boot_{sd}', 'wood', (0.06 * s, -0.05, 0.09), (0.045, 0.072, 0.03))
robe('dress', 'moss', name='Dress', top=0.6, bottom=0.15, r_bot=0.2, r_top=0.11, rags=6)
cone('Shawl', 'purple', (0, 0.0, 0.57), 0.18, 0.09, 0.14)
torus('Shawl_trim', 'purple_dk', (0, 0.0, 0.503), 0.177, 0.012)
for i in range(3):
    sphere(f'Shawl_bead_{i}', 'silver', (-0.06 + i * 0.06, -0.17, 0.51), (0.012, 0.01, 0.012), seg=10)
sphere('Moss_hip', 'moss', (0.12, -0.1, 0.3), (0.05, 0.03, 0.04))
arm('Arm_L', 'dress', (-0.13, 0.0, 0.57), (-0.19, -0.08, 0.5), (-0.19, -0.17, 0.55), 0.035, 0.032, 'skin', 0.03)
staff('Lantern_pole', 'wood', (-0.19, -0.16, 0.13), (-0.2, -0.2, 0.86), r=0.012)
curve('Lantern_arm', 'wood', [(-0.2, -0.2, 0.86), (-0.25, -0.22, 0.9), (-0.29, -0.23, 0.86)], 0.009)
cyl('Lantern_cap', 'wood', (-0.29, -0.23, 0.835), 0.032, 0.02)
sphere('Lantern_glass', 'glow', (-0.29, -0.23, 0.78), (0.04, 0.04, 0.05), seg=24)
cyl('Lantern_base', 'wood', (-0.29, -0.23, 0.725), 0.032, 0.016)
arm('Arm_R', 'dress', (0.13, 0.0, 0.57), (0.18, -0.05, 0.47), (0.14, -0.13, 0.43), 0.035, 0.032, 'skin', 0.03)
curve('Vine', 'lime', [(0.14, -0.14, 0.43), (0.17, -0.16, 0.36), (0.14, -0.15, 0.3), (0.16, -0.16, 0.24)], 0.008)

human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='kind', ears=False)
pointed_ears('skin', c=(0, -0.01, 0.785), x=0.13, length=0.1, up=10)
smile('purple_dk', (0, -0.128, 0.728), w=0.03, depth=0.012, r=0.006)
for s, sd in SIDES:
    curve(f'Hair_{sd}', 'hair', [(0.1 * s, -0.05, 0.84), (0.14 * s, -0.03, 0.72), (0.13 * s, -0.02, 0.6)], 0.035, [1, 0.8, 0.4])
cone('Hat_brim', 'moss', (0, 0.0, 0.875), 0.24, 0.13, 0.03, (R(-8), 0, 0))
cone('Hat', 'moss', (0, 0.02, 0.98), 0.12, 0.02, 0.2, (R(-10), 0, 0))
curve('Hat_tip', 'moss', [(0, 0.04, 1.07), (0.04, 0.09, 1.11), (0.1, 0.1, 1.08)], 0.018, [1, 0.7, 0.3])
torus('Hat_band', 'purple', (0, 0.0, 0.9), 0.12, 0.014, (R(-8), 0, 0))
sphere('Toadstool_cap', 'cap', (0.1, -0.05, 0.92), (0.035, 0.035, 0.022), seg=16)
cyl('Toadstool_stem', 'white', (0.1, -0.05, 0.9), 0.012, 0.03)
for i, (dx, dy) in enumerate(((-0.015, 0.0), (0.012, -0.015))):
    sphere(f'Toadstool_dot_{i}', 'white', (0.1 + dx, -0.065 + dy, 0.937), (0.007, 0.007, 0.004), seg=8)

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Hair_', 'Hat', 'Toadstool'), scale=1.12)
finish('FEN', skip=('Shawl_bead_', 'Lantern_glass', 'Vine', 'Mouth', 'Toadstool_dot_', 'Hat_band'))
