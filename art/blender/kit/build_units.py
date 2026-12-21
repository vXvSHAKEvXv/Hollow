# Builds unit models from Hollow Assets\units\<id>.py: render to units\<id>_render.png, save units\<id>.blend.
# Set UNITS = ['ashwolf', ...] (and optionally FOLDER = 'bosses') in the console before running. Appends results to units\build_log.txt.
import bpy, os, traceback, time
D = os.path.join(os.path.expanduser('~'), 'Documents', 'Hollow Assets', globals().get('FOLDER', 'units'))
log = []
for uid in UNITS:
    t = time.time()
    try:
        _src = os.path.join(D, f'{uid}.py')
        exec(compile(open(_src, encoding='utf-8').read(), _src, 'exec'), {'__name__': '__unit__'})
        sc = bpy.context.scene
        sc.render.filepath = os.path.join(D, f'{uid}_render.png')
        bpy.ops.render.render(write_still=True)
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, f'{uid}.blend'))
        tris = sum(len(o.data.polygons) for o in sc.objects if o.type == 'MESH')
        log.append(f'{uid}: ok {time.time() - t:.0f}s, {len(sc.objects)} objects')
    except Exception:
        log.append(f'{uid}: FAILED\n' + traceback.format_exc())
with open(os.path.join(D, 'build_log.txt'), 'a', encoding='utf-8') as f:
    f.write('\n'.join(log) + '\n')
print('\n'.join(log)); print('DONE')
