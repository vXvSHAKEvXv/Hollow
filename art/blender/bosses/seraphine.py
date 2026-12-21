# Seraphine, the Fallen Sun (boss, act III; Celestial / Assassin, fallen angel). A cold, terrifying fallen angel
# in blackened gold armour, great tattered dark wings edged in gold, a cracked and broken crown, pale skin, white
# blazing eyes and a cruel sneer, a black eclipse sun on her chest and two long curved sun-blades.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Seraphine')
materials({
    'armor':   ('#2a2436', 0.8),
    'armor_lt':('#4a4060', 0.8),
    'gold':    ('#f0b83c', 0.9),
    'sun':     ('#ffe08a', 0.0, '#ffe08a', 2.8),
    'eclipse': '#0e0a14',
    'wing':    ('#3a3250', 0.3),
    'wing_lt': ('#6a5a8a', 0.3),
    'skin':    '#e8dcef',
    'hair':    '#f4f0ff',
    'cloth':   '#5a1a3a',
    'white':   ('#ffffff', 0.0, '#ffffff', 2.4),
    'pupil':   '#1c0f14',
    'lips':    '#5a1a3a',
    'crack': ('#ffe08a', 0.0, '#ffe08a', 3.0),
    'shard': ('#f0b83c', 0.9),
    'mote': ('#fff4c2', 0.0, '#fff4c2', 2.0),
}, 'SRF')

legs('armor', 'armor_lt', hip_x=0.07, hip_z=0.32, foot_z=0.095, toe='gold', r1=0.045, r2=0.038)
for s, sd in SIDES:
    cone(f'Greave_{sd}_spike', 'gold', (0.073 * s, -0.05, 0.22), 0.014, 0.0, 0.05, (R(70), 0, 0))
cone('Skirt', 'cloth', (0, 0.0, 0.37), 0.17, 0.12, 0.18)
for i in range(6):
    a = R(-75 + i * 30)
    cone(f'Skirt_blade_{i}', 'armor_lt', (0.17 * math.sin(a), -0.17 * math.cos(a), 0.29), 0.03, 0.0, 0.1, (R(180) + R(15) * math.cos(a), R(15) * math.sin(a), 0), (1, 0.3, 1))
sphere('Breastplate', 'armor', (0, 0.0, 0.56), (0.14, 0.11, 0.13))
sphere('Chest_eclipse', 'eclipse', (0, -0.105, 0.56), (0.032, 0.01, 0.032), seg=20)
torus('Chest_corona', 'sun', (0, -0.103, 0.56), 0.036, 0.007, (R(90), 0, 0))
torus('Belt', 'gold', (0, 0.0, 0.45), 0.13, 0.014, scale=(1, 0.86, 1))
# great tattered wings, raised menacingly
wings('wing', tip_m='wing_lt', root=(0, 0.09, 0.62), span=0.46, n=6, up=38, fan=13, back=0.6, width=0.055)
for s, sd in SIDES:
    sphere(f'Pauldron_{sd}', 'armor', (0.15 * s, 0.0, 0.64), (0.075, 0.07, 0.05), (0, R(18 * s), 0))
    cone(f'Pauldron_{sd}_spike', 'gold', (0.18 * s, 0.0, 0.69), 0.02, 0.0, 0.08, (0, R(40 * s), 0))
arm('Arm_L', 'armor', (-0.15, 0.0, 0.62), (-0.22, -0.07, 0.54), (-0.24, -0.17, 0.48), 0.033, 0.028, 'armor_lt', 0.032, joint='gold')
dagger('Blade_L', 'sun', 'gold', (-0.24, -0.18, 0.48), direction=(-0.35, -0.65, -0.35), length=0.26)
arm('Arm_R', 'armor', (0.15, 0.0, 0.62), (0.23, -0.05, 0.6), (0.24, -0.14, 0.66), 0.033, 0.028, 'armor_lt', 0.032, joint='gold')
dagger('Blade_R', 'sun', 'gold', (0.24, -0.15, 0.66), direction=(0.25, -0.45, 0.8), length=0.26)

# head: pale cruel face, blazing white eyes, long hair, broken crown
# ---- epic detail: a second layer of torn wings, sun-ray engraving on the armour, light bleeding through
#      cracks, long blade trails, falling light motes ----
wings('wing_lt', root=(0, 0.11, 0.58), span=0.32, n=4, up=20, fan=14, back=0.75, width=0.045, prefix='Wing_low')
for i, a in enumerate((-50, -25, 0, 25, 50)):
    d = Vector((math.sin(R(a)), 0, math.cos(R(a))))
    taper(f'Chest_ray_{i}', 'gold', tuple(Vector((0, -0.11, 0.56)) + d * 0.045), tuple(Vector((0, -0.105, 0.56)) + d * 0.085), 0.006, 0.003)
