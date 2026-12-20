# Hollow Crown unit model: Aldric, Warden of the Last Wall (Celestial / Guardian, human).
# This is the reference unit script for the hollow-crown-model skill: copy it, keep the four kit
# calls (start_unit, materials, head_rig, finish) and replace the parts in between.
# Run in Blender's Python console:
#   import os;D=os.path.join(os.path.expanduser('~'),'Documents','Hollow Assets');A=os.path.join(D,'aldric_cartoon.py');exec(compile(open(A,encoding='utf-8').read(),A,'exec'))
import bpy, math, os
from mathutils import Vector

KIT = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'tools', 'hollow_toon_kit.py')
exec(compile(open(KIT, encoding='utf-8').read(), KIT, 'exec'))

start_unit('Aldric')

# key: hex | (hex, specular 0-1, glow hex, glow strength). Faction colours first (ART_DIRECTION.md), then
# bright cartoon accents; keep the 'rim' (ally base) and 'grass' keys.
materials({
    'armor':   ('#e9edf5', 0.8),
    'steel':   ('#a9b3c8', 0.9),
    'blade':   ('#d6deee', 1.0),
    'gold':    ('#f0b83c', 0.9),
    'blue':    '#3d5ad6',
    'red':     '#e0443c',
    'skin':    '#f4c49c',
    'hair':    '#8a4b26',
    'leather': ('#7a4a2a', 0.3),
    'white':   ('#fffaf0', 0.6),
    'iris':    ('#3f8fff', 0.8, '#9fd0ff', 0.6),
    'pupil':   '#1c0f14',
    'halo':    ('#fff4c2', 0.0, '#fff4c2', 3.0),
    'stone':   '#6f6a80',
    'brick':   '#b8ab98',
    'grass':   '#6ccf4b',
    'rim':     ('#59c46a', 0.3),
}, 'ALD')

# ================= BASE: flagstones and a broken stretch of the Last Wall =================
ally_base('stone')
for i, (x, y, z, sx, sy, sz, rz) in enumerate([
        (-0.27, 0.16, 0.095, 0.15, 0.08, 0.065, 25), (-0.12, 0.27, 0.095, 0.15, 0.08, 0.065, 35),
        (-0.21, 0.22, 0.16, 0.14, 0.075, 0.06, 30), (0.03, 0.31, 0.09, 0.12, 0.07, 0.055, 40),
        (0.27, -0.18, 0.08, 0.07, 0.06, 0.035, 10)]):
    box(f'Wall_stone_{i}', 'brick', (x, y, z), (sx, sy, sz), (0, 0, R(rz)), 0.012)
grass_tufts([(0.3, 0.05, 0.4), (-0.3, -0.12, 1.4), (0.1, -0.33, 2.2)])

# ================= LEGS =================
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Sabaton_{sd}', 'steel', (0.09 * s, -0.03, 0.1), (0.07, 0.105, 0.05))
    sphere(f'Sabaton_{sd}_toe', 'gold', (0.09 * s, -0.115, 0.1), (0.04, 0.03, 0.033))
    taper(f'Greave_{sd}', 'armor', (0.088 * s, 0.0, 0.15), (0.08 * s, 0.0, 0.31), 0.05, 0.06)
    sphere(f'Knee_{sd}', 'gold', (0.084 * s, -0.048, 0.25), (0.036, 0.03, 0.036))

