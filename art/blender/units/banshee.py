# Wailing Banshee (Undead / Assassin, ghost, assassin; ability Wail). A pale teal ghost-woman with long flowing
# white hair, a mouth open in a wail, a tattered purple gown fading into a ghost tail, and long clawed hands.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Banshee')
materials({
    'ghost':   ('#a8f0e0', 0.3, '#a8f0e0', 0.45),
    'ghost_dk':('#5ac8b0', 0.2, '#5ac8b0', 0.3),
    'hair':    ('#f4fbff', 0.3, '#e8fbff', 0.3),
    'gown':    '#7a4fd0',
    'gown_dk': '#4a2e8a',
    'glow':    ('#9dff7a', 0.0, '#9dff7a', 2.6),
    'silver':  ('#eef2e6', 0.9),
    'pupil':   '#1c0f14',
}, 'BAN')

curve('Tail', 'ghost', [(0, 0.0, 0.32), (0.0, 0.06, 0.22), (0.06, 0.14, 0.16), (0.13, 0.22, 0.18)], 0.075, [1.0, 0.75, 0.45, 0.1])
robe('gown', 'gown_dk', top=0.58, bottom=0.26, r_bot=0.18, r_top=0.1, rags=7, name='Gown')
sphere('Body', 'ghost', (0, 0.0, 0.53), (0.1, 0.085, 0.1))
torus('Necklace', 'silver', (0, -0.01, 0.6), 0.07, 0.008, (R(15), 0, 0))
sphere('Necklace_gem', 'glow', (0, -0.075, 0.585), (0.015, 0.01, 0.018), seg=12)
for s, sd in SIDES:
    arm(f'Arm_{sd}', 'ghost', (0.1 * s, 0.0, 0.57), (0.2 * s, -0.06, 0.63), (0.26 * s, -0.12, 0.72), 0.025, 0.02, 'ghost', 0.028)
    for i in range(3):
        cone(f'Claw_{sd}_{i}', 'ghost_dk', (0.27 * s + (i - 1) * 0.02, -0.14, 0.76), 0.007, 0.0, 0.06, (R(-30), R(20 * s), 0))
# head: flowing hair streaming up and back, wailing mouth
sphere('Head', 'ghost', (0, -0.01, 0.78), (0.11, 0.105, 0.12))
glow_eyes('glow', x=0.042, y=-0.105, z=0.8, w=0.022, h=0.026, socket='pupil')
brows('ghost_dk', x_in=0.015, x_out=0.07, y=-0.11, z_in=0.845, z_out=0.83, r=0.009)
sphere('Mouth', 'pupil', (0, -0.105, 0.73), (0.025, 0.01, 0.035), seg=16)
for i, (x, y) in enumerate(((-0.08, 0.04), (0.0, 0.08), (0.08, 0.04), (-0.05, 0.1), (0.05, 0.1))):
    curve(f'Hair_{i}', 'hair', [(x, y - 0.05, 0.86), (x * 1.4, y + 0.06, 0.92), (x * 1.8, y + 0.18, 0.88), (x * 2.2, y + 0.28, 0.8)], 0.035, [1, 0.9, 0.6, 0.15])
sphere('Hair_top', 'hair', (0, 0.01, 0.84), (0.115, 0.11, 0.08))

head_rig(('Head', 'Eye_', 'Brow_', 'Mouth', 'Hair'), scale=1.12)
finish('BAN', skip=('Necklace', 'Eye_', 'Mouth', 'Claw_'))
