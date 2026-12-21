# Thornspeaker (Sylvan / Arcanist, treant, controller; ability Bramble Snare). A slender sapling-mage whose
# bark body flares like a robe, under a pointed moss hood, holding a twisted thorn staff with a glowing seed.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Thornspeaker')
materials({
    'bark':    ('#8a5a3a', 0.1),
    'bark_dk': ('#5e3a24', 0.1),
    'moss':    '#2f9e57',
    'moss_dk': '#1f6e3c',
    'lime':    '#9be35a',
    'flower':  '#b34fd8',
    'thorn':   '#e8d27a',
    'glow':    ('#c6ff8a', 0.0, '#c6ff8a', 2.8),
    'pupil':   '#1c0f14',
}, 'THS')

for i, a in enumerate((-50, -15, 20, 55)):
    taper(f'Root_{i}', 'bark_dk', (0.04 * math.sin(R(a)), -0.04 * math.cos(R(a)), 0.16), (0.17 * math.sin(R(a)), -0.17 * math.cos(R(a)) + 0.03, 0.075), 0.035, 0.012)
cone('Trunk', 'bark', (0, 0.0, 0.37), 0.17, 0.1, 0.46)
torus('Trunk_moss', 'moss', (0, 0.0, 0.17), 0.165, 0.018)
for i, (x, z) in enumerate(((-0.07, 0.33), (0.05, 0.42), (0.1, 0.26))):
    curve(f'Groove_{i}', 'bark_dk', [(x, -0.14 + abs(z - 0.35) * 0.2, z - 0.07), (x + 0.01, -0.13, z), (x - 0.01, -0.12, z + 0.07)], 0.008)
curve('Vine_coil', 'moss', [(0.15, -0.05, 0.2), (0.05, -0.15, 0.28), (-0.12, -0.08, 0.36), (-0.08, 0.1, 0.44), (0.1, 0.06, 0.5)], 0.012)
for i, (x, y, z) in enumerate(((0.05, -0.15, 0.28), (-0.12, -0.08, 0.36))):
    cone(f'Vine_thorn_{i}', 'thorn', (x, y - 0.015, z), 0.008, 0.0, 0.03, (R(90), 0, 0))
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'moss', (0.11 * s, 0.0, 0.58), (0.07, 0.07, 0.05))
arm('Arm_L', 'bark', (-0.11, 0.0, 0.56), (-0.17, -0.08, 0.5), (-0.19, -0.17, 0.55), 0.03, 0.025, 'bark_dk', 0.03)
curve('Staff', 'bark_dk', [(-0.19, -0.15, 0.1), (-0.2, -0.18, 0.4), (-0.18, -0.19, 0.7), (-0.21, -0.2, 0.9), (-0.17, -0.2, 1.0)], 0.016)
for i, (z, s) in enumerate(((0.3, 1), (0.55, -1), (0.8, 1))):
    cone(f'Staff_thorn_{i}', 'thorn', (-0.19 + 0.02 * s, -0.19, z), 0.009, 0.0, 0.04, (0, R(70 * s), 0))
sphere('Seed', 'glow', (-0.17, -0.2, 1.04), (0.035, 0.035, 0.045), seg=24)
for i, a in enumerate((0, 120, 240)):
    sphere(f'Seed_leaf_{i}', 'lime', (-0.17 + 0.04 * math.cos(R(a)), -0.2 + 0.04 * math.sin(R(a)), 1.0), (0.03, 0.012, 0.018), (0, 0, R(a)), seg=12)
arm('Arm_R', 'bark', (0.11, 0.0, 0.56), (0.17, -0.05, 0.47), (0.17, -0.13, 0.44), 0.03, 0.025, 'bark_dk', 0.03)
curve('Snare', 'moss', [(0.17, -0.14, 0.44), (0.21, -0.18, 0.38), (0.16, -0.22, 0.33), (0.22, -0.24, 0.28)], 0.008)

sphere('Head', 'bark', (0, -0.02, 0.75), (0.11, 0.1, 0.115))
glow_eyes('glow', x=0.04, y=-0.115, z=0.76, w=0.022, h=0.026, socket='bark_dk')
brows('bark_dk', x_in=0.018, x_out=0.075, y=-0.12, z_in=0.8, z_out=0.81, r=0.012)
sphere('Nose', 'bark_dk', (0, -0.125, 0.73), (0.018, 0.024, 0.018), seg=12)
cone('Hood', 'moss', (0, 0.02, 0.88), 0.14, 0.0, 0.36, (R(-14), 0, 0))
sphere('Hood_back', 'moss', (0, 0.04, 0.78), (0.135, 0.12, 0.14))
for i, (x, z) in enumerate(((-0.08, 0.86), (0.07, 0.92), (0.0, 1.0))):
    sphere(f'Hood_flower_{i}', 'flower', (x, -0.03 + (z - 0.86) * 0.3, z), (0.022, 0.022, 0.022), seg=12)

head_rig(('Head', 'Eye_', 'Brow_', 'Nose', 'Hood'), scale=1.12)
finish('THS', skip=('Groove_', 'Vine_thorn_', 'Staff_thorn_', 'Seed_leaf_', 'Hood_flower_', 'Eye_', 'Snare'))
