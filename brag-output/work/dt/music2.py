# Music bed + SFX for the DoubleTick cut, laid under the ElevenLabs voiceover (vo2/vo.mp3, starts at 3.0s).
# Reads the scene boundaries from timing.json; writes audio.wav (stereo, 44.1 kHz).
import numpy as np, wave, json, subprocess
B=json.load(open('timing.json'))['B']
SR=44100; DUR=B[8]; N=int(SR*DUR); VO_AT=3.0
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
f=lambda m:440*2**((m-69)/12)
def add(sig,t0,g=1.0,pan=0.0):
    i=int(t0*SR); j=min(N,i+len(sig))
    if j<=i or i<0: return
    s=sig[:j-i]*g; L[i:j]+=s*np.sqrt((1-pan)/2); R[i:j]+=s*np.sqrt((1+pan)/2)
def tone(fr,d,harm=(1,0),det=0.0):
    t=np.arange(int(d*SR))/SR; s=np.sin(2*np.pi*fr*t)
    if det: s=.5*s+.5*np.sin(2*np.pi*fr*(1+det)*t)
    for k,a in enumerate(harm[1:],2): s+=a*np.sin(2*np.pi*fr*k*t)
    return s
def env(n,a,r):
    e=np.ones(n); A=int(a*SR); Rr=int(r*SR); e[:A]=np.linspace(0,1,A); e[-Rr:]*=np.linspace(1,0,Rr); return e
def pluck(m,d=.5,dec=5.0,br=.3):
    t=np.arange(int(d*SR))/SR; s=(np.sin(2*np.pi*f(m)*t)+br*np.sin(2*np.pi*f(m)*2*t)*np.exp(-t*12))*np.exp(-t*dec); s[:60]*=np.linspace(0,1,60); return s
smooth=lambda x,w:np.convolve(x,np.ones(w)/w,'same')
BAR=2.54; E8=BAR/8; Q=BAR/4
END=B[7]+10.4   # end card lands
# chords: D minor tension through the problem, D major lift from "what if", resolve on the end card
minor=[([62,65,69],50),([58,62,65],46),([55,58,62],43),([57,61,64],45)]
maj=[([62,66,69],50),([61,64,69],45),([59,62,66],47),([59,62,67],43)]
prog=[];t=0;k=0
while t<B[2]-1e-6: prog.append((t,minor[k%4]));t+=BAR;k+=1
t=B[2];k=0
while t<END-1e-6: prog.append((t,maj[k%4]));t+=BAR;k+=1
prog.append((END,([62,66,69],50)))
def chord_at(tt):
    c=prog[0][1]
    for s_,cc in prog:
        if s_<=tt: c=cc
    return c
for i,(s_,(notes,root)) in enumerate(prog):
    e_=prog[i+1][0] if i+1<len(prog) else DUR; d=e_-s_+.8; n=int(d*SR)
    en=env(n,.5,3.0 if i==len(prog)-1 else .9)
    for m in notes+[notes[0]+12]: add(tone(f(m),d,(1,.15,.05),.003)*en,s_,.05 if s_<B[2] else .06,(m%5-2)*.15)
    add(tone(f(root-12),d,(1,.3))*en,s_,.10)
# problem: 8th-note pulse + ticks
for b in np.arange(B[1],B[2],E8): add(pluck(chord_at(b)[1]-12,.3,9,.5),b,.10*min(1,(b-B[1])/4+.3))
for b in np.arange(B[1],B[2],Q): add(tone(2400,.03)*np.exp(-np.arange(int(.03*SR))/SR*150),b,.03,.3)
# arps, kick, hats
pat=[0,1,2,1,0,2,1,2]
for k,b in enumerate(np.arange(B[2],B[7],E8)):
    notes,_=chord_at(b+.001); add(pluck(notes[pat[k%8]]+12,.45,7),b,.045 if b<B[3] else .055,.35 if k%2 else -.35)
for k,b in enumerate(np.arange(B[7],END,Q)):
    notes,_=chord_at(b+.001); add(pluck(notes[k%3]+12,.8,4),b,.05,.3*(-1)**k)
def kick():
    t=np.arange(int(.35*SR))/SR; fr=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*9)
