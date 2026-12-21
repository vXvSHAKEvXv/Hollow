# Bramble Warden (Sylvan / Guardian, treant, tank; ability Rootwall). A stumpy young tree-guardian of bark
# and moss with a leafy crown, a round bark shield with a glowing leaf, root feet and green knot-hole eyes.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Bramble')
materials({
    'bark':    ('#8a5a3a', 0.1),
    'bark_dk': ('#5e3a24', 0.1),
    'moss':    '#2f9e57',
    'lime':    '#9be35a',
    'flower':  '#b34fd8',
    'glow':    ('#c6ff8a', 0.0, '#c6ff8a', 2.2),
    'silver':  ('#eef2e6', 0.9),
    'pupil':   '#1c0f14',
}, 'BRW')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'bark', (0.09 * s, 0.0, 0.3), (0.1 * s, -0.01, 0.12), 0.065, 0.06)
    for i, a in enumerate((-40, 0, 40)):
        taper(f'Root_{sd}_{i}', 'bark_dk', (0.1 * s, -0.01, 0.11), (0.1 * s + 0.08 * math.sin(R(a)), -0.01 - 0.08 * math.cos(R(a)), 0.075), 0.028, 0.012)
cone('Trunk', 'bark', (0, 0.0, 0.47), 0.19, 0.16, 0.36)
for i, (x, z) in enumerate(((-0.1, 0.4), (0.06, 0.5), (0.12, 0.36))):
    curve(f'Groove_{i}', 'bark_dk', [(x, -0.17, z - 0.08), (x + 0.01, -0.185, z), (x - 0.01, -0.175, z + 0.08)], 0.009)
sphere('Moss_belly', 'moss', (0, -0.13, 0.33), (0.13, 0.06, 0.06))
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'moss', (0.19 * s, 0.0, 0.62), (0.1, 0.1, 0.07), (0, R(16 * s), 0))
    sphere(f'Pauldron_{sd}_bark', 'bark_dk', (0.2 * s, 0.0, 0.6), (0.085, 0.085, 0.05), (0, R(16 * s), 0))
    for i, (dx, dz) in enumerate(((-0.03, 0.06), (0.04, 0.055))):
        sphere(f'Flower_{sd}_{i}', 'flower', (0.19 * s + dx, -0.05, 0.62 + dz), (0.018, 0.018, 0.018), seg=12)
arm('Arm_L', 'bark', (-0.2, 0.0, 0.56), (-0.24, -0.08, 0.46), (-0.2, -0.18, 0.44), 0.05, 0.045, 'bark_dk', 0.05)
arm('Arm_R', 'bark', (0.2, 0.0, 0.56), (0.25, -0.04, 0.44), (0.22, -0.12, 0.34), 0.05, 0.045, 'bark_dk', 0.055)
# round bark shield
sh = [cyl('Shield', 'bark_dk', (0, 0, 0), 0.17, 0.045, (R(90), 0, 0))]
sh.append(torus('Shield_rim', 'moss', (0, -0.024, 0), 0.165, 0.016, (R(90), 0, 0)))
sh.append(sphere('Shield_leaf', 'glow', (0, -0.03, 0), (0.05, 0.01, 0.09), (0, R(30), 0), seg=20))
sh.append(taper('Shield_vein', 'lime', (-0.03, -0.038, -0.05), (0.03, -0.038, 0.06), 0.005, 0.004, cap=False))
piv = bpy.data.objects.new('Shield_pivot', None); col.objects.link(piv)
for p in sh: p.parent = piv
piv.location = (-0.22, -0.27, 0.43); piv.rotation_euler = (R(-6), 0, R(25))

# head: a knotted bark face under a leafy crown with a twig crest
sphere('Head', 'bark', (0, -0.02, 0.78), (0.13, 0.12, 0.12))
glow_eyes('glow', x=0.045, y=-0.13, z=0.79, w=0.024, h=0.026, socket='bark_dk')
brows('bark_dk', x_in=0.02, x_out=0.085, y=-0.135, z_in=0.82, z_out=0.84, r=0.016)
sphere('Nose', 'bark_dk', (0, -0.14, 0.76), (0.022, 0.03, 0.022), seg=16)
curve('Mouth', 'bark_dk', [(-0.035, -0.126, 0.725), (0, -0.132, 0.72), (0.035, -0.126, 0.725)], 0.008)
for i, (x, y, z, r) in enumerate(((-0.08, 0.02, 0.88, 0.08), (0.07, 0.0, 0.89, 0.085), (0.0, 0.07, 0.92, 0.09), (0.0, -0.06, 0.9, 0.065), (0.11, 0.07, 0.85, 0.06), (-0.11, 0.07, 0.84, 0.06))):
    sphere(f'Crown_{i}', 'moss' if i % 2 else 'lime', (x, y, z), (r, r, r * 0.8), seg=20)
for i, a in enumerate((-20, 0, 20)):
    curve(f'Crest_{i}', 'bark_dk', [(0.03 * i - 0.03, 0.0, 0.95), (0.05 * math.sin(R(a)), -0.01, 1.03), (0.08 * math.sin(R(a)), 0.02, 1.08)], 0.012, [1, 0.7, 0.3])

head_rig(('Head', 'Eye_', 'Brow_', 'Nose', 'Mouth', 'Crown_', 'Crest_'), scale=1.12)
finish('BRW', skip=('Groove_', 'Flower_', 'Shield_leaf', 'Shield_vein', 'Eye_', 'Mouth'))
