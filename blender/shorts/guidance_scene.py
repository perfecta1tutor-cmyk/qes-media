"""Blender test: generic male figure, takbir -> hands on chest -> ruku' -> i'tidal -> kneel -> sujood.
Usage: python3 salah_test.py OUTDIR [still_frame]
"""
import bpy, math, sys, os
from mathutils import Vector, Quaternion, Matrix, Euler

OUT = sys.argv[1]
STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
os.makedirs(OUT, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.render.engine = os.environ.get('ENGINE','BLENDER_WORKBENCH')
if S.render.engine == 'BLENDER_WORKBENCH':
    sh = S.display.shading
    sh.light = os.environ.get('WBLIGHT','FLAT'); sh.color_type = 'MATERIAL'
    sh.show_shadows = True; sh.shadow_intensity = 0.35
    sh.show_cavity = True; sh.cavity_type = 'BOTH'
    sh.show_object_outline = True; sh.object_outline_color = (0.12, 0.1, 0.09)
    sh.show_specular_highlight = False
    S.view_settings.view_transform = 'Standard'
    S.display.render_aa = '8'
S.render.resolution_x, S.render.resolution_y = int(os.environ.get('RW','1280')), int(os.environ.get('RH','720'))
S.render.fps = 25
S.frame_start, S.frame_end = 1, 1000
S.view_settings.view_transform = 'Standard'
S.eevee.taa_render_samples = int(os.environ.get('SAMPLES','16'))


def mat(name, rgb, rough=0.6, disp=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Roughness'].default_value = rough
    m.diffuse_color = (*(disp or rgb), 1)
    return m

def raw(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)

M_CLOTH = mat('shirt', srgb('#7FAEE0'), disp=raw('#7FAEE0'))
M_TROU = mat('trousers', srgb('#2F3440'), disp=raw('#2F3440'))
M_SKIN = mat('skin', srgb('#C99572'), disp=raw('#C99572'))
M_DARK = mat('dark', srgb('#2B211C'), disp=raw('#2B211C'))
M_CAP = mat('cap', srgb('#FFFFFF'), disp=raw('#FFFFFF'))
M_FLOOR = mat('floor', srgb('#C9B08C'), disp=raw('#D2BC9A'))
M_WALL = mat('wall', srgb('#D8C7A8'), disp=raw('#D8C7A8'))
M_MAT = mat('mat', srgb('#1F5E4A'), disp=raw('#1F5E4A'))
M_GOLD = mat('gold', srgb('#C9A24A'), 0.4, disp=raw('#C9A24A'))
M_LIP = mat('lip', srgb('#8E5A45'), disp=raw('#8E5A45'))

# ---------- world, room ----------
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (*srgb('#5E7775'), 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.7

def box(name, size, loc, m, rot=(0, 0, 0), parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object; o.name = name; o.scale = size
    o.data.materials.append(m)
    if parent: o.parent = parent
    return o

box('floor', (12, 12, 0.02), (0, 0, -0.01), mat('carpet', srgb('#9C7B5B'), disp=raw('#9C7B5B')))
box('wall', (12, 0.02, 6), (0, 3.0, 3), M_WALL)
box('mat_border', (1.30, 0.76, 0.012), (0.25, 0, 0.006), M_GOLD)
box('mat', (1.22, 0.68, 0.014), (0.25, 0, 0.008), M_MAT)

bpy.ops.object.light_add(type='SUN', location=(2, -3, 5))
sun = bpy.context.object; sun.data.energy = 2.6; sun.rotation_euler = (math.radians(40), math.radians(10), math.radians(30))
bpy.ops.object.light_add(type='AREA', location=(-1.5, -2.5, 2.5))
fill = bpy.context.object; fill.data.energy = 150; fill.data.size = 3
fill.rotation_euler = (math.radians(60), 0, math.radians(-30))

# ---------- rig: empties with quaternion rotation ----------
def joint(name, loc, parent=None):
    e = bpy.data.objects.new(name, None)
    S.collection.objects.link(e)
    e.empty_display_size = 0.03
    e.rotation_mode = 'QUATERNION'
    if parent:
        e.parent = parent
    e.location = loc
    return e

def capsule(name, parent, length, radius, m, direction=-1, r2=None):
    """cylinder + end spheres along local Z (direction -1 = downwards)."""
    r2 = r2 or radius
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=radius, radius2=r2, depth=length,
                                    location=(0, 0, direction * length / 2))
    c = bpy.context.object; c.name = name; c.data.materials.append(m); c.parent = parent
    bpy.ops.object.shade_smooth()
    for z, r in ((0, radius), (direction * length, r2)):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=(0, 0, z), segments=24, ring_count=12)
        s = bpy.context.object; s.data.materials.append(m); s.parent = parent
        bpy.ops.object.shade_smooth()
    return c

L = dict(torso=0.50, uarm=0.29, farm=0.26, hand=0.15, thigh=0.45, shin=0.43, foot=0.22)
PELVIS0 = Vector((0, 0, 0.97))

pelvis = joint('pelvis', PELVIS0)
torso = joint('torso', (0, 0, 0), pelvis)
head = joint('head', (0, 0, L['torso']), torso)
J = {'pelvis': pelvis, 'torso': torso, 'head': head}
for side, sy in (('L', 1), ('R', -1)):
    J['uarm' + side] = joint('uarm' + side, (0, 0.19 * sy, 0.45), torso)
    J['farm' + side] = joint('farm' + side, (0, 0, -L['uarm']), J['uarm' + side])
    J['hand' + side] = joint('hand' + side, (0, 0, -L['farm']), J['farm' + side])
    J['thigh' + side] = joint('thigh' + side, (0, 0.10 * sy, -0.02), pelvis)
    J['shin' + side] = joint('shin' + side, (0, 0, -L['thigh']), J['thigh' + side])
    J['foot' + side] = joint('foot' + side, (0, 0, -L['shin']), J['shin' + side])

# ---------- body meshes ----------
# torso: tapered thobe body
bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=0.17, radius2=0.20, depth=0.52, location=(0, 0, 0.25))
t = bpy.context.object; t.scale = (0.75, 1, 1); t.data.materials.append(M_CLOTH); t.parent = torso
bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(0, 0, 0.46), segments=32, ring_count=16)
sh = bpy.context.object; sh.scale = (0.72, 1.05, 0.45); sh.data.materials.append(M_CLOTH); sh.parent = torso
bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17, location=(0, 0, 0.0), segments=32, ring_count=16)
hp = bpy.context.object; hp.scale = (0.8, 1.0, 0.6); hp.data.materials.append(M_TROU); hp.parent = pelvis
bpy.ops.object.shade_smooth()
# neck
capsule('neck', head, 0.09, 0.045, M_SKIN, direction=1)
# head
HC = (0, 0, 0.19)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.11, location=HC, segments=40, ring_count=20)
hd = bpy.context.object; hd.scale = (0.95, 0.9, 1.08); hd.data.materials.append(M_SKIN); hd.parent = head
bpy.ops.object.shade_smooth()
# kopiah (white cap)
bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=0.098, depth=0.07, location=(-0.005, 0, 0.27))
cp = bpy.context.object; cp.data.materials.append(M_CAP); cp.parent = head
bpy.ops.object.shade_smooth()
# short beard on chin and jaw only
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(0.066, 0, 0.108), segments=24, ring_count=12)
bd = bpy.context.object; bd.scale = (0.8, 1.3, 0.5); bd.data.materials.append(M_DARK); bd.parent = head
bpy.ops.object.shade_smooth()
# eyes: soft, lowered (calm, humble gaze)
for sy in (1, -1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.014, location=(0.098, 0.038 * sy, 0.205), segments=16, ring_count=8)
    e = bpy.context.object; e.scale = (0.5, 1.25, 0.55); e.data.materials.append(M_DARK); e.parent = head
    # gently arched, relaxed brows
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.0045, depth=0.034, location=(0.1, 0.04 * sy, 0.232),
                                        rotation=(math.radians(90 - 7 * sy), 0, 0))
    b = bpy.context.object; b.data.materials.append(M_DARK); b.parent = head
    # ears
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, location=(0.0, 0.098 * sy, 0.195), segments=12, ring_count=8)
    ea = bpy.context.object; ea.scale = (0.7, 0.45, 1.1); ea.data.materials.append(M_SKIN); ea.parent = head
