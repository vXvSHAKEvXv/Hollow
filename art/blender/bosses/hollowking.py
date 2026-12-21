# The Hollow King (boss, act III; Undead / Guardian, skeleton king). A huge armoured skeleton king in black iron
# plate with bone trim, a spiked iron crown set with green gems, a grinning skull with grave-green fire in its
# eyes, a royal purple cloak, a skull tower shield and a great notched sword.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Hollowking')
materials({
    'plate':   ('#2a2a36', 0.8),
    'plate_lt':('#4a4a5a', 0.8),
    'bone':    ('#efe4c8', 0.3),
    'royal':   '#4a2e8a',
    'royal_dk':'#2a1a50',
    'gold':    ('#c9a24a', 0.9),
    'gem':     ('#9dff7a', 0.6, '#9dff7a', 1.8),
    'fire':    ('#9dff7a', 0.0, '#c6ff8a', 3.2),
    'blade':   ('#b8c0d0', 1.0),
    'rust':    '#7a4a3a',
    'pupil':   '#1c0f14',
    'white':   ('#fffaf0', 0.6),
    'soul': ('#c8ffe0', 0.0, '#c8ffe0', 1.4),
    'bell': ('#8a7a4a', 0.8),
    'iron':    ('#5d6478', 0.8),
}, 'HKG')

for s, sd in SIDES:
    sphere(f'Sabaton_{sd}', 'plate', (0.11 * s, -0.03, 0.1), (0.075, 0.11, 0.05))
    cone(f'Sabaton_{sd}_spike', 'bone', (0.11 * s, -0.14, 0.11), 0.018, 0.0, 0.05, (R(90), 0, 0))
    taper(f'Greave_{sd}', 'plate', (0.105 * s, 0.0, 0.15), (0.1 * s, 0.0, 0.33), 0.06, 0.07)
    sphere(f'Knee_{sd}', 'bone', (0.1 * s, -0.055, 0.26), (0.04, 0.034, 0.04))
cone('Skirt', 'plate_lt', (0, 0, 0.37), 0.24, 0.18, 0.18)
torus('Skirt_hem', 'gold', (0, 0, 0.285), 0.238, 0.012)
sphere('Breastplate', 'plate', (0, 0, 0.58), (0.21, 0.16, 0.18))
for i, z in enumerate((0.54, 0.59, 0.64)):
    torus(f'Rib_{i}', 'bone', (0, -0.135, z), 0.07 - 0.012 * abs(i - 1), 0.01, (R(90), 0, 0), (1, 1, 0.35))
sphere('Chest_gem', 'gem', (0, -0.158, 0.7), (0.022, 0.01, 0.026), seg=12)
torus('Belt', 'gold', (0, 0, 0.45), 0.18, 0.022, scale=(1, 0.86, 1))
cone('Cloak', 'royal', (0, 0.14, 0.46), 0.3, 0.18, 0.56, (R(8), 0, 0), (1, 0.45, 1))
torus('Cloak_hem', 'bone', (0, 0.17, 0.19), 0.298, 0.01, (R(8), 0, 0), (1, 0.45, 1))
for i in range(6):
    cone(f'Cloak_rag_{i}', 'royal', (-0.22 + i * 0.088, 0.17, 0.16), 0.035, 0.0, 0.07, (R(180), 0, 0))
cone('Collar', 'royal_dk', (0, 0.05, 0.76), 0.2, 0.15, 0.12)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'plate', (0.25 * s, 0.0, 0.72), (0.13, 0.12, 0.085), (0, R(15 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.255 * s, 0.0, 0.69), 0.115, 0.012, (0, R(15 * s), 0))
    sphere(f'Pauldron_{sd}_skull', 'bone', (0.27 * s, -0.06, 0.74), (0.045, 0.04, 0.045), seg=16)
    for k, (dx, dy) in enumerate(((0.0, 0.02), (0.05, -0.04))):
        cone(f'Pauldron_{sd}_spike_{k}', 'bone', (0.3 * s + dx * s, dy, 0.79), 0.026, 0.0, 0.1, (0, R(35 * s), 0))
# skull tower shield, viewer's left
arm('Arm_L', 'plate', (-0.24, 0.0, 0.66), (-0.28, -0.08, 0.52), (-0.22, -0.2, 0.5), 0.055, 0.05, 'plate_lt', 0.055, joint='bone')
sh = [box('Shield', 'plate', (0, 0, 0), (0.34, 0.04, 0.56), bevel=0.025)]
sh.append(curve('Shield_rim', 'gold', [(-0.17, -0.024, 0.28), (0.17, -0.024, 0.28), (0.17, -0.024, -0.28), (-0.17, -0.024, -0.28), (-0.17, -0.024, 0.28)], 0.018, kind='POLY'))
sh.append(sphere('Shield_skull', 'bone', (0, -0.035, 0.07), (0.085, 0.02, 0.09)))
sh.append(box('Shield_jaw', 'bone', (0, -0.035, -0.04), (0.085, 0.02, 0.04), bevel=0.008))
for s in (-1, 1):
    sh.append(sphere(f'Shield_eye_{s}', 'fire', (0.032 * s, -0.058, 0.07), (0.02, 0.006, 0.022), seg=12))
    sh.append(cone(f'Shield_horn_{s}', 'bone', (0.1 * s, -0.035, 0.18), 0.022, 0.0, 0.09, (0, R(40 * s), 0)))