for b in np.arange(B[3],B[7],BAR/2): add(kick(),b,.22)
for b in np.arange(B[4],B[7],Q):
    nz=rng.standard_normal(int(.06*SR)); nz=nz-smooth(nz,6); add(nz*np.exp(-np.arange(len(nz))/SR*70),b+E8,.018,.4)
# SFX, tied to on-screen events (scene-local times match index.html)
def whoosh(t0,d=1.0,g=.10):
    n=int(d*SR); nz=smooth(rng.standard_normal(n),int(SR*.0012)); add(nz*np.sin(np.linspace(0,np.pi,n))**2,t0-d/2,g)
for s_ in B[1:8]: whoosh(s_,1.2,.08)
msg=[.6,1.5,2.3,3.1,5.0,6.6,8.0,8.7,9.2,9.7]
for i,a in enumerate(msg): add(pluck([81,77,74,81,76,74][i%6],.5,8,.4),B[1]+a*1.3,.07,.4)
for a in [3.1,6.6]: add(pluck(73,.6,6,.5)+pluck(74,.6,6,.5),B[1]+a*1.3+.4,.05,.4)
S2=B[2]+5.3
whoosh(S2,1.2,.07)
for a,m in [(1.3,78),(2.2,81),(3.2,83),(5.4,86),(8.0,81),(9.6,83)]: add(pluck(m,.6,6),S2+a,.05,.3)
for a in [1.8,7.95]: whoosh(B[3]+a+.6,1.1,.06)
add(pluck(86,.3,20,.2),B[3]+7.85,.04)
for a,m in [(9.05,78),(9.2,81)]: add(pluck(m,.7,5),B[3]+a,.06,.2)
S4=B[4]+5.1
for a,m in [(1.0,81),(1.9,83)]: add(pluck(m,.6,6),B[4]+a,.05,.3)
for a,m in [(2.9,81),(4.1,78),(6.6,81),(10.2,83),(11.4,86)]: add(pluck(m,.6,6),S4+a,.05,.3)
add(pluck(90,.12,30,.1),S4+12.0,.05)                         # tap "Rate us"
add(pluck(90,.12,30,.1),S4+12.8,.05)                         # pick Excellent
for k_ in range(5): add(pluck([74,76,78,81,86][k_],.6,6),S4+13.8+.12*k_,.06,.3)   # rating arrives
add(pluck(57,1.2,2.5,.6)+pluck(58,1.2,2.5,.6),B[5]+10.4,.06)   # 10-minute breach
for a in [12.0,13.6,14.5]: add(pluck(90,.15,30,.1),B[5]+a,.05)  # clicks
for k_,m in enumerate([74,78,81]): add(pluck(m,.8,4),B[5]+15.5+k_*.12,.06,.2)
S6=B[6]+3.8-.1
for a in [7.1,8.6,10.9,12.8]: add(pluck(81,.7,5)+.6*pluck(86,.7,6),S6+a,.05,.3)
n=int(3*SR); add(tone(f(74),3,(1,.2),.004)*np.linspace(0,1,n)**2*env(n,.01,.4),END-3.0,.05)
for m in [62,66,69,74,78]: add(pluck(m,4,1.2,.3),END,.05,(m%3-1)*.3)
mix=np.stack([L,R])
# voiceover
raw=subprocess.run(['ffmpeg','-loglevel','error','-i','../vo2/vo.mp3','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
x=np.frombuffer(raw,'<i2').astype(float)/32768
vo=np.zeros(N); st=int(VO_AT*SR); vo[st:st+len(x)]=x[:N-st]
act=np.clip(smooth(np.abs(vo),int(.25*SR))/0.02,0,1); act=smooth(act,int(.3*SR))
mix=mix*(1-0.55*act)
mix=np.tanh(mix*1.6)/np.tanh(1.6); mix=mix/np.abs(mix).max()*0.50
vo=vo/np.abs(vo).max()*0.85
mix=mix+vo[None,:]
mix[:,:int(.3*SR)]*=np.linspace(0,1,int(.3*SR))
fo=int(2.2*SR); mix[:,-fo:]*=np.linspace(1,0,fo)**1.5
mix=np.tanh(mix*1.05)/np.tanh(1.05); mix=mix/np.abs(mix).max()*.89
with wave.open('audio.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix.T*32767).astype('<i2').tobytes())
print('ok',DUR)
