# Hollow Crown unit model: Morrow, the Gravecaller (Undead / Mystic, skull).
# Silhouette: hooded skeleton in a ragged teal robe, a crook with a hanging green lantern
# (Gravecaller's Lantern), an open bony hand holding a soul-wisp, a floating spectral ring (Mystic cue),
# and a toothy grin ("Speaks for the buried"). Base: graveyard dirt, tombstones, bones, mushrooms.
import bpy, math, os
from mathutils import Vector

KIT = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools', 'hollow_toon_kit.py')
exec(compile(open(KIT, encoding='utf-8').read(), KIT, 'exec'))

start_unit('Morrow')

materials({
    'robe':    '#2e7a63',
    'robe_dk': '#1f4a3e',
    'bone':    ('#efe4c8', 0.4),
    'purple':  '#7a4fd0',
    'glow':    ('#9dff7a', 0.0, '#9dff7a', 3.0),
    'socket':  '#1c0f14',
    'iron':    ('#5d6670', 0.7),
    'wood':    '#6b4a30',
    'dirt':    '#4a3d3a',
    'stone':   '#8d8478',
    'mush':    '#b34fd8',
    'stem':    '#f4ead2',
    'grass':   '#5f8f4e',
    'rim':     ('#59c46a', 0.3),
}, 'MOR')

# ================= BASE: graveyard =================
ally_base('dirt')
for i, (x, y, rz, h) in enumerate([(-0.26, 0.16, 30, 0.16), (0.24, 0.22, -20, 0.13)]):
    box(f'Tomb_{i}', 'stone', (x, y, 0.062 + h / 2), (0.1, 0.04, h), (R(-6), 0, R(rz)), 0.01)
    cyl(f'Tomb_{i}_top', 'stone', (x, y, 0.062 + h), 0.05, 0.04, (R(90 - 6), 0, R(rz)), 32)
for i, (a, b) in enumerate([((0.14, -0.28, 0.07), (0.25, -0.22, 0.07)), ((-0.3, -0.08, 0.07), (-0.22, -0.16, 0.07))]):
    taper(f'Bone_{i}', 'bone', a, b, 0.009, 0.009, cap=False)
    for k, p in enumerate((a, b)):
        sphere(f'Bone_{i}_knob_{k}a', 'bone', (p[0], p[1] - 0.008, p[2]), (0.014, 0.014, 0.012), seg=10)
        sphere(f'Bone_{i}_knob_{k}b', 'bone', (p[0], p[1] + 0.008, p[2]), (0.014, 0.014, 0.012), seg=10)
for i, (x, y, h, r) in enumerate([(0.31, -0.02, 0.05, 0.035), (0.33, 0.06, 0.035, 0.025), (-0.08, -0.33, 0.04, 0.03)]):
    cyl(f'Mush_{i}_stem', 'stem', (x, y, 0.062 + h / 2), r * 0.35, h, verts=16)
    sphere(f'Mush_{i}_cap', 'mush', (x, y, 0.062 + h), (r, r, r * 0.6), seg=20)
grass_tufts([(-0.33, 0.05, 0.5), (0.05, 0.33, 1.2)])

# ================= ROBE AND BODY =================
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Foot_{sd}', 'bone', (0.07 * s, -0.08, 0.085), (0.038, 0.06, 0.026))
cone('Robe', 'robe', (0, 0.0, 0.34), 0.2, 0.12, 0.4)
for i in range(9):
    a = i * math.tau / 9 + 0.2
    cone(f'Rag_{i}', 'robe_dk', (0.195 * math.cos(a), 0.195 * math.sin(a), 0.14), 0.035, 0.0, 0.08, (R(180), 0, 0))
torus('Sash', 'purple', (0, 0, 0.44), 0.135, 0.022, (R(6), 0, 0), (1, 0.9, 1))
sphere('Sash_skull', 'bone', (0.0, -0.125, 0.435), (0.024, 0.016, 0.024), seg=16)
taper('Sash_tail', 'purple', (0.06, -0.11, 0.42), (0.08, -0.13, 0.3), 0.02, 0.012, cap=False)
cone('Mantle', 'robe_dk', (0, 0.0, 0.585), 0.19, 0.08, 0.13)
torus('Mantle_trim', 'bone', (0, 0.0, 0.523), 0.188, 0.01)

