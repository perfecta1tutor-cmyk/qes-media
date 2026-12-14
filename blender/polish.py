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
S.render.fps = 24
S.frame_start, S.frame_end = 1, 252
S.view_settings.view_transform = 'AgX'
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

M_CLOTH = mat('thobe', srgb('#F4F1EA'), disp=raw('#F4F1EA'))
M_SKIN = mat('skin', srgb('#C99572'), disp=raw('#C99572'))
M_DARK = mat('dark', srgb('#2B211C'), disp=raw('#2B211C'))
M_CAP = mat('cap', srgb('#FFFFFF'), disp=raw('#FFFFFF'))
M_FLOOR = mat('floor', srgb('#C9B08C'), disp=raw('#D2BC9A'))
M_WALL = mat('wall', srgb('#8FA9A6'), disp=raw('#9DB5B1'))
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

box('floor', (12, 12, 0.02), (0, 0, -0.01), M_FLOOR)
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

META = []
def meta(parent, length, r1, r2=None, direction=-1, co=None, stiff=2.0):
    """soft blended cloth: a chain of metaball spheres along local Z, all in one 'Cloth' family"""
    r2 = r2 or r1
    mb = bpy.data.metaballs.new('Cloth')
    mb.resolution = 0.03; mb.render_resolution = 0.012; mb.threshold = 0.6
    o = bpy.data.objects.new('Cloth' if not META else 'Cloth.%03d' % len(META), mb)
    S.collection.objects.link(o); o.parent = parent
    n = max(2, int(length / 0.05) + 1)
    for i in range(n):
        t = i / (n - 1)
        el = mb.elements.new(type='BALL')
        base = Vector(co) if co else Vector((0, 0, 0))
        el.co = base + Vector((0, 0, direction * length * t))
        el.radius = (r1 + (r2 - r1) * t) * 1.55
        el.stiffness = stiff
    mb.materials.append(M_CLOTH)
    META.append(o)
    return o

def robe(parent, length, r1, r2, sy, stop=0.0):
    mb = bpy.data.metaballs.new('Cloth')
    mb.resolution = 0.03; mb.render_resolution = 0.012; mb.threshold = 0.6
    o = bpy.data.objects.new('Cloth.%03d' % len(META), mb)
    S.collection.objects.link(o); o.parent = parent
    n = max(2, int(length / 0.045) + 1)
    for i in range(n):
        t = i / (n - 1)
        el = mb.elements.new(type='ELLIPSOID')
        el.co = Vector((0, -0.055 * sy, -(length - stop) * t))
        el.radius = (r1 + (r2 - r1) * t) * 1.55
        el.size_x, el.size_y, el.size_z = 1.0, 1.55, 1.0
        el.stiffness = 2.2
    mb.materials.append(M_CLOTH); META.append(o)
    return o

def blob(parent, co, radius, scale=(1, 1, 1), stiff=2.0):
    mb = bpy.data.metaballs.new('Cloth')
    mb.resolution = 0.03; mb.render_resolution = 0.012; mb.threshold = 0.6
    o = bpy.data.objects.new('Cloth.%03d' % len(META), mb)
    S.collection.objects.link(o); o.parent = parent
    el = mb.elements.new(type='ELLIPSOID'); el.co = co; el.radius = radius * 1.55
    el.size_x, el.size_y, el.size_z = scale; el.stiffness = stiff
    mb.materials.append(M_CLOTH); META.append(o)
    return o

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
# soft thobe body (metaballs blend into one smooth robe)
meta(torso, 0.40, 0.15, 0.17, direction=1, co=(0, 0, 0.02))
blob(torso, (0, 0, 0.44), 0.16, scale=(0.75, 1.15, 0.55))
blob(pelvis, (0, 0, 0.0), 0.16, scale=(0.85, 1.0, 0.7))
# stand-up collar
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.062, depth=0.05, location=(0, 0, 0.035))
cl = bpy.context.object; cl.data.materials.append(M_CLOTH); cl.parent = head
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
    bpy.ops.mesh.primitive_torus_add(major_radius=0.014, minor_radius=0.0028, location=(0.103, 0.038 * sy, 0.208),
                                     rotation=(0, math.radians(90), 0))
    e = bpy.context.object; e.data.materials.append(M_DARK); e.parent = head; e.scale = (1, 1, 0.75)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.object.mode_set(mode='OBJECT')
    me = e.data
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.x > -0.001], context='VERTS')
    bm.to_mesh(me); bm.free()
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

# ---- long, loose thobe: cloth hangs between the legs down to the ankles ----
def mid(name, a, b, wa=None):
    e = bpy.data.objects.new(name, None); S.collection.objects.link(e)
    c1 = e.constraints.new('COPY_LOCATION'); c1.target = a
    c2 = e.constraints.new('COPY_LOCATION'); c2.target = b; c2.influence = 0.5 if wa is None else wa
    return e
mKnee = mid('mKnee', J['shinL'], J['shinR'])
mAnk = mid('mAnk', J['footL'], J['footR'])
mThigh = mid('mThigh', pelvis, mKnee)
mShin = mid('mShin', mKnee, mAnk)
mHem = mid('mHem', mKnee, mAnk, 0.85)
mT2 = mid('mT2', pelvis, mKnee, 0.78)
mS1 = mid('mS1', mKnee, mAnk, 0.25)
mS3 = mid('mS3', mKnee, mAnk, 0.68)
for e, r, sc in ((mT2, 0.16, (1.0, 1.3, 1.0)), (mS1, 0.152, (1.0, 1.4, 1.0)), (mS3, 0.16, (1.05, 1.5, 1.0))):
    blob(e, (0, 0, 0), r, scale=sc)
