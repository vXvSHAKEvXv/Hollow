# Cinder Reaver (Infernal / Berserker, demon, bruiser; ability Whirlwind). A hulking red demon with ember cracks
# down its bare arms, a horned char helm, a spiked kilt and a huge double-bladed axe glowing at the edges.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Reaver')
materials({
    'skin':    '#c42a35',
    'skin_lt': '#e0503a',
    'char':    ('#3a2034', 0.4),
    'ember':   ('#ff7a2f', 0.0, '#ff7a2f', 2.0),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 2.6),
    'gold':    ('#f0b83c', 0.9),
    'iron':    ('#5d6478', 0.8),
    'bone':    ('#efe4c8', 0.3),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ffb03a', 0.6, '#ffb03a', 1.0),
    'pupil':   '#1c0f14',
}, 'RVR')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'skin', (0.1 * s, 0.0, 0.3), (0.11 * s, -0.01, 0.13), 0.06, 0.05)
    sphere(f'Hoof_{sd}', 'char', (0.11 * s, -0.03, 0.095), (0.06, 0.08, 0.04))
for i in range(8):
    a = R(i * 45)
    cone(f'Kilt_{i}', 'char', (0.14 * math.sin(a), -0.14 * math.cos(a), 0.3), 0.05, 0.0, 0.14, (R(180) + R(15) * math.cos(a), R(15) * math.sin(a), 0), (1, 0.5, 1))
torus('Belt', 'gold', (0, 0.0, 0.37), 0.15, 0.024)
sphere('Body', 'skin', (0, 0.0, 0.54), (0.2, 0.15, 0.19))
sphere('Abs', 'skin_lt', (0, -0.1, 0.5), (0.11, 0.06, 0.11))
curve('Crack_chest', 'ember', [(-0.12, -0.12, 0.6), (-0.04, -0.15, 0.55), (0.05, -0.145, 0.6), (0.12, -0.11, 0.52)], 0.009)
taper('Strap', 'char', (-0.17, -0.1, 0.66), (0.15, -0.11, 0.4), 0.018, 0.018, cap=False)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'char', (0.22 * s, 0.0, 0.67), (0.1, 0.09, 0.06), (0, R(18 * s), 0))
    cone(f'Pauldron_{sd}_spike', 'bone', (0.26 * s, 0.0, 0.73), 0.025, 0.0, 0.08, (0, R(40 * s), 0))
arm('Arm_L', 'skin', (-0.23, 0.0, 0.62), (-0.28, -0.06, 0.5), (-0.22, -0.16, 0.44), 0.06, 0.05, 'skin', 0.055)
curve('Crack_arm_L', 'ember', [(-0.27, -0.06, 0.55), (-0.26, -0.1, 0.49), (-0.24, -0.13, 0.46)], 0.007)
arm('Arm_R', 'skin', (0.23, 0.0, 0.62), (0.31, -0.03, 0.54), (0.32, -0.05, 0.62), 0.06, 0.05, 'skin', 0.055)
curve('Crack_arm_R', 'ember', [(0.3, -0.07, 0.55), (0.315, -0.08, 0.6)], 0.007)
axe('Axe', 'char', 'iron', (0.33, -0.03, 0.3), (0.32, -0.07, 1.05), size=0.24, edge='flame', turn=20)

sphere('Head', 'skin', (0, -0.02, 0.83), (0.12, 0.11, 0.11))
taper('Jaw', 'skin_lt', (0, -0.08, 0.77), (0, -0.12, 0.76), 0.07, 0.06)
for s, sd in SIDES:
    cone(f'Tusk_{sd}', 'bone', (0.04 * s, -0.15, 0.77), 0.012, 0.0, 0.04)
eyes('iris', x=0.045, y=-0.11, z=0.84, w=0.026, h=0.024)
brows('char', x_in=0.018, x_out=0.08, y=-0.12, z_in=0.858, z_out=0.882, r=0.014)
sphere('Helm', 'char', (0, 0.01, 0.915), (0.11, 0.105, 0.05))
torus('Helm_rim', 'gold', (0, 0.01, 0.905), 0.105, 0.011)
horns('bone', c=(0, 0.0, 0.93), spread=0.11, length=0.16, out=55, tilt=-15, r=0.035, prefix='Helm_horn')

head_rig(('Head', 'Jaw', 'Tusk_', 'Eye_', 'Brow_', 'Helm'), pivot=(0, -0.02, 0.72), scale=1.1)
finish('RVR', skip=('Crack_', 'Axe_edge', 'Axe2_edge'))
