# biped_rig.py - the shared `biped_large` armature for Hollow Crown bipeds, plus helpers to attach a
# kit-built model to it, author the seven standard clips and export a game-ready GLB.
# Exec this file after hollow_toon_kit.py, in the same namespace (it uses col, scn, M and the kit helpers).
#
# Rigging approach: rigid parts. Every part of a kit-built model is parented to one bone, so no weight
# painting is needed and the cartoon "toy miniature" pieces move like a jointed figure.
#
# Bone names use underscores (three.js strips dots from node names). Character's left = +X (the figure
# faces -Y). Pose rotations are in each bone's local space: for upright bones +X leans forward; for bones
# that point down (legs, arms) +X swings the limb backward, so a forward swing is negative X.
import bpy, math, os
from mathutils import Vector

R = math.radians

# name, head, tail, parent
BONES = [
    ('root',        (0, 0, 0.0),        (0, 0.1, 0.0),       None),
    ('hips',        (0, 0, 0.33),       (0, 0, 0.42),        'root'),
    ('spine1',      (0, 0, 0.42),       (0, 0, 0.52),        'hips'),
    ('spine2',      (0, 0, 0.52),       (0, 0, 0.62),        'spine1'),
    ('neck',        (0, 0, 0.62),       (0, 0, 0.68),        'spine2'),
    ('head',        (0, 0, 0.68),       (0, 0, 0.92),        'neck'),
]
for s, sd in ((1, 'L'), (-1, 'R')):
    BONES += [
        (f'shoulder_{sd}',  (0.04 * s, 0, 0.6),    (0.15 * s, 0, 0.6),      'spine2'),
        (f'upper_arm_{sd}', (0.17 * s, 0, 0.58),   (0.22 * s, 0, 0.46),     f'shoulder_{sd}'),
        (f'forearm_{sd}',   (0.22 * s, 0, 0.46),   (0.2 * s, -0.08, 0.38),  f'upper_arm_{sd}'),
        (f'hand_{sd}',      (0.2 * s, -0.08, 0.38), (0.2 * s, -0.12, 0.35), f'forearm_{sd}'),
        (f'thigh_{sd}',     (0.085 * s, 0, 0.33),  (0.085 * s, 0, 0.2),     'hips'),
        (f'shin_{sd}',      (0.085 * s, 0, 0.2),   (0.085 * s, 0, 0.1),     f'thigh_{sd}'),
        (f'foot_{sd}',      (0.085 * s, 0, 0.1),   (0.085 * s, -0.1, 0.07), f'shin_{sd}'),
    ]
BONES += [
    ('prop_L', (0.2, -0.1, 0.365), (0.2, -0.1, 0.465), 'hand_L'),
    ('prop_R', (-0.2, -0.1, 0.365), (-0.2, -0.1, 0.465), 'hand_R'),
]
BONE_AT = {n: (Vector(h), Vector(t)) for n, h, t, p in BONES}
CLIPS = ('Idle', 'Move', 'Attack', 'Special', 'Hit', 'Death', 'Victory')
STILL_FRAMES = [('Idle', 31), ('Move', 8), ('Attack', 8), ('Special', 20), ('Hit', 3), ('Death', 21), ('Victory', 10)]


def _ctx():
    """A context override with a 3D viewport, so mode changes work when run from the Python console."""
    for win in bpy.context.window_manager.windows:
        for area in win.screen.areas:
            if area.type == 'VIEW_3D':
                region = next(r for r in area.regions if r.type == 'WINDOW')
                return bpy.context.temp_override(window=win, area=area, region=region)
    return bpy.context.temp_override()


def build_rig(name='Rig_biped_large'):
    global arm
    data = bpy.data.armatures.new(name)
    arm = bpy.data.objects.new(name, data)
    col.objects.link(arm)
    vl = bpy.context.view_layer
    for o in vl.objects: o.select_set(False)
    vl.objects.active = arm; arm.select_set(True)
    with _ctx():
        bpy.ops.object.mode_set(mode='EDIT')
    eb = data.edit_bones
    for n, h, t, p in BONES:
        b = eb.new(n); b.head = h; b.tail = t; b.roll = 0.0
        if p: b.parent = eb[p]; b.use_connect = False
    with _ctx():
        bpy.ops.object.mode_set(mode='OBJECT')
    for pb in arm.pose.bones: pb.rotation_mode = 'XYZ'
    arm.show_in_front = True
    vl.update()
    return arm


def attach(obj, bone):
    """Parent a part to a bone and keep it exactly where it is."""
    mw = obj.matrix_world.copy()
    obj.parent = arm; obj.parent_type = 'BONE'; obj.parent_bone = bone
    bpy.context.view_layer.update()
    obj.matrix_world = mw


