import json, subprocess, sys
exec(open('lines.py').read())
J=json.load(open('vo.json'))  # result lines with startSeconds,durationSeconds ; vo.mp3
lines=J['lines']; texts=[tx for sc,tx in L if sc!='INTRO']
idx_intro=[i for i,(sc,tx) in enumerate(L) if sc=='INTRO'][0]  # lines before intro = idx_intro
starts=[l['startSeconds'] for l in lines]; dur=J['durationSeconds']
cut=starts[idx_intro]  # VO time where part B begins
json.dump({'starts':starts,'dur':dur,'intro_at':cut},open('timing.json','w'))
INTRO=7.5; END=dur+INTRO+1.5+25.0
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','vo.mp3','-i','intro.mp4',
 '-f','lavfi','-i',f'sine=f=110:d={END}','-f','lavfi','-i',f'sine=f=164.8:d={END}','-f','lavfi','-i',f'sine=f=220:d={END}',
 '-filter_complex',
 f"[0:a]atrim=0:{cut},asetpts=PTS-STARTPTS,aresample=48000[a1];[0:a]atrim={cut},asetpts=PTS-STARTPTS,aresample=48000,adelay={int(INTRO*1000)}|{int(INTRO*1000)}[a2b];"
 f"[1:a]aresample=48000,volume=0.9[ia];[ia]adelay={int(cut*1000)}|{int(cut*1000)}[ib];"
 f"[a2b]adelay={int(cut*1000)}|{int(cut*1000)}[a2];"
 f"[2][3][4]amix=inputs=3,tremolo=f=0.12:d=0.5,lowpass=f=900,volume=0.07,aresample=48000,afade=t=out:st={END-3}:d=3[pad];"
 f"[a1][ib][a2][pad]amix=inputs=4:duration=longest:normalize=0,atrim=0:{END}[out]",
 '-map','[out]','-ac','2','audio_full.wav'],check=True)
print('cut',cut,'dur',dur,'END',END)
