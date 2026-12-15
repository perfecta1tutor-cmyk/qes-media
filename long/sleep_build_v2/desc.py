import json
T=json.load(open('timeline.json')); N={'36':'Surah Yasin (36)','kursi':'Ayat al-Kursi (2:255)','baq':'Al-Baqarah 2:285-286','112':'Al-Ikhlas (112)','113':'Al-Falaq (113)','114':'An-Nas (114)'}
f=lambda s:f"{int(s)//3600}:{int(s)//60%60:02d}:{int(s)%60:02d}"
L=['0:00 Intro'];r=0
for k,t in T['timeline'][1:-1]:
    if k=='36': r+=1
    L.append(f"{f(t+.999)} {N[k]}, round {r}")
d=f"""Surah Yasin for a calm night, followed by the verses and surahs of the authentic bedtime sunnah: Ayat al-Kursi, the last two verses of Surah Al-Baqarah, and Al-Ikhlas, Al-Falaq and An-Nas. About 2 hours, with the Arabic and the English meaning on screen. The same set is repeated six times, so you can fall asleep to it.

From the bedtime sunnah:
• Ayat al-Kursi: whoever recites it when going to bed, a guard from Allah stays with them and no devil comes near until morning (Sahih al-Bukhari 2311).
• The last two verses of Al-Baqarah: "If somebody recited the last two Verses of Surat Al-Baqara at night, that will be sufficient for him." (Sahih al-Bukhari 5009; also Sahih Muslim 807)
• Al-Ikhlas, Al-Falaq and An-Nas: every night before sleep the Prophet ﷺ recited them into his cupped hands, blew into them and wiped over his body, three times (Sahih al-Bukhari 5017).

CHAPTERS
{chr(10).join(L)}

Recitation: Sheikh Ali al-Hudhaifi — King Fahd Glorious Qur'an Printing Complex
Translation: Saheeh International

▶ Quran series playlist: https://www.youtube.com/playlist?list=PLGzSWIbpofeo

New on this channel (Singapore time):
• Quran series: Fridays 8:30 pm
• The Day the World Ends: Sundays 8:00 pm
• Quran Before Sleep: every week

Send this to someone who needs it 🤍

🌍 surah yasin sebelum tidur | surat yasin pengantar tidur | سورة يس للنوم | سورة يس قبل النوم | surah yaseen sone se pehle | سورہ یٰسین سونے سے پہلے

#SurahYasin #QuranBeforeSleep #AyatulKursi #Quran #SleepQuran"""
open('description.txt','w').write(d); print(d); print(len(d))
