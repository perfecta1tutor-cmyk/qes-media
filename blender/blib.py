"""Blender helper library for QES story Shorts (pip bpy, Workbench). Derived from qes-media/blender/salah_test.py."""
import bpy, math, os
from mathutils import Vector, Quaternion

FPS = 25
def F(sec): return int(round(sec * FPS)) + 1

def setup(w=720, h=1280, frames=1000, world='#5E7775'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'BLENDER_WORKBENCH'
    sh = S.display.shading
    sh.light = 'FLAT'; sh.color_type = 'MATERIAL'
    sh.show_shadows = True; sh.shadow_intensity = 0.35
    sh.show_cavity = True; sh.cavity_type = 'BOTH'
    sh.show_object_outline = True; sh.object_outline_color = (0.12, 0.1, 0.09)
    sh.show_specular_highlight = False
    S.display.render_aa = os.environ.get('AA', '8')
    S.view_settings.view_transform = 'Standard'
    S.render.resolution_x, S.render.resolution_y = w, h
    S.render.fps = FPS; S.frame_start, S.frame_end = 1, frames
    wd = bpy.data.worlds.new('w'); S.world = wd; wd.use_nodes = True
    wd.node_tree.nodes['Background'].inputs['Color'].default_value = (*srgb(world), 1)
    S.render.image_settings.file_format = 'PNG'
    bpy.ops.object.light_add(type='SUN', location=(2, -3, 5))
    sun = bpy.context.object; sun.data.energy = 2.4
    sun.rotation_euler = (math.radians(50), math.radians(-15), math.radians(150))
    return S

def raw(hx):
    hx = hx.lstrip('#'); return tuple(int(hx[i:i+2], 16) / 255 for i in (0, 2, 4))
def srgb(hx):
    c = raw(hx); return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)
_M = {}
def mat(hx):
    if hx in _M: return _M[hx]
    m = bpy.data.materials.new(hx); m.use_nodes = True
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*srgb(hx), 1)
    m.diffuse_color = (*raw(hx), 1); _M[hx] = m; return m

