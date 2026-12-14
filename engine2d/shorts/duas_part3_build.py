import sys, math
sys.path.insert(0, "/home/claude/e2d")
from dua_short import *
from scenes2d import *
D = "/home/claude/s3/proc"
names = ["v8", "v9", "v10", "v11", "v13", "v14", "v15"]
tl, total = prep_audio(D, names, {"v11": 0.4, "v13": 0.3, "v14": 0.5, "v15": 0.4})
talk = talk_env(tl, D)
S = dict(band=("MIND WON’T STOP?", "SAY THIS DU’A"), series="DU’AS FOR HARD MOMENTS · PART 3",
    captions={"v8": "I'm sitting in the car outside our block. I can't go up yet… my mind won't stop.",
              "v9": "His job. The bills. The kids. Every thought makes the next one louder.",
              "v10": "Then I remember the du’a the Prophet ﷺ taught for the one in distress:",
              "v14": "Not to myself. Not even for a blink. I breathe… and I go up.",
              "v15": "Save it for the nights your mind won't stop. And send it to someone who needs it."},
    dua=dict(**{"from": "v11", "to": "v13"}, meaning_line="v13", intro="The du’a for the one in distress:", h=900, asize=56, alh=110,
             arabic=["اللَّهُمَّ رَحْمَتَكَ أَرْجُو، فَلَا تَكِلْنِي", "إِلَى نَفْسِي طَرْفَةَ عَيْنٍ، وَأَصْلِحْ لِي", "شَأْنِي كُلَّهُ، لَا إِلَهَ إِلَّا أَنْتَ"],
             translit="Allahumma rahmataka arju, fala takilni ila nafsi tarfata ’ayn, wa aslih li sha’ni kullah, la ilaha illa ant",
             meaning="O Allah, it is Your mercy that I hope for. Do not leave me to myself even for the blink of an eye, and set right all my affairs. There is no god but You.",
             ref="Sunan Abi Dawud 5090 · hasan (al-Albani)"),
    cards=[], end=dict(line="v15", delay=2.2, t1="For the nights your", t2="mind won’t stop."))
her = Person("woman", skin="light", top="#6B5B8E", hijab="#D9C7E8", seed=8)
def scene(cr, t):
    s0, e0 = tl["v11"][0], tl["v13"][1]
    zk = 1.0 + 0.10 * inout(min(1, t / tl["v9"][1])) if t < s0 else 1.06 - 0.04 * inout((t - s0) / (total - s0))
    cr.save(); cr.translate(VW / 2, 1050); cr.scale(zk, zk); cr.translate(-VW / 2, -1050)
    car_evening(cr, t)
    wheel = {"L": [(-10, 190), (140, 250)], "R": [(10, 190), (-140, 250)]}
    if t < tl["v9"][1]:
        ex, ex2, k = "worried", "stressed", min(1, t / 8); arms = wheel
    elif t < s0 - 0.3:
        ex, ex2, k = "stressed", "calm", min(1, (t - tl["v9"][1]) / 2); arms = wheel
    elif t <= e0:
        ex, ex2, k = "peaceful", None, 0; arms = {"L": arm_raise_dua("L"), "R": arm_raise_dua("R")}
    else:
        ex, ex2, k = "calm", "smile", min(1, (t - e0) / 2); arms = wheel
    her.draw(cr, 540, 1330, 1.55, t, ex, ex2, k, talk=talk("v14", t) * 0.5, look=(0.1, -0.2) if t < s0 else (0, 0), arms=arms)
    # steering wheel rim over her hands
    cr.new_path(); cr.arc(540, 1700, 300, math.pi * 1.08, math.pi * 1.92); col(cr, h("111318")); cr.set_line_width(52); cr.stroke()
    cr.restore()
if __name__ == "__main__":
    mix(tl, D, total, "/home/claude/s3/wed_mix.wav", {"whoosh": [tl["v11"][0] - 0.4]})
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: render(S, tl, total, scene, None, None, still=float(tt)).save(f"/home/claude/s3/wed_{tt}.png")
    else:
        print(total, render(S, tl, total, scene, "/home/claude/s3/worry_night.mp4", "/home/claude/s3/wed_mix.wav"))
