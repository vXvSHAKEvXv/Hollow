# Mother Thornroot (boss, act I; Sylvan / Guardian, treant). A hunched, ancient tree-hag: a gnarled bark body
# bristling with thorns, long branch arms ending in thorn claws, a bark face with a gaping thorn-toothed maw and
# furious green eyes, a crown of twisted thorny branches, and little thornlings clinging to her shoulders.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Thornmother')
materials({
    'bark':    ('#5e3a2a', 0.1),
    'bark_dk': ('#3a2218', 0.1),
    'moss':    '#2f7a3c',
    'moss_dk': '#1a4a24',
    'thorn':   ('#e8d27a', 0.3),
    'poison':  '#b34fd8',
    'berry':   '#e0443c',
    'glow':    ('#b8ff5a', 0.0, '#c6ff8a', 3.2),
    'maw':     '#1a0a0e',
    'pupil':   '#1c0f14',
    'heart': ('#7dff3a', 0.0, '#b8ff5a', 3.4),
    'pod': ('#e8ff8a', 0.0, '#f4ff8a', 2.4),
    'skullb': ('#efe4c8', 0.3),
    'spore': ('#c6ff8a', 0.0, '#c6ff8a', 1.6),
}, 'THM')

# root legs splaying out
for i, a in enumerate((-60, -25, 15, 50, 85, -95)):
    taper(f'Root_{i}', 'bark_dk', (0.06 * math.sin(R(a)), -0.06 * math.cos(R(a)), 0.22), (0.24 * math.sin(R(a)), -0.24 * math.cos(R(a)) + 0.04, 0.075), 0.05, 0.014)
cone('Trunk', 'bark', (0, 0.02, 0.42), 0.24, 0.15, 0.46, (R(10), 0, 0))
for i, (x, z) in enumerate(((-0.14, 0.36), (0.04, 0.46), (0.15, 0.32), (-0.04, 0.28))):
    curve(f'Groove_{i}', 'bark_dk', [(x, -0.2, z - 0.1), (x + 0.02, -0.215, z), (x - 0.015, -0.2, z + 0.1)], 0.012)
for i, (x, z, a) in enumerate(((-0.16, 0.3, 40), (0.12, 0.42, -30), (0.18, 0.25, -50), (-0.1, 0.5, 30), (0.0, 0.2, 0))):
    cone(f'Thorn_body_{i}', 'thorn', (x, -0.19 - abs(x) * 0.1, z), 0.018, 0.0, 0.08, (R(90), R(a), 0))
curve('Vine_a', 'moss', [(0.22, 0.0, 0.2), (0.1, -0.22, 0.32), (-0.14, -0.18, 0.44), (-0.22, 0.05, 0.56)], 0.016)
sphere('Hump', 'bark', (0, 0.12, 0.66), (0.2, 0.16, 0.15))
for i, (x, y, z) in enumerate(((-0.12, 0.18, 0.76), (0.0, 0.22, 0.8), (0.13, 0.16, 0.75))):
    cone(f'Thorn_back_{i}', 'thorn', (x, y, z), 0.025, 0.0, 0.12, (R(-35), R(x * 120), 0))
# moss shawl with poison flowers and berries
cone('Shawl', 'moss', (0, 0.02, 0.63), 0.25, 0.13, 0.13, (R(10), 0, 0))
for i, (x, y) in enumerate(((-0.17, -0.1), (0.12, -0.14), (0.2, 0.02), (-0.2, 0.06))):
    sphere(f'Flower_{i}', 'poison', (x, y, 0.6), (0.025, 0.025, 0.02), seg=12)
for i, (x, y) in enumerate(((-0.06, -0.19), (0.05, -0.2))):
    sphere(f'Berry_{i}', 'berry', (x, y, 0.57), (0.018, 0.018, 0.018), seg=12)
# thornlings clinging to her shoulders
for s, sd in SIDES:
    sphere(f'Thornling_{sd}', 'bark_dk', (0.24 * s, 0.02, 0.73), (0.05, 0.05, 0.055), seg=16)
    for k, a in enumerate((-30, 0, 30)):
        cone(f'Thornling_{sd}_spike_{k}', 'moss', (0.24 * s + 0.02 * math.sin(R(a)), 0.02, 0.78), 0.012, 0.0, 0.05, (0, R(a), 0))
    sphere(f'Thornling_{sd}_eye', 'glow', (0.24 * s, -0.035, 0.735), (0.012, 0.006, 0.01), seg=8)
# long branch arms with thorn claws, reaching forward
for s, sd in SIDES:
    arm(f'Arm_{sd}', 'bark', (0.2 * s, 0.0, 0.66), (0.33 * s, -0.12, 0.55), (0.3 * s, -0.3, 0.46), 0.05, 0.035, 'bark_dk', 0.045)
    for k in range(4):
        a = R(-45 + k * 30)
        curve(f'Claw_{sd}_{k}', 'thorn', [(0.3 * s, -0.31, 0.46), (0.3 * s + 0.06 * math.sin(a), -0.38, 0.45 + 0.02 * k - 0.03), (0.3 * s + 0.08 * math.sin(a), -0.44, 0.41 + 0.02 * k - 0.03)], 0.011, [1, 0.7, 0.15])
    curve(f'Vine_arm_{sd}', 'moss', [(0.22 * s, -0.02, 0.64), (0.3 * s, -0.1, 0.57), (0.33 * s, -0.17, 0.52), (0.31 * s, -0.24, 0.48)], 0.01)