# nose
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.016, location=(0.108, 0, 0.183), segments=16, ring_count=8)
n = bpy.context.object; n.scale = (0.9, 0.8, 1.2); n.data.materials.append(M_SKIN); n.parent = head
# gentle, peaceful mouth: small arc
bpy.ops.mesh.primitive_torus_add(major_radius=0.018, minor_radius=0.0032, location=(0.104, 0, 0.162),
                                 rotation=(0, math.radians(90), 0))
mo = bpy.context.object; mo.data.materials.append(M_LIP); mo.parent = head
mo.scale = (1, 1, 0.5)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
for v in mo.data.vertices:  # keep only the lower half of the ring (smile)
    v.select = v.co.x > -0.002
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.delete(type='VERT'); bpy.ops.object.mode_set(mode='OBJECT')

for side in ('L', 'R'):
    capsule('uarm' + side, J['uarm' + side], L['uarm'], 0.058, M_CLOTH, r2=0.05)
    capsule('farm' + side, J['farm' + side], L['farm'], 0.05, M_CLOTH, r2=0.04)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(0, 0, -0.075), segments=20, ring_count=10)
    h = bpy.context.object; h.scale = (0.45, 0.95, 1.5); h.data.materials.append(M_SKIN); h.parent = J['hand' + side]
    bpy.ops.object.shade_smooth()
    capsule('thigh' + side, J['thigh' + side], L['thigh'], 0.085, M_TROU, r2=0.065)
    capsule('shin' + side, J['shin' + side], L['shin'], 0.062, M_TROU, r2=0.05)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.06, location=(0.085, 0, -0.035), segments=20, ring_count=10)
    f = bpy.context.object; f.scale = (1.9, 0.8, 0.55); f.data.materials.append(M_SKIN); f.parent = J['foot' + side]
    bpy.ops.object.shade_smooth()

