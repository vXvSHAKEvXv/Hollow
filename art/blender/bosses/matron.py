# The Pale Matron (boss, act II; Undead / Mystic, ghost). A tall, gaunt ghost-woman in a long tattered veil and
# gown that fades into a ghost tail, a hollow skull-like face with glowing eyes and a wailing mouth, long clawed
# fingers, iron chains, a soul-lantern of green flame, and two little ghost children clinging to her skirts.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Matron')
materials({
    'ghost':   ('#b8f0e8', 0.3, '#b8f0e8', 0.5),
    'ghost_dk':('#6ac8b8', 0.2, '#6ac8b8', 0.3),
    'gown':    '#3d4d70',
    'gown_dk': '#22283e',
    'veil':    ('#d8d4f0', 0.2, '#d8d4f0', 0.25),
    'purple':  '#7a4fd0',
    'iron':    ('#5d6478', 0.8),
    'soul':    ('#9dff7a', 0.0, '#9dff7a', 3.0),
    'hollow':  '#0e0a14',
    'pupil':   '#1c0f14',
    'wisp': ('#c8ffe0', 0.0, '#c8ffe0', 1.4),
    'tear': ('#9dff7a', 0.0, '#9dff7a', 2.0),
}, 'MTR')

curve('Tail', 'ghost', [(0, 0.02, 0.3), (0.0, 0.08, 0.2), (0.07, 0.16, 0.14), (0.16, 0.26, 0.16)], 0.09, [1.0, 0.75, 0.45, 0.1])
robe('gown', 'purple', top=0.66, bottom=0.24, r_bot=0.22, r_top=0.11, rags=8, name='Gown')
cone('Gown_front', 'gown_dk', (0, -0.1, 0.45), 0.07, 0.03, 0.4, (R(-14), 0, 0), (1, 0.4, 1))
sphere('Bodice', 'gown', (0, 0.0, 0.66), (0.11, 0.09, 0.11))
for i, z in enumerate((0.62, 0.67)):
    torus(f'Rib_{i}', 'ghost_dk', (0, -0.08, z), 0.045, 0.007, (R(90), 0, 0), (1, 1, 0.35))
# chains wrapped around her
for i in range(9):
    t = i / 8
    torus(f'Chain_{i}', 'iron', (0.2 * math.cos(R(200 + t * 200)) * 0.9, -0.2 * math.sin(R(200 + t * 200)) * 0.75, 0.5 - t * 0.14), 0.02, 0.006, (R(90), 0, R(i * 50)))
# little ghost children at her skirts
for s, sd in SIDES:
    cx = 0.2 * s
    sphere(f'Child_{sd}', 'ghost', (cx, -0.14, 0.3), (0.05, 0.045, 0.055), seg=16)
    curve(f'Child_{sd}_tail', 'ghost', [(cx, -0.13, 0.26), (cx + 0.02 * s, -0.1, 0.2), (cx + 0.05 * s, -0.06, 0.18)], 0.03, [1, 0.6, 0.1])
    for k in (-1, 1):
        sphere(f'Child_{sd}_eye_{k}', 'hollow', (cx + 0.016 * k, -0.185, 0.31), (0.011, 0.006, 0.014), seg=8)
    sphere(f'Child_{sd}_mouth', 'hollow', (cx, -0.185, 0.285), (0.008, 0.005, 0.01), seg=8)
# long arms with claws; the lantern hangs from the viewer's left hand
arm('Arm_L', 'ghost', (-0.11, 0.0, 0.72), (-0.22, -0.06, 0.64), (-0.27, -0.16, 0.66), 0.024, 0.02, 'ghost', 0.026)
for k in range(4):
    cone(f'Claw_L_{k}', 'ghost_dk', (-0.27 + (k - 1.5) * 0.016, -0.19, 0.64), 0.006, 0.0, 0.07, (R(150), 0, 0))
curve('Lantern_chain', 'iron', [(-0.27, -0.17, 0.64), (-0.275, -0.18, 0.56)], 0.005, kind='POLY')
cyl('Lantern_cap', 'iron', (-0.275, -0.18, 0.545), 0.03, 0.02)
sphere('Lantern', 'soul', (-0.275, -0.18, 0.49), (0.04, 0.04, 0.05), seg=24)
cyl('Lantern_base', 'iron', (-0.275, -0.18, 0.435), 0.03, 0.016)
arm('Arm_R', 'ghost', (0.11, 0.0, 0.72), (0.22, -0.06, 0.78), (0.27, -0.13, 0.88), 0.024, 0.02, 'ghost', 0.026)
for k in range(4):
    cone(f'Claw_R_{k}', 'ghost_dk', (0.27 + (k - 1.5) * 0.016, -0.15, 0.93), 0.006, 0.0, 0.08, (R(-20), 0, 0))

