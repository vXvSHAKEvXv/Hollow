# Plaguebringer (Undead / Mystic, plague doctor, controller; ability Miasma). A plague doctor in a long teal
# coat and a wide black hat, a bone beak mask with glowing green lenses, swinging a censer of green miasma.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Plague')
materials({
    'coat':    '#2e7a63',
    'coat_dk': '#1f5546',
    'black':   '#2a2630',
    'bone':    ('#efe4c8', 0.3),
    'leather': ('#7a4a2a', 0.3),
    'purple':  '#7a4fd0',
    'brass':   ('#c9a24a', 0.9),
    'glow':    ('#9dff7a', 0.0, '#9dff7a', 2.6),
    'miasma':  ('#8fe35a', 0.0, '#8fe35a', 0.8),
    'pupil':   '#1c0f14',
}, 'PLG')

for s, sd in SIDES:
    sphere(f'Boot_{sd}', 'black', (0.065 * s, -0.04, 0.09), (0.05, 0.08, 0.035))
robe('coat', 'purple', top=0.62, bottom=0.14, r_bot=0.19, r_top=0.12, name='Coat')
cone('Coat_front', 'coat_dk', (0, -0.1, 0.37), 0.06, 0.035, 0.44, (R(-11), 0, 0), (1, 0.4, 1))
for i, z in enumerate((0.55, 0.48, 0.41)):
    sphere(f'Button_{i}', 'brass', (0, -0.142 + (0.55 - z) * 0.1, z), (0.012, 0.008, 0.012), seg=10)
torus('Belt', 'leather', (0, 0.0, 0.44), 0.14, 0.018, scale=(1, 0.88, 1))
for i in range(3):
    cyl(f'Vial_{i}', 'glow', (-0.12 + i * 0.03, -0.1, 0.41), 0.01, 0.04)
cone('Capelet', 'coat_dk', (0, 0.0, 0.6), 0.17, 0.09, 0.1)
arm('Arm_L', 'coat', (-0.13, 0.0, 0.58), (-0.19, -0.08, 0.5), (-0.19, -0.17, 0.53), 0.035, 0.032, 'black', 0.032)
curve('Censer_chain', 'brass', [(-0.19, -0.18, 0.52), (-0.2, -0.19, 0.44), (-0.21, -0.2, 0.37)], 0.004, kind='POLY')
sphere('Censer', 'brass', (-0.21, -0.2, 0.33), (0.05, 0.05, 0.045), seg=20)
sphere('Censer_glow', 'glow', (-0.21, -0.245, 0.335), (0.03, 0.012, 0.02), seg=16)
for i, (dx, dz, r) in enumerate(((-0.04, 0.08, 0.04), (0.03, 0.12, 0.035), (-0.06, 0.16, 0.03), (0.0, 0.05, 0.03))):
    sphere(f'Miasma_{i}', 'miasma', (-0.21 + dx, -0.2, 0.33 + dz), (r, r, r), seg=16)
arm('Arm_R', 'coat', (0.13, 0.0, 0.58), (0.18, -0.05, 0.47), (0.15, -0.13, 0.43), 0.035, 0.032, 'black', 0.032)
staff('Cane', 'black', (0.15, -0.14, 0.1), (0.15, -0.15, 0.55), r=0.01, top='bone', top_r=0.025)

sphere('Head', 'black', (0, -0.01, 0.78), (0.115, 0.11, 0.12))
cone('Beak', 'bone', (0, -0.2, 0.73), 0.065, 0.006, 0.2, (R(-100), 0, 0))
taper('Beak_strap', 'leather', (-0.11, -0.06, 0.77), (0.11, -0.06, 0.77), 0.012, 0.012, cap=False)
for s, sd in SIDES:
    cyl(f'Lens_{sd}_rim', 'brass', (0.045 * s, -0.1, 0.8), 0.032, 0.02, (R(90), 0, 0))
    sphere(f'Eye_{sd}_lens', 'glow', (0.045 * s, -0.112, 0.8), (0.025, 0.006, 0.025), seg=16)
cone('Hat_brim', 'black', (0, 0.0, 0.875), 0.21, 0.13, 0.025, (R(-8), 0, 0))
cyl('Hat', 'black', (0, 0.01, 0.94), 0.1, 0.12, (R(-8), 0, 0))
torus('Hat_band', 'purple', (0, 0.0, 0.9), 0.1, 0.014, (R(-8), 0, 0))

head_rig(('Head', 'Beak', 'Lens_', 'Eye_', 'Hat'), scale=1.12)
finish('PLG', skip=('Button_', 'Vial_', 'Censer_glow', 'Censer_chain', 'Miasma_', 'Eye_', 'Hat_band'))
