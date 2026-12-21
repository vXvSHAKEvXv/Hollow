# Stormwing Roc (Beast / Ranger, giant bird, mage; ability Chain Lightning). A great storm bird standing with
# its wings half raised, slate-teal feathers with plum tips, a hooked gold beak, a jagged crest, and blue
# lightning crackling between its wingtips.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Roc')
materials({
    'feather': '#3a8a9a',
    'feather_dk': '#24606e',
    'plum':    '#5d3a9b',
    'cream':   '#f7e4bd',
    'beak':    ('#f0b83c', 0.7),
    'talon':   '#2a2630',
    'bolt':    ('#9fd4ff', 0.0, '#c8e8ff', 3.0),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#9fd4ff', 0.6, '#c8e8ff', 1.2),
    'pupil':   '#1c0f14',
}, 'ROC')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'beak', (0.07 * s, 0.0, 0.26), (0.075 * s, -0.02, 0.11), 0.022, 0.02)
    for i, a in enumerate((-30, 0, 30)):
        taper(f'Talon_{sd}_{i}', 'beak', (0.075 * s, -0.02, 0.1), (0.075 * s + 0.06 * math.sin(R(a)), -0.02 - 0.07 * math.cos(R(a)), 0.085), 0.016, 0.01)
        cone(f'Claw_{sd}_{i}', 'talon', (0.075 * s + 0.065 * math.sin(R(a)), -0.02 - 0.08 * math.cos(R(a)), 0.085), 0.01, 0.0, 0.025, (R(90), 0, R(a)))
    sphere(f'Thigh_{sd}', 'feather', (0.075 * s, 0.0, 0.3), (0.06, 0.07, 0.06))
sphere('Body', 'feather', (0, 0.02, 0.45), (0.17, 0.17, 0.2), (R(12), 0, 0))
sphere('Breast', 'cream', (0, -0.1, 0.48), (0.11, 0.07, 0.14))
for i, z in enumerate((0.4, 0.47, 0.54)):
    torus(f'Breast_bar_{i}', 'feather_dk', (0, -0.15, z), 0.06, 0.006, (R(90), 0, 0), (1, 1, 0.3))
for i, a in enumerate((-20, 0, 20)):
    sphere(f'Tail_{i}', 'plum' if i == 1 else 'feather_dk', (0.05 * math.sin(R(a)), 0.2, 0.32), (0.04, 0.14, 0.012), (R(-30), 0, R(a)), seg=16)
# wings half raised, long primaries, plum tips
for s, sd in SIDES:
    sphere(f'Wing_{sd}_arm', 'feather', (0.2 * s, 0.04, 0.58), (0.09, 0.07, 0.12), (0, R(-30 * s), 0))
wings('feather', tip_m='plum', root=(0, 0.05, 0.62), span=0.42, n=5, up=50, fan=16, back=0.25, width=0.045)
for s, sd in SIDES:
    curve(f'Bolt_{sd}', 'bolt', [(0.35 * s, 0.2, 0.95), (0.4 * s, 0.12, 0.85), (0.36 * s, 0.08, 0.8), (0.42 * s, 0.0, 0.7)], 0.01, kind='POLY')
# head
sphere('Head', 'feather', (0, -0.1, 0.76), (0.11, 0.11, 0.1))
sphere('Cheek', 'cream', (0, -0.15, 0.73), (0.085, 0.05, 0.06))
cone('Beak', 'beak', (0, -0.24, 0.74), 0.045, 0.0, 0.12, (R(-100), 0, 0), (1, 0.8, 1))
curve('Beak_hook', 'beak', [(0, -0.28, 0.75), (0, -0.31, 0.73), (0, -0.305, 0.705)], 0.014, [1, 0.8, 0.3])
eyes('iris', x=0.055, y=-0.18, z=0.79, w=0.024, h=0.026, toe_in=25)
brows('feather_dk', x_in=0.02, x_out=0.085, y=-0.19, z_in=0.808, z_out=0.83, r=0.013)
for i, (y, z, ln) in enumerate(((-0.08, 0.85, 0.13), (-0.03, 0.86, 0.15), (0.03, 0.84, 0.12))):
    cone(f'Crest_{i}', 'plum' if i == 1 else 'feather_dk', (0, y + 0.03, z + ln / 2), 0.025, 0.0, ln, (R(-35), 0, 0), (0.5, 1, 1))
cone('Crest_bolt', 'bolt', (0, -0.04, 0.95), 0.012, 0.0, 0.08, (R(-35), 0, 0))

head_rig(('Head', 'Cheek', 'Beak', 'Eye_', 'Brow_', 'Crest'), pivot=(0, -0.06, 0.62), scale=1.15, rot=(-10, 0, 20))
finish('ROC', skip=('Bolt_', 'Crest_bolt', 'Breast_bar_', 'Claw_', 'Eye_'))
