"""display text of every take ( | = new caption ), matched to the recorded words"""
import tl,difflib,re
TX=dict(
a1="Two things.|That’s all his dad asked him to do.|Go to Grandma’s door.|And say one word: sorry.",
a2="Rayyan had shouted at her.|He knew it was wrong.|But her door was at the end of the hall…|and his phone was in his hand.|So he typed:|“Soz, Grandma.”|Laughing face. Send.",
a3="“Done,” he said. “I said it.”|His dad looked at the screen.|Then he sat down next to him.|“Let me tell you about some people|who were also given one word.|And what they said instead.”",
t1="Bismillah. Assalamu alaikum.|This is Quran Explained Simply.|Surah Al-Baqarah, verses 58 to 66.",
b1="“They were standing in front of a town,”|said his dad. “And Allah told them:”|Enter this town, and eat freely from it wherever you like.|Go in through the gate with humility,|and ask for your sins to be lifted.|We will forgive you your sins,|and We will give even more to those who do good.",
b2="“Ask for your sins to be lifted.|In Arabic, that’s one word. Hittah.”|Rayyan shrugged. “That’s easy.”|“It was easy,” said his dad.|“Walk in humbly, and ask.|And Allah promised to forgive them.”|“So… what did they do?”",
b3="But those who did wrong|replaced what they had been told to say with different words.|So We sent a punishment down from the sky|on those who did wrong, because they kept disobeying.",
b4="“The Prophet ﷺ told us what they said.|They dragged themselves in,|and said something like: a grain, in a hair.”|Rayyan nearly laughed.|“That doesn’t even mean anything.”|“No,” said his dad. “It was a joke.|At the door of forgiveness.”|Rayyan turned his phone face down.",
c1="“Maybe they were angry,” he said.|“Maybe Allah hadn’t given them anything.”|His dad slid a glass of water across the table.|“Drink. And listen to what He had given them.|This was in the desert.|There was nothing to drink.”",
c2="Remember when Musa (alayhis salaam) asked for water for his people,|and We said: “Strike the rock with your staff.”|Twelve springs burst out of it,|and each group knew its drinking place.|“Eat and drink from what Allah provides,|and do not spread corruption through the land.”",
c3="“Twelve springs,” said Rayyan.|“From a rock.”|“And every tribe knew its own place to drink.”",
d1="“Then they must have been so thankful.”|His dad didn’t answer.|Dinner was on the table. Rayyan looked at it.|“Chicken again?”|His dad smiled.|“That’s almost what they said.|They had manna, and quails.|Food they never had to plant, or buy, or carry home.”",
d2="Remember when you said:|“Musa, we will not put up with just one kind of food.|So ask your Lord to bring out for us what the earth grows:|its greens, its cucumbers, its garlic*,|its lentils and its onions.”",
d3="He said: “Would you trade what is better for what is lesser?|Go down to a town, and you will find what you asked for.”|Disgrace and poverty were laid upon them,|and they earned the anger of Allah.|That was because they rejected the signs of Allah|and killed the prophets unjustly.|That was because they disobeyed|and kept crossing the limits.",
d5="Rayyan looked at his plate for a while.|“Is it wrong to want onions?”|“No,” said his dad.|“Nothing is wrong with an onion.|But the verse doesn’t stop at onions.|It speaks of people who rejected the signs of Allah,|killed prophets, and kept on crossing the limits.”|Rayyan picked up his fork.|“The chicken’s nice,” he said quietly.",
e1="It was getting dark.|His voice was smaller now.|“So… were they all bad?”|“No,” his dad said at once.|“Listen to what comes next.”",
e2="The believers, and the Jews, the Christians and the Sabians:|whoever believed in Allah and the Last Day, and did good,|will have their reward with their Lord.|They will have nothing to fear, and they will not grieve.",
e3="“Every community that truly followed its own prophet,|in its own time, has its reward with Allah.|And when Allah sent His final Messenger ﷺ to all people,|believing in him became part of that same faith.”|“So Allah didn’t forget the good ones,” said Rayyan.|“Allah doesn’t forget anyone’s good.”",
f1="“Dad? I’ll be better. I promise.”|His dad nodded.|“They made a promise too.”",
f2="Remember when We took your pledge,|and raised the mountain above you:|“Hold firmly to what We have given you, and remember what is in it,|so that you may be mindful of Allah.”|But after that, you turned away.|If it were not for the favour of Allah on you, and His mercy,|you would have been among the losers.",
f3="Rayyan waited for the bad part.|“They broke it. So that was the end?”|His dad shook his head.|“Think about the last line.|If it were not for the favour of Allah, and His mercy…|They turned away.|And His mercy was still there.”",
g1="Rayyan thought about it.|Then he picked up his phone.|“But technically… I did say sorry.|It’s right there. I sent it.”|His dad was quiet for a moment.|“There were people by the sea.|One day a week, the Sabbath,|they were told not to fish.|And that was the day the fish came.”",
g2="“Ibn Kathir tells us what some of them did.|They put their nets out before the Sabbath.|The fish swam in.|And they collected them afterwards.”|Rayyan saw it before his dad said it.|“So… technically, they didn’t fish.”|“Technically.”",
g3="You already know about those among you who broke the Sabbath.|We said to them: “Be apes, despised.”|So We made it a deterrent for those before it and those after it,|and a lesson for those who are mindful of Allah.",
g4="For a moment, nobody said anything.|“They didn’t shout, ‘We refuse,’” said his dad.|“They found a way around it.|But Allah knew what the net was for.”|Rayyan looked at the message.|Soz. Laughing face.|He knew what it was for, too.",
h1="He put the phone down, and got up.|The hall felt longer than it was.|There was a light under her door.|Two things.|That’s all he’d been asked to do.|He knocked.|He lowered his head.|And he said the word.|“Sorry, Grandma.”|She had already opened her arms.",
i1="Allah gave us a word as well.|The Prophet ﷺ said he asked Allah for forgiveness|more than seventy times a day.|Astaghfirullah.|Not typed. Not as a joke.|Said, and meant.|So when Allah tells you something…|do you follow it? Or do you edit it?",
j1="Tonight, say it once, slowly.|And if there’s a door you’ve been avoiding, go and knock.|Next time: one simple instruction,|and question after question after question.|The story that gave this surah its name.|Share this with someone who needs it.|And Allah knows best.")
VERSE={'b1':2,'b3':0,'c2':0,'d2':0,'d3':0,'e2':0,'f2':0,'g3':0}      # caption index from which the take is verse meaning
n=tl.nrm
AL={};CAPS=[]
for k,s in TX.items():
    ch=s.split('|'); dw=[(w,i) for i,c in enumerate(ch) for w in c.split(' ') if n(w) or 'ﷺ' in w]; A=[n(w) or '#' for w,_ in dw]; B=[n(x[2]) for x in tl.W[k]]
    T=[None]*len(A)
    for a,b,l in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
        for j in range(l): T[a+j]=tuple(tl.W[k][b+j][:2])
    known=[-1]+[i for i in range(len(A)) if T[i]]+[len(A)]
    for p,q in zip(known,known[1:]):      # unmatched stretch: spread over the gap between known neighbours
        m=q-p-1
        if m>0:
            t0=T[p][1] if p>=0 else 0; t1=T[q][0] if q<len(A) else tl.LEN[k]-.1
            for j in range(m): T[p+1+j]=(t0+(t1-t0)*j/m,t0+(t1-t0)*(j+1)/m)
    AL[k]=[(dw[i][0],tl.ST[k]+T[i][0],tl.ST[k]+T[i][1],dw[i][1]) for i in range(len(A))]
    for i,c in enumerate(ch):
        w=[x for x in AL[k] if x[3]==i]; CAPS.append([w[0][1]-.06,None,c,k in VERSE and i>=VERSE[k],k])
for i,c in enumerate(CAPS):
    e=tl.ST[c[4]]+tl.LEN[c[4]]+.15; c[1]=min(e,CAPS[i+1][0]) if i+1<len(CAPS) else e
def cue(k,ph,nth=1,end=False):
    P=[n(w) for w in ph.split()]; L=[n(x[0]) for x in AL[k]]; c=0
    for i in range(len(L)-len(P)+1):
        if L[i:i+len(P)]==P:
            c+=1
            if c==nth: return AL[k][i+len(P)-1][2] if end else AL[k][i][1]
    raise KeyError((k,ph,nth,L))
if __name__=='__main__':
    for k in TX:
        ch=[c for c in CAPS if c[4]==k]; print(k,' / '.join(f"{c[0]-tl.ST[k]:.1f} {c[2][:22]}" for c in ch))
