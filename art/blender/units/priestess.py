# Pyre Priestess (Infernal / Mystic, human, support; ability Kindle the Faithful). A fire priestess in crimson
# and gold robes with a tall flame-shaped gold headdress, long black hair, holding a small burning brazier bowl
# up in one open hand.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Priestess')
materials({
    'robe':    '#c42a35',
    'robe_dk': '#7a1a24',
    'char':    '#3a2034',
    'gold':    ('#f0b83c', 0.9),
    'ember':   ('#ff7a2f', 0.0, '#ff7a2f', 2.0),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 3.0),
    'skin':    '#c08a6a',
    'hair':    '#1c1418',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ff9a3c', 0.6, '#ffb03a', 0.8),
    'pupil':   '#1c0f14',
    'red':     '#8a1a22',
}, 'PYR')

for s, sd in SIDES:
    sphere(f'Sandal_{sd}', 'gold', (0.06 * s, -0.05, 0.09), (0.042, 0.07, 0.025))
robe('robe', 'gold', top=0.62, bottom=0.14, r_bot=0.2, r_top=0.11)
cone('Robe_front', 'char', (0, -0.1, 0.37), 0.07, 0.035, 0.44, (R(-11), 0, 0), (1, 0.4, 1))
for i, z in enumerate((0.25, 0.35, 0.45)):
    cone(f'Robe_flame_{i}', 'ember', (0, -0.14 + (0.46 - z) * 0.09, z), 0.014, 0.0, 0.04, scale=(1, 0.4, 1))
torus('Sash', 'gold', (0, 0.0, 0.44), 0.135, 0.016, scale=(1, 0.88, 1))
cone('Mantle', 'robe_dk', (0, 0.0, 0.6), 0.17, 0.09, 0.1)
torus('Mantle_trim', 'gold', (0, 0.0, 0.552), 0.168, 0.01)
arm('Arm_L', 'robe', (-0.13, 0.0, 0.58), (-0.19, -0.08, 0.52), (-0.19, -0.17, 0.6), 0.038, 0.042, 'skin', 0.028)
cone('Brazier', 'gold', (-0.19, -0.17, 0.65), 0.035, 0.065, 0.05)
torus('Brazier_rim', 'gold', (-0.19, -0.17, 0.675), 0.065, 0.01)
for i, (dx, dz, r, hgt) in enumerate(((0.0, 0.07, 0.04, 0.13), (-0.03, 0.05, 0.03, 0.09), (0.03, 0.05, 0.03, 0.1))):
    cone(f'Pyre_{i}', 'flame' if i == 0 else 'ember', (-0.19 + dx, -0.17, 0.68 + dz), r, 0.0, hgt)
arm('Arm_R', 'robe', (0.13, 0.0, 0.58), (0.18, -0.05, 0.47), (0.14, -0.13, 0.43), 0.038, 0.042, 'skin', 0.028)
for i in range(2):
    torus(f'Bangle_{i}', 'gold', (0.16, -0.1 - i * 0.012, 0.445 - i * 0.012), 0.03, 0.006, (R(60), 0, R(30)))

human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='kind')
smile('red', (0, -0.128, 0.728), w=0.022, depth=0.008, r=0.005)
sphere('Bindi', 'ember', (0, -0.116, 0.835), (0.01, 0.005, 0.012), seg=8)
for s, sd in SIDES:
    curve(f'Hair_{sd}', 'hair', [(0.1 * s, -0.04, 0.84), (0.135 * s, -0.02, 0.72), (0.13 * s, 0.0, 0.58), (0.12 * s, 0.02, 0.5)], 0.04, [1, 0.9, 0.7, 0.4])
sphere('Hair_top', 'hair', (0, 0.02, 0.845), (0.125, 0.115, 0.075))
cone('Headdress', 'gold', (0, 0.0, 0.95), 0.1, 0.0, 0.2, (R(-6), 0, 0), (1, 0.45, 1))
cone('Headdress_flame', 'flame', (0, -0.03, 0.95), 0.045, 0.0, 0.12, (R(-6), 0, 0), (1, 0.4, 1))
torus('Circlet', 'gold', (0, 0.0, 0.85), 0.122, 0.011, (R(-8), 0, 0))

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Bindi', 'Hair', 'Headdress', 'Circlet'), scale=1.12)
finish('PYR', skip=('Robe_flame_', 'Pyre_', 'Bangle_', 'Bindi', 'Mouth', 'Headdress_flame'))