def box(name, size, loc, color, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size; o.data.materials.append(mat(color))
    if parent: o.parent = parent
    return o

def cyl(name, r, depth, loc, color, rot=(0, 0, 0), verts=32, parent=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=depth, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.data.materials.append(mat(color)); bpy.ops.object.shade_smooth()
    if parent: o.parent = parent
    return o

def sphere(r, loc, color, parent, scale=(1, 1, 1), seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.scale = scale; o.data.materials.append(mat(color)); o.parent = parent
    bpy.ops.object.shade_smooth(); return o

def joint(name, loc, parent=None):
    e = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(e)
    e.empty_display_size = 0.03; e.rotation_mode = 'QUATERNION'
    if parent: e.parent = parent
    e.location = loc; return e

def capsule(parent, length, radius, color, r2=None):
    r2 = r2 or radius
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=radius, radius2=r2, depth=length, location=(0, 0, -length / 2))
    c = bpy.context.object; c.data.materials.append(mat(color)); c.parent = parent; bpy.ops.object.shade_smooth()
    for z, r in ((0, radius), (-length, r2)):
        sphere(r, (0, 0, z), color, parent)
    return c

L = dict(torso=0.50, uarm=0.29, farm=0.26, thigh=0.45, shin=0.43)

def person(name, kind, loc=(0, 0, 0), yaw=0, colors=None):
    """kind: 'man' (shirt, hair), 'man_cap' (kopiah), 'woman' (abaya + hijab)."""
    c = dict(top='#7FAEE0', bottom='#2F3440', skin='#C99572', hair='#2B211C', hijab='#EFE3CC', dress='#B9837A')
    c.update(colors or {})
    root = joint(name + '_root', loc); root.rotation_mode = 'XYZ'; root.rotation_euler = (0, 0, math.radians(yaw))
    pelvis = joint(name + '_pelvis', (0, 0, 0.97), root)
    torso = joint(name + '_torso', (0, 0, 0), pelvis)
    head = joint(name + '_head', (0, 0, L['torso']), torso)
    J = dict(root=root, pelvis=pelvis, torso=torso, head=head)
    for side, sy in (('L', 1), ('R', -1)):
        J['uarm' + side] = joint(name + 'uarm' + side, (0, 0.19 * sy, 0.45), torso)
        J['farm' + side] = joint(name + 'farm' + side, (0, 0, -L['uarm']), J['uarm' + side])
        J['hand' + side] = joint(name + 'hand' + side, (0, 0, -L['farm']), J['farm' + side])
        J['thigh' + side] = joint(name + 'thigh' + side, (0, 0.10 * sy, -0.02), pelvis)
        J['shin' + side] = joint(name + 'shin' + side, (0, 0, -L['thigh']), J['thigh' + side])
        J['foot' + side] = joint(name + 'foot' + side, (0, 0, -L['shin']), J['shin' + side])
    woman = kind == 'woman'
    top = c['dress'] if woman else c['top']
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.17, radius2=0.20, depth=0.52, location=(0, 0, 0.25))
    t = bpy.context.object; t.scale = (0.75, 1, 1); t.data.materials.append(mat(top)); t.parent = torso; bpy.ops.object.shade_smooth()
    sphere(0.2, (0, 0, 0.46), top, torso, (0.72, 1.05, 0.45), 32)
    sphere(0.17, (0, 0, 0.0), c['dress'] if woman else c['bottom'], pelvis, (0.8, 1.0, 0.6), 32)
    if woman:  # long abaya skirt from hips to ankles (follows pelvis)
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.30, radius2=0.16, depth=0.92, location=(0.0, 0, -0.47))
        sk = bpy.context.object; sk.scale = (0.85, 1, 1); sk.data.materials.append(mat(c['dress'])); sk.parent = pelvis
        bpy.ops.object.shade_smooth(); J['skirt'] = sk
    capsule_up(head, 0.09, 0.045, c['skin'])
    HC = (0, 0, 0.19)
    sphere(0.11, HC, c['skin'], head, (0.95, 0.9, 1.08), 40)
    if kind == 'man_cap':
        cyl(name + 'cap', 0.098, 0.07, (-0.005, 0, 0.27), '#FFFFFF', parent=head)
    elif kind == 'man':
        sphere(0.116, (-0.022, 0, 0.232), c['hair'], head, (0.95, 0.97, 0.78), 32)
    if woman:
        # hijab: covers hair, ears and neck, leaves the face
        sphere(0.128, (-0.012, 0, 0.2), c['hijab'], head, (0.98, 0.98, 1.1), 40)
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0.24, radius2=0.10, depth=0.30, location=(-0.01, 0, 0.04))
        dr = bpy.context.object; dr.scale = (0.85, 1.05, 1); dr.data.materials.append(mat(c['hijab'])); dr.parent = head; bpy.ops.object.shade_smooth()
        # face opening: skin oval pushed forward
        sphere(0.085, (0.06, 0, 0.19), c['skin'], head, (0.75, 0.85, 1.05), 32)
    else:
        sphere(0.05, (0.066, 0, 0.108), c['hair'], head, (0.8, 1.3, 0.5))  # short beard
    for sy in (1, -1):
        fx = 0.118 if woman else 0.098
        sphere(0.014, (fx, 0.036 * sy, 0.205), '#2B211C', head, (0.5, 1.25, 0.65), 16)
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.0045, depth=0.034, location=(fx + 0.002, 0.04 * sy, 0.232),
                                            rotation=(math.radians(90 - 7 * sy), 0, 0))
        b = bpy.context.object; b.data.materials.append(mat('#2B211C')); b.parent = head
        if not woman:
            sphere(0.022, (0.0, 0.098 * sy, 0.195), c['skin'], head, (0.7, 0.45, 1.1), 12)
    sphere(0.016, (0.128 if woman else 0.108, 0, 0.183), c['skin'], head, (0.9, 0.8, 1.2), 16)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.016, minor_radius=0.0032, location=(0.124 if woman else 0.104, 0, 0.162),
                                     rotation=(0, math.radians(90), 0))
    mo = bpy.context.object; mo.data.materials.append(mat('#8E5A45')); mo.parent = head; mo.scale = (1, 1, 0.5)
    for side in ('L', 'R'):
        capsule(J['uarm' + side], L['uarm'], 0.058, top, 0.05)
        capsule(J['farm' + side], L['farm'], 0.05, top, 0.04)
        sphere(0.05, (0, 0, -0.075), c['skin'], J['hand' + side], (0.45, 0.95, 1.5), 20)
        if not woman:
            capsule(J['thigh' + side], L['thigh'], 0.085, c['bottom'], 0.065)
            capsule(J['shin' + side], L['shin'], 0.062, c['bottom'], 0.05)
        sphere(0.06, (0.085, 0, -0.035), '#3A2F2A' if woman else c['skin'], J['foot' + side], (1.9, 0.8, 0.55), 20)
    return J

def capsule_up(parent, length, radius, color):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=radius, radius2=radius, depth=length, location=(0, 0, length / 2))
    c = bpy.context.object; c.data.materials.append(mat(color)); c.parent = parent; bpy.ops.object.shade_smooth()

# ---------- pose solver (person-local coordinates, x = forward) ----------
def rot_y(deg): return Quaternion((0, 1, 0), math.radians(deg))
def rot_z(deg): return Quaternion((0, 0, 1), math.radians(deg))
def two_bone(a, c, l1, l2, pole):
    d = (c - a); dist = min(d.length, l1 + l2 - 1e-4); dn = d.normalized()
    x = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist); hh = math.sqrt(max(l1 * l1 - x * x, 0))
    p = Vector(pole); perp = (p - p.dot(dn) * dn).normalized()
    return a + dn * x + perp * hh, a + dn * dist
def aim(rest, direction): return Vector(rest).rotation_difference(Vector(direction).normalized())

