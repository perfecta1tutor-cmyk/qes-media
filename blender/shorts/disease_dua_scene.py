import sys, os, math
sys.path.insert(0, '/home/claude/bl')
from blib import *

OUT = sys.argv[1]; STILL = int(sys.argv[2]) if len(sys.argv) > 2 else None
S = setup(720, 1280, 1100, world='#A9C3D6')

# ---------- Set A: office pantry (around x=0) ----------
box('A_floor', (8, 8, 0.02), (0, 0, -0.01), '#B9B2A6')
box('A_wall', (8, 0.05, 4), (0, 1.6, 2), '#DCE3E8')
box('A_wall2', (0.05, 8, 4), (-1.6, 0, 2), '#C9D3DA')
box('A_counter', (1.8, 0.6, 0.9), (0.4, 1.25, 0.45), '#8C9AA8')
box('A_top', (1.84, 0.64, 0.05), (0.4, 1.25, 0.92), '#E9ECEF')
box('A_sink', (0.45, 0.35, 0.04), (0.95, 1.2, 0.94), '#9AA6B2')
cyl('A_tap', 0.02, 0.3, (0.95, 1.42, 1.08), '#C0C8D0')
box('A_lunch', (0.26, 0.18, 0.09), (0.05, 1.15, 0.99), '#E0703A')
box('A_lunchlid', (0.27, 0.19, 0.02), (0.05, 1.15, 1.04), '#F29A55')
# wall TV showing a neutral alert screen
box('A_tv', (0.95, 0.05, 0.55), (-0.95, 1.56, 1.75), '#15181F')
box('A_tvscreen', (0.88, 0.04, 0.48), (-0.95, 1.54, 1.75), '#C9D6E2')
box('A_tvband', (0.88, 0.035, 0.10), (-0.95, 1.53, 1.92), '#C0453A')
# pantry window (evening for the last shot)
box('A_win', (0.9, 0.05, 1.0), (1.35, 1.57, 1.75), '#F6C98A')
box('A_winframe', (0.96, 0.04, 1.06), (1.35, 1.585, 1.75), '#5F6B78')
bpy.ops.object.text_add(location=(-1.35, 1.50, 1.89), rotation=(math.radians(90), 0, 0))
tx = bpy.context.object; tx.data.body = 'HEALTH ALERT'; tx.data.size = 0.075; tx.data.materials.append(mat('#FFFFFF'))
bpy.ops.object.text_add(location=(-1.35, 1.50, 1.70), rotation=(math.radians(90), 0, 0))
tx2 = bpy.context.object; tx2.data.body = 'New virus cases reported'; tx2.data.size = 0.05; tx2.data.materials.append(mat('#2A3340'))
son = person('son', 'man', loc=(0.05, 0.55, 0), yaw=-60, colors=dict(top='#5E8FC9', bottom='#2F3440'))

# ---------- Set B: mother's sunny window (around x=20) ----------
X = 20
box('B_floor', (8, 8, 0.02), (X, 0, -0.01), '#C9A97E')
box('B_wall', (8, 0.05, 4), (X, 1.6, 2), '#F0E2C4')
box('B_win', (1.5, 0.05, 1.5), (X + 0.6, 1.57, 1.65), '#FFF1C2')
box('B_winframe_v', (0.05, 0.06, 1.5), (X + 0.6, 1.55, 1.65), '#FFFFFF')
box('B_winframe_h', (1.5, 0.06, 0.05), (X + 0.6, 1.55, 1.65), '#FFFFFF')
box('B_sill', (1.7, 0.3, 0.05), (X + 0.6, 1.45, 0.9), '#FFFFFF')
for i, cx in enumerate((-0.05, 0.45, 0.95)):
    cyl('B_pot%d' % i, 0.09, 0.16, (X + cx + 0.1, 1.45, 1.0), '#C8643C')
    sphere(0.13, (X + cx + 0.1, 1.45, 1.18), '#4E9A5A', None, (1, 1, 0.9))
box('B_curtain', (0.25, 0.06, 1.7), (X - 0.35, 1.5, 1.6), '#E7B9A0')
mom = person('mom', 'woman', loc=(X + 0.25, 0.75, 0), yaw=-110, colors=dict(dress='#A8746C', hijab='#F1E6D2'))

