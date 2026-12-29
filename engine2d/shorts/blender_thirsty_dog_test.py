"""True-3D technical test (Blender/Cycles, headless): desert, stone well, CC0 dog model, sun + sky, moving camera.
Asset: low-poly-gray-wolf.glb from github.com/mintdotgg/free-low-poly-models (CC0-1.0), recoloured to a tan desert dog."""
import bpy, math, sys, os
from mathutils import Vector
OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "/home/claude/d3/frames/f_"
RES = (540, 960); FR = int(os.environ.get("FRAMES", "96")); SAMPLES = int(os.environ.get("SAMPLES", "12"))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = RES; sc.render.fps = 24; sc.frame_start = 1; sc.frame_end = FR
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = -1.6

def mat(name, base, rough=0.8, noise=None, bump=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*base, 1); b.inputs["Roughness"].default_value = rough
    if noise:
        tex = nt.nodes.new("ShaderNodeTexNoise"); tex.inputs["Scale"].default_value = noise; tex.inputs["Detail"].default_value = 8
        ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].color = (*[c * 0.7 for c in base], 1); ramp.color_ramp.elements[1].color = (*[min(1, c * 1.15) for c in base], 1)
        nt.links.new(tex.outputs["Fac"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
            nt.links.new(tex.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

# world: physical sky, low warm sun
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
sky = w.node_tree.nodes.new("ShaderNodeTexSky")
try: sky.sky_type = 'NISHITA'
except Exception: pass
for k, v in (("sun_elevation", math.radians(9)), ("sun_rotation", math.radians(200)), ("air_density", 1.6), ("dust_density", 4.0)):
    if hasattr(sky, k): setattr(sky, k, v)
bg = w.node_tree.nodes["Background"]; w.node_tree.links.new(sky.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 0.25
bpy.ops.object.light_add(type='SUN', rotation=(math.radians(80), 0, math.radians(35))); sun = bpy.context.object
sun.data.energy = 3.2; sun.data.color = (1.0, 0.68, 0.38); sun.data.angle = math.radians(2)

# dunes: subdivided plane displaced by noise
bpy.ops.mesh.primitive_plane_add(size=80); g = bpy.context.object
mod = g.modifiers.new("sub", 'SUBSURF'); mod.levels = 5; mod.render_levels = 5; mod.subdivision_type = 'SIMPLE'
tx = bpy.data.textures.new("dn", 'CLOUDS'); tx.noise_scale = 6.0
dm = g.modifiers.new("disp", 'DISPLACE'); dm.texture = tx; dm.strength = 1.2
g.data.materials.append(mat("sand", (0.72, 0.42, 0.20), 0.95, noise=40, bump=0.25))

# rocks
for i, (x, y, s) in enumerate(((-2.6, -1.2, 0.5), (3.0, 1.5, 0.8), (-4.5, 4.0, 1.2), (1.6, -2.4, 0.35))):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=s, location=(x, y, s * 0.3)); r = bpy.context.object
    r.scale = (1.3, 1.0, 0.7); r.rotation_euler = (0.3 * i, 0.2, i)
    r.data.materials.append(mat(f"rock{i}", (0.42, 0.30, 0.22), 0.9, noise=12, bump=0.6))

# stone well: hollow ring + posts + beam + rope + bucket
stone = mat("stone", (0.42, 0.33, 0.24), 0.9, noise=25, bump=0.8); wood = mat("wood", (0.33, 0.20, 0.11), 0.7, noise=60, bump=0.3)
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.9, depth=0.9, location=(0, 0, 0.45)); outer = bpy.context.object
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.72, depth=1.2, location=(0, 0, 0.5)); inner = bpy.context.object
b = outer.modifiers.new("hole", 'BOOLEAN'); b.object = inner; b.operation = 'DIFFERENCE'
bpy.context.view_layer.objects.active = outer; bpy.ops.object.modifier_apply(modifier="hole"); bpy.data.objects.remove(inner)
outer.data.materials.clear(); outer.data.materials.append(stone); outer.active_material = stone
for poly in outer.data.polygons: poly.material_index = 0
bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.71, depth=0.02, location=(0, 0, 0.05)); water = bpy.context.object
water.data.materials.append(mat("dark", (0.02, 0.02, 0.02), 0.2))
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(sx * 0.95, 0, 1.2)); p = bpy.context.object; p.scale = (0.1, 0.1, 1.5); p.data.materials.append(wood)
bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.07, depth=2.1, location=(0, 0, 1.92), rotation=(0, math.radians(90), 0)); bpy.context.object.data.materials.append(wood)
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.012, depth=0.8, location=(0, 0, 1.5)); bpy.context.object.data.materials.append(wood)
bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.14, depth=0.22, location=(0, 0, 1.05)); bpy.context.object.data.materials.append(wood)

# dog: CC0 model, recoloured tan, head lowered to the wet patch; breathing via shape scale
bpy.ops.import_scene.gltf(filepath="/home/claude/d3/assets/low-poly-gray-wolf.glb")
dog = [o for o in bpy.context.selected_objects if o.type == 'MESH'][0]
for o in bpy.context.selected_objects:
    if o.parent is None: root = o
dims = dog.dimensions; sc_ = 1.05 / max(dims); root.scale = (sc_, sc_, sc_)
root.rotation_mode = "XYZ"; root.location = (1.55, -0.9, 0.0); root.rotation_euler = (0, 0, math.radians(35))
tan = mat("dogfur", (0.55, 0.34, 0.16), 0.85, noise=80, bump=0.15)
dog.data.materials.clear(); dog.data.materials.append(tan)
bpy.context.view_layer.update()
low = min((dog.matrix_world @ v.co).z for v in dog.data.vertices); root.location.z -= low
for f in range(1, FR + 1, 4):                                                         # panting breath
    s = sc_ * (1 + 0.025 * math.sin(f * 1.7)); root.scale = (sc_, s, sc_ * (1 + 0.02 * math.sin(f * 1.7))); root.keyframe_insert("scale", frame=f)
# wet mud patch
bpy.ops.mesh.primitive_circle_add(vertices=32, radius=0.45, fill_type='NGON', location=(2.05, -1.45, 0.02)); wet = bpy.context.object; wet.scale = (1, 0.6, 1)
wm = mat("wet", (0.22, 0.14, 0.08), 0.08); wet.data.materials.append(wm)

# camera: slow dolly arc from behind the well rim to a low shot on the dog (occlusion + parallax)
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam; cam.data.lens = 32
bpy.ops.object.empty_add(location=(0.9, -0.6, 0.6)); tgt = bpy.context.object
tc = cam.constraints.new('TRACK_TO'); tc.target = tgt; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
for f, ang, r, z in ((1, 115, 5.5, 1.6), (FR, 60, 3.6, 0.7)):
    a = math.radians(ang); cam.location = (math.cos(a) * r, math.sin(a) * r, z); cam.keyframe_insert("location", frame=f)
tgt.location = (0.4, -0.2, 0.9); tgt.keyframe_insert("location", frame=1); tgt.location = (1.7, -1.1, 0.35); tgt.keyframe_insert("location", frame=FR)
cam.data.dof.use_dof = True; cam.data.dof.focus_object = tgt; cam.data.dof.aperture_fstop = 2.8

sc.render.filepath = OUT; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92
if os.environ.get("ONE"):
    sc.frame_set(int(os.environ["ONE"])); sc.render.filepath = OUT; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start = int(os.environ.get('FS', 1)); sc.frame_end = int(os.environ.get('FE', FR)); sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('TH', 2))
    bpy.ops.render.render(animation=True)
