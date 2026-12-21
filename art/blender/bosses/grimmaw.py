# Grimmaw, the Pack Alpha (boss, act I; Beast / Berserker, wolf). A towering scarred black wolf on two legs,
# jaws open in a snarl, blood-red eyes, a horned skull helm, a bone-trophy necklace, a shaggy fur mantle with
# spiked iron pauldrons, and a huge jagged war axe.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Grimmaw')
materials({
    'fur':     '#3a3a48',
    'fur_lt':  '#6a6a7a',
    'cream':   '#d8ccb0',
    'bone':    ('#efe4c8', 0.3),
    'iron':    ('#5d6478', 0.8),
    'blade':   ('#c0c8d8', 1.0),
    'red':     '#c42a35',
    'blood':   '#8a1a22',
    'gold':    ('#f0b83c', 0.9),
    'wood':    ('#4a2e1e', 0.2),
    'maw':     '#3a0a14',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#ff3a2a', 0.6, '#ff3a2a', 2.2),
    'pupil':   '#1c0f14',
    'rune': ('#ff3a2a', 0.0, '#ff5a3a', 2.4),
    'breath': ('#e8eef8', 0.0, '#e8eef8', 0.5),
}, 'GRM')

for s, sd in SIDES:
    taper(f'Thigh_{sd}', 'fur', (0.1 * s, 0.03, 0.34), (0.13 * s, -0.05, 0.22), 0.07, 0.05)
    taper(f'Shin_{sd}', 'fur', (0.13 * s, -0.05, 0.22), (0.12 * s, 0.04, 0.12), 0.05, 0.035)
    sphere(f'Foot_{sd}', 'fur', (0.12 * s, -0.02, 0.09), (0.055, 0.1, 0.035))
    for k in range(3):
        cone(f'Toe_claw_{sd}_{k}', 'bone', (0.12 * s + (k - 1) * 0.025, -0.12, 0.085), 0.01, 0.0, 0.035, (R(90), 0, 0))
sphere('Body', 'fur', (0, 0.02, 0.52), (0.21, 0.17, 0.21), (R(15), 0, 0))
sphere('Chest', 'fur_lt', (0, -0.11, 0.56), (0.13, 0.06, 0.13))
for i, (x0, z0) in enumerate(((-0.08, 0.64), (0.02, 0.6))):
    taper(f'Scar_{i}', 'blood', (x0, -0.165, z0), (x0 + 0.09, -0.16, z0 - 0.1), 0.008, 0.006)
torus('Belt', 'iron', (0, 0.0, 0.37), 0.17, 0.024, scale=(1, 0.86, 1))
for i in range(7):
    a = R(i * 51)
    cone(f'Kilt_{i}', 'fur_lt', (0.16 * math.sin(a), -0.16 * math.cos(a), 0.3), 0.05, 0.0, 0.14, (R(180) + R(12) * math.cos(a), R(12) * math.sin(a), 0), (1, 0.5, 1))
curve('Tail', 'fur', [(0, 0.15, 0.36), (0.06, 0.28, 0.28), (0.15, 0.34, 0.32)], 0.05, [0.8, 1, 0.4])
# bone trophy necklace
for i in range(7):
    a = R(-60 + i * 20)
    cone(f'Trophy_{i}', 'bone', (0.13 * math.sin(a), -0.14 * math.cos(a) * 0.9, 0.66 - abs(i - 3) * 0.012), 0.013, 0.0, 0.05, (R(180), 0, 0))
torus('Necklace', 'blood', (0, -0.03, 0.69), 0.13, 0.008, (R(20), 0, 0))
# fur mantle and spiked pauldrons
cone('Mantle', 'fur_lt', (0, 0.03, 0.74), 0.28, 0.12, 0.13)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'iron', (0.26 * s, 0.0, 0.76), (0.11, 0.1, 0.065), (0, R(18 * s), 0))
    for k, (dx, dy) in enumerate(((0.0, 0.0), (0.04, -0.06), (-0.03, 0.06))):
        cone(f'Pauldron_{sd}_spike_{k}', 'bone', (0.28 * s + dx * s, dy, 0.82), 0.022, 0.0, 0.09, (0, R(35 * s), 0))
arm('Arm_L', 'fur', (-0.27, 0.0, 0.7), (-0.33, -0.08, 0.55), (-0.27, -0.2, 0.48), 0.07, 0.055, 'fur', 0.055)
for k in range(4):
    cone(f'Claw_L_{k}', 'bone', (-0.27 + (k - 1.5) * 0.024, -0.26, 0.46), 0.011, 0.0, 0.07, (R(110), 0, 0))
arm('Arm_R', 'fur', (0.27, 0.0, 0.7), (0.35, -0.03, 0.58), (0.37, -0.05, 0.66), 0.07, 0.055, 'fur', 0.055)
axe('Axe', 'wood', 'blade', (0.38, -0.02, 0.3), (0.37, -0.07, 1.14), size=0.28, edge='white', turn=20)
for k, z in enumerate((0.98, 1.06)):
    cone(f'Axe_spike_{k}', 'iron', (0.33, -0.065, z), 0.012, 0.0, 0.06, (0, R(-90), 0))
taper('Axe_wrap', 'red', (0.372, -0.055, 0.82), (0.371, -0.057, 0.88), 0.022, 0.022, cap=False)