# head: gaunt hollow face under a long veil
# ---- epic detail: a second pair of reaching arms, shackled chains, a third ghost child, souls swirling ----
for s, sd in SIDES:
    arm(f'Arm2_{sd}', 'ghost', (0.1 * s, 0.0, 0.6), (0.2 * s, -0.12, 0.52), (0.22 * s, -0.24, 0.5), 0.02, 0.016, 'ghost', 0.022)
    for k in range(4):
        cone(f'Claw2_{sd}_{k}', 'ghost_dk', (0.22 * s + (k - 1.5) * 0.014, -0.27, 0.49), 0.005, 0.0, 0.06, (R(100), 0, 0))
sphere('Child_C', 'ghost', (0.02, -0.22, 0.24), (0.045, 0.04, 0.05), seg=16)
for k in (-1, 1):
    sphere(f'Child_C_eye_{k}', 'hollow', (0.02 + 0.014 * k, -0.258, 0.25), (0.01, 0.005, 0.013), seg=8)
for i in range(6):
    a = R(-75 + i * 30)
    sphere(f'Hem_rune_{i}', 'tear', (0.218 * math.sin(a), -0.218 * math.cos(a), 0.275), (0.012, 0.006, 0.016), seg=8)

HZ = 0.9
sphere('Head', 'ghost', (0, -0.02, HZ), (0.1, 0.095, 0.12))
for s, sd in SIDES:
    sphere(f'Eye_{sd}_hollow', 'hollow', (0.04 * s, -0.095, HZ + 0.015), (0.03, 0.014, 0.036), seg=16)
    sphere(f'Eye_{sd}_glow', 'soul', (0.04 * s, -0.108, HZ + 0.01), (0.012, 0.006, 0.014), seg=10)
    sphere(f'Cheek_{sd}', 'ghost_dk', (0.06 * s, -0.08, HZ - 0.04), (0.025, 0.01, 0.03), seg=10)
    box(f'Brow_{sd}', 'ghost_dk', (0.04 * s, -0.1, HZ + 0.055), (0.06, 0.02, 0.014), (0, R(-25 * s), 0), bevel=0.005)
sphere('Mouth', 'hollow', (0, -0.1, HZ - 0.065), (0.025, 0.01, 0.04), seg=16)
sphere('Veil', 'veil', (0, 0.03, HZ + 0.02), (0.14, 0.13, 0.15))
cone('Veil_back', 'veil', (0, 0.1, HZ - 0.15), 0.2, 0.1, 0.36, (R(12), 0, 0), (1, 0.5, 1))
for i in range(5):
    cone(f'Veil_rag_{i}', 'veil', (-0.16 + i * 0.08, 0.15, HZ - 0.36), 0.03, 0.0, 0.08, (R(180), 0, 0))
for i, a in enumerate((-50, -25, 0, 25, 50)):
    cone(f'Crown_{i}', 'iron', (0.09 * math.sin(R(a)), -0.01 - 0.07 * math.cos(R(a)), HZ + 0.15 - abs(a) * 0.0006), 0.014, 0.0, 0.1 if i == 2 else 0.07, (R(-15), R(a * 0.4), 0))

# ---- epic detail: glowing tears streaking from the hollow eyes, a cracked jaw, longer veil tatters ----
for s, sd in SIDES:
    taper(f'Eye_{sd}_tear', 'tear', (0.04 * s, -0.106, HZ - 0.015), (0.045 * s, -0.1, HZ - 0.09), 0.006, 0.003)
taper('Mouth_crack', 'hollow', (0.0, -0.104, HZ - 0.1), (0.015, -0.1, HZ - 0.14), 0.006, 0.003)
for i in range(4):
    cone(f'Veil_tatter_{i}', 'veil', (-0.13 + i * 0.085, 0.05, HZ - 0.12), 0.025, 0.0, 0.14, (R(180), 0, 0))

head_rig(('Head', 'Eye_', 'Cheek_', 'Brow_', 'Mouth', 'Veil', 'Crown'), pivot=(0, -0.01, 0.76), scale=1.1, rot=(-6, 0, 20))
finish('MTR', skip=('Rib_', 'Chain_', 'Child_L_eye', 'Child_R_eye', 'Child_L_mouth', 'Child_R_mouth', 'Claw_', 'Lantern', 'Eye_', 'Mouth', 'Cheek_', 'Claw2_', 'Shackle_', 'Child_C_eye_', 'Soul_', 'Hem_rune_', 'Mouth_crack'))
