import sys, math
sys.path.insert(0, "/home/claude/e2d")
from dua_short import *
from scenes2d import *
D = "/home/claude/s4/proc"
names = ["t0", "t1", "t2", "t3", "t4", "t5", "t6"]
tl, total = prep_audio(D, names, {"t1": 0.4, "t2": 0.4, "t3": 0.5, "t4": 0.5, "t5": 0.7, "t6": 0.8})
talk = talk_env(tl, D)
S = dict(band=("WANT REVENGE?", "READ THIS FIRST"),
    captions={"t0": "They laughed at me in front of everyone. I'm typing the perfect reply… the one that will destroy him.",
              "t1": "Then I remember the day the Prophet ﷺ called the hardest day of his life.",
              "t2": "Aishah (radiyallahu anha) asked him if he had ever faced a day harder than Uhud. He said yes: the day he asked a leader of Ta’if for support, and was turned away.",
              "t3": "He walked away in deep grief. Then the angel of the mountains came, and said: if you wish, I will bring the two mountains down on them.",
              "t5": "He had the power to destroy them… and he chose hope.",
              "t6": "I delete my reply. Someone hurt you today? Choose hope. And send this to someone who needs it."},
    cards=[dict(line="t4", h=430, text="\u201CNo, I hope that Allah will let them beget children who will worship Allah alone, and will worship none besides Him.\u201D",
                ref="Sahih al-Bukhari 3231"),
           dict(line="t5", h=200, text="He chose hope.", ref="Sahih al-Bukhari 3231 · Sahih Muslim 1795")],
    end=dict(line="t6", delay=2.6, t1="Someone hurt you?", t2="Choose hope."))
guy = Person("man", skin="light", top="#3F5E78", hair="#3A2A20", seed=14)
def scene(cr, t):
    s2, s6 = tl["t2"][0], tl["t6"][0]
    if t < s2 - 0.2 or t >= s6 - 0.3:
        zk = 1.04 + 0.06 * inout(min(1, t / tl["t1"][1])) if t < s2 else 1.06
        cr.save(); cr.translate(VW / 2, 1100); cr.scale(zk, zk); cr.translate(-VW / 2, -1100)
        bus_evening(cr, t)
        if t < s2:
            guy.draw(cr, 540, 1300, 1.45, t, "angry" if t < tl["t1"][0] else "angry", "sad", min(1, max(0, (t - tl["t1"][0]) / 2)),
                     look=(0.0, 0.8), arms={"R": arm_hold_front("R"), "L": arm_hold_front("L")})
            phone(cr, 540 + 1.45 * -40, 1300 + 1.45 * 195, 1.5, 0.0, 1.0)
        else:
            guy.draw(cr, 540, 1300, 1.45, t, "calm", "smile", min(1, (t - s6) / 2.5), look=(0, 0), arms={"R": arm_hold_front("R")})
            phone(cr, 540 + 1.45 * 20, 1300 + 1.45 * 195, 1.3, 0.1, 0.3)
        cr.restore()
    else:   # the story: Ta'if valley and its mountains (no people shown)
        zk = 1.0 + 0.10 * inout((t - s2) / (s6 - s2))
        cr.save(); cr.translate(VW / 2, 900); cr.scale(zk, zk); cr.translate(-VW / 2, -900)
        mountains(cr, t, cloud=min(1, max(0, (t - tl["t3"][0] - 1.5) / 1.5)))
        cr.restore()
if __name__ == "__main__":
    mix(tl, D, total, "/home/claude/s4/sat_mix.wav", {"whoosh": [tl["t2"][0] - 0.3, tl["t6"][0] - 0.3]})
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: render(S, tl, total, scene, None, None, still=float(tt)).save(f"/home/claude/s4/sat_{tt}.png")
    else: print(total, render(S, tl, total, scene, "/home/claude/s4/taif_hope.mp4", "/home/claude/s4/sat_mix.wav"))
