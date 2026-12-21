# Archlich Varkoth (Undead / Arcanist, lich, summoner; legendary; ability Raise Dead). A towering lich-king: a
# gold-crowned skull with green gems, a high-collared purple robe over teal, a great staff topped with a
# glowing green skull, and spirit wisps rising around him.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Archlich')
materials({
    'bone':    ('#efe4c8', 0.3),
    'robe':    '#4a2e8a',
    'robe_lt': '#7a4fd0',
    'teal':    '#2e7a63',
    'gold':    ('#f0b83c', 0.9),
    'gem':     ('#9dff7a', 0.6, '#9dff7a', 1.6),
    'glow':    ('#9dff7a', 0.0, '#9dff7a', 2.8),
    'spirit':  ('#c8ffe0', 0.0, '#c8ffe0', 1.0),
    'black':   '#2a2630',
    'pupil':   '#1c0f14',
    'white':   ('#fffaf0', 0.6),
}, 'ALC')

robe('robe', 'gold', top=0.64, bottom=0.1, r_bot=0.24, r_top=0.13, rags=7)
cone('Robe_front', 'teal', (0, -0.12, 0.36), 0.08, 0.04, 0.5, (R(-12), 0, 0), (1, 0.4, 1))
for i, z in enumerate((0.25, 0.37, 0.49)):
    sphere(f'Robe_gem_{i}', 'gem', (0, -0.16 + (0.5 - z) * 0.08, z), (0.016, 0.008, 0.02), seg=10)
torus('Sash', 'gold', (0, 0.0, 0.46), 0.155, 0.016, scale=(1, 0.88, 1))
sphere('Chest', 'robe', (0, 0.0, 0.58), (0.16, 0.13, 0.12))
for i, z in enumerate((0.56, 0.6)):
    torus(f'Rib_{i}', 'bone', (0, -0.11, z), 0.05, 0.008, (R(90), 0, 0), (1, 1, 0.35))
# high collar
for i in range(5):
    a = R(-80 + i * 40)
    cone(f'Collar_{i}', 'robe_lt', (0.13 * math.sin(a), 0.06 - 0.06 * math.cos(a), 0.74), 0.04, 0.0, 0.16, (R(-15) * math.cos(a), R(25) * math.sin(a), 0), (1, 0.35, 1))
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'gold', (0.17 * s, 0.0, 0.66), (0.08, 0.075, 0.05), (0, R(18 * s), 0))
    sphere(f'Pauldron_{sd}_skull', 'bone', (0.18 * s, -0.05, 0.68), (0.035, 0.03, 0.035), seg=16)
arm('Arm_L', 'bone', (-0.17, 0.0, 0.62), (-0.22, -0.08, 0.55), (-0.22, -0.17, 0.58), 0.024, 0.02, 'bone', 0.03, joint='bone')
staff('Staff', 'black', (-0.22, -0.16, 0.1), (-0.22, -0.19, 0.98), r=0.016)
for i, a in enumerate((-40, 40, 140, 220)):
    curve(f'Staff_claw_{i}', 'gold', [(-0.22, -0.19, 0.96), (-0.22 + 0.055 * math.cos(R(a)), -0.19 + 0.02 * math.sin(R(a)), 1.01), (-0.22 + 0.035 * math.cos(R(a)), -0.19, 1.07)], 0.008)
sphere('Staff_skull', 'glow', (-0.22, -0.2, 1.04), (0.045, 0.04, 0.045), seg=20)
for s in (-1, 1):
    sphere(f'Staff_skull_eye_{s}', 'pupil', (-0.22 + 0.016 * s, -0.238, 1.045), (0.011, 0.006, 0.012), seg=8)
arm('Arm_R', 'bone', (0.17, 0.0, 0.62), (0.23, -0.06, 0.6), (0.24, -0.13, 0.68), 0.024, 0.02, 'bone', 0.03, joint='bone')
for i, (x, y, z) in enumerate(((0.28, -0.16, 0.8), (0.33, -0.08, 0.92), (0.24, -0.04, 1.0))):
    sphere(f'Spirit_{i}', 'spirit', (x, y, z), (0.028, 0.028, 0.035), seg=16)
    curve(f'Spirit_{i}_tail', 'spirit', [(x, y, z), (x - 0.01, y + 0.02, z - 0.05), (x + 0.01, y + 0.03, z - 0.09)], 0.02, [1, 0.6, 0.1])

skull('bone', 'glow', c=(0, -0.04, 0.83))
taper('Beard', 'bone', (0, -0.08, 0.74), (0, -0.09, 0.66), 0.03, 0.006)
torus('Crown_band', 'gold', (0, -0.035, 0.89), 0.09, 0.016, (R(-8), 0, 0))
for i in range(7):
    a = R(-90 + i * 30)
    cone(f'Crown_spike_{i}', 'gold', (0.09 * math.sin(a), -0.035 - 0.09 * math.cos(a), 0.93), 0.016, 0.0, 0.07 if i % 2 else 0.1)
for i, a in enumerate((-30, 0, 30)):
    sphere(f'Crown_gem_{i}', 'gem', (0.092 * math.sin(R(a)), -0.035 - 0.092 * math.cos(R(a)), 0.89), (0.014, 0.01, 0.016), seg=10)

head_rig(('Skull', 'Jaw', 'Tooth_', 'Eye_', 'Nose_hole', 'Beard', 'Crown_'), pivot=(0, -0.01, 0.7), scale=1.12)
finish('ALC', skip=('Robe_gem_', 'Rib_', 'Staff_skull_eye_', 'Spirit_', 'Tooth_', 'Eye_', 'Nose_hole', 'Crown_gem_', 'Staff_claw_'))
