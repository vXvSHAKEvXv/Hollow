# Dawnguard Archer (Celestial / Ranger, human, controller; ability Sunshot). A young archer in white enamel
# and a royal-blue hood and cape, drawing on a golden sun bow, with sun-tipped arrows in her quiver.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Dawnarcher')
materials({
    'armor':   ('#e9edf5', 0.8),
    'blue':    '#3d5ad6',
    'cream':   '#f3ead6',
    'gold':    ('#f0b83c', 0.9),
    'sun':     ('#ffe08a', 0.0, '#ffe08a', 2.2),
    'leather': ('#7a4a2a', 0.3),
    'skin':    '#f4c49c',
    'hair':    '#8a4b26',
    'red':     '#e0443c',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#3f8fff', 0.8, '#9fd0ff', 0.6),
    'pupil':   '#1c0f14',
    'string':  '#fff4c2',
}, 'DWA')

legs('blue', 'cream', hip_x=0.07, hip_z=0.3, foot_z=0.095, toe='gold', r1=0.045, r2=0.04)
for s, sd in SIDES:
    torus(f'Boot_{sd}_cuff', 'gold', (0.074 * s, -0.005, 0.15), 0.045, 0.009)
cone('Tunic', 'cream', (0, 0.0, 0.35), 0.16, 0.12, 0.16)
torus('Tunic_hem', 'gold', (0, 0.0, 0.272), 0.158, 0.009)
sphere('Breastplate', 'armor', (0, 0.0, 0.52), (0.135, 0.11, 0.125))
sun_emblem('Chest_sun', (0, -0.11, 0.52), 0.024, 0.024)
torus('Belt', 'leather', (0, 0.0, 0.42), 0.13, 0.018, scale=(1, 0.86, 1))
box('Belt_buckle', 'gold', (0, -0.112, 0.42), (0.04, 0.016, 0.032), bevel=0.005)
taper('Strap', 'leather', (-0.11, -0.085, 0.62), (0.11, -0.1, 0.43), 0.013, 0.013, cap=False)
cone('Cape', 'blue', (0, 0.1, 0.42), 0.19, 0.12, 0.42, (R(8), 0, 0), (1, 0.42, 1))
torus('Cape_hem', 'gold', (0, 0.118, 0.21), 0.187, 0.008, (R(8), 0, 0), (1, 0.42, 1))
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'armor', (0.145 * s, 0.0, 0.6), (0.07, 0.065, 0.045), (0, R(15 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.148 * s, 0.0, 0.59), 0.062, 0.008, (0, R(15 * s), 0))
quiver('Quiver', 'leather', (0.1, 0.16, 0.76), 'sun', (0.05, 0.11, 0.42))
# arms: viewer's left holds the sun bow, right draws an arrow of light
arm('Arm_L', 'blue', (-0.15, 0.0, 0.58), (-0.2, -0.1, 0.52), (-0.21, -0.25, 0.5), 0.034, 0.03, 'skin', 0.032, joint='gold')
bow('Bow', 'gold', 'string', (-0.21, -0.27, 0.5), half=0.34, bend=0.1, turn=25, tip='sun')
sun_emblem('Bow_sun', (-0.21, -0.29, 0.5), 0.018, 0.016)
arm('Arm_R', 'blue', (0.15, 0.0, 0.58), (0.19, -0.04, 0.47), (0.16, -0.13, 0.4), 0.034, 0.03, 'skin', 0.032, joint='gold')
taper('Arrow_shaft', 'gold', (0.16, -0.14, 0.32), (0.16, -0.15, 0.6), 0.006, 0.006, cap=False)
cone('Arrow_head', 'sun', (0.16, -0.15, 0.63), 0.018, 0.0, 0.05)

# head: human face, blue hood thrown forward, chestnut fringe and a braid
human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='stern')
smile('red', (0, -0.128, 0.728), w=0.024, depth=0.009, r=0.006)
for i, x in enumerate((-0.07, -0.025, 0.025, 0.07)):
    sphere(f'Fringe_{i}', 'hair', (x, -0.085, 0.865 - abs(x) * 0.4), (0.04, 0.03, 0.03), seg=16)
sphere('Hood', 'blue', (0, 0.035, 0.81), (0.148, 0.14, 0.155))
cone('Hood_tip', 'blue', (0, 0.15, 0.86), 0.06, 0.0, 0.14, (R(-60), 0, 0))
curve('Braid', 'hair', [(0.1, -0.02, 0.73), (0.14, -0.04, 0.65), (0.15, -0.05, 0.57)], 0.022, [1.0, 0.8, 0.5])
sphere('Braid_tie', 'gold', (0.15, -0.05, 0.565), (0.016, 0.016, 0.016), seg=12)

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Fringe_', 'Hood', 'Braid'), scale=1.15)
finish('DWA', skip=('Chest_sun', 'Bow_sun', 'Belt_buckle', 'Bow_string', 'Bow_tip', 'Arrow_', 'Quiver_fletch', 'Braid_tie', 'Mouth'))
