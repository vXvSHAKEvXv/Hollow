# Lantern Warden (Celestial / Guardian, human, tank; ability Beacon of Wardship). A heavy armoured warden with a
# crested open helm, a tall blue tower shield with a sun, and a glowing lantern raised on a short pole.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Lantern')
materials({
    'armor':   ('#e9edf5', 0.8),
    'steel':   ('#a9b3c8', 0.9),
    'blue':    '#3d5ad6',
    'gold':    ('#f0b83c', 0.9),
    'light':   ('#ffe9a0', 0.0, '#ffe9a0', 3.2),
    'red':     '#e0443c',
    'skin':    '#c98a62',
    'hair':    '#2a1e1a',
    'leather': ('#7a4a2a', 0.3),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#5a3a1a', 0.6),
    'pupil':   '#1c0f14',
}, 'LNW')

for s, sd in SIDES:
    sphere(f'Sabaton_{sd}', 'steel', (0.09 * s, -0.03, 0.1), (0.07, 0.105, 0.05))
    sphere(f'Sabaton_{sd}_toe', 'gold', (0.09 * s, -0.115, 0.1), (0.04, 0.03, 0.033))
    taper(f'Greave_{sd}', 'armor', (0.088 * s, 0.0, 0.15), (0.08 * s, 0.0, 0.31), 0.055, 0.065)
cone('Skirt', 'blue', (0, 0, 0.34), 0.2, 0.15, 0.16)
torus('Skirt_hem', 'gold', (0, 0, 0.265), 0.198, 0.012)
sphere('Breastplate', 'armor', (0, 0, 0.53), (0.175, 0.14, 0.155))
sun_emblem('Chest_sun', (0, -0.15, 0.53), 0.028, 0.028)
torus('Belt', 'leather', (0, 0, 0.42), 0.16, 0.022, scale=(1, 0.86, 1))
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'armor', (0.21 * s, 0.0, 0.61), (0.12, 0.11, 0.08), (0, R(15 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.215 * s, 0.0, 0.584), 0.105, 0.012, (0, R(15 * s), 0), (1, 0.95, 1))
# tower shield on the viewer's left
arm('Arm_L', 'armor', (-0.2, 0.0, 0.57), (-0.24, -0.07, 0.46), (-0.18, -0.17, 0.45), 0.05, 0.045, 'steel', 0.05, joint='gold')
sh = [box('Shield', 'blue', (0, 0, 0), (0.3, 0.035, 0.5), bevel=0.02)]
sh.append(curve('Shield_rim', 'gold', [(-0.15, -0.02, 0.25), (0.15, -0.02, 0.25), (0.15, -0.02, -0.25), (-0.15, -0.02, -0.25), (-0.15, -0.02, 0.25)], 0.016, kind='POLY'))
sh += sun_emblem('Shield_sun', (0, -0.025, 0.05), 0.045, 0.045)
piv = bpy.data.objects.new('Shield_pivot', None); col.objects.link(piv)
for p in sh: p.parent = piv
piv.location = (-0.2, -0.27, 0.4); piv.rotation_euler = (R(-6), 0, R(25))
# lantern raised on a pole in the other hand
arm('Arm_R', 'armor', (0.2, 0.0, 0.57), (0.26, -0.05, 0.5), (0.24, -0.12, 0.58), 0.05, 0.045, 'steel', 0.05, joint='gold')
staff('Pole', 'gold', (0.24, -0.11, 0.42), (0.24, -0.14, 0.92), r=0.012)
curve('Lantern_hook', 'gold', [(0.24, -0.14, 0.92), (0.28, -0.15, 0.95), (0.3, -0.16, 0.91)], 0.007)
cyl('Lantern_cap', 'gold', (0.3, -0.16, 0.89), 0.035, 0.02)
sphere('Lantern_glass', 'light', (0.3, -0.16, 0.835), (0.04, 0.04, 0.05), seg=24)
cyl('Lantern_base', 'gold', (0.3, -0.16, 0.78), 0.035, 0.018)

human_head('skin', 'hair', 'iris', c=(0, -0.01, 0.78), mood='stern')
sphere('Beard', 'hair', (0, -0.09, 0.705), (0.07, 0.05, 0.045))
sphere('Helm', 'armor', (0, 0.012, 0.835), (0.142, 0.137, 0.105))
for s, sd in SIDES:
    sphere(f'Cheekguard_{sd}', 'armor', (0.122 * s, -0.03, 0.765), (0.028, 0.07, 0.075))
torus('Helm_band', 'gold', (0, 0.0, 0.843), 0.134, 0.014, (R(-8), 0, 0), (1, 1.03, 1))
curve('Helm_plume', 'blue', [(0, -0.07, 0.93), (0, 0.01, 1.0), (0, 0.11, 1.0), (0, 0.2, 0.93), (0, 0.25, 0.84)], 0.04, [0.5, 1.0, 1.1, 0.9, 0.4])

head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Nose', 'Beard', 'Helm', 'Cheekguard_'), scale=1.12)
finish('LNW', skip=('Chest_sun', 'Shield_sun', 'Shield_rim', 'Lantern_glass'))