# ---------- pose solver ----------
def rot_y(deg):
    return Quaternion((0, 1, 0), math.radians(deg))

def two_bone(a, c, l1, l2, pole):
    d = (c - a); dist = min(d.length, l1 + l2 - 1e-4); dn = d.normalized()
    x = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist)
    h = math.sqrt(max(l1 * l1 - x * x, 0))
    p = Vector(pole); perp = (p - p.dot(dn) * dn).normalized()
    return a + dn * x + perp * h, a + dn * dist

def aim(rest, direction):
    return Vector(rest).rotation_difference(Vector(direction).normalized())

def pose(P):
    """returns dict joint -> local quaternion, plus pelvis location"""
    out = {}
    pl = Vector(P['pelvis'])
    tq = rot_y(P['torso'])
    out['torso'] = tq
    hq_w = rot_y(P['head'])
    out['head'] = tq.inverted() @ hq_w
    for side, sy in (('L', 1), ('R', -1)):
        sh = pl + tq @ Vector((0, 0.19 * sy, 0.45))
        wr = Vector(P['wrist' + side])
        el, wr = two_bone(sh, wr, L['uarm'], L['farm'], Vector(P['epole' + side]))
        uq = aim((0, 0, -1), el - sh)
        fq = aim((0, 0, -1), wr - el)
        hq = aim((0, 0, -1), P['hdir' + side])
        out['uarm' + side] = tq.inverted() @ uq
        out['farm' + side] = uq.inverted() @ fq
        out['hand' + side] = fq.inverted() @ hq
        hip = pl + Vector((0, 0.10 * sy, -0.02))
        an = Vector(P['ankle' + side])
        kn, an = two_bone(hip, an, L['thigh'], L['shin'], Vector(P.get('kpole', (1, 0, 0))))
        thq = aim((0, 0, -1), kn - hip)
        shq = aim((0, 0, -1), an - kn)
        ftq = aim((1, 0, 0), P['fdir'])
        out['thigh' + side] = thq
        out['shin' + side] = thq.inverted() @ shq
        out['foot' + side] = shq.inverted() @ ftq
    return pl, out

def sym(d):
    """fill R from L by mirroring y"""
    for k in list(d):
        if k.endswith('L'):
            v = d[k]
            d[k[:-1] + 'R'] = (v[0], -v[1], v[2])
    return d

STAND = sym(dict(pelvis=(0, 0, 0.97), torso=0, head=12,
                 wristL=(0.03, 0.23, 0.885), epoleL=(-1, 0.2, 0), hdirL=(0.05, 0, -1),
                 ankleL=(0, 0.11, 0.07), fdir=(1, 0, 0)))