piv = bpy.data.objects.new('Shield_pivot', None); col.objects.link(piv)
for p in sh: p.parent = piv
piv.location = (-0.25, -0.32, 0.43); piv.rotation_euler = (R(-6), 0, R(25))
# great notched sword, point down, in the other hand
arm('Arm_R', 'plate', (0.24, 0.0, 0.66), (0.3, -0.05, 0.54), (0.27, -0.16, 0.5), 0.055, 0.05, 'plate_lt', 0.055, joint='bone')
taper('Sword_grip', 'rust', (0.27, -0.17, 0.46), (0.27, -0.17, 0.6), 0.015, 0.015)
sphere('Sword_pommel', 'gem', (0.27, -0.17, 0.62), (0.026, 0.026, 0.026), seg=16)
taper('Sword_guard', 'gold', (0.17, -0.17, 0.45), (0.37, -0.17, 0.45), 0.016, 0.016)
box('Sword_blade', 'blade', (0.27, -0.18, 0.25), (0.07, 0.016, 0.38), bevel=0.006)
for k, z in enumerate((0.33, 0.2)):
    box(f'Sword_notch_{k}', 'pupil', (0.305, -0.188, z), (0.02, 0.006, 0.02), (0, R(45), 0), bevel=0.002)

# head: grinning skull with grave fire, spiked crown
# ---- epic detail: a ribcage window with a burning heart, the grave bell, a throne-high collar of spikes,
#      rune-lit sword, chains, and souls rising around him ----
sphere('Chest_window', 'pupil', (0, -0.14, 0.6), (0.07, 0.03, 0.08))
sphere('Chest_heart', 'fire', (0, -0.15, 0.6), (0.03, 0.015, 0.035), seg=12)
for i in range(7):
    a = R(-75 + i * 25)
    cone(f'Collar_spike_{i}', 'plate', (0.17 * math.sin(a), 0.07 - 0.12 * math.cos(a), 0.86), 0.025, 0.0, 0.16 + 0.05 * (i % 2), (R(-15) * math.cos(a), R(20) * math.sin(a), 0))
curve('Bell_chain', 'iron', [(0.12, -0.12, 0.44), (0.15, -0.14, 0.36)], 0.006, kind='POLY')
cone('Bell', 'bell', (0.15, -0.14, 0.31), 0.045, 0.018, 0.07)
sphere('Bell_clapper', 'fire', (0.15, -0.14, 0.27), (0.012, 0.012, 0.012), seg=8)
for k, z in enumerate((0.2, 0.28, 0.36)):
    box(f'Sword_rune_{k}', 'fire', (0.255, -0.19, z), (0.016, 0.006, 0.022), (0, R(45), 0), bevel=0.002)
for s, sd in SIDES:
    for k in range(3):
        torus(f'Chain_{sd}_{k}', 'iron', (0.27 * s, -0.08 - 0.03 * k, 0.66 - 0.04 * k), 0.016, 0.005, (R(90), R(60 * k), 0))

skull('bone', 'fire', c=(0, -0.05, 0.92))
for s, sd in SIDES:
    box(f'Brow_{sd}', 'bone', (0.04 * s, -0.125, 0.955), (0.065, 0.025, 0.018), (0, R(28 * s), 0), bevel=0.006)
taper('Beard_bone', 'bone', (0, -0.085, 0.82), (0, -0.095, 0.75), 0.035, 0.008)
cyl('Crown', 'plate_lt', (0, -0.04, 1.02), 0.1, 0.05)
torus('Crown_rim', 'gold', (0, -0.04, 1.0), 0.1, 0.012)
for i in range(8):
    a = R(i * 45)
    cone(f'Crown_spike_{i}', 'plate_lt', (0.09 * math.sin(a), -0.04 - 0.09 * math.cos(a), 1.08), 0.018, 0.0, 0.13 if i % 2 == 0 else 0.08, (R(-12) * math.cos(a), R(12) * math.sin(a), 0))
for i, a in enumerate((-35, 0, 35)):
    sphere(f'Crown_gem_{i}', 'gem', (0.102 * math.sin(R(a)), -0.04 - 0.102 * math.cos(R(a)), 1.025), (0.016, 0.01, 0.018), seg=10)
for i, (x, hh) in enumerate(((-0.03, 0.08), (0.02, 0.1))):
    cone(f'Crown_fire_{i}', 'fire', (x, -0.04, 1.06 + hh / 2), 0.025, 0.0, hh)

# ---- epic detail: ghost-fire streaming up from the eye sockets, a cracked skull, a taller crown ----
for s, sd in SIDES:
    cone(f'Eye_{sd}_flame', 'fire', (0.036 * s, -0.12, 0.97), 0.014, 0.0, 0.07, (R(-20), R(-10 * s), 0))
taper('Skull_crack', 'pupil', (0.05, -0.11, 0.99), (0.02, -0.125, 0.95), 0.005, 0.003)
for i in range(4):
    a = R(i * 90 + 45)
    cone(f'Crown_tall_{i}', 'plate_lt', (0.075 * math.sin(a), -0.04 - 0.075 * math.cos(a), 1.12), 0.014, 0.0, 0.16, (R(-8) * math.cos(a), R(8) * math.sin(a), 0))

head_rig(('Skull', 'Jaw', 'Tooth_', 'Eye_', 'Nose_hole', 'Brow_', 'Beard_bone', 'Crown'), pivot=(0, -0.03, 0.78), scale=1.12, rot=(-8, 0, 20))
finish('HKG', skip=('Rib_', 'Chest_gem', 'Shield_eye_', 'Sword_pommel', 'Sword_notch_', 'Tooth_', 'Eye_', 'Nose_hole', 'Crown_gem_', 'Crown_fire_', 'Chest_heart', 'Bell_clapper', 'Sword_rune_', 'Chain_', 'Soul_', 'Skull_crack'))
