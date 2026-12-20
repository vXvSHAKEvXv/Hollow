# Hollow Crown - export the Grimble blockout as a test GLB with one animation ("Spin").
# Run inside grimble_cartoon.blend. Works on a temporary copy of the scene state and
# reverts the file afterwards, so the saved .blend is not changed.
import bpy, math, os

OUT = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', 'grimble_blockout_test.glb')

col = bpy.data.collections['Grimble_Blockout']
col.hide_viewport = False
col.hide_render = False

# Curves (bow, tail, string) -> meshes, so every part exports.
dg = bpy.context.evaluated_depsgraph_get()
for o in list(col.objects):
    if o.type == 'CURVE':
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        m = bpy.data.objects.new(o.name, me)
        m.matrix_world = o.matrix_world.copy()
        col.objects.link(m)
        bpy.data.objects.remove(o, do_unlink=True)

# One root, so a single animation moves the whole figure.
root = bpy.data.objects.new('Grimble_root', None)
col.objects.link(root)
for o in col.objects:
    if o is not root and o.parent is None:
        mw = o.matrix_world.copy()
        o.parent = root
        o.matrix_world = mw

prefs = bpy.context.preferences.edit
old_interp = prefs.keyframe_new_interpolation_type
prefs.keyframe_new_interpolation_type = 'LINEAR'
scn = bpy.context.scene
scn.frame_start, scn.frame_end = 1, 49
root.rotation_euler = (0, 0, 0)
root.keyframe_insert('rotation_euler', index=2, frame=1)
root.rotation_euler = (0, 0, 2 * math.pi)
root.keyframe_insert('rotation_euler', index=2, frame=49)
root.animation_data.action.name = 'Spin'
prefs.keyframe_new_interpolation_type = old_interp

for o in bpy.context.view_layer.objects:
    o.select_set(False)
for o in col.objects:
    o.select_set(True)
bpy.context.view_layer.objects.active = root

bpy.ops.export_scene.gltf(
    filepath=OUT, export_format='GLB', use_selection=True, export_apply=True,
    export_animations=True, export_cameras=False, export_lights=False, export_yup=True)
print('EXPORTED', OUT, os.path.getsize(OUT))

bpy.ops.wm.revert_mainfile()