TAKBIR = sym(dict(pelvis=(0, 0, 0.97), torso=0, head=10,
                  wristL=(0.10, 0.21, 1.42), epoleL=(0.2, 0.4, -1), hdirL=(0.05, 0.05, 1),
                  ankleL=(0, 0.11, 0.07), fdir=(1, 0, 0)))
CHEST = dict(pelvis=(0, 0, 0.97), torso=0, head=14,
             wristL=(0.19, 0.035, 1.13), epoleL=(-0.2, 1, -0.6), hdirL=(0.25, -1, 0.05),
             wristR=(0.215, -0.005, 1.145), epoleR=(-0.2, -1, -0.6), hdirR=(0.25, 1, 0.12),
             ankleL=(0, 0.11, 0.07), ankleR=(0, -0.11, 0.07), fdir=(1, 0, 0))
RUKU = sym(dict(pelvis=(-0.07, 0, 0.955), torso=90, head=92,
                wristL=(-0.02, 0.13, 0.56), epoleL=(-1, 0.3, 0), hdirL=(-0.1, 0, -1),
                ankleL=(0, 0.11, 0.07), fdir=(1, 0, 0)))
KNEEL = sym(dict(pelvis=(0.10, 0, 0.55), torso=35, head=50,
                 wristL=(0.42, 0.22, 0.32), epoleL=(-0.5, 1, 0), hdirL=(0.4, 0, -1),
                 ankleL=(-0.20, 0.11, 0.27), kpole=(1, 0, -1), fdir=(0.2, 0, -1)))
SUJOOD = sym(dict(pelvis=(0.0, 0, 0.46), torso=118, head=132,
                  wristL=(0.58, 0.24, 0.05), epoleL=(-0.3, 0.8, 0.6), hdirL=(1, 0, -0.05),
                  ankleL=(-0.14, 0.11, 0.27), kpole=(1, 0, -1), fdir=(0.2, 0, -1)))


# ---------- room props ----------
M_WIN = mat('win', srgb('#FFE3A8'), disp=raw('#FFE6B0'))
M_FRAME = mat('frame', srgb('#7A5A3C'), disp=raw('#7A5A3C'))
M_PHONE = mat('phone', srgb('#111318'), disp=raw('#111318'))
M_SCREEN = mat('screen', srgb('#9FD6FF'), disp=raw('#9FD6FF'))
M_SHELF = mat('shelf', srgb('#8A6A48'), disp=raw('#8A6A48'))
M_BOOK = mat('book', srgb('#1F5E4A'), disp=raw('#1F5E4A'))
M_WALL2 = mat('wall2', srgb('#C9B48F'), disp=raw('#C9B48F'))
box('win_frame', (1.25, 0.05, 1.45), (1.6, 2.98, 1.75), M_FRAME)
box('win', (1.12, 0.06, 1.32), (1.6, 2.97, 1.75), M_WIN)
box('win_bar_v', (0.04, 0.08, 1.32), (1.6, 2.95, 1.75), M_FRAME)
box('win_bar_h', (1.12, 0.08, 0.04), (1.6, 2.95, 1.75), M_FRAME)
box('wall_side', (0.02, 12, 6), (-2.6, 0, 3), M_WALL2)
box('win2_frame', (0.05, 1.25, 1.45), (-2.58, 0.6, 1.75), M_FRAME)
box('win2', (0.06, 1.12, 1.32), (-2.57, 0.6, 1.75), M_WIN)
box('win2_bar', (0.08, 0.04, 1.32), (-2.55, 0.6, 1.75), M_FRAME)
box('shelf', (0.7, 0.22, 0.04), (-1.3, 2.85, 1.35), M_SHELF)
for i, c in enumerate(('#1F5E4A', '#7A2E2E', '#2E3F7A', '#1F5E4A')):
    box('bk%d' % i, (0.07, 0.17, 0.26), (-1.55 + i * 0.09, 2.85, 1.5), mat('bk%d' % i, srgb(c), disp=raw(c)))
