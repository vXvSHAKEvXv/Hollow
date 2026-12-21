# Flamecaller (Infernal / Ranger, demon, marksman; ability Burning Quiver). A lean crimson demon archer in a
# char hood with horns poking through, a black bow strung with fire, and a quiver of flaming arrows.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Flamecaller')
materials({
    'skin':    '#c42a35',
    'char':    '#3a2034',
    'char_lt': '#5a3a4a',
    'ember':   ('#ff7a2f', 0.0, '#ff7a2f', 2.0),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 2.8),
    'gold':    ('#f0b83c', 0.9),
    'leather': ('#5a3a2a', 0.3),
    'bone':    ('#efe4c8', 0.3),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb03a', 0.6, '#ffb03a', 1.0),
    'pupil':   '#1c0f14',
}, 'FLC')

legs('char_lt', 'char', hip_x=0.065, hip_z=0.3, foot_z=0.095, toe='gold', r1=0.042, r2=0.036)
cone('Tunic', 'char', (0, 0.0, 0.35), 0.15, 0.115, 0.16)
torus('Tunic_hem', 'ember', (0, 0.0, 0.272), 0.148, 0.009)
sphere('Chest', 'skin', (0, 0.0, 0.52), (0.125, 0.105, 0.125))
curve('Crack', 'ember', [(-0.06, -0.1, 0.56), (0.0, -0.115, 0.52), (0.06, -0.1, 0.55)], 0.007)
torus('Belt', 'leather', (0, 0.0, 0.42), 0.125, 0.017, scale=(1, 0.86, 1))
taper('Strap', 'leather', (-0.1, -0.085, 0.62), (0.1, -0.1, 0.43), 0.012, 0.012, cap=False)
cone('Cape', 'char', (0, 0.09, 0.43), 0.17, 0.1, 0.4, (R(8), 0, 0), (1, 0.42, 1))
curve('Tail', 'skin', [(0, 0.08, 0.3), (0.08, 0.18, 0.2), (0.16, 0.2, 0.26)], 0.013, [1, 0.7, 0.5])
cone('Tail_tip', 'char', (0.17, 0.2, 0.28), 0.03, 0.0, 0.05, (0, R(40), 0), (1, 0.35, 1))
quiver('Quiver', 'leather', (0.09, 0.15, 0.76), 'flame', (0.04, 0.1, 0.42))
arm('Arm_L', 'skin', (-0.13, 0.0, 0.58), (-0.19, -0.1, 0.53), (-0.21, -0.25, 0.52), 0.03, 0.026, 'char', 0.03)
bow('Bow', 'char', 'flame', (-0.21, -0.27, 0.52), half=0.33, bend=0.11, turn=25, tip='ember')
arm('Arm_R', 'skin', (0.13, 0.0, 0.58), (0.13, -0.1, 0.55), (-0.06, -0.24, 0.53), 0.03, 0.026, 'char', 0.03)
taper('Arrow', 'char', (-0.05, -0.245, 0.53), (-0.26, -0.33, 0.52), 0.006, 0.006, cap=False)
sphere('Arrow_fire', 'flame', (-0.275, -0.335, 0.52), (0.03, 0.025, 0.03), seg=16)
cone('Arrow_flame', 'ember', (-0.275, -0.335, 0.56), 0.02, 0.0, 0.06)

sphere('Head', 'skin', (0, -0.01, 0.78), (0.115, 0.11, 0.12))
eyes('iris', x=0.045, y=-0.1, z=0.79, w=0.03, h=0.03)
brows('char', x_in=0.018, x_out=0.08, y=-0.11, z_in=0.818, z_out=0.845, r=0.011)
curve('Mouth', 'char', [(-0.03, -0.11, 0.735), (0.0, -0.118, 0.73), (0.035, -0.108, 0.745)], 0.006)
cone('Fang', 'white', (0.018, -0.115, 0.725), 0.007, 0.0, 0.02, (R(180), 0, 0))
sphere('Hood', 'char', (0, 0.035, 0.81), (0.14, 0.13, 0.145))
cone('Hood_tip', 'char', (0, 0.14, 0.86), 0.055, 0.0, 0.13, (R(-62), 0, 0))
horns('bone', c=(0, -0.01, 0.9), spread=0.08, length=0.11, out=38, tilt=-25, r=0.025)

head_rig(('Head', 'Eye_', 'Brow_', 'Mouth', 'Fang', 'Hood', 'Horn_'), scale=1.15)
finish('FLC', skip=('Crack', 'Bow_string', 'Bow_tip', 'Arrow', 'Quiver_fletch', 'Mouth', 'Fang', 'Tunic_hem'))
