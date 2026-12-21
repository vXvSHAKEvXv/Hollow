# Hexweaver (Undead / Arcanist, skeleton, controller; ability Hex). A skeletal witch-mage in a tall crooked
# purple hat and teal robes, holding up a staff crowned with a glowing purple hex crystal.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Hexweaver')
materials({
    'bone':    ('#efe4c8', 0.3),
    'robe':    '#2e7a63',
    'robe_dk': '#1f5546',
    'purple':  '#7a4fd0',
    'purple_dk':'#4a2e8a',
    'hex':     ('#c58aff', 0.0, '#c58aff', 2.8),
    'glow':    ('#9dff7a', 0.0, '#9dff7a', 2.4),
    'wood':    ('#4a3a3a', 0.2),
    'gold':    ('#f0b83c', 0.9),
    'pupil':   '#1c0f14',
    'white':   ('#fffaf0', 0.6),
}, 'HEX')

for s, sd in SIDES:
    sphere(f'Foot_{sd}', 'bone', (0.06 * s, -0.05, 0.09), (0.04, 0.07, 0.025))
robe('robe', 'purple', top=0.62, bottom=0.15, r_bot=0.2, r_top=0.12, rags=5)
cone('Robe_front', 'robe_dk', (0, -0.1, 0.35), 0.065, 0.03, 0.44, (R(-11), 0, 0), (1, 0.4, 1))
torus('Sash', 'purple', (0, 0.0, 0.43), 0.145, 0.016, scale=(1, 0.88, 1))
for i in range(3):
    sphere(f'Charm_{i}', 'bone', (-0.06 + i * 0.06, -0.13, 0.4), (0.016, 0.01, 0.02), seg=12)
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'robe', (0.13 * s, 0.0, 0.6), (0.075, 0.075, 0.055))
    sphere(f'Pauldron_{sd}', 'bone', (0.14 * s, 0.0, 0.635), (0.05, 0.045, 0.028), (0, R(18 * s), 0))
# staff in the viewer's left hand, hex crystal on top
arm('Arm_L', 'bone', (-0.14, 0.0, 0.6), (-0.2, -0.08, 0.53), (-0.2, -0.17, 0.56), 0.022, 0.02, 'bone', 0.03, joint='bone')
staff('Staff', 'wood', (-0.2, -0.16, 0.12), (-0.2, -0.19, 0.95), r=0.013)
for i, a in enumerate((-30, 30, 150, 210)):
    curve(f'Staff_claw_{i}', 'bone', [(-0.2, -0.19, 0.93), (-0.2 + 0.04 * math.cos(R(a)), -0.19, 0.97), (-0.2 + 0.03 * math.cos(R(a)), -0.19, 1.02)], 0.007)
cone('Hex_crystal', 'hex', (-0.2, -0.19, 1.04), 0.04, 0.0, 0.09, scale=(1, 0.6, 1))
cone('Hex_crystal_b', 'hex', (-0.2, -0.19, 0.975), 0.04, 0.0, 0.05, (R(180), 0, 0), (1, 0.6, 1))
arm('Arm_R', 'bone', (0.14, 0.0, 0.6), (0.19, -0.06, 0.5), (0.17, -0.14, 0.46), 0.022, 0.02, 'bone', 0.03, joint='bone')
for i, (dx, dz) in enumerate(((-0.02, 0.06), (0.03, 0.09))):
    sphere(f'Hex_spark_{i}', 'hex', (0.17 + dx, -0.16, 0.46 + dz), (0.014, 0.014, 0.014), seg=10)

skull('bone', 'glow', c=(0, -0.04, 0.79))
brows('robe_dk', x_in=0.015, x_out=0.07, y=-0.115, z_in=0.818, z_out=0.836, r=0.01)
cone('Hat_brim', 'purple_dk', (0, 0.02, 0.875), 0.15, 0.11, 0.022, (R(-10), 0, 0))
curve('Hat', 'purple', [(0, 0.0, 0.86), (0, 0.02, 0.98), (0.02, 0.06, 1.08), (0.08, 0.1, 1.12)], 0.11, [1.0, 0.65, 0.35, 0.08])
torus('Hat_band', 'robe', (0, 0.0, 0.88), 0.105, 0.014, (R(-10), 0, 0))

head_rig(('Skull', 'Jaw', 'Tooth_', 'Eye_', 'Nose_hole', 'Brow_', 'Hat'), scale=1.12)
finish('HEX', skip=('Charm_', 'Hex_spark_', 'Tooth_', 'Eye_', 'Nose_hole', 'Hat_band', 'Staff_claw_'))
