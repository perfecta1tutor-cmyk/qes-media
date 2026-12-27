import json, html, pathlib, datetime
ROOT = pathlib.Path("/tmp/claude-0/-home-claude-qes-media/46bbdf03-190c-5b44-8c7b-4878d90ce36c/scratchpad/sbroot/project")
ids = "6623cb5426afc1e202d85695fa7db5a9 199ac35bd701f812a02a8e29340c5f15 c4350fb10b0dedc838796600954811a3 c900ada7be467e1a73827a9b4c9218fb 03472db674678075b69f055a20a11b0f a2d2e7530b166b68105997de0035777a 4dda208f51cf56834cfe4d8c80c4a135 822b9825fe7096dc2a3b9dda2eff1829 949b2354774dd397e46ed31c165aefe6 5930ce409987ed79270990732c79fbf3 46830d13658c804df137085761a9afd5 fc821175935d57e9e91fb54727b6145b 4eecdca4c4451ac90f664642251d1f7e 710ad253492f24c7239fae6878a9cb7a 771226f4e96974adac9bb7309e06d829 df66c1d642955b83d7390cb36171e1f8 6709f906e96c40618d85bdca883b214a d4e9266b30fa5d30d706f1e303d747da 696bbd6de3097fb83d80c171f7c55def ad85afd54717d9f82f18fa5adee416eb e2092383198cd125f79a27efb1e70747 9d59dc5b6cb96d043d6bf7f094ab37c3 684026c69b1f75bc5e635c5921ab880f 223cd702ac99461527b48b1ecf21f005".split()
img = {f"{e}{i:02d}": ids[(0 if e=='a' else 12)+i-1] for e in "ab" for i in range(1,13)}
Q,S,R,N = ("QURAN","#E8C06A"),("SAHIH HADITH","#F6EEDC"),("SEERAH · MURSAL","#A9B4C2"),("STORY","#7ED3C3")
A = [
 ("a01","A1–A3","0:00","Cold open","Night street, low angle across from a closed door. Torchlight, sword hilts. \"They had a plan to stop the Prophet ﷺ… and yet, by sunrise, their plan had failed.\"",[N]),
 ("a02","A4–A6","0:22","Makkah under pressure","13 years of da'wah, followers leave for Yathrib. Map line north. Only a few remain.",[N]),
 ("a03","A7–A8c","0:52","The council","Faces in shadow, three lamps: prison, exile, death. Verse 8:30 recited. Plan of clans striking together labelled as early seerah.",[Q,R]),
 ("a04","A9–A9c","1:50","What we know, and how","Chain card: Ibn Ishaq ← Yazid ibn Ziyad ← Muhammad ibn Ka'b. \"A mursal report: there is a gap in its chain.\"",[R]),
 ("a05","A10–A10b","2:37","Yasin 36:8–9","Empty doorway, verse typography only, recitation with nothing underneath. Note: in the Quran these verses describe blindness to guidance.",[Q]),
 ("a06","A11–A13","3:11","They wait; dawn","Men doze and pace by the wall. Morning: \"by then he was gone\". Ali stays to return the trusts (objects only).",[R]),
 ("a07","A13b–A13d","3:43","Midday: permission to leave","An empty lane at noon. \"I have been given permission to leave.\" Food bag tied with a torn waistband (Asma).",[S]),
 ("a08","A14–A15","4:24","Two camels, one guide","Camels fed for months; a trusted guide hired.",[S]),
 ("a09","A16–A17","4:46","South first","Map: Mount Thawr south of Makkah, three nights. Abdullah brings news; Amir ibn Fuhayra's flock covers the tracks.",[S]),
 ("a10","A18–A21","5:09","The cave","From inside looking out: trackers' shadows cross the entrance. \"What do you think of two, when Allah is the third?\" Then 9:40.",[S,Q]),
 ("a11","A22–A24","5:56","To Yathrib","Camel tracks north at sunrise. Makkah at dawn + Tirmidhi 3925 card (not dated to the night).",[S]),
 ("a12","A25–A28","6:37","Plan, then trust","Objects montage, doorway in morning light. \"Not a formula for becoming unseen.\" End card: full Surah Yasin.",[N]),
]
B = [
 ("b01","B1–B3","0:00","Cold open","A long road through a walled town; a man runs (seen from behind). \"One man ran from the far end of the city…\"",[N]),
 ("b02","B4","0:24","The town","Wide, unnamed town. \"The Quran does not name it, or tell us when.\" 36:13.",[Q]),
 ("b03","B5–B8","0:41","Messengers rejected","Footprints to a shut gate; people on the wall. \"You are only human, like us.\" Messengers never shown.",[Q]),
 ("b04","B9–B11","1:13","The town hardens","Men pick up stones (no target shown). \"We will stone you.\" \"Your bad omen is with yourselves.\"",[Q]),
 ("b05","B12–B13","1:41","He came running","Far end of the city: a dropped basket, running feet. 36:20 recited.",[Q]),
 ("b06","B14–B16b","2:15","\"My people\"","At the edge of the crowd: \"Follow those who ask you for no reward.\" He speaks like family.",[Q]),
 ("b07","B17–B18","3:49","\"So listen to me\"","From high above, the crowd closes in. Cut to black. No violence shown.",[Q]),
 ("b08","B19–B19b","4:02","Empty square","Dawn, the basket in the dust. \"The Quran skips what they did, and gives the last word to the believer.\"",[N]),
 ("b09","B20–B22","4:29","His welcome","Verse over sky only, no Paradise imagery: \"If only my people knew…\" Ibn Abbas line (tafsir report).",[Q,R]),
 ("b10","B23–B25b","5:13","One Blast","Silent town, then layers of ruins. 36:28–32.",[Q]),
 ("b11","B26–B28","5:55","For us today","The family group chat. Speak up kindly, ask nothing in return.",[N]),
 ("b12","B29–B32","6:50","Signs and the bone","Dead earth turns green; an old bone in sand, 36:79. End card: full surah + Hijrah episode.",[Q]),
]
def chips(cs): return "".join(f'<span style="display: inline-block; padding: 3px 10px; border-radius: 12px; border: 1px solid {c}; color: {c}; font-size: 11px; font-weight: 600; letter-spacing: .04em; margin-right: 6px">{t}</span>' for t,c in cs)
def panel(p):
    k,shots,t,title,body,cs = p
    return f'''<div style="background: #0E2440; border-radius: 20px; overflow: hidden; display: flex; flex-direction: column">
<img src="/_blob/{img[k]}" alt="Storyboard sketch: {html.escape(title)}" style="width: 100%; aspect-ratio: 16 / 9; display: block; object-fit: cover">
<div style="padding: 18px 20px 22px; display: flex; flex-direction: column; gap: 8px">
<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="color: #E8C06A; font-weight: 600; font-size: 14px">{shots}</span><span style="color: #A9B4C2; font-size: 13px">{t}</span></div>
<h3 style="margin: 0; color: #F6EEDC; font-size: 20px; font-weight: 600">{html.escape(title)}</h3>
<p style="margin: 0; color: #C9D2DC; font-family: Lora, Georgia, serif; font-size: 14px; line-height: 1.5">{html.escape(body)}</p>
<div style="margin-top: 4px">{chips(cs)}</div>
</div></div>'''
def board(fname, title, h1, sub, meta, panels, rules, w, h):
    grid = "\n".join(panel(p) for p in panels)
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&amp;family=Lora&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#7ED3C3}}a:hover{{color:#E8C06A}}
</style>
</helmet>
<div style="width: {w}px; box-sizing: border-box; padding: 64px; background: #0A1A2E; font-family: Poppins, system-ui, sans-serif; display: flex; flex-direction: column; gap: 32px">
<div style="display: flex; flex-direction: column; gap: 10px">
<span style="color: #7ED3C3; font-weight: 600; font-size: 14px; letter-spacing: .12em">QURAN EXPLAINED SIMPLY · SURAH YASIN · STORYBOARD v2</span>
<h1 style="margin: 0; color: #F6EEDC; font-size: 48px; line-height: 1.1; font-weight: 700">{html.escape(h1)}</h1>
<p style="margin: 0; color: #E8C06A; font-size: 20px; font-weight: 600">{html.escape(sub)}</p>
<p style="margin: 0; color: #A9B4C2; font-size: 15px; line-height: 1.5; max-width: 1100px">{html.escape(meta)}</p>
</div>
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 28px">
{grid}
</div>
<div style="border: 1px solid #16395A; border-radius: 20px; padding: 22px 26px; color: #C9D2DC; font-size: 14px; line-height: 1.6"><strong style="color: #E8C06A">Rules on screen.</strong> {html.escape(rules)}</div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>'''
    (ROOT/fname).write_text(doc)
W,H = 1480, 2350
board("Main.dc.html","Ep A storyboard","The Night They Plotted Against the Prophet ﷺ","Surah Yasin & the Hijrah · about 7½–8½ min · release first",
      "Camera stays in the world around the events (across the street, at the cave mouth looking out). Third-person narration by Sarah. Sketches show composition only; final frames will be photo-real stills with slow camera moves.",
      A,"The Prophet ﷺ, Ali, Abu Bakr and every other Sahabi are never shown: no body, hands, clothes, shadow or voice, and nobody looks into the lens. Opponents are generic and unnamed. No dust, blinding or spider's web on screen. Each seerah-only detail carries a grey label.",W,H)
board("EpB.dc.html","Ep B storyboard","He Ran to Warn His People. They Rejected Him","Surah Yasin Explained, 36:13–32 · about 7¾–8¾ min · release second",
      "One man's story from start to finish, then a short bridge to the signs and the bone. The man is unnamed (no Habib, no Antioch) and seen from behind or far away.",
      B,"The messengers are never shown, only footprints, a shut gate and the crowd's reactions. No death scene, no violence, no Paradise or angel imagery. The 'heart of the Quran' note goes in the description only.",W,H)
now = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")
canvas = {"v":3,"createdOnFiles":{"v":1,"at":now},"title":"Surah Yasin episodes: storyboards","launch":{"view":"canvas"},"pages":[],
 "boards":{"Main.dc.html":{"x":0,"y":0,"w":W,"h":H,"title":"Ep A · The Night They Plotted"},"EpB.dc.html":{"x":W+80,"y":0,"w":W,"h":H,"title":"Ep B · The Man Who Ran"}},
 "order":["Main.dc.html","EpB.dc.html"],"notes":{},
 "designSystems":[{"title":"Quran Explained Simply — Brand","namespace":"qes","artifact":"https://claude.ai/artifact/JCo3c977y6haJ78wHvWv3w","version":None,"copiedAt":now}]}
(ROOT/"canvas.json").write_text(json.dumps(canvas, ensure_ascii=False, indent=1))
print("ok")
