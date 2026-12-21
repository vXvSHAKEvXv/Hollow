# Cinderknife (Berserker / Assassin, demon, assassin; ability Ember Dance). A slim char-skinned demon rogue in a
# crimson hood and trailing scarf, two glowing eyes in the shadow and a glowing ember dagger in each hand.
import bpy, math, os
from mathutils import Vector

T = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools')
for _f in ('hollow_toon_kit.py', 'hollow_unit_parts.py'):
    exec(compile(open(os.path.join(T, _f), encoding='utf-8').read(), _f, 'exec'))
start_unit('Cinderknife')
materials({
    'char':    '#3a2034',
    'char_lt': '#5a3a4a',
    'crimson': '#c42a35',
    'crim_dk': '#7a1a24',
    'ember':   ('#ff7a2f', 0.0, '#ff7a2f', 2.2),
    'flame':   ('#ffb03a', 0.0, '#ffd27a', 2.8),
    'gold':    ('#f0b83c', 0.9),
    'leather': ('#5a3a2a', 0.3),
    'pupil':   '#1c0f14',
}, 'CDK')

for s, sd in SIDES:
    taper(f'Leg_{sd}', 'char_lt', (0.065 * s, 0.0, 0.3), (0.09 * s, -0.03, 0.12), 0.04, 0.032)
    sphere(f'Boot_{sd}', 'char', (0.09 * s, -0.06, 0.09), (0.045, 0.08, 0.032))
cone('Tunic', 'crim_dk', (0, 0.0, 0.36), 0.14, 0.11, 0.16)
sphere('Body', 'char_lt', (0, 0.0, 0.5), (0.12, 0.1, 0.12))
torus('Belt', 'leather', (0, 0.0, 0.42), 0.12, 0.016, scale=(1, 0.86, 1))
for i in range(3):
    cone(f'Belt_knife_{i}', 'ember', (-0.06 + i * 0.06, -0.11, 0.39), 0.008, 0.0, 0.05, (R(180), 0, 0))
curve('Scarf', 'crimson', [(0.05, -0.08, 0.62), (0.12, 0.05, 0.62), (0.2, 0.14, 0.58), (0.3, 0.18, 0.6)], 0.03, [1, 0.9, 0.7, 0.4])
curve('Tail', 'char', [(0, 0.08, 0.32), (0.1, 0.18, 0.22), (0.18, 0.16, 0.3)], 0.012)
cone('Tail_tip', 'ember', (0.19, 0.16, 0.33), 0.025, 0.0, 0.05, (0, R(30), 0), (1, 0.35, 1))
arm('Arm_L', 'char_lt', (-0.12, 0.0, 0.56), (-0.2, -0.07, 0.5), (-0.22, -0.16, 0.44), 0.03, 0.026, 'char', 0.03)
dagger('Dagger_L', 'ember', 'gold', (-0.22, -0.17, 0.44), direction=(-0.3, -0.6, -0.4), length=0.16)
arm('Arm_R', 'char_lt', (0.12, 0.0, 0.56), (0.2, -0.05, 0.53), (0.21, -0.14, 0.58), 0.03, 0.026, 'char', 0.03)
dagger('Dagger_R', 'ember', 'gold', (0.21, -0.15, 0.58), direction=(0.2, -0.5, 0.7), length=0.16)

sphere('Head', 'char', (0, -0.02, 0.76), (0.1, 0.095, 0.105))
hood('crimson', 'char', c=(0, -0.02, 0.77), r=0.14)
glow_eyes('flame', x=0.04, y=-0.135, z=0.77, w=0.026, h=0.014)
horns('char_lt', c=(0, 0.0, 0.87), spread=0.07, length=0.09, out=35, tilt=-25, r=0.02)

head_rig(('Head', 'Hood', 'Eye_', 'Horn_'), scale=1.12)
finish('CDK', skip=('Belt_knife_', 'Eye_', 'Dagger_'))
