# hollow_unit_parts.py - reusable body parts for Hollow Crown unit models, built on hollow_toon_kit.py.
# A unit script execs the kit, then this file, then calls start_unit/materials as usual.
# Every helper uses the kit's conventions: figure faces -Y, viewer's left is -x, sides s = -1 (L) / +1 (R).
# Material keys the helpers expect when used: 'white', 'pupil' (eyes); others are passed in.

SIDES = ((-1, 'L'), (1, 'R'))


def eyes(iris, x=0.048, y=-0.112, z=0.795, w=0.034, h=0.04, look=0.0, pupil=True, toe_in=10):
    """Cartoon eyes: white, iris, pupil, shine. (x, y, z) is the centre of the viewer's right eye's white;
    the left mirrors it. look shifts iris and pupil sideways (+ = toward +x)."""
    for s, sd in SIDES:
        sphere(f'Eye_{sd}_white', 'white', (x * s, y, z), (w, 0.018, h), (0, 0, R(-toe_in * s)))
        sphere(f'Eye_{sd}_iris', iris, (x * s - 0.002 * s + look, y - 0.014, z - 0.004), (w * 0.66, 0.008, h * 0.66))
        if pupil:
            sphere(f'Eye_{sd}_pupil', 'pupil', (x * s - 0.003 * s + look, y - 0.02, z - 0.004), (w * 0.33, 0.005, h * 0.36), seg=12)
        sphere(f'Eye_{sd}_shine', 'white', (x * s - 0.01 * s + look, y - 0.023, z + h * 0.3), (w * 0.18, 0.004, w * 0.18), seg=12)


def glow_eyes(m, x=0.045, y=-0.13, z=0.79, w=0.026, h=0.02, socket=None):
    """Glowing eyes for skulls, golems and wraiths: an optional dark socket and an emissive light."""
    for s, sd in SIDES:
        if socket:
            sphere(f'Eye_{sd}_socket', socket, (x * s, y + 0.008, z), (w * 1.35, 0.014, h * 1.5))
        sphere(f'Eye_{sd}_glow', m, (x * s, y - 0.004, z), (w, 0.01, h))


def brows(m, x_in=0.022, x_out=0.085, y=-0.12, z_in=0.832, z_out=0.85, r=0.013):
    """Brows as short tapered bars from the inner end to the outer end. z_in < z_out reads stern,
    z_in > z_out reads kind or worried."""
    for s, sd in SIDES:
        taper(f'Brow_{sd}', m, (x_in * s, y, z_in), (x_out * s, y + 0.012, z_out), r, r * 0.65)


def human_head(skin, hair, iris, c=(0, -0.01, 0.78), mood='stern', ears=True, nose=True):
    """Round cartoon head with ears, eyes, brows and nose, centred at c (the template's proportions)."""
    cx, cy, cz = c
    sphere('Head', skin, c, (0.125, 0.12, 0.135))
    if ears:
        for s, sd in SIDES:
            sphere(f'Ear_{sd}', skin, (cx + 0.125 * s, cy + 0.01, cz - 0.005), (0.02, 0.03, 0.035), seg=16)
    eyes(iris, 0.048, cy - 0.102, cz + 0.015)
    if mood == 'stern':
        brows(hair, y=cy - 0.112, z_in=cz + 0.05, z_out=cz + 0.068)
    else:
        brows(hair, y=cy - 0.112, z_in=cz + 0.07, z_out=cz + 0.06)
    if nose:
        sphere('Nose', skin, (cx, cy - 0.126, cz - 0.013), (0.022, 0.022, 0.026))


def smile(m, c=(0, -0.128, 0.735), w=0.03, depth=0.012, r=0.007):
    """A small curved mouth."""
    cx, cy, cz = c
    curve('Mouth', m, [(cx - w, cy + 0.004, cz + depth * 0.4), (cx, cy - 0.002, cz - depth), (cx + w, cy + 0.004, cz + depth * 0.4)], r)