# ================= BODY =================
cone('Tabard_skirt', 'blue', (0, 0, 0.34), 0.2, 0.15, 0.16)
torus('Tabard_hem', 'gold', (0, 0, 0.265), 0.198, 0.012)
sphere('Breastplate', 'armor', (0, 0, 0.53), (0.168, 0.135, 0.15))
sphere('Tabard_chest', 'blue', (0, -0.1, 0.515), (0.115, 0.045, 0.115))
sun_emblem('Chest_sun', (0, -0.148, 0.52), 0.03, 0.03)
torus('Belt', 'leather', (0, 0, 0.42), 0.158, 0.022, scale=(1, 0.86, 1))
box('Belt_buckle', 'gold', (0, -0.138, 0.42), (0.05, 0.02, 0.04), bevel=0.006)
torus('Gorget', 'armor', (0, -0.005, 0.645), 0.07, 0.032)
cone('Cape', 'blue', (0, 0.115, 0.4), 0.235, 0.15, 0.44, (R(8), 0, 0), (1, 0.42, 1))
torus('Cape_hem', 'gold', (0, 0.135, 0.18), 0.232, 0.01, (R(8), 0, 0), (1, 0.42, 1))
for s in (-1, 1):
    sphere(f'Cape_clasp_{s}', 'gold', (0.13 * s, -0.06, 0.625), (0.024, 0.02, 0.024), seg=16)
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Pauldron_{sd}', 'armor', (0.2 * s, 0.0, 0.605), (0.115, 0.108, 0.078), (0, R(15 * s), 0))
    sphere(f'Pauldron_{sd}_lower', 'armor', (0.215 * s, 0.0, 0.555), (0.1, 0.095, 0.05), (0, R(22 * s), 0))
    torus(f'Pauldron_{sd}_rim', 'gold', (0.205 * s, 0.0, 0.578), 0.1, 0.012, (0, R(15 * s), 0), (1, 0.95, 1))

# ================= SHIELD ARM (his right, viewer's left) and the great shield =================
taper('Arm_L_upper', 'armor', (-0.2, 0.0, 0.57), (-0.235, -0.07, 0.46), 0.05, 0.045)
taper('Arm_L_lower', 'armor', (-0.235, -0.07, 0.46), (-0.17, -0.17, 0.46), 0.045, 0.04)
sphere('Elbow_L', 'gold', (-0.235, -0.07, 0.46), (0.034, 0.034, 0.034), seg=16)
sphere('Gauntlet_L', 'steel', (-0.16, -0.19, 0.46), (0.05, 0.05, 0.05))
outline = [(-0.17, 0.2), (0.17, 0.2), (0.17, 0.05), (0.15, -0.06), (0.1, -0.15), (0.04, -0.21), (0.0, -0.24),
           (-0.04, -0.21), (-0.1, -0.15), (-0.15, -0.06), (-0.17, 0.05)]
me = bpy.data.meshes.new('Shield')
me.from_pydata([(u, 0.0, v) for u, v in outline], [], [list(range(len(outline)))])
shield = bpy.data.objects.new('Shield', me); col.objects.link(shield); me.materials.append(M['blue'])
sol = shield.modifiers.new('Thickness', 'SOLIDIFY'); sol.thickness = 0.03; sol.offset = 0.0
rim = curve('Shield_rim', 'gold', [(u, 0.0, v) for u, v in outline] + [(outline[0][0], 0.0, outline[0][1])], 0.017, kind='POLY')
shield_parts = [shield, rim] + sun_emblem('Shield_sun', (0, -0.022, 0.0), 0.05, 0.05)
shield_parts.append(box('Shield_band', 'gold', (0, -0.019, 0.12), (0.3, 0.008, 0.03), bevel=0.004))
pivot = bpy.data.objects.new('Shield_pivot', None); col.objects.link(pivot)
for p in shield_parts: p.parent = pivot
pivot.location = (-0.2, -0.27, 0.43)
pivot.rotation_euler = (R(-6), 0, R(25))

# ================= SWORD ARM (his left, viewer's right), sword planted point-down =================
taper('Arm_R_upper', 'armor', (0.2, 0.0, 0.57), (0.24, -0.05, 0.46), 0.05, 0.045)
taper('Arm_R_lower', 'armor', (0.24, -0.05, 0.46), (0.2, -0.15, 0.42), 0.045, 0.04)
sphere('Elbow_R', 'gold', (0.24, -0.05, 0.46), (0.034, 0.034, 0.034), seg=16)
sphere('Gauntlet_R', 'steel', (0.2, -0.172, 0.405), (0.05, 0.05, 0.05))
sphere('Sword_pommel', 'gold', (0.2, -0.178, 0.462), (0.026, 0.026, 0.026), seg=20)
taper('Sword_grip', 'leather', (0.2, -0.178, 0.445), (0.2, -0.182, 0.37), 0.014, 0.014, cap=False)
taper('Sword_guard', 'gold', (0.13, -0.185, 0.36), (0.27, -0.185, 0.36), 0.016, 0.016)
blade = taper('Sword_blade', 'blade', (0.2, -0.186, 0.35), (0.205, -0.2, 0.075), 0.032, 0.006, cap=False)
blade.scale = (1, 0.3, 1)

