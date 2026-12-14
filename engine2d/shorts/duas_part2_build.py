import sys, math
sys.path.insert(0, "/home/claude/e2d")
from dua_short import *
from scenes2d import *
D = "/home/claude/s3/proc"
names = ["v0", "v1", "v2", "v4", "v5", "v6", "v7"]
tl, total = prep_audio(D, names, {"v4": 0.4, "v5": 0.3, "v6": 0.5, "v7": 0.5})
talk = talk_env(tl, D)
S = dict(band=("LOST YOUR JOB?", "SAY THIS DU’A TONIGHT"), series="DU’AS FOR HARD MOMENTS · PART 2",
    captions={"v0": "He came home early today. He didn't say a word… he just showed me the email. His job is gone.",
              "v1": "Rent. School fees. The car loan. I could see all of it on his face.",
              "v2": "So I held his hand, and we said the du’a the Prophet ﷺ used to make:",
              "v6": "Then I reminded him what Allah says:",
              "v7": "Tomorrow, he starts looking again. Tonight, we say it together. Save it, and send it to someone who needs it."},
    dua=dict(**{"from": "v4", "to": "v5"}, meaning_line="v5", intro="The Prophet ﷺ used to say:", h=900, asize=58, alh=92,
             arabic=["اللَّهُمَّ إِنِّي أَعُوذُ بِكَ مِنَ الْهَمِّ وَالْحَزَنِ،", "وَالْعَجْزِ وَالْكَسَلِ، وَالْجُبْنِ وَالْبُخْلِ،", "وَضَلَعِ الدَّيْنِ، وَغَلَبَةِ الرِّجَالِ"],
             translit="Allahumma inni a’udhu bika minal-hammi wal-hazan, wal-’ajzi wal-kasal, wal-jubni wal-bukhl, wa dala’id-dayni wa ghalabatir-rijal",
             meaning="O Allah, I seek refuge in You from worry and grief, from helplessness and laziness, from cowardice and stinginess, from crushing debt, and from being overpowered by people.",
             ref="Sahih al-Bukhari 6369"),
    cards=[dict(line="v0", delay=1.2, hold=0.0, h=300, text="\u201CYour role has been made redundant, effective immediately.\u201D", ref="Email from HR \u00B7 4:12 pm"),
           dict(line="v6", delay=1.8, h=560, asize=52, arabic=["وَمَن يَتَّقِ ٱللَّهَ يَجۡعَل لَّهُۥ مَخۡرَجٗا", "وَيَرۡزُقۡهُ مِنۡ حَيۡثُ لَا يَحۡتَسِبُۚ"],
                text="“Whoever fears Allah – He will make for him a way out, and will provide for him from where he does not expect.”",
                ref="Surah At-Talaq 65:2–3 · Saheeh International")],
    end=dict(line="v7", delay=2.5, t1="Tonight, say it together.", t2="Save it for hard days."))
husband = Person("man", skin="medium", top="#4F7A5A", seed=6)
wife = Person("woman", skin="light", top="#6B5B8E", hijab="#D9C7E8", seed=8)
def scene(cr, t):
    s0 = tl["v4"][0]; s6 = tl["v6"][0]
    zk = 1.0 + 0.05 * math.sin(t * 0.15)
    cr.save(); cr.translate(VW / 2, 1000); cr.scale(zk, zk); cr.translate(-VW / 2, -1000)
    kitchen_table(cr, t)
    dua = s0 - 0.3 <= t <= tl["v5"][1]
    if t < tl["v1"][1]:
        he, she, ha, sa = ("sad", "worried", {}, {})
        if t < tl["v1"][0]: ha = {"R": arm_hold_front("R", -20)}
    elif dua:
        he, she = "peaceful", "peaceful"; ha = {"L": arm_raise_dua("L"), "R": arm_raise_dua("R")}; sa = dict(ha)
    elif t < s6:
        he, she = "sad", "calm"; ha = {}; sa = {"L": [(-90, 120), (-230, 160)]}   # she reaches for his hand
    else:
        he, she = ("calm", "smile"); ha = {}; sa = {"L": [(-90, 120), (-230, 160)]}
    husband.draw(cr, 320, 1270, 1.22, t, he, look=(0.3, 0.5) if t < tl["v0"][1] else (0.4, 0), arms=ha)
    wife.draw(cr, 770, 1270, 1.22, t, she, talk=talk("v2", t) + talk("v6", t, 0) * 0.6, look=(-0.6, 0), arms=sa)
    table_front(cr, t, bills=True, laptop=t < s6)
    if t < s6:   # email on laptop
        cr.select_font_face("Poppins", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(22); col(cr, h("FFFFFF"))
        cr.move_to(690, 1371); cr.show_text("Inbox · HR")
        cr.set_font_size(21); col(cr, h("2A3340")); cr.move_to(690, 1420); cr.show_text("Your role has been")
        cr.move_to(690, 1450); cr.show_text("made redundant."); cr.set_font_size(17); col(cr, h("6B7685")); cr.move_to(690, 1490); cr.show_text("Effective immediately")
    cr.restore()
if __name__ == "__main__":
    mix(tl, D, total, "/home/claude/s3/tue_mix.wav", {"whoosh": [tl["v4"][0] - 0.4, tl["v6"][0] + 1.5]})
    if len(sys.argv) > 1:
        for tt in sys.argv[1:]: render(S, tl, total, scene, None, None, still=float(tt)).save(f"/home/claude/s3/tue_{tt}.png")
    else:
        print(total, render(S, tl, total, scene, "/home/claude/s3/money_worry.mp4", "/home/claude/s3/tue_mix.wav"))
