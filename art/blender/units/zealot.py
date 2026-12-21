# Ashen Zealot (Infernal / Berserker, human, bruiser; ability Blood Rite). A wild-eyed fanatic with ash-pale
# skin, a crimson hooded mantle with a horned iron mask-helm, bare chained arms and a flaming axe.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Zealot')
materials({
    'ash':     '#d8d0d8',
    'crimson': '#c42a35',
    'char':    '#3a2034',
    'iron':    ('#5d6478', 0.8),
    'gold':    ('#f0b83c', 0.9),
    'ember':   ('#ff7a2f', 0.0, '#ff7a2f', 1.8),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 2.8),
    'wood':    ('#5a3a2a', 0.2),
    'blood':   '#8a1a22',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#e0443c', 0.6, '#ff5a4a', 0.9),
    'pupil':   '#1c0f14',
}, 'ZEL')

legs('char', 'char', hip_x=0.075, hip_z=0.3, foot_z=0.095, r1=0.05, r2=0.044)
cone('Kilt', 'crimson', (0, 0.0, 0.33), 0.18, 0.13, 0.16)
torus('Kilt_hem', 'gold', (0, 0.0, 0.255), 0.178, 0.01)
sphere('Body', 'ash', (0, 0.0, 0.52), (0.155, 0.125, 0.15))
for i, (x, z) in enumerate(((-0.06, 0.56), (0.05, 0.5), (0.0, 0.6))):
    taper(f'Ash_mark_{i}', 'blood', (x - 0.03, -0.125, z), (x + 0.03, -0.12, z - 0.04), 0.009, 0.006)
torus('Belt', 'char', (0, 0.0, 0.42), 0.14, 0.022, scale=(1, 0.86, 1))
cone('Mantle', 'crimson', (0, 0.02, 0.62), 0.2, 0.1, 0.14)
torus('Mantle_trim', 'gold', (0, 0.02, 0.556), 0.198, 0.01)
cone('Cape', 'crimson', (0, 0.1, 0.4), 0.18, 0.12, 0.42, (R(8), 0, 0), (1, 0.42, 1))
for i in range(4):
    torus(f'Chain_{i}', 'iron', (-0.14 + i * 0.03, -0.1, 0.62 - i * 0.025), 0.014, 0.005, (R(90), R(30), 0))
arm('Arm_L', 'ash', (-0.17, 0.0, 0.58), (-0.22, -0.07, 0.48), (-0.17, -0.16, 0.44), 0.045, 0.04, 'ash', 0.04)
torus('Cuff_L', 'iron', (-0.21, -0.1, 0.465), 0.042, 0.013, (R(60), 0, R(-30)))
arm('Arm_R', 'ash', (0.17, 0.0, 0.58), (0.25, -0.03, 0.5), (0.27, -0.06, 0.58), 0.045, 0.04, 'ash', 0.04)
torus('Cuff_R', 'iron', (0.25, -0.04, 0.53), 0.042, 0.013, (R(60), 0, R(30)))
axe('Axe', 'wood', 'iron', (0.28, -0.03, 0.3), (0.27, -0.07, 0.98), size=0.2, edge='flame', turn=20)
for i, (dx, dz) in enumerate(((0.1, 0.0), (0.14, 0.06), (0.08, 0.08))):
    cone(f'Axe_flame_{i}', 'ember', (0.27 + dx, -0.05, 0.84 + dz), 0.025, 0.0, 0.08)

human_head('ash', 'char', 'iris', c=(0, -0.01, 0.78), mood='stern')
curve('Mouth', 'blood', [(-0.035, -0.125, 0.725), (0, -0.135, 0.715), (0.035, -0.125, 0.725)], 0.008)
for s, sd in SIDES:
    taper(f'Paint_{sd}', 'blood', (0.045 * s, -0.115, 0.77), (0.05 * s, -0.112, 0.73), 0.008, 0.005)
sphere('Hood', 'crimson', (0, 0.03, 0.81), (0.145, 0.135, 0.15))
sphere('Helm', 'iron', (0, 0.0, 0.875), (0.12, 0.115, 0.06))
horns('char', c=(0, -0.01, 0.9), spread=0.09, length=0.13, out=45, tilt=-20, r=0.028, prefix='Helm_horn')

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Paint_', 'Hood', 'Helm'), scale=1.12)
finish('ZEL', skip=('Ash_mark_', 'Chain_', 'Axe_flame_', 'Axe_edge', 'Paint_', 'Mouth'))