for e, r, sc in ((mThigh, 0.17, (1.0, 1.25, 1.0)), (mKnee, 0.15, (1.0, 1.35, 1.0)),
                 (mShin, 0.155, (1.05, 1.45, 1.0)), (mHem, 0.165, (1.1, 1.55, 0.9))):
    blob(e, (0, 0, 0), r, scale=sc)
# stand-up collar
bpy.ops.mesh.primitive_torus_add(major_radius=0.052, minor_radius=0.014, location=(0, 0, 0.02))
cl = bpy.context.object; cl.data.materials.append(M_CLOTH); cl.parent = head; cl.scale = (1, 1, 1.6)
bpy.ops.object.shade_smooth()
for side in ('L', 'R'):
    meta(J['uarm' + side], L['uarm'], 0.06, 0.052)
    meta(J['farm' + side], L['farm'] - 0.02, 0.052, 0.042)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.05, location=(0, 0, -0.075), segments=20, ring_count=10)
    h = bpy.context.object; h.scale = (0.45, 0.95, 1.5); h.data.materials.append(M_SKIN); h.parent = J['hand' + side]
    bpy.ops.object.shade_smooth()
    sy = 1 if side == 'L' else -1
    robe(J['thigh' + side], L['thigh'], 0.105, 0.095, sy)
    robe(J['shin' + side], L['shin'] - 0.08, 0.095, 0.112, sy)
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

KEYS = [(1, STAND), (12, STAND), (34, TAKBIR), (46, TAKBIR), (68, CHEST), (92, CHEST), (122, RUKU), (146, RUKU), (172, STAND), (184, STAND), (210, KNEEL), (236, SUJOOD), (252, SUJOOD)]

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

# smooth ease in/out
for o in bpy.data.objects:
    if o.animation_data and o.animation_data.action:
        act = o.animation_data.action
        curves = []
        if hasattr(act, 'fcurves'):
            curves = act.fcurves
        else:
            for layer in act.layers:
                for strip in layer.strips:
                    for cb in strip.channelbags:
                        curves.extend(cb.fcurves)
        for fc in curves:
            for kp in fc.keyframe_points:
                kp.interpolation = 'BEZIER'
                kp.easing = 'EASE_IN_OUT'

# ---------- cameras ----------
tgt = bpy.data.objects.new('tgt', None); S.collection.objects.link(tgt); tgt.location = (0.2, 0, 0.85)
def cam(name, loc, lens=40):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.object; c.name = name; c.data.lens = lens
    tc = c.constraints.new('TRACK_TO'); tc.target = tgt; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
    return c
front = cam('front', (2.9, -2.9, 1.45), 40)
side = front
S.camera = front
tgt.location = (0.15, 0, 0.92)
front.keyframe_insert('location', frame=1)
front.location = (2.3, -3.1, 1.15); front.keyframe_insert('location', frame=252)
tgt.keyframe_insert('location', frame=1)
tgt.location = (0.3, 0, 0.42); tgt.keyframe_insert('location', frame=252)
# arched window on the back wall
box('win', (0.7, 0.03, 1.1), (0.6, 2.98, 1.55), mat('winm', srgb('#E8DCC0'), disp=raw('#E8DCC0')))
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.35, depth=0.03, location=(0.6, 2.98, 2.1), rotation=(math.radians(90), 0, 0))
bpy.context.object.data.materials.append(bpy.data.materials['winm'])
wm = bpy.data.materials['winm']; bsdf = wm.node_tree.nodes['Principled BSDF']
bsdf.inputs['Emission Color'].default_value = (*srgb('#FFE9B8'), 1); bsdf.inputs['Emission Strength'].default_value = 2.5
S.render.image_settings.file_format = 'PNG'
if os.environ.get('COLOR'):
    cols={'thigh':(1,0,0),'shin':(0,0,1),'uarm':(0,1,0),'farm':(1,1,0),'hand':(1,0,1),'foot':(0,1,1)}
    for o in bpy.data.objects:
        if o.type=='MESH' and o.parent:
            for k,cv in cols.items():
                if o.parent.name.startswith(k):
                    m=mat('dbg'+k,cv); o.data.materials.clear(); o.data.materials.append(m)
if os.environ.get('DBG'):
    S.frame_set(int(os.environ['DBG']))
    for n in ('uarmR','farmR','handR','thighR','shinR','footR'):
        o=J[n]; print('DBG', n, tuple(round(x,3) for x in o.matrix_world.translation))
    from mathutils import Vector as V
    for o in bpy.data.objects:
        if o.type=='MESH' and o.parent and o.parent.name in ('torso','pelvis'):
            c=sum((o.matrix_world @ V(b) for b in o.bound_box), V())/8
            print('MESH', o.name, o.parent.name, tuple(round(x,2) for x in c))
elif STILL:
    S.frame_set(STILL)
    S.render.filepath = os.path.join(OUT, f'still_{STILL:04d}.png')
    bpy.ops.render.render(write_still=True)
else:
    S.render.filepath = os.path.join(OUT, 'f_')
    if os.environ.get('FR'):
        a,b=os.environ['FR'].split('-'); S.frame_start, S.frame_end = int(a), int(b)
    S.frame_step = int(os.environ.get('STEP','1'))
    bpy.ops.render.render(animation=True)
print("DONE")