def bow(prefix, wood, string, grip, half=0.33, bend=0.1, turn=25, tip=None):
    """A long bow held upright at `grip` (the hand), bowed toward the viewer, turned `turn` degrees about Z
    so it faces the board camera. Returns the parts, parented to a pivot."""
    pts = [(0, bend * 0.15, half), (0, -bend * 0.55, half * 0.55), (0, -bend, 0), (0, -bend * 0.55, -half * 0.55), (0, bend * 0.15, -half)]
    limb = curve(prefix + '_limb', wood, pts, 0.016, [0.45, 0.9, 1.1, 0.9, 0.45])
    st = curve(prefix + '_string', string, [pts[0], (0, bend * 0.35, 0), pts[-1]], 0.003, kind='POLY')
    parts = [limb, st]
    if tip:
        for k, z in (('top', half), ('bot', -half)):
            parts.append(sphere(f'{prefix}_tip_{k}', tip, (0, bend * 0.15, z), (0.018, 0.018, 0.018), seg=16))
    piv = bpy.data.objects.new(prefix + '_pivot', None); col.objects.link(piv)
    for p in parts:
        p.parent = piv
    piv.location = grip
    piv.rotation_euler = (0, R(6), R(turn))
    return parts


def arm(prefix, m, shoulder, elbow, hand, r1=0.045, r2=0.038, hand_m=None, hand_r=0.042, joint=None):
    """Upper and lower arm tapers, an optional elbow joint and a round hand."""
    taper(prefix + '_upper', m, shoulder, elbow, r1, (r1 + r2) / 2)
    taper(prefix + '_lower', m, elbow, hand, (r1 + r2) / 2, r2)
    if joint:
        sphere(prefix + '_elbow', joint, elbow, (r1 * 0.75,) * 3, seg=16)
    sphere(prefix + '_hand', hand_m or m, hand, (hand_r, hand_r, hand_r), seg=20)


def legs(m, boot, hip_x=0.075, hip_z=0.3, foot_z=0.1, foot_m=None, r1=0.05, r2=0.042, toe=None):
    """Two straight legs with rounded boots pointing at the viewer."""
    for s, sd in SIDES:
        taper(f'Leg_{sd}', m, (hip_x * s, 0.0, hip_z), (hip_x * s * 1.05, -0.005, foot_z + 0.04), r1, r2)
        sphere(f'Boot_{sd}', boot, (hip_x * s * 1.05, -0.035, foot_z), (0.058, 0.09, 0.045))
        if toe:
            sphere(f'Boot_{sd}_toe', toe, (hip_x * s * 1.05, -0.11, foot_z), (0.034, 0.026, 0.03), seg=16)


def quiver(prefix, m, top, fletch, base, n=3, tilt=(R(-20), R(15), 0)):
    """A quiver on the back from `base` (bottom) upward, with n arrow fletchings poking out the top."""
    base, top = Vector(base), Vector(top)
    taper(prefix, m, tuple(base), tuple(top), 0.042, 0.048)
    d = (top - base).normalized()
    for i in range(n):
        off = Vector(((i - (n - 1) / 2) * 0.022, 0.0, 0.0))
        cone(f'{prefix}_fletch_{i}', fletch, tuple(top + d * 0.05 + off), 0.018, 0.004, 0.07, tuple(d.to_track_quat('Z', 'Y').to_euler()))


def robe(m, hem_m, top=0.62, bottom=0.13, r_bot=0.2, r_top=0.12, y=0.0, rags=0, name='Robe'):
    """A flared robe or cloak from `bottom` to `top`, with a trim ring at the hem and optional ragged points."""
    cone(name, m, (0, y, (top + bottom) / 2), r_bot, r_top, top - bottom)
    torus(name + '_hem', hem_m, (0, y, bottom + 0.012), r_bot - 0.004, 0.009)
    for i in range(rags):
        a = R(-70 + i * 140 / max(1, rags - 1))
        cone(f'{name}_rag_{i}', m, (r_bot * 0.96 * math.sin(a), y - r_bot * 0.96 * math.cos(a), bottom - 0.02), 0.03, 0.0, 0.06, (R(180), 0, 0))