def attach_all(rules, default='spine1'):
    """rules: list of (name prefix, bone). Every unparented part in the collection goes to the first rule
    that matches its name, else to `default`. Base parts (names starting 'Base_') stay unattached."""
    for o in list(col.objects):
        if o is arm or o.parent is not None or o.type not in ('MESH', 'CURVE') or o.name.startswith('Base_'):
            continue
        bone = next((b for pfx, b in rules if o.name.startswith(pfx)), default)
        attach(o, bone)


def aim(direction):
    """Pose value that points a bone along a world direction (x, y, z), whatever its parents are doing.
    The figure faces -Y, +Z is up and the character's right hand side is -X."""
    return ('aim', tuple(direction))


def _aim(pb, direction):
    pb.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update()
    cur = pb.matrix.to_3x3()                       # armature space = world (the armature is not moved)
    q = cur.col[1].normalized().rotation_difference(Vector(direction).normalized())
    pb.rotation_euler = (cur.inverted() @ q.to_matrix() @ cur).to_euler('XYZ')


def _pose(p):
    for pb in arm.pose.bones:
        pb.rotation_euler = (0, 0, 0); pb.location = (0, 0, 0)
    aims = {}
    for k, v in p.items():
        if k == 'hips_up':
            arm.pose.bones['hips'].location = (0, v, 0)      # bone-local Y is up for the hips
        elif isinstance(v, tuple) and v and v[0] == 'aim':
            aims[k] = v[1]
        else:
            arm.pose.bones[k].rotation_euler = tuple(R(a) for a in (v if isinstance(v, tuple) else (v, 0, 0)))
    for n, h, t, par in BONES:                       # parents first, so children aim from the posed parent
        if n in aims: _aim(arm.pose.bones[n], aims[n])
    bpy.context.view_layer.update()


def clip(name, keys):
    """keys: list of (frame, pose). A pose maps bone -> X degrees or (x, y, z) degrees; 'hips_up' raises
    the hips. Every bone is keyed on every key so clips never leak into each other."""
    act = bpy.data.actions.get(name)
    if act: bpy.data.actions.remove(act)
    act = bpy.data.actions.new(name); act.use_fake_user = True
    ad = arm.animation_data or arm.animation_data_create()
    ad.action = act
    for f, p in keys:
        _pose(p)
        for pb in arm.pose.bones:
            pb.keyframe_insert('rotation_euler', frame=f)
            pb.keyframe_insert('location', frame=f)
    track = ad.nla_tracks.new(); track.name = name
    track.strips.new(name, int(keys[0][0]), act)
    ad.action = None
    _pose({})
    return act


def standard_clips(prop_arm='R'):
    """The seven clips for an armed biped. `prop_arm` is the weapon side ('R' or 'L')."""
    w, o = prop_arm, ('L' if prop_arm == 'R' else 'R')
    stride = {'spine1': 6}
    clip('Idle', [(1, {}), (31, {'hips_up': 0.008, 'spine1': 2, 'head': -3, f'upper_arm_{w}': (0, 0, -3), f'upper_arm_{o}': (0, 0, 3)}), (61, {})])
    a = {**stride, 'thigh_L': -28, 'thigh_R': 25, 'shin_R': 20, f'upper_arm_{o}': 20, f'upper_arm_{w}': -15}
    b = {**stride, 'thigh_L': 25, 'shin_L': 20, 'thigh_R': -28, f'upper_arm_{o}': -20, f'upper_arm_{w}': 10}
    clip('Move', [(1, a), (4, {**stride, 'hips_up': 0.02}), (8, b), (11, {**stride, 'hips_up': 0.02}), (15, a)])
    clip('Attack', [(1, {}), (4, {'spine1': (-6, 0, -15), f'upper_arm_{w}': -150, f'forearm_{w}': -30}),
                    (8, {'spine1': (12, 0, 15), f'upper_arm_{w}': -60, f'forearm_{w}': -10, f'upper_arm_{o}': -30}), (13, {})])
    raise_ = {f'upper_arm_{w}': -170, f'upper_arm_{o}': -60, 'spine1': -8, 'head': -10}
    clip('Special', [(1, {}), (10, raise_), (16, {**raise_, 'spine1': -10}),
                     (20, {'spine1': 25, 'thigh_L': -30, 'shin_L': 40, f'upper_arm_{o}': -80, f'upper_arm_{w}': -70, 'hips_up': -0.04}), (29, {})])
    clip('Hit', [(1, {}), (3, {'spine1': (-14, 0, 6), 'head': -12, 'hips_up': -0.01, f'upper_arm_{o}': -25}), (7, {})])
    clip('Death', [(1, {}), (8, {'thigh_L': -50, 'shin_L': 90, 'thigh_R': -50, 'shin_R': 90, 'hips_up': -0.12, 'spine1': 20}),
                   (21, {'hips': -75, 'hips_up': -0.22, 'thigh_L': -80, 'shin_L': 60, 'thigh_R': -70, 'shin_R': 50,
                         'upper_arm_L': (-40, 0, 30), 'upper_arm_R': (-40, 0, -30)})])
    clip('Victory', [(1, {}), (10, {f'upper_arm_{w}': -175, 'hips_up': 0.03, 'head': -12}), (20, {f'upper_arm_{w}': -170}),
                     (30, {f'upper_arm_{w}': -175, 'hips_up': 0.03, 'head': -12}), (46, {f'upper_arm_{w}': -175, 'head': -8})])