phone(son, 'R'); phone(mom, 'L')
# ---------- timing ----------
T = dict(m0=(0.2, 6.2), m1=(6.5, 12.65), m2=(13.0, 20.56), m5=(20.9, 28.29), m6=(28.7, 36.07), m7=(36.5, 41.76))
WASH = P(head=20, wristL=(0.40, 0.07, 1.0), epoleL=(-0.5, 1, -0.3), hdirL=(1, -0.2, -0.6),
         wristR=(0.40, -0.07, 1.0), epoleR=(-0.5, -1, -0.3), hdirR=(1, 0.2, -0.6))
WASH2 = P(head=20, wristL=(0.42, 0.02, 1.02), epoleL=(-0.5, 1, -0.3), hdirL=(1, -0.4, -0.5),
          wristR=(0.38, -0.02, 0.98), epoleR=(-0.5, -1, -0.3), hdirR=(1, 0.4, -0.5))
CALM = P(head=-2)
LOOKDOWN = P(head=22, twist=0)
animate(son, [(F(0), PHONE_EAR), (F(6.0), PHONE_EAR), (F(6.6), STAND), (F(28.7), STAND),
              (F(29.5), WASH), (F(30.3), WASH2), (F(31.1), WASH), (F(31.9), WASH2), (F(32.7), WASH), (F(33.5), WASH2),
              (F(34.3), WASH), (F(36.3), STAND), (F(44), CALM)])
POINT = P(head=4, wristR=(0.48, -0.16, 1.32), epoleR=(0, -1, -0.5), hdirR=(1, 0, 0.1),
          wristL=(0.09, 0.12, 1.56), epoleL=(0.35, 0.35, -1), hdirL=(0.05, -0.25, 1))
MPHONE = P(head=2, htwist=-6, wristL=(0.09, 0.12, 1.56), epoleL=(0.35, 0.35, -1), hdirL=(0.05, -0.25, 1))
animate(mom, [(F(0), MPHONE), (F(28.4), MPHONE), (F(29.2), POINT), (F(32.0), POINT), (F(33.0), MPHONE), (F(44), MPHONE)])
r = son['root']
for f, loc, yaw in ((F(0), (0.55, 0.55, 0), -60), (F(32.0), (0.55, 0.55, 0), -60), (F(32.1), (0.72, 0.72, 0), 70), (F(36.3), (0.72, 0.72, 0), 70), (F(36.4), (0.6, 0.6, 0), -40), (F(44), (0.6, 0.6, 0), -40)):
    r.location = loc; r.rotation_euler = (0, 0, math.radians(yaw)); r.keyframe_insert('location', frame=f); r.keyframe_insert('rotation_euler', frame=f)
smooth_all()
for fc_owner in (r,):
    pass

# ---------- cameras ----------
# son in pantry (0-6.5): medium front 3/4, push in
c1, t1 = camera('c1', 40, (0.2, 0.6, 1.4))
keyloc(c1, F(0), (2.2, -1.55, 1.55)); keyloc(c1, F(6.5), (1.9, -1.15, 1.5))
# mother at window (6.5-28.7): front 3/4, slow push; tighter during the du'a
c2, t2 = camera('c2', 38, (X + 0.2, 0.8, 1.3))
keyloc(c2, F(6.5), (X - 1.6, -1.4, 1.5)); keyloc(c2, F(28.7), (X - 1.15, -0.95, 1.45))
# mother points gently (28.7-32.6)
c3, t3 = camera('c3', 45, (X + 0.3, 0.75, 1.3))
keyloc(c3, F(28.7), (X - 1.4, -0.8, 1.45)); keyloc(c3, F(32.6), (X - 1.25, -0.7, 1.45))
# son washes hands (32.6-36.4)
c4, t4 = camera('c4', 40, (0.6, 1.0, 1.1))
keyloc(c4, F(32.6), (2.1, -0.6, 1.5)); keyloc(c4, F(36.4), (1.95, -0.45, 1.45))
# son calm, end (36.4-44)
c5, t5 = camera('c5', 36, (0.3, 0.8, 1.3))
keyloc(c5, F(36.4), (2.0, -1.4, 1.5)); keyloc(c5, F(44), (2.6, -2.0, 1.6))
render(S, OUT, [(c1, 0), (c2, 6.5), (c3, 28.7), (c4, 32.6), (c5, 36.4)], still=STILL,
       fr=tuple(map(int, os.environ.get('FR', '1-1100').split('-'))))
