# Hornbow Centaur (Beast / Ranger, centaur, marksman; ability Hit and Run). A chestnut horse body with a
# muscular rider's torso, ram horns curling from his head, a teal sash and a big horn bow.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Centaur')
materials({
    'coat':    '#a8602e',
    'coat_lt': '#e8873a',
    'mane':    '#5d3a2a',
    'skin':    '#d89a6a',
    'horn':    ('#f7e4bd', 0.4),
    'teal':    '#1aa391',
    'plum':    '#5d3a9b',
    'gold':    ('#f0b83c', 0.9),
    'leather': ('#7a4a2a', 0.3),
    'hoof':    '#2a2630',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#3f8f5f', 0.6),
    'pupil':   '#1c0f14',
    'string':  '#f7e4bd',
}, 'CNT')

quad('coat', 'coat_lt', 'hoof', length=0.25, height=0.32, width=0.14, leg_x=0.08, front_y=-0.1, back_y=0.22, leg_r=0.038, chest=False)
for s, sd in SIDES:
    torus(f'Fetlock_{sd}', 'mane', (0.082 * s, -0.135, 0.15), 0.04, 0.012)
curve('Tail', 'mane', [(0, 0.28, 0.36), (0.02, 0.38, 0.32), (0.05, 0.42, 0.22)], 0.04, [0.7, 1, 0.5])
sphere('Blanket', 'teal', (0, 0.08, 0.42), (0.145, 0.14, 0.05))
torus('Blanket_trim', 'gold', (0, 0.08, 0.41), 0.14, 0.009, scale=(1, 1.0, 1))
# rider torso rising from the front of the horse body
sphere('Waist', 'coat', (0, -0.12, 0.44), (0.12, 0.1, 0.1))
sphere('Torso', 'skin', (0, -0.13, 0.6), (0.135, 0.105, 0.13))
torus('Sash', 'teal', (0, -0.13, 0.52), 0.12, 0.018, scale=(1, 0.86, 1))
taper('Strap', 'leather', (-0.1, -0.21, 0.69), (0.1, -0.22, 0.5), 0.012, 0.012, cap=False)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'leather', (0.14 * s, -0.13, 0.69), (0.06, 0.06, 0.04), (0, R(15 * s), 0))
quiver('Quiver', 'leather', (0.1, 0.02, 0.84), 'plum', (0.05, -0.03, 0.52))
arm('Arm_L', 'skin', (-0.14, -0.13, 0.66), (-0.2, -0.22, 0.62), (-0.22, -0.35, 0.62), 0.035, 0.03, 'skin', 0.032)
bow('Bow', 'horn', 'string', (-0.22, -0.37, 0.62), half=0.3, bend=0.12, turn=25, tip='gold')
arm('Arm_R', 'skin', (0.14, -0.13, 0.66), (0.19, -0.18, 0.56), (0.17, -0.26, 0.52), 0.035, 0.03, 'skin', 0.032)

human_head('skin', 'mane', 'iris', c=(0, -0.14, 0.86), mood='stern')
smile('mane', (0, -0.258, 0.81), w=0.022, depth=0.008, r=0.005)
sphere('Hair', 'mane', (0, -0.11, 0.92), (0.125, 0.115, 0.07))
curve('Ponytail', 'mane', [(0, -0.05, 0.92), (0, 0.03, 0.88), (0.02, 0.07, 0.78)], 0.03, [1, 0.8, 0.4])
for s, sd in SIDES:
    curve(f'Horn_{sd}', 'horn', [(0.08 * s, -0.12, 0.93), (0.16 * s, -0.1, 0.96), (0.19 * s, -0.15, 0.9), (0.16 * s, -0.2, 0.86)], 0.025, [1, 0.85, 0.6, 0.3])

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Hair', 'Ponytail', 'Horn_'), pivot=(0, -0.14, 0.72), scale=1.12)
finish('CNT', skip=('Bow_string', 'Bow_tip', 'Quiver_fletch', 'Mouth', 'Fetlock_', 'Blanket_trim'))
