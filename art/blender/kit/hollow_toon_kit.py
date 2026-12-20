# hollow_toon_kit.py - shared building blocks for Hollow Crown cartoon unit models (Blender 5.x).
# Proven on Grimble and Aldric. A unit script exec()s this file into its own namespace, then:
#   start_unit('Aldric')            -> fresh scene + collection (globals scn, col)
#   materials({...})                -> toon materials dict (global M) + ink material (global INK)
#   ... build parts with sphere/cyl/cone/taper/torus/curve/box/coin/sun_emblem ...
#   head_rig(('Head', 'Eye_', ...))  -> bigger head, tilted up and turned toward the board camera
#   finish('ALD', skip=(...))        -> ink outlines, lights, world, camera, render + viewport settings
# Conventions: 1 unit = 1 board tile, base 0.85 wide with its top at z=0.062, figure faces -Y,
# board camera looks from (+x, -y, up), so the viewer's left is -x.
import bpy, math
from mathutils import Vector

R = math.radians


def srgb(h):
    h = h.lstrip('#'); return [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]

def lin(c):
    return (*[x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c], 1.0)

def hexc(h): return lin(srgb(h))

def shade(h, kind):
    c = srgb(h)
    if kind == 'dark':   # cool, purple-leaning shadow
        t = (0.28, 0.16, 0.42); c = [(x * 0.62) * 0.75 + tt * 0.25 * 0.62 for x, tt in zip(c, t)]
    else:                # warm highlight
        t = (1.0, 0.95, 0.78); c = [min(1, x * 0.8 + tt * 0.2 + 0.04) for x, tt in zip(c, t)]
    return lin(c)

def ramp_node(nt, stops):
    r = nt.nodes.new('ShaderNodeValToRGB'); cr = r.color_ramp; cr.interpolation = 'CONSTANT'
    cr.elements[0].position, cr.elements[0].color = stops[0]
    cr.elements[1].position, cr.elements[1].color = stops[1]
    for p, c in stops[2:]:
        e = cr.elements.new(p); e.color = c
    return r

def glossy(nt):
    for idn in ('ShaderNodeBsdfGlossy', 'ShaderNodeBsdfAnisotropic'):
        try: return nt.nodes.new(idn)
        except Exception: pass