def solve(P):
    out = {}; pl = Vector(P['pelvis'])
    tq = rot_z(P.get('twist', 0)) @ rot_y(P['torso']); out['torso'] = tq
    hq_w = rot_z(P.get('htwist', 0)) @ rot_y(P['head']); out['head'] = tq.inverted() @ hq_w
    for side, sy in (('L', 1), ('R', -1)):
        sh = pl + tq @ Vector((0, 0.19 * sy, 0.45))
        el, wr = two_bone(sh, Vector(P['wrist' + side]), L['uarm'], L['farm'], Vector(P['epole' + side]))
        uq = aim((0, 0, -1), el - sh); fq = aim((0, 0, -1), wr - el); hq = aim((0, 0, -1), P['hdir' + side])
        out['uarm' + side] = tq.inverted() @ uq; out['farm' + side] = uq.inverted() @ fq; out['hand' + side] = fq.inverted() @ hq
        hip = pl + Vector((0, 0.10 * sy, -0.02))
        kn, an = two_bone(hip, Vector(P['ankle' + side]), L['thigh'], L['shin'], Vector(P.get('kpole', (1, 0, 0))))
        thq = aim((0, 0, -1), kn - hip); shq = aim((0, 0, -1), an - kn); ftq = aim((1, 0, 0), P['fdir'])
        out['thigh' + side] = thq; out['shin' + side] = thq.inverted() @ shq; out['foot' + side] = shq.inverted() @ ftq
    return pl, out

def sym(d):
    for k in list(d):
        if k.endswith('L'):
            v = d[k]; d[k[:-1] + 'R'] = (v[0], -v[1], v[2])
    return d

def P(**kw):
    base = dict(pelvis=(0, 0, 0.97), torso=0, head=8,
                wristL=(0.03, 0.23, 0.885), epoleL=(-1, 0.2, 0), hdirL=(0.05, 0, -1),
                wristR=(0.03, -0.23, 0.885), epoleR=(-1, -0.2, 0), hdirR=(0.05, 0, -1),
                ankleL=(0, 0.11, 0.07), ankleR=(0, -0.11, 0.07), fdir=(1, 0, 0))
    base.update(kw); return base

STAND = P()
PHONE_EAR = P(head=4, htwist=8, wristR=(0.09, -0.12, 1.56), epoleR=(0.35, -0.35, -1), hdirR=(0.05, 0.25, 1))
HOLD_FRONT = P(wristL=(0.30, 0.16, 1.10), epoleL=(-0.3, 1, -0.6), hdirL=(1, 0, 0.1))
SIT = P(pelvis=(-0.02, 0, 0.55), torso=-4, head=6, ankleL=(0.42, 0.11, 0.07), ankleR=(0.42, -0.11, 0.07), kpole=(1, 0, 0.3))

def animate(J, keys):
    prev = {}
    for f, Pz in keys:
        pl, q = solve(Pz)
        J['pelvis'].location = pl; J['pelvis'].keyframe_insert('location', frame=f)
        for n, quat in q.items():
            o = J[n]
            if n in prev and prev[n].dot(quat) < 0: quat = -quat
            prev[n] = quat; o.rotation_quaternion = quat; o.keyframe_insert('rotation_quaternion', frame=f)

def smooth_all():
    for o in bpy.data.objects:
        if o.animation_data and o.animation_data.action:
            act = o.animation_data.action; curves = []
            if hasattr(act, 'fcurves'): curves = act.fcurves
            else:
                for layer in act.layers:
                    for strip in layer.strips:
                        for cb in strip.channelbags: curves.extend(cb.fcurves)
            for fc in curves:
                for kp in fc.keyframe_points: kp.interpolation = 'BEZIER'; kp.easing = 'EASE_IN_OUT'

def camera(name, lens, tgt):
    bpy.ops.object.camera_add(location=(0, 0, 0))
    c = bpy.context.object; c.name = name; c.data.lens = lens
    t = bpy.data.objects.new(name + '_t', None); bpy.context.scene.collection.objects.link(t); t.location = tgt
    tc = c.constraints.new('TRACK_TO'); tc.target = t; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
    return c, t

def keyloc(o, f, loc): o.location = loc; o.keyframe_insert('location', frame=f)

def render(S, out, cams, still=None, fr=None):
    """cams: list of (camera, start_sec)."""
    cams = sorted(cams, key=lambda x: x[1])
    for c, sec in cams:
        m = S.timeline_markers.new(c.name, frame=F(sec)); m.camera = c
    S.camera = cams[0][0]
    os.makedirs(out, exist_ok=True)
    if still:
        S.frame_set(still)
        for c, sec in cams:
            if still >= F(sec): S.camera = c
        S.render.filepath = os.path.join(out, f'still_{still:04d}.png'); bpy.ops.render.render(write_still=True)
    else:
        a, b = fr; S.frame_start, S.frame_end = a, b
        S.render.filepath = os.path.join(out, 'f_'); bpy.ops.render.render(animation=True)

def phone(J, side='R', color='#111318'):
    o = box(J['hand' + side].name + '_phone', (0.018, 0.075, 0.14), (0.03, 0, -0.10), color, parent=J['hand' + side])
    return o
