import sys, math
sys.path.insert(0, "/home/claude/e2d")
from dua_short import *
from scenes2d import *
D = "/home/claude/s4/proc"
names = ["p0", "p1", "p2", "p3", "p4", "p5", "p6"]
tl, total = prep_audio(D, names, {"p2": 0.3, "p4": 0.4, "p5": 0.4, "p6": 0.5})
talk = talk_env(tl, D)
S = dict(band=("ABOUT TO SHOUT AT YOUR KIDS?", "READ THIS FIRST"),
    captions={"p0": "Cereal on the floor. Shoes not on. The school bus is in ten minutes… and I can feel the shout coming.",
              "p1": "Then I remember how Allah describes the people He loves:", "p3": "Restrain. Not ‘never feel angry’. Just… hold it.",
              "p4": "So I breathe. I kneel down. And I say: ‘Okay. Let’s do it together.’",
              "p6": "Tired parent? Save this for tomorrow morning. And send it to someone who needs it."},
    cards=[dict(line="p2", h=520, asize=50, arabic=["وَٱلۡكَٰظِمِينَ ٱلۡغَيۡظَ وَٱلۡعَافِينَ عَنِ ٱلنَّاسِۗ", "وَٱللَّهُ يُحِبُّ ٱلۡمُحۡسِنِينَ"],
                text="“…who restrain anger and who pardon the people – and Allah loves the doers of good.”", ref="From Surah Aal Imran 3:134 · Saheeh International"),
           dict(line="p5", delay=1.0, h=420, asize=56, arabic="لَا يُكَلِّفُ ٱللَّهُ نَفۡسًا إِلَّا وُسۡعَهَاۚ",
                text="“Allah does not charge a soul except [with that within] its capacity.”", ref="From Surah Al-Baqarah 2:286 · Saheeh International")],
    end=dict(line="p6", delay=2.0, t1="Restrain. Breathe.", t2="Do it together."))
mom = Person("woman", skin="medium", top="#2F6F73", hijab="#F3D9C9", seed=9)
kid = Person("boy", skin="medium", top="#E0703A", hair="#2B211C", seed=11, age="child")
def scene(cr, t):
    s1, s4, s6 = tl["p1"][0], tl["p4"][0], tl["p6"][0]
    zk = 1.0 + 0.06 * inout(min(1, t / tl["p0"][1])) if t < s1 else 1.04
    cr.save(); cr.translate(VW / 2, 1100); cr.scale(zk, zk); cr.translate(-VW / 2, -1100)
    kitchen_table(cr, t, dusk=False); cereal_spill(cr, t)
    if t < s1:
        mk = min(1, t / tl["p0"][1])
        mom.draw(cr, 700, 1230, 1.2, t, "stressed", "angry", mk, look=(-0.6, 0.6), arms={})
        kid.draw(cr, 250, 1440, 0.95, t, "sad", look=(0.5, -0.3), tilt=-0.05)
    elif t < s4:
        mom.draw(cr, 690, 1230, 1.2, t, "calm", "peaceful", min(1, (t - s1) / 1.5), arms={})
        kid.draw(cr, 250, 1440, 0.95, t, "worried", look=(0.5, -0.4))
    else:
        k = min(1, (t - s4) / 1.2)
        mom.draw(cr, 640, lerp(1230, 1420, k), 1.2, t, "smile", talk=talk("p4", t, 2.4) * 0.6, look=(-0.6, 0),
                 arms={"L": [(-60, 140), (-190, 210)]} if k > 0.5 else {})
        kid.draw(cr, 250, 1440, 0.95, t, "worried", "smile", min(1, (t - s4) / 3), look=(0.5, 0))
    cr.restore()
if __name__ == "__main__":
    mix(tl, D, total, "/home/claude/s4/thu_mix.wav", {"whoosh": [tl["p2"][0] - 0.3, tl["p5"][0] + 0.8]})
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: render(S, tl, total, scene, None, None, still=float(tt)).save(f"/home/claude/s4/thu_{tt}.png")
    else: print(total, render(S, tl, total, scene, "/home/claude/s4/parent_anger.mp4", "/home/claude/s4/thu_mix.wav"))