# ================= BANNER: the Warden's Standard on his back =================
taper('Banner_pole', 'gold', (0.09, 0.17, 0.22), (0.13, 0.23, 1.12), 0.011, 0.011, cap=False)
sphere('Banner_finial', 'gold', (0.13, 0.23, 1.135), (0.022, 0.022, 0.022), seg=16)
flag = box('Banner_flag', 'blue', (0.21, 0.235, 1.02), (0.15, 0.008, 0.13), (0, 0, R(-8)), 0.004)
sun_emblem('Banner_sun', (0.21, 0.225, 1.02), 0.022, 0.022)

# ================= HEAD =================
sphere('Head', 'skin', (0, -0.01, 0.78), (0.125, 0.12, 0.135))
for s, sd in ((-1, 'L'), (1, 'R')):
    sphere(f'Ear_{sd}', 'skin', (0.125 * s, 0.0, 0.775), (0.02, 0.03, 0.035), seg=16)
    sphere(f'Eye_{sd}_white', 'white', (0.048 * s, -0.112, 0.795), (0.034, 0.018, 0.04), (0, 0, R(-10 * s)))
    sphere(f'Eye_{sd}_iris', 'iris', (0.046 * s, -0.126, 0.79), (0.022, 0.008, 0.026))
    sphere(f'Eye_{sd}_pupil', 'pupil', (0.045 * s, -0.132, 0.79), (0.011, 0.005, 0.014), seg=12)
    sphere(f'Eye_{sd}_shine', 'white', (0.038 * s, -0.135, 0.803), (0.006, 0.004, 0.006), seg=12)
    cone(f'Brow_{sd}', 'hair', (0.05 * s, -0.12, 0.84), 0.017, 0.005, 0.066, (0, R(42 if s > 0 else -76), 0))
    sphere(f'Sideburn_{sd}', 'hair', (0.105 * s, -0.045, 0.735), (0.03, 0.04, 0.06), seg=16)
    taper(f'Moustache_{sd}', 'hair', (0.006 * s, -0.137, 0.745), (0.075 * s, -0.118, 0.728), 0.019, 0.008)
    sphere(f'Cheekguard_{sd}', 'armor', (0.122 * s, -0.03, 0.765), (0.028, 0.07, 0.075))
sphere('Nose', 'skin', (0, -0.136, 0.767), (0.022, 0.022, 0.026))
sphere('Beard', 'hair', (0, -0.1, 0.69), (0.075, 0.055, 0.055))
sphere('Helm', 'armor', (0, 0.012, 0.835), (0.142, 0.137, 0.105))
torus('Helm_band', 'gold', (0, 0.0, 0.843), 0.134, 0.014, (R(-8), 0, 0), (1, 1.03, 1))
curve('Helm_ridge', 'gold', [(0, -0.09, 0.9), (0, 0.0, 0.945), (0, 0.1, 0.925), (0, 0.15, 0.87)], 0.016)
curve('Helm_plume', 'red', [(0, -0.07, 0.93), (0, 0.01, 1.0), (0, 0.11, 1.0), (0, 0.2, 0.93), (0, 0.25, 0.84)], 0.04, [0.5, 1.0, 1.1, 0.9, 0.4])


head_rig(('Head', 'Ear_', 'Eye_', 'Brow_', 'Sideburn_', 'Moustache_', 'Cheekguard_', 'Nose', 'Beard', 'Helm'))

# ---- halo of the Celestial faction, behind the head and facing the board camera
view = Vector((1, -1, 1.15)).normalized()
halo = torus('Halo', 'halo', tuple(Vector((0.02, 0.02, 0.93)) - view * 0.22), 0.25, 0.012)
halo.rotation_euler = view.to_track_quat('Z', 'Y').to_euler()

finish('ALD', skip=('Halo', 'Chest_sun', 'Shield_sun', 'Banner_sun', 'Shield_band', 'Shield_rim', 'Belt_buckle'))