def hood(m, dark, c=(0, -0.01, 0.8), r=0.15, tip=True, name='Hood'):
    """A deep hood around a head centred at c, with a shadowed opening facing the viewer."""
    cx, cy, cz = c
    sphere(name, m, (cx, cy + 0.03, cz), (r, r, r * 1.03))
    sphere(name + '_dark', dark, (cx, cy - 0.045, cz - 0.01), (r * 0.77, r * 0.53, r * 0.83))
    if tip:
        cone(name + '_tip', m, (cx, cy + 0.13, cz + 0.1), r * 0.42, 0.0, r * 1.05, (R(-58), 0, 0))


def skull(bone, glow, c=(0, -0.075, 0.79), socket='pupil', teeth='white', jaw=True):
    """A cartoon skull face: cranium, jaw, teeth, glowing eyes in dark sockets and a nose hole."""
    cx, cy, cz = c
    sphere('Skull', bone, c, (0.095, 0.085, 0.1))
    if jaw:
        box('Jaw', bone, (cx, cy - 0.035, cz - 0.075), (0.075, 0.05, 0.035), bevel=0.012)
        for i in range(4):
            box(f'Tooth_{i}', teeth, (cx - 0.024 + i * 0.016, cy - 0.062, cz - 0.057), (0.011, 0.006, 0.014), bevel=0.002)
    glow_eyes(glow, x=0.036, y=cy - 0.077, z=cz + 0.005, w=0.018, h=0.02, socket=socket)
    cone('Nose_hole', socket, (cx, cy - 0.083, cz - 0.028), 0.012, 0.0, 0.022, (R(180), 0, 0), (1, 0.4, 1))


def wings(m, tip_m=None, root=(0, 0.1, 0.6), span=0.32, n=4, up=35, fan=22, back=0.35, width=0.04, prefix='Wing'):
    """Feathered wings: n long feathers per side fanned from `root`, sweeping outward and back."""
    rx, ry, rz = root
    for s, sd in SIDES:
        for i in range(n):
            a = R(up - i * fan)
            ln = span * (1.0 - i * 0.14)
            d = Vector((s * math.cos(a), back, math.sin(a))).normalized()
            c = Vector((rx + 0.04 * s, ry, rz)) + d * (ln / 2)
            q = d.to_track_quat('X', 'Z').to_euler()
            sphere(f'{prefix}_{sd}_{i}', tip_m if (tip_m and i == 0) else m, tuple(c), (ln / 2, width * (1 - i * 0.1), 0.012), tuple(q), seg=20)


def staff(prefix, wood, a, b, r=0.012, top=None, top_r=0.04):
    """A staff from a (bottom) to b (top), with an optional glowing orb on top."""
    a, b = Vector(a), Vector(b)
    taper(prefix, wood, tuple(a), tuple(b), r, r * 0.9, cap=False)
    if top:
        d = (b - a).normalized()
        sphere(prefix + '_orb', top, tuple(b + d * top_r * 0.9), (top_r, top_r, top_r), seg=24)


def horns(m, c=(0, -0.01, 0.88), spread=0.08, length=0.1, out=35, tilt=-15, r=0.024, prefix='Horn'):
    """A pair of cone horns on the head, pointing up and outward."""
    cx, cy, cz = c
    for s, sd in SIDES:
        cone(f'{prefix}_{sd}', m, (cx + spread * s, cy, cz), r, 0.0, length, (R(tilt), R(out * s), 0))