def curves_to_meshes():
    """Replace every curve part with an equivalent mesh (needed before merging)."""
    dg = bpy.context.evaluated_depsgraph_get()
    for o in list(col.objects):
        if o.type != 'CURVE': continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        name, mw = o.name, o.matrix_world.copy()
        bpy.data.objects.remove(o, do_unlink=True)
        n = bpy.data.objects.new(name, me); col.objects.link(n)
        n.matrix_world = mw


def merge_by_bone(detail_prefixes=()):
    """Join the parts on each bone into one mesh, so a unit costs a few draw calls instead of dozens.
    Parts whose names start with a detail prefix go into a separate 'Detail_<bone>' mesh that gets no
    ink outline; everything else becomes 'Body_<bone>'. Modifiers are applied first."""
    dg = bpy.context.evaluated_depsgraph_get()
    groups = {}
    for o in list(col.objects):
        if o.parent is not arm or o.type != 'MESH': continue
        if o.modifiers:
            me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
            o.modifiers.clear(); o.data = me
        detail = o.name.startswith(tuple(detail_prefixes))
        groups.setdefault((o.parent_bone, detail), []).append(o)
    for (bone, detail), objs in groups.items():
        head = objs[0]
        if len(objs) > 1:
            with bpy.context.temp_override(active_object=head, object=head, selected_objects=objs, selected_editable_objects=objs):
                bpy.ops.object.join()
        head.name = f"{'Detail' if detail else 'Body'}_{bone}"
        for p in head.data.polygons: p.use_smooth = True
    bpy.context.view_layer.update()


def triangle_count():
    n = 0
    for o in col.objects:
        if o.parent is arm and o.type == 'MESH':
            n += sum(len(p.vertices) - 2 for p in o.data.polygons)
    return n


def _flat_material(m):
    """A plain Principled copy of a kit toon material, which glTF can export."""
    flat = bpy.data.materials.get(m.name + '_flat') or bpy.data.materials.new(m.name + '_flat')
    flat.use_nodes = True
    b = flat.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = tuple(m.diffuse_color)
    b.inputs['Roughness'].default_value = 0.8
    b.inputs['Metallic'].default_value = 0.0
    glow = [n for n in (m.node_tree.nodes if m.node_tree else []) if n.type == 'EMISSION' and not n.inputs[0].is_linked]
    if glow:
        for k in ('Emission Color', 'Emission'):
            if k in b.inputs: b.inputs[k].default_value = tuple(glow[0].inputs[0].default_value); break
        if 'Emission Strength' in b.inputs: b.inputs['Emission Strength'].default_value = min(3.0, glow[0].inputs[1].default_value)
    return flat


def export_glb(path):
    """Export the rig and every attached part as a GLB with all clips. Kit toon materials are swapped for
    flat copies during the export (the game rebuilds the toon bands and outlines), then restored."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    parts = [o for o in col.objects if o.parent is arm]
    swaps = []
    for o in parts:
        for i, m in enumerate(o.data.materials if o.data else []):
            if m and not m.name.endswith('_flat') and m.name != getattr(INK, 'name', None):
                swaps.append((o, i, m)); o.data.materials[i] = _flat_material(m)
    vl = bpy.context.view_layer
    for o in vl.objects: o.select_set(False)
    arm.select_set(True)
    for o in parts: o.select_set(True)
    vl.objects.active = arm
    try:
        bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_apply=False,
                                  export_animations=True, export_cameras=False, export_lights=False, export_yup=True)
    finally:
        for o, i, m in swaps: o.data.materials[i] = m
    print('EXPORTED', path, os.path.getsize(path))


def render_clip_stills(folder, prefix, res=512):
    """One still per clip at its most telling frame, for a quick visual check of the poses."""
    sc = scn; old = (sc.render.resolution_x, sc.render.filepath)
    sc.render.resolution_x = sc.render.resolution_y = res
    ad = arm.animation_data
    tracks = {t.name: t for t in ad.nla_tracks}
    for t in tracks.values(): t.mute = True
    for name, frame in STILL_FRAMES:
        tracks[name].mute = False
        sc.frame_set(frame)
        sc.render.filepath = os.path.join(folder, f'{prefix}_{name}.png')
        bpy.ops.render.render(write_still=True)
        tracks[name].mute = True
    for t in tracks.values(): t.mute = False
    sc.frame_set(1)
    sc.render.resolution_x = sc.render.resolution_y = old[0]; sc.render.filepath = old[1]