def toon(name, col, spec=0.0, glow=None, gs=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    dif = nt.nodes.new('ShaderNodeBsdfDiffuse'); dif.inputs[0].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new('ShaderNodeShaderToRGB'); nt.links.new(dif.outputs[0], s2r.inputs[0])
    rmp = ramp_node(nt, [(0.0, shade(col, 'dark')), (0.14, hexc(col)), (0.8, shade(col, 'light'))])
    nt.links.new(s2r.outputs[0], rmp.inputs[0])
    em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(rmp.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.0
    sh = em.outputs[0]
    extras = []
    if spec:
        g = glossy(nt)
        if g:
            if 'Roughness' in g.inputs: g.inputs['Roughness'].default_value = 0.22
            s2 = nt.nodes.new('ShaderNodeShaderToRGB'); nt.links.new(g.outputs[0], s2.inputs[0])
            r2 = ramp_node(nt, [(0.0, (0, 0, 0, 1)), (0.55, (spec, spec, spec * 0.9, 1))])
            nt.links.new(s2.outputs[0], r2.inputs[0])
            e2 = nt.nodes.new('ShaderNodeEmission'); nt.links.new(r2.outputs[0], e2.inputs[0])
            extras.append(e2.outputs[0])
    if glow:
        e3 = nt.nodes.new('ShaderNodeEmission'); e3.inputs[0].default_value = hexc(glow); e3.inputs[1].default_value = gs
        extras.append(e3.outputs[0])
    for x in extras:
        add = nt.nodes.new('ShaderNodeAddShader'); nt.links.new(sh, add.inputs[0]); nt.links.new(x, add.inputs[1]); sh = add.outputs[0]
    nt.links.new(sh, out.inputs['Surface'])
    m.diffuse_color = hexc(col)
    return m

def ink():
    m = bpy.data.materials.get('HC_ink') or bpy.data.materials.new('HC_ink')
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); em = nt.nodes.new('ShaderNodeEmission')
    em.inputs[0].default_value = hexc('#1c0f14'); em.inputs[1].default_value = 1.0
    nt.links.new(em.outputs[0], out.inputs['Surface'])
    m.use_backface_culling = True
    try: m.use_backface_culling_shadow = True
    except Exception: pass
    m.diffuse_color = hexc('#1c0f14')
    return m


def start_unit(name):
    """Build in a fresh scene called `name`. Other scenes are dropped from this session (save first);
    their .blend files on disk are not touched."""
    global scn, col
    old_scenes = list(bpy.data.scenes)
    scn = bpy.data.scenes.get(name) or bpy.data.scenes.new(name)
    bpy.context.window.scene = scn
    for s in old_scenes:
        if s is not scn: bpy.data.scenes.remove(s, do_unlink=True)
    try: bpy.data.orphans_purge(do_recursive=True)
    except Exception: pass
    cname = name + '_Cartoon'
    old = bpy.data.collections.get(cname)
    if old:
        for o in list(old.all_objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(old)
    col = bpy.data.collections.new(cname)
    scn.collection.children.link(col)
    return scn, col

def materials(spec, prefix):
    """spec = {key: (hex, spec=0.0, glow_hex=None, glow_strength=0.0)} -> global M of toon materials."""
    global M, INK
    M = {}
    for k, v in spec.items():
        v = v if isinstance(v, tuple) else (v,)
        M[k] = toon(f'{prefix}_{k}', *v)
    INK = ink()
    return M

def put(o, m, name):
    o.name = name
    for c in list(o.users_collection): c.objects.unlink(o)
    col.objects.link(o)
    o.data.materials.clear(); o.data.materials.append(M[m])
    if o.type == 'MESH':
        for p in o.data.polygons: p.use_smooth = True
    return o

# DETAIL scales every helper's mesh resolution. 1.0 = render quality (the commander portraits);
# game models use about 0.3 to stay inside the triangle budget. Set it before building.
DETAIL = 1.0
def _n(base, lo):
    return max(lo, int(round(base * DETAIL / 2)) * 2)

def sphere(name, m, loc, scale, rot=(0, 0, 0), seg=32):
    seg = _n(seg, 8)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=max(4, seg // 2), radius=1, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale
    return put(o, m, name)

def cyl(name, m, loc, r, depth, rot=(0, 0, 0), verts=40):
    bpy.ops.mesh.primitive_cylinder_add(vertices=_n(verts, 8), radius=r, depth=depth, location=loc, rotation=rot)
    return put(bpy.context.active_object, m, name)

def cone(name, m, loc, r1, r2, depth, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_cone_add(vertices=_n(32, 8), radius1=r1, radius2=r2, depth=depth, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale
    return put(o, m, name)

def taper(name, m, a, b, r1, r2, cap=True):
    """Tapered limb from a (radius r1) to b (radius r2), with rounded ends."""
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=_n(24, 8), radius1=r1, radius2=r2, depth=d.length, location=(a + b) / 2)
    o = bpy.context.active_object; o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    put(o, m, name)
    if cap:
        sphere(name + '_capA', m, tuple(a), (r1, r1, r1), seg=20)
        sphere(name + '_capB', m, tuple(b), (r2, r2, r2), seg=20)
    return o

def torus(name, m, loc, Rm, r, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=Rm, minor_radius=r, major_segments=_n(48, 12), minor_segments=_n(12, 4), location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = scale
    return put(o, m, name)

def curve(name, m, pts, bevel, radii=None, kind='NURBS'):
    cd = bpy.data.curves.new(name, 'CURVE'); cd.dimensions = '3D'
    cd.bevel_depth = bevel; cd.bevel_resolution = max(1, int(6 * DETAIL)); cd.use_fill_caps = True
    sp = cd.splines.new(kind); sp.points.add(len(pts) - 1)
    for i, (p, c) in enumerate(zip(sp.points, pts)):
        p.co = (*c, 1); p.radius = radii[i] if radii else 1.0
    if kind == 'NURBS': sp.use_endpoint_u = True; sp.order_u = min(4, len(pts)); sp.resolution_u = max(4, int(16 * DETAIL))
    o = bpy.data.objects.new(name, cd); col.objects.link(o); cd.materials.append(M[m])
    return o

def coin(name, loc, rot=(0, 0, 0), r=0.035):
    return cyl(name, 'coin', loc, r, r * 0.28, rot, 28)

def box(name, m, loc, size, rot=(0, 0, 0), bevel=0.01):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.active_object; o.scale = size
    put(o, m, name)
    for p in o.data.polygons: p.use_smooth = False
    bv = o.modifiers.new('Bevel', 'BEVEL'); bv.width = bevel; bv.segments = 2
    return o

def parent_keep(child, par):
    mw = child.matrix_world.copy(); child.parent = par; child.matrix_world = mw

def sun_emblem(prefix, center, r, ray_len, mat='gold'):
    """A gold sun: disc + 8 rays, lying in the XZ plane (facing -Y) around `center`."""
    c = Vector(center)
    parts = [cyl(prefix + '_disc', mat, tuple(c), r, 0.012, (R(90), 0, 0), 32)]
    for i in range(8):
        a = i * math.pi / 4
        d = Vector((math.cos(a), 0, math.sin(a)))
        ray = cone(f'{prefix}_ray_{i}', mat, tuple(c + d * (r + ray_len * 0.5)), r * 0.35, 0.0, ray_len)
        ray.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); ray.scale = (1, 0.35, 1)
        parts.append(ray)
    return parts


def ally_base(top_key, rim_key='rim'):
    """The standard round base: bevelled ally-green rim + a top disc in the unit's ground material."""
    cyl('Base_rim', rim_key, (0, 0, 0.03), 0.425, 0.06, verts=96)
    bpy.context.active_object.modifiers.new('Bevel', 'BEVEL').width = 0.012
    cyl('Base_top', top_key, (0, 0, 0.061), 0.405, 0.004, verts=96)

def grass_tufts(spots, mat='grass'):
    for i, (x, y, rz) in enumerate(spots):
        for k, (dx, dy, tilt) in enumerate([(0, 0, 0), (0.015, 0.01, 18), (-0.014, 0.008, -18)]):
            cone(f'Base_grass_{i}_{k}', mat, (x + dx, y + dy, 0.09), 0.012, 0.0, 0.06, (R(tilt), R(tilt * 0.6), rz))

def head_rig(head_parts, pivot=(0, -0.01, 0.64), scale=1.15, rot=(-12, 0, 20)):
    """Parent every object whose name starts with one of `head_parts` to a neck pivot, then enlarge the head
    and tilt it up and toward the board camera so the face reads from above."""
    neck = bpy.data.objects.new('Head_pivot', None); col.objects.link(neck)
    neck.location = pivot
    bpy.context.view_layer.update()
    for o in list(col.objects):
        if o is not neck and o.parent is None and o.name.startswith(tuple(head_parts)) and o.name != 'Head_pivot':
            o.parent = neck; o.matrix_parent_inverse = neck.matrix_world.inverted()
    neck.scale = (scale, scale, scale)
    neck.rotation_euler = tuple(R(a) for a in rot)
    bpy.context.view_layer.update()
    return neck

def finish(prefix, skip=()):
    """Ink outlines on every part not in `skip` (name prefixes), then lights, world, camera and render settings."""
    SKIP = ('Eye_', 'Base_grass', 'Base_top') + tuple(skip)
    sc = scn
    for o in list(col.objects):
        if o.name.startswith(SKIP) or o.name.endswith(('_capA', '_capB')) or o.type not in ('MESH', 'CURVE'):
            continue
        size = max(o.dimensions)
        w = min(0.007, max(0.0025, size * 0.035))
        try:
            n = len(o.data.materials)              # the ink slot's index: every shell face maps to it
            o.data.materials.append(INK)
            sol = o.modifiers.new('Ink', 'SOLIDIFY')
            sol.thickness = w; sol.offset = 1.0; sol.use_flip_normals = True
            sol.material_offset = n; sol.use_rim = False
        except Exception as e:
            print('no outline for', o.name, e)
    
    for n in (f'{prefix}_Key', f'{prefix}_Fill', f'{prefix}_Rim'):
        o = bpy.data.objects.get(n)
        if o: bpy.data.objects.remove(o, do_unlink=True)
    
    def sun(name, colr, energy, direction, angle=0.1):
        ld = bpy.data.lights.new(name, 'SUN'); ld.color = hexc(colr)[:3]; ld.energy = energy; ld.angle = angle
        o = bpy.data.objects.new(name, ld); bpy.context.scene.collection.objects.link(o)
        o.rotation_euler = Vector(direction).normalized().to_track_quat('-Z', 'Y').to_euler()
        return o
    
    sun(f'{prefix}_Key', '#ffd9a0', 4.0, (0.6, 0.6, -1.0), 0.15)
    sun(f'{prefix}_Fill', '#3a4a6a', 0.6, (-0.7, -0.5, -0.4), 1.0)
    sun(f'{prefix}_Rim', '#ffc27a', 1.5, (0.1, -1.0, -0.35), 0.1)
    
    sc = scn
    w = sc.world or bpy.data.worlds.new('World'); sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes.get('Background')
    if bg: bg.inputs[0].default_value = hexc('#0c0a0e'); bg.inputs[1].default_value = 1.0
    
    cam = bpy.data.objects.get('Camera')
    if not cam:
        cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam)
    cam.data.type = 'ORTHO'; cam.data.ortho_scale = 1.45
    target = Vector((0, 0, 0.52))
    cam.location = target + Vector((1, -1, 1.15)).normalized() * 6
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
    sc.camera = cam
    
    for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try: sc.render.engine = eng; break
        except Exception: pass
    sc.render.resolution_x = sc.render.resolution_y = 1024
    sc.render.film_transparent = True
    try: sc.view_settings.view_transform = 'Standard'
    except Exception: pass
    
    for scr in bpy.data.screens:
        for a in scr.areas:
            if a.type == 'VIEW_3D':
                sp = a.spaces.active
                sp.shading.type = 'RENDERED'; sp.overlay.show_overlays = False
                sp.region_3d.view_perspective = 'CAMERA'
    
    print(scn.name, 'built:', len(col.all_objects), 'objects')