def pointed_ears(m, c=(0, -0.01, 0.785), x=0.125, length=0.1, inner=None, up=12):
    """Long elf or fae ears pointing sideways and a little up."""
    cx, cy, cz = c
    for s, sd in SIDES:
        cone(f'Ear_{sd}', m, (cx + x * s, cy + 0.01, cz), 0.026, 0.0, length, (0, R((90 - up) * s), 0), (1, 0.5, 1))
        if inner:
            cone(f'Ear_{sd}_inner', inner, (cx + x * s, cy - 0.004, cz), 0.015, 0.0, length * 0.75, (0, R((90 - up) * s), 0), (1, 0.25, 1))


def quad(fur, belly, paw, length=0.24, height=0.34, width=0.14, leg_x=0.085, front_y=-0.16, back_y=0.2, leg_r=0.045, foot_z=0.09, chest=True):
    """A four-legged body facing -Y: torso, chest, belly, haunches and four legs with paws."""
    sphere('Body', fur, (0, 0.04, height), (width, length, width * 0.95))
    if chest:
        sphere('Chest', fur, (0, front_y + 0.03, height + 0.05), (width * 0.97, 0.13, width * 1.05))
    sphere('Belly', belly, (0, 0.02, height - width * 0.6), (width * 0.7, length * 0.75, 0.06))
    for s, sd in SIDES:
        sphere(f'Haunch_{sd}', fur, (leg_x * 1.12 * s, back_y, height - 0.02), (0.075, 0.11, 0.11))
        taper(f'Fleg_{sd}', fur, (leg_x * s, front_y, height), (leg_x * s * 1.03, front_y - 0.03, foot_z + 0.02), leg_r, leg_r * 0.78)
        sphere(f'Fpaw_{sd}', paw, (leg_x * s * 1.03, front_y - 0.06, foot_z), (leg_r, leg_r * 1.35, 0.03))
        taper(f'Hleg_{sd}', fur, (leg_x * 1.1 * s, back_y + 0.02, height - 0.04), (leg_x * 1.05 * s, back_y + 0.02, foot_z + 0.02), leg_r * 1.05, leg_r * 0.78)
        sphere(f'Hpaw_{sd}', paw, (leg_x * 1.05 * s, back_y - 0.01, foot_z), (leg_r, leg_r * 1.35, 0.03))


def axe(prefix, haft, blade, a, b, size=0.12, edge=None, turn=25):
    """A big axe: haft from a (bottom) to b (top) with a wedge blade near the top, its flat side turned toward
    the camera (`turn` degrees about Z) and its wide cutting edge facing outward."""
    from mathutils import Matrix
    a, b = Vector(a), Vector(b)
    taper(prefix + '_haft', haft, tuple(a), tuple(b), 0.016, 0.014)
    d = (b - a).normalized()
    side = Vector((math.cos(R(turn)), math.sin(R(turn)), 0))
    side = (side - d * side.dot(d)).normalized()
    n = d.cross(side).normalized()
    rot = Matrix((d, n, -side)).transposed().to_euler()
    c = b - d * size * 0.55 + side * size * 0.42
    bpy.ops.mesh.primitive_cone_add(vertices=_n(24, 8), radius1=size * 0.62, radius2=size * 0.14, depth=size * 0.75, location=tuple(c), rotation=tuple(rot))
    o = bpy.context.active_object; o.scale = (1, 0.13, 1); put(o, blade, prefix + '_blade')
    if edge:
        sphere(prefix + '_edge', edge, tuple(c + side * size * 0.38), (size * 0.62, 0.012, size * 0.05), tuple(Matrix((d, n, side)).transposed().to_euler()), seg=16)


def dagger(prefix, blade, grip, hand, direction=(0, -0.3, 1), length=0.16):
    """A short blade held in a hand, pointing along `direction`."""
    h = Vector(hand); d = Vector(direction).normalized()
    taper(prefix + '_grip', grip, tuple(h - d * 0.03), tuple(h + d * 0.03), 0.01, 0.01, cap=False)
    taper(prefix + '_blade', blade, tuple(h + d * 0.035), tuple(h + d * (0.035 + length)), 0.02, 0.003, cap=False)
