# Retimes the composition onto the ElevenLabs voiceover (vo11/vo.mp3).
# Old (authored) timeline: timing B + vo/words.json (Piper). New: vo11/words.json.
# Each scene's audio is cut at the pauses between scenes, placed on the new
# timeline, and its animation clock is warped through word anchors (SM).
import json, re, difflib, subprocess, numpy as np, wave
TJ=json.load(open('timing.json')); OB=TJ.get('OB',TJ['B']); TJ['B']=OB
OW=json.load(open('vo/words.json')); NW=json.load(open('vo11/words.json'))
norm=lambda w:re.sub(r'[^a-z0-9]','',w.lower().replace('&m','m'))
ot=[norm(w[0]) for w in OW]; nt=[norm(w[0]) for w in NW]
pairs=[]
for a,b,n in difflib.SequenceMatcher(None,ot,nt,autojunk=False).get_matching_blocks():
    for k in range(n): pairs.append((OW[a+k],NW[b+k]))
SP=json.load(open('vo11/splice.json'))
pairs=[(o,n) for o,n in pairs if not SP['then']<=n[1]<SP['fu_end']]  # spliced replacement line has no Piper counterpart
NS=len(OB)-1
sc_of=lambda t:max(i for i in range(NS) if OB[i]<=t+.3)
# new-voice word ranges per scene (from the matched words)
first=[None]*NS; last=[None]*NS
for o,n in pairs:
    i=sc_of(o[1])
    if first[i] is None or n[1]<first[i]: first[i]=n[1]
    if last[i] is None or n[2]>last[i]: last[i]=n[2]
first[8]=SP['then']; last[7]=SP['prev_end']  # spliced line 'Then the RM takes over the same chat' starts here
SR=44100
raw=subprocess.run(['ffmpeg','-loglevel','error','-i','vo11/vo_fix.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
x=np.frombuffer(raw,'<i2').astype(float)/32768
cuts=[0.0]+[(last[i]+first[i+1])/2 for i in range(NS-1)]+[len(x)/SR]
EXTRA=[.4,.8,3.5,1.6,1.8,2.2,2.0,1.2,1.2,1.8,2.2,3.4]
LEAD=.35
NB=[0.0];place=[]
for i in range(NS):
    st=NB[i]+LEAD-(first[i]-cuts[i]) if i else NB[i]+.5-first[0]  # first word lands LEAD after scene start (.5 for scene 0)
    place.append(st)                       # new-timeline time of audio sample cuts[i]
    end=st+(last[i]-cuts[i])
    NB.append(round(end+EXTRA[i],2))
out=np.zeros(int((NB[-1]+1)*SR))
for i in range(NS):
    seg=x[int(cuts[i]*SR):int(cuts[i+1]*SR)]; s=int(max(0,place[i])*SR); seg=seg[int(max(0,-place[i])*SR):]
    out[s:s+len(seg)]+=seg
with wave.open('vo11/vo_placed.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
tl=lambda t,i:place[i]+(t-cuts[i])          # new-voice time -> new timeline
SM=[]
for i in range(NS):
    an=[(0.0,0.0)]
    for o,n in pairs:
        if sc_of(o[1])!=i: continue
        nl=tl(n[1],i)-NB[i]; ol=o[1]-OB[i]
        if nl>an[-1][0]+.7 and ol>an[-1][1]+.45 and .5<(ol-an[-1][1])/(nl-an[-1][0])<2: an.append((round(nl,3),round(ol,3)))
    nl,ol=an[-1]; an.append((round(nl+30,3),round(ol+30,3)))   # after the last word, 1:1
    SM.append(an)
# words on the new timeline (for captions)
WN=[]
for i in range(NS):
    for w in NW:
        if cuts[i]<=w[1]<cuts[i+1]: WN.append([w[0],round(tl(w[1],i),2),round(tl(w[2],i),2)])
json.dump(WN,open('vo11/words_tl.json','w'))
TJ.update({'OB':OB,'NB':NB,'SM':SM})
json.dump(TJ,open('timing.json','w'))
open('timing.js','w').write(f"window.__INTRO={TJ['I']};window.__B={OB};window.__NB={NB};window.__SM={json.dumps(SM)};")
print('NB',NB); print('anchors',[len(a) for a in SM]); print('matched',len(pairs),'of',len(OW))
