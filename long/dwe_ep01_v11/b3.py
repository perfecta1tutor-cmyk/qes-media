import bpy,math,random,sys
from mathutils import Vector
which=sys.argv[1]; SM=int(sys.argv[2]); scale=int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SM; S.cycles.use_denoising=True
S.cycles.max_bounces=5; S.render.resolution_x=2112; S.render.resolution_y=1188; S.render.resolution_percentage=scale
S.view_settings.view_transform='AgX'; S.render.image_settings.file_format='PNG'
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True
def world(c,s): b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*c,1); b.inputs[1].default_value=s
def mat(name,c1,c2,sc=4,stretch=(1,1,1),bump=.3,rough=.85,detail=8,dist=.6):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; p=n['Principled BSDF']
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=stretch
    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=sc; nz.inputs['Detail'].default_value=detail; nz.inputs['Distortion'].default_value=dist
    r=n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.32; r.color_ramp.elements[1].position=.7
    r.color_ramp.elements[0].color=(*c1,1); r.color_ramp.elements[1].color=(*c2,1)
    b=n.new('ShaderNodeBump'); b.inputs['Strength'].default_value=bump; b.inputs['Distance'].default_value=.05
    l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],nz.inputs['Vector']); l.new(nz.outputs[0],r.inputs[0]); l.new(r.outputs[0],p.inputs['Base Color']); l.new(nz.outputs[0],b.inputs['Height']); l.new(b.outputs[0],p.inputs['Normal'])
    p.inputs['Roughness'].default_value=rough; return m