for i, (x, z) in enumerate(((-0.08, 0.6), (0.09, 0.52), (0.04, 0.64))):
    curve(f'Armor_crack_{i}', 'crack', [(x - 0.02, -0.11, z + 0.03), (x, -0.115, z), (x + 0.015, -0.11, z - 0.03)], 0.005, kind='POLY')

HZ = 0.84
sphere('Head', 'skin', (0, -0.01, HZ), (0.11, 0.105, 0.125))
for s, sd in SIDES:
    sphere(f'Eye_{sd}_glow', 'white', (0.042 * s, -0.1, HZ + 0.01), (0.026, 0.01, 0.012), (0, 0, R(-14 * s)), seg=14)
    box(f'Brow_{sd}', 'armor', (0.042 * s, -0.106, HZ + 0.035), (0.062, 0.02, 0.013), (0, R(36 * s), 0), bevel=0.005)
    sphere(f'Shadow_{sd}', 'armor_lt', (0.045 * s, -0.095, HZ - 0.008), (0.03, 0.006, 0.012), seg=10)
curve('Mouth', 'lips', [(-0.03, -0.105, HZ - 0.05), (0.0, -0.11, HZ - 0.06), (0.035, -0.1, HZ - 0.045)], 0.006)
sphere('Nose', 'skin', (0, -0.115, HZ - 0.015), (0.016, 0.016, 0.02))
for s, sd in SIDES:
    curve(f'Hair_{sd}', 'hair', [(0.09 * s, -0.03, HZ + 0.07), (0.13 * s, 0.0, HZ - 0.06), (0.12 * s, 0.04, HZ - 0.2), (0.1 * s, 0.07, HZ - 0.3)], 0.045, [1, 0.9, 0.6, 0.2])
sphere('Hair_top', 'hair', (0, 0.02, HZ + 0.06), (0.118, 0.11, 0.08))
torus('Crown_band', 'gold', (0, 0.0, HZ + 0.09), 0.11, 0.013, (R(-8), 0, 0))
for i, (a, hh, tilt) in enumerate(((-60, 0.1, 0), (-30, 0.06, 25), (0, 0.13, 0), (30, 0.04, -40), (60, 0.09, 10))):
    cone(f'Crown_spike_{i}', 'gold', (0.105 * math.sin(R(a)), -0.105 * math.cos(R(a)), HZ + 0.12), 0.016, 0.0, hh, (R(-10), R(tilt), 0))
sphere('Crown_gem', 'eclipse', (0, -0.108, HZ + 0.095), (0.016, 0.008, 0.018), seg=10)

# ---- epic detail: glowing cracks across her face, a cruel fang, crown shards breaking away ----
for s, sd in SIDES:
    curve(f'Head_crack_{sd}', 'crack', [(0.05 * s, -0.098, HZ + 0.04), (0.07 * s, -0.09, HZ - 0.01), (0.06 * s, -0.095, HZ - 0.05)], 0.004, kind='POLY')
cone('Mouth_fang', 'white', (0.02, -0.108, HZ - 0.058), 0.006, 0.0, 0.02, (R(180), 0, 0))
for i, (x, y, z, a) in enumerate(((-0.14, -0.06, HZ + 0.2, 30), (0.15, -0.04, HZ + 0.23, -40), (0.05, -0.1, HZ + 0.27, 10))):
    cone(f'Crown_shard_{i}', 'shard', (x, y, z), 0.012, 0.0, 0.05, (R(20), R(a), 0))

head_rig(('Head', 'Eye_', 'Brow_', 'Shadow_', 'Mouth', 'Nose', 'Hair', 'Crown'), scale=1.1, rot=(-6, 0, 20))
finish('SRF', skip=('Greave_', 'Chest_eclipse', 'Chest_corona', 'Eye_', 'Shadow_', 'Mouth', 'Crown_gem', 'Blade_', 'Wing_L_edge', 'Wing_R_edge', 'Chest_ray_', 'Armor_crack_', 'Blade_L_trail', 'Blade_R_trail', 'Mote_', 'Head_crack_', 'Mouth_fang'))
