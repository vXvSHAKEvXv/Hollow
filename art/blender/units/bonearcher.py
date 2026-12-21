# Bone Archer (Undead / Ranger, skeleton, marksman; ability Piercing Bolt). A grinning skeleton in a ragged
# teal hooded cloak with purple trim, a dark recurve bow across the body and grave-green glowing eyes.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Bonearcher')
materials({
    'bone':    ('#efe4c8', 0.3),
    'bone_dk': '#c9b98f',
    'cloak':   '#2e7a63',
    'cloak_dk':'#1f5546',
    'purple':  '#7a4fd0',
    'wood':    ('#6b3f2a', 0.2),
    'leather': ('#7a4a2a', 0.3),
    'glow':    ('#9dff7a', 0.0, '#9dff7a', 2.4),
    'string':  '#efe4c8',
    'pupil':   '#1c0f14',
    'white':   ('#fffaf0', 0.6),
}, 'BNA')

# bony legs and feet under the cloak
for s, sd in SIDES:
    taper(f'Leg_{sd}', 'bone', (0.065 * s, 0.0, 0.3), (0.072 * s, -0.01, 0.12), 0.022, 0.02)
    sphere(f'Knee_{sd}', 'bone', (0.068 * s, -0.012, 0.21), (0.03, 0.03, 0.03), seg=16)
    sphere(f'Foot_{sd}', 'bone', (0.075 * s, -0.05, 0.09), (0.038, 0.07, 0.025))
# ragged cloak
cone('Cloak', 'cloak', (0, 0.03, 0.44), 0.2, 0.11, 0.46)
torus('Cloak_hem', 'purple', (0, 0.03, 0.215), 0.196, 0.012)
for i in range(7):
    a = R(-60 + i * 40)
    cone(f'Cloak_rag_{i}', 'cloak', (0.19 * math.sin(a), 0.03 - 0.19 * math.cos(a), 0.19), 0.035, 0.0, 0.07, (R(180), 0, 0))
# open front showing the ribs
sphere('Chest_dark', 'cloak_dk', (0, -0.075, 0.52), (0.09, 0.05, 0.12))
for i, z in enumerate((0.47, 0.52, 0.57)):
    torus(f'Rib_{i}', 'bone', (0, -0.075, z), 0.062 - 0.008 * abs(i - 1), 0.011, (R(90), 0, 0), (1, 1, 0.35))
taper('Spine', 'bone', (0, -0.08, 0.42), (0, -0.08, 0.62), 0.012, 0.012)
torus('Belt', 'leather', (0, 0.02, 0.42), 0.15, 0.018, scale=(1, 0.85, 1))
taper('Strap', 'leather', (-0.13, -0.08, 0.63), (0.12, -0.11, 0.42), 0.014, 0.014, cap=False)
for s, sd in SIDES:
    sphere(f'Shoulder_{sd}', 'cloak', (0.14 * s, 0.0, 0.63), (0.07, 0.07, 0.05))
    sphere(f'Pauldron_{sd}', 'bone', (0.15 * s, 0.0, 0.66), (0.055, 0.05, 0.03), (0, R(18 * s), 0))
quiver('Quiver', 'leather', (0.09, 0.17, 0.74), 'purple', (0.04, 0.12, 0.42))
# arms: viewer's left holds the bow out front, right holds a glowing bolt
arm('Arm_L', 'bone', (-0.15, 0.0, 0.62), (-0.2, -0.11, 0.55), (-0.22, -0.27, 0.5), 0.022, 0.02, 'bone', 0.032, joint='bone')
bow('Bow', 'wood', 'string', (-0.22, -0.29, 0.5), half=0.34, bend=0.1, turn=25, tip='purple')
arm('Arm_R', 'bone', (0.15, 0.0, 0.62), (0.19, -0.05, 0.5), (0.17, -0.13, 0.41), 0.022, 0.02, 'bone', 0.032, joint='bone')
taper('Bolt_shaft', 'wood', (0.17, -0.14, 0.33), (0.17, -0.15, 0.6), 0.007, 0.007, cap=False)
cone('Bolt_head', 'glow', (0.17, -0.15, 0.63), 0.018, 0.0, 0.05)

# head: skull in a deep hood
sphere('Hood', 'cloak', (0, 0.02, 0.8), (0.15, 0.15, 0.155))
cone('Hood_tip', 'cloak', (0, 0.12, 0.9), 0.07, 0.0, 0.16, (R(-55), 0, 0))
sphere('Hood_dark', 'cloak_dk', (0, -0.055, 0.785), (0.115, 0.08, 0.125))
sphere('Skull', 'bone', (0, -0.075, 0.79), (0.095, 0.085, 0.1))
box('Jaw', 'bone', (0, -0.11, 0.715), (0.075, 0.05, 0.035), bevel=0.012)
for i in range(4):
    box(f'Tooth_{i}', 'white', (-0.024 + i * 0.016, -0.137, 0.733), (0.011, 0.006, 0.014), bevel=0.002)
glow_eyes('glow', x=0.036, y=-0.152, z=0.795, w=0.017, h=0.019, socket='pupil')
cone('Nose_hole', 'pupil', (0, -0.158, 0.762), 0.012, 0.0, 0.022, (R(180), 0, 0), (1, 0.4, 1))
brows('bone_dk', x_in=0.015, x_out=0.07, y=-0.15, z_in=0.818, z_out=0.835, r=0.01)
torus('Hood_trim', 'purple', (0, -0.04, 0.79), 0.125, 0.012, (R(80), 0, 0), (1, 1.1, 1))

head_rig(('Hood', 'Skull', 'Jaw', 'Tooth_', 'Eye_', 'Nose_hole', 'Brow_'), pivot=(0, -0.01, 0.64), scale=1.15, rot=(-12, 0, 20))
finish('BNA', skip=('Rib_', 'Tooth_', 'Eye_', 'Nose_hole', 'Bolt_', 'Bow_string', 'Bow_tip', 'Quiver_fletch'))