def box(loc,size,m,bev=.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=size; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    o.data.materials.append(m); return o
def cam(loc,tgt,lens,fs=None,fd=None):
    d=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',d); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); d.lens=lens
    if fs: d.dof.use_dof=True; d.dof.aperture_fstop=fs; d.dof.focus_distance=fd or (Vector(tgt)-Vector(loc)).length
    S.camera=o
def light(kind,loc,e,c,size=1,tgt=None,ang=None):
    d=bpy.data.lights.new('l',kind); d.energy=e; d.color=c; o=bpy.data.objects.new('l',d); S.collection.objects.link(o); o.location=loc
    if kind=='AREA': d.size=size
    if kind=='SUN': d.angle=.02
    if kind=='POINT': d.shadow_soft_size=size
    if tgt: o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
random.seed(4)
if which.startswith('m'):
    mud=mat('mud',(.22,.13,.07),(.40,.26,.15),3,bump=.5); sand=mat('sand',(.26,.17,.10),(.42,.30,.18),9,bump=.35)
    bark=mat('bark',(.07,.04,.02),(.22,.13,.07),5,(1,1,3.5),bump=.9); wood=mat('wood',(.10,.045,.018),(.30,.15,.06),3,(1,9,9),bump=.25,rough=.55)
    frond=mat('frond',(.10,.07,.02),(.30,.22,.08),6,(1,8,1),bump=.8); reed=mat('reed',(.28,.19,.09),(.44,.32,.16),8,(1,14,1),bump=.5)
    box((0,0,-.1),(30,30,.2),sand,0)
    # back wall of mud bricks
    for r in range(13):
        for c in range(22):
            x=-11+c+(.5 if r%2 else 0); z=.16+r*.31
            if 8<=r<=10 and c in(6,15): continue
            box((x,6.1+random.uniform(-.025,.025),z),(.97,.45,.285),mud,.035,(0,random.uniform(-.008,.008),random.uniform(-.012,.012)))
    box((-9.5,0,2),(.5,14,4.2),mud,.03)
    # palm trunk columns, segmented rings
    for (x,y) in [(-5.4,3.6),(-2.7,3.6),(2.7,3.6),(5.4,3.6),(-5.4,-.2),(5.4,-.2),(-2.9,-.4),(2.9,-.4),(-5.6,-4),(5.6,-4)]:
        for k in range(22):
            z=.09+k*.185; rr=.23+.012*math.sin(k*2.1)-.0015*k
            bpy.ops.mesh.primitive_cone_add(vertices=14,radius1=rr-.025,radius2=rr+.035,depth=.19,location=(x+.02*math.sin(k*.3+x),y,z),rotation=(0,0,k*.55)); bpy.context.object.data.materials.append(bark)
    # beams and palm-frond roof with gaps
    for y in (3.6,-.2,-4): 
        bpy.ops.mesh.primitive_cylinder_add(radius=.17,depth=24,location=(0,y,4.2),rotation=(0,math.pi/2,0)); bpy.context.object.data.materials.append(bark)
    box((0,6.42,2),(26,.2,4.6),mud,0)
    for i in range(260):
        x=random.uniform(-11,11); y=random.uniform(-6,6)
        if (abs(x-.9)<.75 and -.4<y<2.6) or (abs(x+3.6)<.35 and 0<y<2): continue
        box((x,y,4.42+random.uniform(0,.3)),(random.uniform(.08,.17),random.uniform(1.6,3.4),.02),frond,0,(random.uniform(-.05,.05),random.uniform(-.1,.1),random.uniform(-.35,.35)))
    for i in range(24):
        bpy.ops.mesh.primitive_cylinder_add(radius=.06,depth=12.4,location=(-10.4+i*.9+random.uniform(-.08,.08),0,4.42),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(bark)
    for i in range(44):
        for j in range(26):
            x=-10.8+i*.5; y=-6.2+j*.5
            if random.random()<.10 or (abs(x-1.9)<.55 and -.6<y<1.4) or (abs(x+2.2)<.4 and .2<y<1.4): continue
            box((x,y,4.74+random.uniform(0,.05)),(.56,.56,.04),frond,0,(0,0,random.uniform(-.12,.12)))
    # simple three-step wooden pulpit against the back wall
    if which!='mats':
        for k in range(3):
            y0=5.5; d=1.65-k*.5; z=.3*(k+1)
            box((0,y0-d/2,z-.04),(1.15,d,.08),wood,.015)
            box((0,y0-d+.04,z-.19),(1.05,.05,.24),wood,.01)
        for sx in(-1,1):
            for k in range(3): box((sx*.55,5.5-(1.65-k*.5)/2,.3*(k+1)-.2),(.06,1.65-k*.5,.3),wood,.01)
            box((sx*.55,5.42,1.25),(.09,.09,.95),wood,.02)
        box((0,5.46,1.42),(1.1,.06,.42),wood,.02)
    # reed mats
    for r in range(4):
        for c in range(5): box((-4.4+c*2.2+random.uniform(-.06,.06),-4.6+r*1.75,.012),(1.95,1.15,.02),reed,.004,(0,0,random.uniform(-.03,.03)))
    world((.30,.36,.5),.16)
    light('SUN',(3,-2,9),26,(1,.80,.55),tgt=(-.6,4.6,0)) if which!='m3' else light('SUN',(-6,2,7),26,(1,.70,.42),tgt=(1.2,4.8,0))
    light('AREA',(.6,2.2,3.9),95,(1,.85,.62),2.2,(0,4.8,.5)); light('AREA',(0,-5.5,2.6),75,(.85,.75,.7),6,(0,3,1))
    if which=='m1': cam((.9,-6.2,1.65),(0,4.8,1.35),27)
    if which=='m2': cam((1.9,2.5,.62),(-.1,5.1,.95),32,2.0)
    if which=='m3': cam((-4.4,-3.4,1.0),(.3,4.8,1.0),40,2.8)
    if which=='mats': cam((-4.2,-6.3,.75),(1.6,2.0,.25),30,2.2,4.2)
    if which=='m4': cam((-1.25,3.3,1.75),(.15,5.3,.75),42,1.8)
else:
    deck=mat('deck',(.045,.022,.012),(.16,.085,.045),2.2,(1,10,10),bump=.5,rough=.6); fib=mat('fib',(.28,.17,.075),(.62,.43,.22),30,(1,1,1),bump=.5,rough=.95)
    for i in range(16): box((0,-4+i*.52,-.1),(16,.5,.2),deck,.02)
    R=.085
    # rope centreline with knots
    N=int(which[1:].split('_')[0]); pts=[]
    def centre(u): return Vector((-5.6+11.2*u, .55*math.sin(u*6.0+.4)+.25*math.sin(u*13), R*1.03))
    kn=[(i+.8)/(N+.6) for i in range(N)]
    M=1500
    def path():
        out=[]
        for i in range(M+1):
            out.append(centre(i/M))
        return out
    C=path()
    def strand(C,ph,turns,r,off):
        cu=bpy.data.curves.new('s','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; sp=cu.splines.new('POLY'); sp.points.add(len(C)-1)
        for i,p in enumerate(C):
            t=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]).normalized(); up=Vector((0,0,1)); s=t.cross(up).normalized(); u=s.cross(t)
            a=ph+turns*i/len(C)*2*math.pi; q=p+s*math.cos(a)*off+u*math.sin(a)*off; sp.points[i].co=(*q,1)
        o=bpy.data.objects.new('s',cu); S.collection.objects.link(o); cu.materials.append(fib)
    for k in range(3): strand(C,k*2*math.pi/3,46,R*.56,R*.52)
    # overhand-style knots: a tight wrapped trefoil sitting on the rope
    for u in kn:
        c=centre(u); t=(centre(u+.002)-centre(u-.002)).normalized(); s=t.cross(Vector((0,0,1))).normalized(); up=s.cross(t)
        K=[]; rr=random.uniform(.92,1.08); tw=random.uniform(-.5,.5)
        for i in range(241):
            a=i/240*2*math.pi
            x=math.sin(a)+2*math.sin(2*a); y=math.cos(a)-2*math.cos(2*a); z=-math.sin(3*a)
            y2=y*math.cos(tw)-z*math.sin(tw); z2=y*math.sin(tw)+z*math.cos(tw)
            K.append(c+up*.06+(t*x*.052+s*y2*.066+up*z2*.085)*rr)
        for k in range(3): strand(K,k*2*math.pi/3,7,R*.50,R*.46)
    world((.012,.02,.05),.5)
    light('POINT',(-2.4,2.6,2.1),620,(1,.50,.17),.12); light('AREA',(6,4,6),150,(.35,.5,1),4,(0,0,0))
    if which=='k3_a': cam((-1.5,-3.0,1.35),(-.5,.1,.12),48,1.6)
    if which=='k9_b': cam((-5.0,-2.1,1.0),(.6,.25,.1),42,1.8,4.0)
    if which=='k14_c': cam((.2,-2.6,4.6),(.2,.15,.1),38,3.5)
S.render.filepath=f'/{"/".join(__file__.split("/")[1:-1])}/r3/{which}.png' if __file__.startswith('/') else f'r3/{which}.png'
bpy.ops.render.render(write_still=True)