# ================= LANTERN ARM (viewer's left): crook with the Gravecaller's Lantern =================
taper('Arm_L_sleeve', 'robe', (-0.15, 0.0, 0.56), (-0.225, -0.11, 0.5), 0.045, 0.058, cap=False)
sphere('Hand_L', 'bone', (-0.245, -0.158, 0.5), (0.03, 0.03, 0.034))
taper('Crook', 'wood', (-0.25, -0.16, 0.08), (-0.24, -0.15, 0.95), 0.013, 0.016)
curve('Crook_hook', 'wood', [(-0.24, -0.15, 0.94), (-0.24, -0.2, 1.03), (-0.24, -0.29, 1.03), (-0.24, -0.31, 0.96)], 0.016, [1, 1, 0.9, 0.8])
taper('Lantern_chain', 'iron', (-0.24, -0.31, 0.95), (-0.24, -0.31, 0.89), 0.004, 0.004, cap=False)
cone('Lantern_cap', 'iron', (-0.24, -0.31, 0.875), 0.04, 0.012, 0.03)
sphere('Lantern_glass', 'glow', (-0.24, -0.31, 0.83), (0.035, 0.035, 0.042))
torus('Lantern_ring_top', 'iron', (-0.24, -0.31, 0.86), 0.036, 0.007)
torus('Lantern_ring_bot', 'iron', (-0.24, -0.31, 0.8), 0.033, 0.007)
cyl('Lantern_base', 'iron', (-0.24, -0.31, 0.79), 0.03, 0.014, verts=24)

# ================= WISP HAND (viewer's right) =================
taper('Arm_R_sleeve', 'robe', (0.15, 0.0, 0.56), (0.22, -0.08, 0.5), 0.045, 0.058, cap=False)
sphere('Hand_R', 'bone', (0.225, -0.125, 0.5), (0.034, 0.03, 0.02))
for k, dx in enumerate((-0.022, 0.0, 0.022)):
    taper(f'Finger_R_{k}', 'bone', (0.225 + dx, -0.135, 0.505), (0.228 + dx * 1.3, -0.16, 0.53), 0.007, 0.005)
sphere('Wisp', 'glow', (0.225, -0.15, 0.6), (0.034, 0.034, 0.04))
cone('Wisp_tail', 'glow', (0.22, -0.15, 0.66), 0.022, 0.0, 0.07, (0, R(-15), 0))

# ================= SPECTRAL RING (Mystic cue) =================
torus('Ring_spectral', 'glow', (0, 0.0, 0.47), 0.31, 0.007, (R(14), R(-6), 0))

# ================= HEAD: skull in a deep hood =================
sphere('Head', 'bone', (0, -0.01, 0.79), (0.13, 0.12, 0.12))
sphere('Jaw', 'bone', (0, -0.04, 0.712), (0.09, 0.08, 0.05))
box('Mouth_gap', 'socket', (0, -0.112, 0.73), (0.1, 0.01, 0.028), bevel=0.004)
for k, x in enumerate((-0.04, -0.02, 0.0, 0.02, 0.04)):
    box(f'Tooth_{k}', 'bone', (x, -0.12, 0.73), (0.015, 0.01, 0.022), bevel=0.003)
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Eye_{sd}_socket', 'socket', (0.05 * s, -0.103, 0.8), (0.039, 0.02, 0.043))
    sphere(f'Eye_{sd}_light', 'glow', (0.048 * s, -0.12, 0.795), (0.017, 0.01, 0.017), seg=16)
    cone(f'Brow_{sd}', 'bone', (0.05 * s, -0.112, 0.842), 0.016, 0.006, 0.07, (0, R(42 if s > 0 else -76), 0))
sphere('Nose_hole', 'socket', (0, -0.12, 0.758), (0.014, 0.01, 0.017), seg=12)
sphere('Hood', 'robe', (0, 0.06, 0.81), (0.165, 0.155, 0.16))
torus('Hood_rim', 'robe_dk', (0, -0.07, 0.8), 0.135, 0.022, (R(78), 0, 0), (1.0, 1.1, 1.0))
cone('Hood_peak', 'robe', (0, 0.13, 0.95), 0.06, 0.0, 0.12, (R(-35), 0, 0))

head_rig(('Head', 'Jaw', 'Mouth_', 'Tooth_', 'Eye_', 'Brow_', 'Nose_', 'Hood'))

finish('MOR', skip=('Tooth_', 'Mouth_gap', 'Sash_skull', 'Ring_', 'Lantern_chain', 'Bone_', 'Rag_', 'Mush_'))
