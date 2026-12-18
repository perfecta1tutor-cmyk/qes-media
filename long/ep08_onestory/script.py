"""The script as caption phrases: who|text. D dad, B boy, N narrator, V verse meaning, S both verse and quote. Times come from the recorded words."""
import json, re, difflib
P = {
"p01": """N|Two things.
N|That’s all his dad asked him to do.
N|Go to Grandma’s door… and say one word.
N|Sorry.
N|Rayyan had shouted at her.
N|He knew it was wrong.
N|But her door was at the end of the hall,
N|and his phone was in his hand.
N|So he typed her a message instead.
N|“Sorry… not sorry.”
N|Laughing face. Send.
B|“Done,” he said. “I said it.”
N|His dad looked at the screen.
N|Then he sat down next to him.
D|“Let me tell you about some people
D|who were also given one word…
D|and what they said instead.”""",
"p02": """D|“They were standing in front of a town.
D|And Allah ﷻ told them:
V|Enter this town, and eat freely from it wherever you like.
V|Go in through the gate with humility, and ask for your sins to be lifted.
V|We will forgive you your sins,
V|and We will give even more to those who do good.”
D|“In Arabic, that was one word,” said his dad.
D|“Hittah. Ibn Abbas (radiyallahu anhuma)
D|explained it as asking for forgiveness.”
N|Rayyan shrugged.
B|“That’s easy.”
D|“It was easy. Walk in humbly, and ask.”
B|“So what did they do?”""",
"p03": """V|“But those who did wrong replaced what they had been told to say with different words.
V|So We sent a punishment down from the sky on those who did wrong,
V|because they kept disobeying.”
D|“The Prophet ﷺ told us what they did.
D|They dragged themselves in,
D|and said something like: a grain in a hair.”
N|Rayyan nearly laughed.
B|“That doesn’t even mean anything.”
D|“No,” said his dad.
D|“It was a joke… at the door of forgiveness.”
N|Rayyan turned his phone face down.""",
"p04": """B|“Maybe they were angry,” he said.
B|“Maybe Allah hadn’t given them anything.”
N|His dad slid a glass of water across the table.
D|“Drink.
D|Now imagine a whole people… thirsty.”
V|“Remember when Musa asked for water for his people, and We said:
V|Strike the rock with your staff.
V|Twelve springs burst out of it,
V|and each group knew its drinking place.
V|Eat and drink from what Allah provides,
V|and do not spread corruption through the land.”
B|“Twelve springs,” said Rayyan. “From a rock.”
D|“And every tribe had its own.”""",
"p05": """B|“Then they must have been so thankful.”
N|His dad didn’t answer.
N|Dinner was on the table.
N|Rayyan looked at it.
B|“Chicken again?”
N|His dad smiled.
D|“That’s almost what they said.
D|Allah gave them manna and quails.
D|Food they never had to plant, or buy, or carry home.
D|And listen to what they told Musa (alayhis salaam).”""",
"p06": """V|“Remember when you said: Musa, we will not put up with just one kind of food.
V|So ask your Lord to bring out for us what the earth grows:
V|its greens, its cucumbers, its garlic*, its lentils and its onions.
V|He said: Would you trade what is better for what is lesser?
V|Go down to a town, and you will find what you asked for.
V|Disgrace and poverty were laid upon them, and they earned the anger of Allah.
V|That was because they rejected the signs of Allah and killed the prophets unjustly.
V|That was because they disobeyed and kept crossing the limits.”""",
"p07": """N|Rayyan looked at his plate for a while.
B|“Is it wrong to want onions?”
D|“No. Nothing is wrong with an onion.
D|But the verse doesn’t stop at onions.
D|It names the things that were truly wrong.”
N|It was getting dark outside.
N|When Rayyan spoke again, his voice was smaller.
B|“So… were they all bad?”
D|“No,” his dad said at once.
D|“Listen to what comes next.”
V|“The believers, and the Jews, the Christians and the Sabians:
V|whoever believed in Allah and the Last Day, and did good,
V|will have their reward with their Lord.
V|They will have nothing to fear, and they will not grieve.”""",
"p08": """D|“Ibn Kathir explains it like this,” said his dad.
D|“It is every community that truly followed its own prophet, in its own time.
D|And when Allah sent His final Messenger ﷺ to all people,
D|believing in him became part of that same faith.”
B|“So Allah didn’t forget the good ones.”
D|“Allah doesn’t forget anyone’s good.”""",
"p09": """B|“Dad? I’ll be better. I promise.”
N|His dad nodded slowly.
D|“They made a promise too.”
V|“Remember when We took your pledge, and raised the mountain above you:
V|Hold firmly to what We have given you, and remember what is in it,
V|so that you may be mindful of Allah.
V|But after that, you turned away.
V|If it were not for the favour of Allah on you, and His mercy,
V|you would have been among the losers.”
B|“They broke it,” said Rayyan. “So that was the end?”
D|“Listen to that last line again.
D|If it were not for the favour of Allah on you, and His mercy.
D|They turned away… and His mercy was still there.”""",
"p10": """N|Rayyan thought about that.
N|Then he picked up his phone.
B|“But technically… I did say sorry.
B|It’s right there. I sent it.”
N|His dad was quiet for a moment.
D|“There were people who lived by the sea.
D|One day a week, the Sabbath, they were told not to fish.
D|And that was the day the fish came.
D|Ibn Kathir tells us what some of them did.
D|They put their nets out before the Sabbath.
D|The fish swam in.
D|And they collected them afterwards.”
N|Rayyan saw it before his dad said it.
B|“So… technically, they didn’t fish.”
D|“Technically.”""",
"p11": """V|“You already know about those among you who broke the Sabbath.
V|We said to them: Be apes, despised.
V|So We made it a deterrent for those before it and those after it,
V|and a lesson for those who are mindful of Allah.”
N|For a moment, nobody said anything.
D|“They didn’t shout, we refuse,” said his dad.
D|“They found a way around it.
D|But Allah knew what the net was for.”
N|Rayyan looked at his message.
N|Sorry… not sorry.
N|And he knew what it was for, too.""",
"p12": """N|He put the phone down, and he got up.
N|The hall felt longer than it was.
N|There was a light under her door.
N|Two things. That’s all he’d been asked to do.
N|He knocked.
N|He lowered his head.
N|And he said the word.
B|“Sorry, Grandma.”
N|She had already opened her arms.""",
"p13": """N|We were given a word as well.
N|The Prophet ﷺ said that he asked Allah
N|for forgiveness more than seventy times a day.
N|Astaghfirullah.
N|Not typed. Not as a joke.
N|Said… and meant.
N|So when Allah tells you something,
N|do you follow it? Or do you change it?
N|Tonight, say it once, slowly.
N|And if there’s a door you’ve been avoiding… go and knock.
N|Next time: one simple instruction,
N|and question after question after question.
N|The story that gave this surah its name.
N|Share this with someone who needs it.
N|And Allah knows best."""}
nz = lambda s: re.sub(r"[^a-z]", "", s.lower().replace("’", ""))
def build(W):
    ws = json.load(open(W + "/words.json")); C = []
    for p, txt in P.items():
        w = [x for x in ws if x[3] == p]; a = [nz(x[2]) for x in w]; L = [l.split("|", 1) for l in txt.split("\n")]; b = []; own = []
        for i, (_, l) in enumerate(L):
            for q in l.replace("…", " ").split(): 
                if nz(q): b.append(nz(q)); own.append(i)
        T = [None] * len(b)
        for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            for k in range(m.size): T[m.b + k] = (w[m.a + k][0], w[m.a + k][1])
        for i, (who, l) in enumerate(L):
            t = [T[k] for k in range(len(b)) if own[k] == i and T[k]]; n0 = [k for k in range(len(b)) if own[k] == i]
            first = T[n0[0]]; s = first[0] if first else (t[0][0] - .35 if t else None); C.append([s, t[-1][1] if t else None, who, l, p])
    for i, c in enumerate(C):
        if c[0] is None: c[0] = C[i - 1][1] + .1 if C[i - 1][1] else C[i - 1][0] + .8
        if c[1] is None: c[1] = c[0] + .9
    for i, c in enumerate(C):
        nxt = C[i + 1][0] if i + 1 < len(C) and C[i + 1][4] == c[4] else c[1] + .55; c.append(min(nxt - .04, c[1] + 1.3) if nxt > c[0] else c[1])
    return C
if __name__ == "__main__":
    import sys
    for c in build(sys.argv[1]): print(f"{c[0]:7.2f} {c[1]:7.2f} {c[5]:7.2f} {c[2]} {c[3]}")
