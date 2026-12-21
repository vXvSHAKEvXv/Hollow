# Shade Cutthroat (Undead / Assassin, wraith, assassin; ability Shadowstep). A hunched wraith in a tattered
# deep hood, nothing inside but two glowing eyes, trailing a ghostly tail and holding two curved daggers.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Shade')
materials({
    'cloak':   '#3d4d70',
    'cloak_dk':'#141020',
    'purple':  '#7a4fd0',
    'ghost':   ('#9de8d8', 0.2, '#9de8d8', 0.6),
    'glow':    ('#9dff7a', 0.0, '#9dff7a', 2.8),
    'blade':   ('#d6deee', 1.0),
    'grip':    '#3a2034',
    'pupil':   '#1c0f14',
}, 'SHD')

# ghostly tail where legs would be
curve('Tail', 'ghost', [(0, 0.0, 0.3), (0.02, 0.05, 0.2), (0.07, 0.12, 0.14), (0.12, 0.2, 0.13)], 0.08, [1.0, 0.75, 0.45, 0.1])
robe('cloak', 'purple', name='Cloak', top=0.6, bottom=0.24, r_bot=0.2, r_top=0.11, rags=6)
sphere('Chest_dark', 'cloak_dk', (0, -0.08, 0.5), (0.08, 0.05, 0.09))
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'cloak', (0.13 * s, 0.0, 0.58), (0.075, 0.075, 0.055))
    curve(f'Wisp_{sd}', 'ghost', [(0.15 * s, 0.05, 0.3), (0.22 * s, 0.1, 0.26), (0.27 * s, 0.14, 0.31)], 0.02, [1, 0.6, 0.1])
# arms holding daggers point-down, low and ready
arm('Arm_L', 'cloak', (-0.14, 0.0, 0.56), (-0.21, -0.08, 0.47), (-0.2, -0.17, 0.4), 0.035, 0.03, 'ghost', 0.028)
dagger('Dagger_L', 'blade', 'grip', (-0.2, -0.18, 0.4), direction=(-0.2, -0.6, -0.5), length=0.15)
arm('Arm_R', 'cloak', (0.14, 0.0, 0.56), (0.22, -0.06, 0.5), (0.22, -0.16, 0.45), 0.035, 0.03, 'ghost', 0.028)
dagger('Dagger_R', 'blade', 'grip', (0.22, -0.17, 0.45), direction=(0.3, -0.5, 0.6), length=0.15)

hood('cloak', 'cloak_dk', c=(0, -0.02, 0.76), r=0.155)
glow_eyes('glow', x=0.042, y=-0.15, z=0.77, w=0.026, h=0.016)
for s, sd in SIDES:
    sphere(f'Eye_{sd}_trail', 'glow', (0.065 * s, -0.145, 0.765), (0.03, 0.006, 0.006), (0, 0, R(-8 * s)), seg=10)

head_rig(('Hood', 'Eye_'), scale=1.12, rot=(-8, 0, 20))
finish('SHD', skip=('Eye_', 'Chest_dark', 'Dagger_'))
