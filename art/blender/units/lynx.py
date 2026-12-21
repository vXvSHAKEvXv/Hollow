# Shadeleaf Lynx (Sylvan / Assassin, lynx, assassin; ability Vanish). A sleek lynx on all fours, leaf-dappled
# golden-green fur, tufted ears, a purple mask-scarf and two leaf-blades strapped to its forelegs.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Lynx')
materials({
    'fur':     '#b8a04a',
    'fur_lt':  '#f7e4bd',
    'leaf':    '#2f9e57',
    'lime':    '#9be35a',
    'purple':  '#b34fd8',
    'purple_dk':'#7a2fa0',
    'blade':   ('#c6ff8a', 0.6, '#c6ff8a', 0.4),
    'black':   '#2a2630',
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#9be35a', 0.6, '#c6ff8a', 1.0),
    'pupil':   '#1c0f14',
}, 'LNX')

quad('fur', 'fur_lt', 'fur_lt', length=0.24, height=0.33, width=0.12, leg_x=0.075, front_y=-0.15, back_y=0.21, leg_r=0.038)
for i, (x, y) in enumerate(((-0.06, -0.05), (0.07, 0.02), (-0.04, 0.12), (0.06, 0.18), (0.0, 0.05))):
    sphere(f'Spot_{i}', 'leaf', (x, y, 0.45), (0.035, 0.05, 0.012), seg=12)
curve('Tail', 'fur', [(0, 0.27, 0.38), (0.0, 0.34, 0.42), (0.02, 0.37, 0.48)], 0.03, [1, 0.9, 0.7])
sphere('Tail_tip', 'black', (0.02, 0.375, 0.5), (0.032, 0.032, 0.035), seg=16)
for s, sd in SIDES:
    taper(f'Blade_strap_{sd}', 'purple_dk', (0.075 * s, -0.16, 0.25), (0.075 * s, -0.17, 0.2), 0.042, 0.042, cap=False)
    sphere(f'Blade_{sd}', 'blade', (0.1 * s, -0.22, 0.24), (0.018, 0.09, 0.03), (R(-10), 0, R(-15 * s)), seg=16)
# scarf
torus('Scarf', 'purple', (0, -0.18, 0.48), 0.09, 0.03, (R(60), 0, 0))
curve('Scarf_tail', 'purple', [(0.05, -0.12, 0.52), (0.12, -0.05, 0.5), (0.18, 0.02, 0.53)], 0.025, [1, 0.8, 0.5])

sphere('Head', 'fur', (0, -0.24, 0.58), (0.115, 0.105, 0.1))
sphere('Muzzle', 'fur_lt', (0, -0.33, 0.55), (0.065, 0.045, 0.045))
sphere('Nose', 'pupil', (0, -0.37, 0.57), (0.018, 0.012, 0.012), seg=12)
sphere('Mask', 'purple_dk', (0, -0.285, 0.605), (0.105, 0.03, 0.036))
eyes('iris', x=0.048, y=-0.315, z=0.605, w=0.028, h=0.022, toe_in=18)
brows('black', x_in=0.02, x_out=0.08, y=-0.325, z_in=0.628, z_out=0.65, r=0.009)
for s, sd in SIDES:
    cone(f'Ear_{sd}', 'fur', (0.075 * s, -0.22, 0.68), 0.04, 0.0, 0.1, (R(-8), R(18 * s), 0), (1, 0.5, 1))
    cone(f'Ear_{sd}_tuft', 'black', (0.09 * s, -0.22, 0.75), 0.008, 0.0, 0.06, (R(-8), R(18 * s), 0))
    sphere(f'Cheek_{sd}', 'fur_lt', (0.085 * s, -0.27, 0.54), (0.045, 0.035, 0.04), seg=16)

head_rig(('Head', 'Muzzle', 'Nose', 'Mask', 'Eye_', 'Brow_', 'Ear_', 'Cheek_'), pivot=(0, -0.18, 0.45), scale=1.25, rot=(-8, 0, 20))
finish('LNX', skip=('Spot_', 'Eye_', 'Nose', 'Blade_strap_'))