# phone on the floor beside the mat, screen lit
box('phone', (0.16, 0.08, 0.012), (0.62, -0.52, 0.008), M_PHONE)
box('screen', (0.145, 0.068, 0.004), (0.62, -0.52, 0.016), M_SCREEN)
sun.rotation_euler = (math.radians(55), math.radians(-20), math.radians(160))
sun.data.energy = 2.2

FPS = 25
def F(sec): return int(round(sec * FPS)) + 1
CH = dict(CHEST)
KEYS = [(F(0), CH), (F(18.9), CH), (F(20.2), RUKU), (F(23.0), RUKU), (F(24.2), STAND), (F(25.2), KNEEL), (F(26.2), SUJOOD),
        (F(28.6), SUJOOD), (F(29.6), KNEEL), (F(31.0), STAND), (F(32.0), CH), (F(40.0), CH)]
prev = {}
for f, P in KEYS:
    pl, q = pose(P)
    pelvis.location = pl
    pelvis.keyframe_insert('location', frame=f)
    for name, quat in q.items():
        o = J[name]
        if name in prev and prev[name].dot(quat) < 0:
            quat = -quat
        prev[name] = quat
        o.rotation_quaternion = quat
        o.keyframe_insert('rotation_quaternion', frame=f)
for o in bpy.data.objects:
    if o.animation_data and o.animation_data.action:
        act = o.animation_data.action
        curves = []
        if hasattr(act, 'fcurves'): curves = act.fcurves
        else:
            for layer in act.layers:
                for strip in layer.strips:
                    for cb in strip.channelbags: curves.extend(cb.fcurves)
        for fc in curves:
            for kp in fc.keyframe_points:
                kp.interpolation = 'BEZIER'; kp.easing = 'EASE_IN_OUT'

# ---------- cameras (portrait) ----------
def cam(name, lens, tgt_loc):
    bpy.ops.object.camera_add(location=(0, 0, 0))
    c = bpy.context.object; c.name = name; c.data.lens = lens
    t = bpy.data.objects.new(name + '_t', None); S.collection.objects.link(t); t.location = tgt_loc
    tc = c.constraints.new('TRACK_TO'); tc.target = t; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
    return c, t
def keyloc(o, f, loc):
    o.location = loc; o.keyframe_insert('location', frame=f)
# A: close 3/4 front, slow push (0-12.5 s)
cA, tA = cam('A', 50, (0.05, 0, 1.38))
keyloc(cA, F(0), (2.6, -1.9, 1.55)); keyloc(cA, F(12.5), (2.15, -1.55, 1.5))
# B: side medium with window behind (12.5-18.9 s)
cB, tB = cam('B', 42, (0.1, 0, 1.05))
keyloc(cB, F(12.5), (0.6, -3.3, 1.2)); keyloc(cB, F(18.9), (0.6, -3.0, 1.15))
# C: wide 3/4 for ruku/sujood (18.9-31 s)
cC, tC = cam('C', 32, (0.25, 0, 0.6))
keyloc(cC, F(18.9), (2.8, -2.7, 1.5)); keyloc(cC, F(31.0), (2.6, -2.5, 1.35))
# D: back to front close, slow pull back at the end (31-40 s)
cD, tD = cam('D', 45, (0.05, 0, 1.2))
keyloc(cD, F(31.0), (2.2, -1.4, 1.45)); keyloc(cD, F(40.0), (3.0, -2.1, 1.6))
for c, sec in ((cA, 0), (cB, 12.5), (cC, 18.9), (cD, 31.0)):
    m = S.timeline_markers.new(c.name, frame=F(sec)); m.camera = c
S.camera = cA
S.render.resolution_x, S.render.resolution_y = int(os.environ.get('RW', '720')), int(os.environ.get('RH', '1280'))
S.render.image_settings.file_format = 'PNG'
if STILL:
    S.frame_set(STILL)
    for c, sec in sorted(((cA, 0), (cB, 12.5), (cC, 18.9), (cD, 31.0)), key=lambda x: x[1]):
        if STILL >= F(sec): S.camera = c
    S.render.filepath = os.path.join(OUT, f'still_{STILL:04d}.png')
    bpy.ops.render.render(write_still=True)
else:
    S.render.filepath = os.path.join(OUT, 'f_')
    a, b = os.environ['FR'].split('-'); S.frame_start, S.frame_end = int(a), int(b)
    bpy.ops.render.render(animation=True)
print('DONE')
