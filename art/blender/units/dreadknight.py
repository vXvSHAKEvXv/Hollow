# Dread Knight (Undead / Guardian, skeleton knight, tank; ability Pale Ward). A death knight in dark teal plate
# with bone trim, a grinning skull inside an open helm topped with a ghost-flame crest, a skull tower shield
# and a tattered purple cape.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Dreadknight')
materials({
    'plate':   ('#2e5a52', 0.8),
    'plate_dk':('#1f3a36', 0.8),
    'bone':    ('#efe4c8', 0.3),
    'purple':  '#7a4fd0',
    'purple_dk':'#4a2e8a',
    'ghost':   ('#9dff7a', 0.0, '#9dff7a', 2.4),
    'iron':    ('#a9b3c8', 0.9),
    'leather': ('#4a3a3a', 0.3),
    'pupil':   '#1c0f14',
    'white':   ('#fffaf0', 0.6),
}, 'DRK')

for s, sd in SIDES:
    sphere(f'Sabaton_{sd}', 'plate_dk', (0.09 * s, -0.03, 0.1), (0.07, 0.105, 0.05))
    taper(f'Greave_{sd}', 'plate', (0.088 * s, 0.0, 0.15), (0.08 * s, 0.0, 0.31), 0.055, 0.065)
    sphere(f'Knee_{sd}', 'bone', (0.084 * s, -0.05, 0.25), (0.036, 0.03, 0.036))
cone('Skirt', 'plate_dk', (0, 0, 0.34), 0.2, 0.15, 0.16)
torus('Skirt_hem', 'bone', (0, 0, 0.265), 0.198, 0.011)
sphere('Breastplate', 'plate', (0, 0, 0.53), (0.175, 0.14, 0.155))
for i, z in enumerate((0.5, 0.55, 0.6)):
    torus(f'Rib_{i}', 'bone', (0, -0.11, z), 0.06 - 0.01 * abs(i - 1), 0.009, (R(90), 0, 0), (1, 1, 0.35))
torus('Belt', 'leather', (0, 0, 0.42), 0.16, 0.022, scale=(1, 0.86, 1))
cone('Cape', 'purple', (0, 0.12, 0.4), 0.24, 0.15, 0.44, (R(8), 0, 0), (1, 0.42, 1))
for i in range(5):
    cone(f'Cape_rag_{i}', 'purple', (-0.16 + i * 0.08, 0.14, 0.16), 0.03, 0.0, 0.06, (R(180), 0, 0))
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'plate', (0.21 * s, 0.0, 0.61), (0.12, 0.11, 0.08), (0, R(15 * s), 0))
    sphere(f'Pauldron_{sd}_skull', 'bone', (0.22 * s, -0.05, 0.64), (0.04, 0.035, 0.04), seg=16)
    cone(f'Pauldron_{sd}_spike', 'bone', (0.26 * s, 0.0, 0.68), 0.025, 0.0, 0.08, (0, R(40 * s), 0))
arm('Arm_L', 'plate', (-0.2, 0.0, 0.57), (-0.24, -0.07, 0.46), (-0.18, -0.17, 0.45), 0.05, 0.045, 'plate_dk', 0.05, joint='bone')
sh = [box('Shield', 'plate_dk', (0, 0, 0), (0.3, 0.035, 0.48), bevel=0.02)]
sh.append(curve('Shield_rim', 'bone', [(-0.15, -0.02, 0.24), (0.15, -0.02, 0.24), (0.15, -0.02, -0.24), (-0.15, -0.02, -0.24), (-0.15, -0.02, 0.24)], 0.016, kind='POLY'))
sh.append(sphere('Shield_skull', 'bone', (0, -0.03, 0.06), (0.07, 0.02, 0.075)))
sh.append(box('Shield_jaw', 'bone', (0, -0.03, -0.03), (0.07, 0.02, 0.035), bevel=0.008))
for s in (-1, 1):
    sh.append(sphere(f'Shield_eye_{s}', 'ghost', (0.026 * s, -0.052, 0.06), (0.016, 0.006, 0.018), seg=12))
piv = bpy.data.objects.new('Shield_pivot', None); col.objects.link(piv)
for p in sh: p.parent = piv
piv.location = (-0.2, -0.27, 0.4); piv.rotation_euler = (R(-6), 0, R(25))
arm('Arm_R', 'plate', (0.2, 0.0, 0.57), (0.24, -0.05, 0.46), (0.2, -0.15, 0.42), 0.05, 0.045, 'plate_dk', 0.05, joint='bone')
taper('Sword_guard', 'bone', (0.14, -0.17, 0.37), (0.26, -0.17, 0.37), 0.014, 0.014)
taper('Sword_blade', 'iron', (0.2, -0.17, 0.36), (0.205, -0.19, 0.08), 0.03, 0.006, cap=False)
sphere('Sword_pommel', 'ghost', (0.2, -0.165, 0.47), (0.022, 0.022, 0.022), seg=16)

skull('bone', 'ghost', c=(0, -0.04, 0.78))
sphere('Helm', 'plate', (0, 0.02, 0.83), (0.135, 0.13, 0.11))
for s, sd in SIDES:
    sphere(f'Cheekguard_{sd}', 'plate', (0.115 * s, -0.04, 0.76), (0.028, 0.065, 0.075))
torus('Helm_band', 'bone', (0, 0.0, 0.84), 0.128, 0.012, (R(-8), 0, 0), (1, 1.03, 1))
for i, (y, hgt) in enumerate(((-0.06, 0.1), (0.0, 0.14), (0.06, 0.12), (0.12, 0.08))):
    cone(f'Crest_{i}', 'ghost', (0, y, 0.92 + hgt / 2), 0.03, 0.0, hgt, (R(-15), 0, 0), (0.6, 1, 1))

head_rig(('Skull', 'Jaw', 'Tooth_', 'Eye_', 'Nose_hole', 'Helm', 'Cheekguard_', 'Crest_'), scale=1.12)
finish('DRK', skip=('Rib_', 'Tooth_', 'Eye_', 'Nose_hole', 'Shield_eye_', 'Sword_pommel', 'Crest_', 'Shield_rim'))
