# Elder Treant (Sylvan / Guardian, treant, tank; ability Strangling Vines). A huge, ancient tree giant with a
# gnarled trunk body, thick branch arms wrapped in vines, a mossy beard, a wide leafy crown and a great bark
# shield, glowing green eyes deep in the bark.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Treant')
materials({
    'bark':    ('#7a4e30', 0.1),
    'bark_dk': ('#4e3020', 0.1),
    'moss':    '#2f9e57',
    'moss_dk': '#1f6e3c',
    'lime':    '#9be35a',
    'flower':  '#b34fd8',
    'glow':    ('#c6ff8a', 0.0, '#c6ff8a', 2.4),
    'silver':  ('#eef2e6', 0.9),
    'pupil':   '#1c0f14',
}, 'TRE')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'bark', (0.11 * s, 0.0, 0.3), (0.13 * s, -0.01, 0.12), 0.08, 0.075)
    for i, a in enumerate((-45, 0, 45)):
        taper(f'Root_{sd}_{i}', 'bark_dk', (0.13 * s, -0.01, 0.11), (0.13 * s + 0.1 * math.sin(R(a)), -0.01 - 0.1 * math.cos(R(a)), 0.07), 0.035, 0.012)
cone('Trunk', 'bark', (0, 0.0, 0.5), 0.23, 0.2, 0.44)
for i, (x, z) in enumerate(((-0.13, 0.45), (0.05, 0.55), (0.15, 0.4), (-0.03, 0.38))):
    curve(f'Groove_{i}', 'bark_dk', [(x, -0.2, z - 0.09), (x + 0.015, -0.215, z), (x - 0.01, -0.205, z + 0.09)], 0.01)
curve('Vine_a', 'moss', [(0.2, -0.08, 0.3), (0.05, -0.22, 0.42), (-0.15, -0.16, 0.52), (-0.2, 0.05, 0.6)], 0.014)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'moss', (0.24 * s, 0.0, 0.7), (0.13, 0.12, 0.08), (0, R(16 * s), 0))
    sphere(f'Pauldron_{sd}_bark', 'bark_dk', (0.25 * s, 0.0, 0.68), (0.11, 0.1, 0.06), (0, R(16 * s), 0))
    for i, (dx, dz) in enumerate(((-0.04, 0.07), (0.05, 0.065), (0.0, 0.08))):
        sphere(f'Flower_{sd}_{i}', 'flower', (0.24 * s + dx, -0.06, 0.7 + dz), (0.02, 0.02, 0.02), seg=12)
arm('Arm_L', 'bark', (-0.26, 0.0, 0.64), (-0.31, -0.08, 0.5), (-0.25, -0.2, 0.45), 0.065, 0.055, 'bark_dk', 0.06)
arm('Arm_R', 'bark', (0.26, 0.0, 0.64), (0.32, -0.04, 0.5), (0.29, -0.12, 0.36), 0.065, 0.055, 'bark_dk', 0.065)
curve('Vine_arm', 'moss', [(0.3, -0.06, 0.55), (0.34, -0.1, 0.48), (0.3, -0.14, 0.42), (0.34, -0.16, 0.36), (0.3, -0.2, 0.28), (0.33, -0.24, 0.2)], 0.012)
for i, (y, z) in enumerate(((-0.1, 0.48), (-0.16, 0.36), (-0.24, 0.2))):
    sphere(f'Vine_leaf_{i}', 'lime', (0.32, y - 0.02, z), (0.025, 0.012, 0.035), seg=12)
sh = [cyl('Shield', 'bark_dk', (0, 0, 0), 0.2, 0.05, (R(90), 0, 0))]
sh.append(torus('Shield_rim', 'moss', (0, -0.027, 0), 0.195, 0.02, (R(90), 0, 0)))
for i in range(3):
    a = R(90 + i * 120)
    sh.append(sphere(f'Shield_leaf_{i}', 'glow', (0.06 * math.cos(a), -0.035, 0.06 * math.sin(a)), (0.03, 0.01, 0.065), (0, -a + R(90), 0), seg=16))
sh.append(sphere('Shield_knot', 'silver', (0, -0.038, 0), (0.025, 0.01, 0.025), seg=12))
piv = bpy.data.objects.new('Shield_pivot', None); col.objects.link(piv)
for p in sh: p.parent = piv
piv.location = (-0.27, -0.31, 0.45); piv.rotation_euler = (R(-6), 0, R(25))

sphere('Head', 'bark', (0, -0.03, 0.86), (0.14, 0.13, 0.13))
glow_eyes('glow', x=0.05, y=-0.15, z=0.87, w=0.025, h=0.028, socket='bark_dk')
brows('bark_dk', x_in=0.02, x_out=0.095, y=-0.155, z_in=0.905, z_out=0.925, r=0.02)
sphere('Nose', 'bark_dk', (0, -0.16, 0.84), (0.024, 0.032, 0.026), seg=16)
for i, (x, z, ln) in enumerate(((-0.05, 0.8, 0.14), (0.0, 0.79, 0.18), (0.05, 0.8, 0.14))):
    curve(f'Beard_{i}', 'moss', [(x, -0.14, z), (x * 1.2, -0.16, z - ln * 0.5), (x * 1.4, -0.15, z - ln)], 0.025, [1, 0.8, 0.3])
for i, (x, y, z, r) in enumerate(((-0.12, 0.02, 0.98, 0.1), (0.1, 0.0, 0.99, 0.105), (0.0, 0.08, 1.03, 0.11), (0.0, -0.07, 1.0, 0.08), (0.16, 0.08, 0.94, 0.08), (-0.16, 0.08, 0.93, 0.08), (0.0, 0.0, 1.08, 0.08))):
    sphere(f'Crown_{i}', 'moss' if i % 2 else 'lime', (x, y, z), (r, r, r * 0.8), seg=20)
for s, sd in SIDES:
    curve(f'Branch_{sd}', 'bark_dk', [(0.1 * s, 0.0, 0.93), (0.18 * s, -0.01, 1.0), (0.24 * s, 0.02, 1.06)], 0.014, [1, 0.7, 0.3])

head_rig(('Head', 'Eye_', 'Brow_', 'Nose', 'Beard_', 'Crown_', 'Branch_'), pivot=(0, -0.02, 0.74), scale=1.08)
finish('TRE', skip=('Groove_', 'Flower_', 'Vine_leaf_', 'Shield_leaf_', 'Shield_knot', 'Eye_'))
