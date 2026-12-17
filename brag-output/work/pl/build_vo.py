# Places the per-scene Piper lines on one timeline -> vo/vo.wav, timing.json/timing.js
import numpy as np, wave, json
SR=22050; LEAD=.5; PAD=[1.6,2.0,2.2,2.8,3.0,3.4,3.2,2.4,2.4,3.0,2.0,4.6]
segs=[];D=[]
for i in range(12):
    with wave.open(f'vo/s{i}.wav') as w: sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),'<i2')/32767
    assert sr==SR; segs.append(a); D.append(len(a)/SR)
B=[0.0]
for i in range(12): B.append(round(B[-1]+LEAD+D[i]+PAD[i],2))
out=np.zeros(int(B[-1]*SR)+SR)
for i,a in enumerate(segs): s=int((B[i]+LEAD)*SR); out[s:s+len(a)]+=a
with wave.open('vo/vo.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
TJ={'B':B,'D':D,'I':3.2,'LEAD':LEAD}
json.dump(TJ,open('timing.json','w'))
open('timing.js','w').write(f"window.__INTRO=3.2;window.__B={B};window.__NB={B};")
print(B)
