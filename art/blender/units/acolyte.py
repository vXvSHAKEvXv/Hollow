# Acolyte of Dawn (Celestial / Mystic, human, support; ability Dawnlight). A young monk in a cream robe with
# a lavender sash and a gold sun pendant, cupping a glowing dawn light in one open hand.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Acolyte')
materials({
    'robe':    '#f3ead6',
    'lavender':'#8a7fd0',
    'dawn':    '#ff9f43',
    'gold':    ('#f0b83c', 0.9),
    'light':   ('#ffe9a0', 0.0, '#ffe9a0', 3.0),
    'rope':    '#c9a36a',
    'skin':    '#e8b48a',
    'hair':    '#5a3a26',
    'leather': ('#7a4a2a', 0.3),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#8a5a2a', 0.6),
    'pupil':   '#1c0f14',
    'red':     '#e0443c',
}, 'ACO')

for s, sd in SIDES:
    sphere(f'Sandal_{sd}', 'leather', (0.06 * s, -0.04, 0.09), (0.045, 0.075, 0.03))
robe('robe', 'dawn', top=0.62, bottom=0.15, r_bot=0.19, r_top=0.12)
cone('Robe_front', 'lavender', (0, -0.095, 0.36), 0.06, 0.035, 0.42, (R(-11), 0, 0), (1, 0.4, 1))
torus('Sash', 'rope', (0, 0.0, 0.43), 0.145, 0.016, scale=(1, 0.88, 1))
curve('Sash_tail', 'rope', [(0.06, -0.12, 0.43), (0.08, -0.15, 0.35), (0.07, -0.15, 0.28)], 0.011)
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'robe', (0.13 * s, 0.0, 0.6), (0.07, 0.07, 0.055))
taper('Pendant_cord', 'rope', (-0.05, -0.09, 0.64), (0, -0.125, 0.55), 0.005, 0.005, cap=False)
sun_emblem('Pendant', (0, -0.135, 0.535), 0.02, 0.018)
# arms in wide sleeves; viewer's left cups the light
arm('Arm_L', 'robe', (-0.14, 0.0, 0.58), (-0.19, -0.08, 0.5), (-0.17, -0.18, 0.52), 0.045, 0.05, 'skin', 0.03)
sphere('Light', 'light', (-0.17, -0.2, 0.585), (0.055, 0.055, 0.055), seg=24)
for i, a in enumerate(range(0, 360, 60)):
    d = Vector((math.cos(R(a)), 0, math.sin(R(a))))
    cone(f'Light_ray_{i}', 'light', tuple(Vector((-0.17, -0.2, 0.585)) + d * 0.085), 0.012, 0.0, 0.035, tuple(d.to_track_quat('Z', 'Y').to_euler()))
arm('Arm_R', 'robe', (0.14, 0.0, 0.58), (0.18, -0.05, 0.47), (0.13, -0.13, 0.44), 0.045, 0.05, 'skin', 0.03)

human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='kind')
smile('red', (0, -0.128, 0.728), w=0.026, depth=0.012, r=0.006)
sphere('Hair', 'hair', (0, 0.02, 0.84), (0.125, 0.115, 0.08))
for i, x in enumerate((-0.06, 0.0, 0.06)):
    sphere(f'Fringe_{i}', 'hair', (x, -0.09, 0.875), (0.035, 0.025, 0.022), seg=16)

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Hair', 'Fringe_'), scale=1.15)
finish('ACO', skip=('Pendant', 'Light_ray_', 'Mouth', 'Sash_tail'))
