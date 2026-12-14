import sys, math
sys.path.insert(0, "/home/claude/e2d")
from dua_short import *
from scenes2d import *
D = "/home/claude/s4/proc"
names = ["f0", "f1", "f2", "f3", "f4"]
tl, total = prep_audio(D, names, {"f1": 0.4, "f2": 0.6, "f3": 0.6, "f4": 0.6}, tail=3.5)
talk = talk_env(tl, D)
S = dict(band=("THERE’S AN HOUR EVERY FRIDAY", "YOU SHOULDN’T WASTE"),
    captions={"f0": "Friday, after Asr. My daughter asks why I'm not on my phone.",
              "f1": "I tell her: the Prophet ﷺ said Friday has an hour when a Muslim asks Allah for something, and He gives it to him. And he said: look for it in the last hour, after Asr.",
              "f2": "She goes quiet. Then she raises her little hands… and asks Allah to make Grandma better.",
              "f3": "Scholars differ on exactly which hour it is. So we keep asking, together, until Maghrib.",
              "f4": "Friday's last hour. Don't waste it on your phone. Send this to someone before Maghrib."},
    cards=[dict(line="f1", delay=2.0, hold=0.8, h=420, text="“Friday has twelve hours… in it is an hour when a Muslim asks Allah for something and He gives it to him. Seek it in the last hour after ’Asr.”",
                ref="Sunan Abi Dawud 1048 · sahih (al-Albani)"),
           dict(line="f3", h=250, text="Scholars differ on which hour it is.", ref="So keep asking until Maghrib")],
    end=dict(line="f4", delay=2.0, t1="Asr to Maghrib", t2="Don’t waste it.", t3="Send this to someone before Maghrib."))
dad = Person("man", skin="tan", top="#E8E3D8", cap=True, seed=12)
girl = Person("girl", skin="tan", top="#F2A6B3", hair="#2B211C", seed=13, age="child")
def scene(cr, t):
    s2 = tl["f2"][0]
    zk = 1.04 + 0.03 * math.sin(t * 0.12)
    cr.save(); cr.translate(VW / 2, 1100); cr.scale(zk, zk); cr.translate(-VW / 2, -1100)
    home_window(cr, t)
    glow(cr, 540, 600, 700, h("FFC97A"), 0.25)   # late-afternoon gold
    dua = t >= s2 + 1.2
    da = {"L": arm_raise_dua("L"), "R": arm_raise_dua("R")} if t >= tl["f3"][0] else {}
    dad.draw(cr, 700, 1220, 1.25, t, "calm" if t < s2 else "smile", talk=talk("f1", t) * 0.8, look=(-0.5, 0.4), arms=da)
    ga = {"L": arm_raise_dua("L"), "R": arm_raise_dua("R")} if dua else {}
    girl.draw(cr, 300, 1300, 1.1, t, "surprised" if t < tl["f0"][1] else ("peaceful" if dua else "calm"), look=(0.6, -0.5), arms=ga)
    cr.restore()
if __name__ == "__main__":
    mix(tl, D, total, "/home/claude/s4/fri_mix.wav", {"whoosh": [tl["f1"][0] + 1.8]})
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: render(S, tl, total, scene, None, None, still=float(tt)).save(f"/home/claude/s4/fri_{tt}.png")
    else: print(total, render(S, tl, total, scene, "/home/claude/s4/friday_hour.mp4", "/home/claude/s4/fri_mix.wav"))