# head: craggy bark face, thorn-toothed maw, furious eyes, thorn crown
# ---- epic detail: a split trunk with a glowing heart caged in roots, hanging trophy skulls, spores ----
sphere('Heart_cavity', 'maw', (0, -0.17, 0.5), (0.085, 0.04, 0.11))
sphere('Heart_core', 'heart', (0, -0.19, 0.5), (0.04, 0.02, 0.05), seg=16)
for i, x in enumerate((-0.07, -0.025, 0.025, 0.07)):
    curve(f'Heart_root_{i}', 'bark_dk', [(x * 1.3, -0.17, 0.62), (x, -0.215, 0.5), (x * 1.3, -0.17, 0.38)], 0.013)
for i, (x, z) in enumerate(((-0.19, 0.4), (0.2, 0.34), (0.08, 0.26))):
    curve(f'Trophy_vine_{i}', 'moss_dk', [(x, -0.16, z + 0.16), (x * 1.05, -0.2, z + 0.06)], 0.006)
    sphere(f'Trophy_skull_{i}', 'skullb', (x * 1.05, -0.21, z), (0.032, 0.028, 0.034), seg=14)
    for k in (-1, 1):
        sphere(f'Trophy_eye_{i}_{k}', 'maw', (x * 1.05 + 0.011 * k, -0.236, z + 0.004), (0.008, 0.004, 0.009), seg=8)
for s, sd in SIDES:
    for k in range(3):
        cone(f'Arm_thorn_{sd}_{k}', 'thorn', (0.26 * s + 0.02 * k * s, -0.06 - 0.07 * k, 0.6 - 0.03 * k), 0.012, 0.0, 0.06, (R(-30), R(70 * s), 0))

HZ = 0.86
sphere('Head', 'bark', (0, -0.06, HZ), (0.15, 0.13, 0.15))
sphere('Maw', 'maw', (0, -0.175, HZ - 0.08), (0.075, 0.025, 0.04))
for i in range(5):
    cone(f'Tooth_top_{i}', 'thorn', (-0.05 + i * 0.025, -0.19, HZ - 0.055), 0.008, 0.0, 0.03, (R(180), 0, 0))
for i in range(4):
    cone(f'Tooth_bot_{i}', 'thorn', (-0.037 + i * 0.025, -0.19, HZ - 0.11), 0.008, 0.0, 0.026)
glow_eyes('glow', x=0.055, y=-0.175, z=HZ + 0.02, w=0.03, h=0.018, socket='maw')
for s, sd in SIDES:
    box(f'Brow_{sd}', 'bark_dk', (0.055 * s, -0.17, HZ + 0.06), (0.09, 0.035, 0.03), (0, R(28 * s), 0), bevel=0.01)
taper('Nose', 'bark_dk', (0, -0.16, HZ + 0.03), (0, -0.23, HZ - 0.02), 0.025, 0.008)
for i, (x, y, z, ln, a) in enumerate(((-0.1, 0.0, HZ + 0.12, 0.2, -30), (-0.04, -0.03, HZ + 0.14, 0.24, -10), (0.04, -0.02, HZ + 0.14, 0.22, 12), (0.1, 0.0, HZ + 0.12, 0.2, 32), (0.0, 0.06, HZ + 0.12, 0.18, 0))):
    d = Vector((math.sin(R(a)), 0.15, 1.0)).normalized()
    curve(f'Crown_{i}', 'bark_dk', [(x, y, z), tuple(Vector((x, y, z)) + d * ln * 0.5 + Vector((0.02, 0, 0))), tuple(Vector((x, y, z)) + d * ln)], 0.02, [1, 0.6, 0.15])
    cone(f'Crown_thorn_{i}', 'thorn', tuple(Vector((x, y, z)) + d * ln * 0.5), 0.01, 0.0, 0.04, (0, R(90), 0))
for i, (x, z) in enumerate(((-0.13, HZ - 0.04), (0.13, HZ - 0.06))):
    curve(f'Hair_moss_{i}', 'moss_dk', [(x, -0.04, z + 0.05), (x * 1.3, -0.02, z - 0.06), (x * 1.2, 0.0, z - 0.18)], 0.03, [1, 0.7, 0.2])

# ---- epic detail: a second pair of small eyes, glowing seed pods in the crown, dripping sap ----
for s, sd in SIDES:
    sphere(f'Eye_{sd}_2_socket', 'maw', (0.1 * s, -0.15, HZ + 0.075), (0.02, 0.012, 0.014), seg=10)
    sphere(f'Eye_{sd}_2_glow', 'glow', (0.1 * s, -0.16, HZ + 0.075), (0.012, 0.006, 0.008), seg=10)
    taper(f'Head_drip_{sd}', 'heart', (0.04 * s, -0.19, HZ - 0.1), (0.045 * s, -0.19, HZ - 0.16), 0.007, 0.003)
for i, (x, y, z) in enumerate(((-0.1, -0.02, HZ + 0.27), (0.06, -0.06, HZ + 0.33), (0.13, 0.0, HZ + 0.26))):
    sphere(f'Crown_pod_{i}', 'pod', (x, y, z), (0.022, 0.022, 0.03), seg=12)

head_rig(('Head', 'Maw', 'Tooth_', 'Eye_', 'Brow_', 'Nose', 'Crown_', 'Hair_moss_'), pivot=(0, -0.04, 0.72), scale=1.1, rot=(-6, 0, 20))
finish('THM', skip=('Groove_', 'Thorn_body_', 'Flower_', 'Berry_', 'Thornling_L_eye', 'Thornling_R_eye', 'Thornling_L_spike', 'Thornling_R_spike', 'Tooth_', 'Eye_', 'Crown_thorn_', 'Claw_', 'Heart_core', 'Heart_root_', 'Trophy_', 'Spore_', 'Arm_thorn_', 'Head_drip_', 'Crown_pod_'))
