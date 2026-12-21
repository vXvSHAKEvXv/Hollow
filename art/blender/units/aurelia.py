# Aurelia, Dawn Queen (Celestial / Mystic, angel, support; legendary; ability Sunrise). An angel queen in a
# flowing white and gold gown, great white wings tipped in gold, a tall gold crown on golden hair, a sun scepter
# in one hand and a glowing sunrise held up in the other.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Aurelia')
materials({
    'gown':    '#f3ead6',
    'white':   ('#fffaf0', 0.6),
    'gold':    ('#f0b83c', 0.9),
    'dawn':    '#ff9f43',
    'royal':   '#3d5ad6',
    'sun':     ('#ffe08a', 0.0, '#ffe08a', 3.0),
    'feather': ('#f7f4ff', 0.3),
    'skin':    '#f2c8a8',
    'hair':    '#f3c85a',
    'iris':    ('#ff9f43', 0.7, '#ffd27a', 0.6),
    'pupil':   '#1c0f14',
    'red':     '#e0443c',
}, 'AUR')

robe('gown', 'gold', top=0.62, bottom=0.12, r_bot=0.24, r_top=0.12, name='Gown')
cone('Gown_front', 'dawn', (0, -0.12, 0.36), 0.08, 0.04, 0.46, (R(-13), 0, 0), (1, 0.4, 1))
sun_emblem('Gown_sun', (0, -0.165, 0.3), 0.024, 0.022)
torus('Sash', 'gold', (0, 0.0, 0.44), 0.14, 0.016, scale=(1, 0.88, 1))
sphere('Bodice', 'gown', (0, 0.0, 0.53), (0.12, 0.1, 0.11))
torus('Necklace', 'gold', (0, -0.02, 0.6), 0.07, 0.009, (R(15), 0, 0))
cone('Cape', 'royal', (0, 0.12, 0.4), 0.22, 0.12, 0.46, (R(8), 0, 0), (1, 0.42, 1))
torus('Cape_hem', 'gold', (0, 0.14, 0.18), 0.218, 0.009, (R(8), 0, 0), (1, 0.42, 1))
wings('feather', tip_m='gold', root=(0, 0.1, 0.6), span=0.44, n=5, up=48, fan=17, back=0.45, width=0.05)
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'gold', (0.13 * s, 0.0, 0.6), (0.065, 0.06, 0.04), (0, R(18 * s), 0))
arm('Arm_L', 'gown', (-0.13, 0.0, 0.58), (-0.19, -0.08, 0.52), (-0.2, -0.17, 0.55), 0.035, 0.04, 'skin', 0.028)
staff('Scepter', 'gold', (-0.2, -0.16, 0.32), (-0.2, -0.19, 0.88), r=0.012)
sun_emblem('Scepter_sun', (-0.2, -0.2, 0.93), 0.035, 0.035)
sphere('Scepter_gem', 'sun', (-0.2, -0.215, 0.93), (0.022, 0.012, 0.022), seg=16)
arm('Arm_R', 'gown', (0.13, 0.0, 0.58), (0.23, -0.03, 0.62), (0.28, -0.07, 0.72), 0.035, 0.04, 'skin', 0.028)
sphere('Sunrise', 'sun', (0.29, -0.08, 0.8), (0.055, 0.055, 0.055), seg=24)
for i, a in enumerate(range(0, 360, 45)):
    d = Vector((math.cos(R(a)), 0, math.sin(R(a))))
    cone(f'Sunrise_ray_{i}', 'sun', tuple(Vector((0.29, -0.08, 0.8)) + d * 0.085), 0.012, 0.0, 0.04, tuple(d.to_track_quat('Z', 'Y').to_euler()))

human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='kind')
smile('red', (0, -0.128, 0.728), w=0.024, depth=0.01, r=0.006)
for s, sd in SIDES:
    curve(f'Hair_{sd}', 'hair', [(0.1 * s, -0.03, 0.85), (0.135 * s, 0.0, 0.72), (0.13 * s, 0.03, 0.58), (0.11 * s, 0.05, 0.47)], 0.045, [1, 0.9, 0.7, 0.3])
sphere('Hair_top', 'hair', (0, 0.02, 0.845), (0.128, 0.118, 0.078))
cyl('Crown', 'gold', (0, 0.0, 0.905), 0.085, 0.05, (R(-8), 0, 0))
for i in range(7):
    a = R(-90 + i * 30)
    cone(f'Crown_spike_{i}', 'gold', (0.085 * math.sin(a), -0.085 * math.cos(a) + 0.005, 0.95), 0.016, 0.0, 0.09 if i == 3 else 0.06)
sphere('Crown_gem', 'sun', (0, -0.088, 0.91), (0.016, 0.01, 0.018), seg=12)

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Hair', 'Crown'), scale=1.12)
finish('AUR', skip=('Gown_sun', 'Necklace', 'Scepter_sun', 'Scepter_gem', 'Sunrise_ray_', 'Crown_gem', 'Mouth'))