# head: snarling wolf, skull helm
# ---- epic detail: bone chest plates, glowing blood runes, chained wrists, tufted mantle, a bloodied axe ----
for i, (z, w) in enumerate(((0.62, 0.11), (0.55, 0.1), (0.48, 0.085))):
    box(f'Plate_bone_{i}', 'bone', (0, -0.165 + (0.62 - z) * 0.06, z), (w * 2, 0.02, 0.04), (R(-10), 0, 0), bevel=0.012)
for i, (x, z) in enumerate(((-0.12, 0.5), (0.14, 0.46), (-0.06, 0.4))):
    box(f'Rune_{i}', 'rune', (x, -0.15, z), (0.03, 0.008, 0.012), (0, R(35 if i % 2 else -35), 0), bevel=0.002)
for i in range(10):
    a = R(i * 36)
    cone(f'Mantle_tuft_{i}', 'fur', (0.24 * math.sin(a), 0.03 - 0.22 * math.cos(a), 0.79), 0.04, 0.0, 0.1, (R(-35) * math.cos(a), R(35) * math.sin(a), 0), (1, 0.5, 1))
for k, (dx, dz) in enumerate(((-0.03, 0.0), (0.0, -0.04), (0.02, 0.05))):
    sphere(f'Blood_{k}', 'blood', (0.41 + dx, -0.12, 0.95 + dz), (0.018, 0.008, 0.014), seg=8)

HZ = 0.94
sphere('Head', 'fur', (0, -0.05, HZ), (0.13, 0.12, 0.12))
taper('Snout', 'fur', (0, -0.14, HZ - 0.02), (0, -0.27, HZ - 0.05), 0.07, 0.045)
sphere('Nose', 'pupil', (0, -0.31, HZ - 0.035), (0.028, 0.02, 0.022), seg=12)
sphere('Jaw', 'fur_lt', (0, -0.2, HZ - 0.12), (0.055, 0.075, 0.025), (R(-20), 0, 0))
sphere('Maw', 'maw', (0, -0.21, HZ - 0.09), (0.045, 0.06, 0.025), (R(-10), 0, 0))
for s, sd in SIDES:
    cone(f'Fang_top_{sd}', 'white', (0.03 * s, -0.25, HZ - 0.075), 0.011, 0.0, 0.045, (R(180), 0, 0))
    cone(f'Fang_bot_{sd}', 'white', (0.025 * s, -0.23, HZ - 0.125), 0.009, 0.0, 0.035)
    cone(f'Ear_{sd}', 'fur', (0.09 * s, -0.02, HZ + 0.1), 0.035, 0.0, 0.1, (R(-15), R(25 * s), 0), (1, 0.5, 1))
eyes('iris', x=0.052, y=-0.152, z=HZ + 0.025, w=0.03, h=0.02, toe_in=20)
for s, sd in SIDES:
    box(f'Brow_{sd}', 'fur_lt', (0.05 * s, -0.155, HZ + 0.045), (0.075, 0.03, 0.022), (0, R(30 * s), 0), bevel=0.008)
taper('Scar_face', 'blood', (0.07, -0.13, HZ + 0.09), (0.04, -0.17, HZ - 0.02), 0.007, 0.005)
sphere('Helm', 'bone', (0, 0.0, HZ + 0.1), (0.1, 0.09, 0.045))
for s, sd in SIDES:
    curve(f'Helm_horn_{sd}', 'bone', [(0.08 * s, 0.0, HZ + 0.12), (0.16 * s, 0.0, HZ + 0.15), (0.21 * s, -0.03, HZ + 0.22), (0.2 * s, -0.08, HZ + 0.27)], 0.028, [1, 0.8, 0.5, 0.1])

# ---- epic detail: a wider snarl with a second row of teeth, a torn ear, glowing helm sockets, frosty breath ----
for i in range(4):
    cone(f'Fang_row_{i}', 'white', (-0.033 + i * 0.022, -0.24, HZ - 0.08), 0.006, 0.0, 0.02, (R(180), 0, 0))
cone('Ear_torn', 'blood', (0.1, -0.035, HZ + 0.14), 0.012, 0.0, 0.03, (R(-15), R(25), 0))
for s, sd in SIDES:
    sphere(f'Helm_socket_{sd}', 'rune', (0.035 * s, -0.08, HZ + 0.11), (0.014, 0.008, 0.01), seg=8)
    taper(f'Head_paint_{sd}', 'rune', (0.03 * s, -0.17, HZ + 0.07), (0.07 * s, -0.15, HZ - 0.03), 0.006, 0.004)
for i, (x, y, z, r) in enumerate(((0.0, -0.36, HZ - 0.09, 0.03), (0.03, -0.4, HZ - 0.06, 0.022), (-0.02, -0.42, HZ - 0.03, 0.016))):
    sphere(f'Head_breath_{i}', 'breath', (x, y, z), (r, r, r), seg=10)

head_rig(('Head', 'Snout', 'Nose', 'Jaw', 'Maw', 'Fang_', 'Ear_', 'Eye_', 'Brow_', 'Scar_face', 'Helm'), pivot=(0, -0.04, 0.78), scale=1.12, rot=(-10, 0, 20))
finish('GRM', skip=('Scar_', 'Toe_claw_', 'Trophy_', 'Necklace', 'Fang_', 'Eye_', 'Axe_wrap', 'Axe_edge', 'Helm_socket_', 'Maw', 'Rune_', 'Shackle_', 'Chain_', 'Blood_', 'Fang_row_', 'Ear_torn', 'Helm_socket_', 'Head_paint_', 'Head_breath_'))
