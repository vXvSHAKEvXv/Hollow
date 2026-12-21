# Sunblade Seraph (Celestial / Assassin, angel, assassin; ability Judgment). A sleek angelic assassin in white
# and gold armour, a deep royal-blue hood with glowing gold eyes inside, swept-back white wings and two curved
# sun-blades.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Seraph')
materials({
    'armor':   ('#e9edf5', 0.8),
    'blue':    '#3d5ad6',
    'blue_dk': '#1a2460',
    'gold':    ('#f0b83c', 0.9),
    'sun':     ('#ffe08a', 0.0, '#ffe08a', 2.6),
    'feather': ('#f7f4ff', 0.3),
    'leather': ('#7a4a2a', 0.3),
    'pupil':   '#1c0f14',
}, 'SRP')

legs('blue', 'armor', hip_x=0.065, hip_z=0.3, foot_z=0.095, toe='gold', r1=0.04, r2=0.034)
cone('Tunic', 'blue', (0, 0.0, 0.35), 0.15, 0.11, 0.16)
torus('Tunic_hem', 'gold', (0, 0.0, 0.272), 0.148, 0.009)
sphere('Breastplate', 'armor', (0, 0.0, 0.51), (0.125, 0.1, 0.12))
sun_emblem('Chest_sun', (0, -0.1, 0.51), 0.022, 0.022)
torus('Belt', 'leather', (0, 0.0, 0.42), 0.12, 0.016, scale=(1, 0.86, 1))
wings('feather', tip_m='gold', root=(0, 0.08, 0.56), span=0.36, n=4, up=30, fan=16, back=0.7, width=0.04)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'armor', (0.135 * s, 0.0, 0.59), (0.06, 0.055, 0.04), (0, R(18 * s), 0))
arm('Arm_L', 'blue', (-0.13, 0.0, 0.56), (-0.2, -0.07, 0.5), (-0.22, -0.16, 0.44), 0.03, 0.026, 'armor', 0.03, joint='gold')
dagger('Blade_L', 'sun', 'gold', (-0.22, -0.17, 0.44), direction=(-0.35, -0.6, -0.35), length=0.2)
arm('Arm_R', 'blue', (0.13, 0.0, 0.56), (0.2, -0.05, 0.53), (0.21, -0.14, 0.58), 0.03, 0.026, 'armor', 0.03, joint='gold')
dagger('Blade_R', 'sun', 'gold', (0.21, -0.15, 0.58), direction=(0.25, -0.45, 0.75), length=0.2)

sphere('Head', 'blue_dk', (0, -0.02, 0.76), (0.1, 0.095, 0.105))
hood('blue', 'blue_dk', c=(0, -0.02, 0.77), r=0.14)
glow_eyes('sun', x=0.04, y=-0.135, z=0.77, w=0.024, h=0.014)
cone('Hood_crest', 'gold', (0, -0.04, 0.9), 0.02, 0.0, 0.07, (R(-20), 0, 0), (0.5, 1, 1))

head_rig(('Head', 'Hood', 'Eye_'), scale=1.12)
finish('SRP', skip=('Chest_sun', 'Eye_', 'Blade_', 'Tunic_hem'))
