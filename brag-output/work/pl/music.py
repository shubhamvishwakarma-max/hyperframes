# Music bed + SFX for the DoubleTick x PL Capital cut, under the Piper voiceover (vo/vo.wav, already placed on the timeline).
import numpy as np, wave, json, subprocess
TJ=json.load(open('timing.json')); B=TJ['B']
OLD=[0,2,3,4,5,6,7,9,11]
mp=lambda i,a:B[OLD[i]]+a
np_=lambda i,a:B[i]+a
SR=44100; DUR=B[-1]; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(11)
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
BAR=2.4; E8=BAR/8; Q=BAR/4; END=mp(8,11.0)
minor=[([62,65,69],50),([58,62,65],46),([55,58,62],43),([57,61,64],45)]
maj=[([62,66,69],50),([61,64,69],45),([59,62,66],47),([59,62,67],43)]
prog=[];t=0;k=0
while t<B[1]-1e-6: prog.append((t,minor[k%4]));t+=BAR;k+=1
t=B[1];k=0
while t<END-1.2: prog.append((t,maj[k%4]));t+=BAR;k+=1
prog.append((END,([62,66,69],50)))
def chord_at(tt):
    c=prog[0][1]
    for s_,cc in prog:
        if s_<=tt: c=cc
    return c
for i,(s_,(notes,root)) in enumerate(prog):
    e_=prog[i+1][0] if i+1<len(prog) else DUR; d=min(e_-s_+.8,DUR-s_); n=int(d*SR)
    if n<SR*.5: continue
    en=env(n,.5,3.0 if i==len(prog)-1 else .9)
    for m in notes+[notes[0]+12]: add(tone(f(m),d,(1,.15,.05),.003)*en,s_,.05 if s_<B[1] else .06,(m%5-2)*.15)
    add(tone(f(root-12),d,(1,.3))*en,s_,.10)
for b in np.arange(0,B[1],E8): add(pluck(chord_at(b)[1]-12,.3,9,.5),b,.10*min(1,b/4+.3))
for b in np.arange(0,B[1],Q): add(tone(2400,.03)*np.exp(-np.arange(int(.03*SR))/SR*150),b,.03,.3)
pat=[0,1,2,1,0,2,1,2]
for k,b in enumerate(np.arange(B[1],B[11],E8)):
    notes,_=chord_at(b+.001); add(pluck(notes[pat[k%8]]+12,.45,7),b,.045 if b<B[2] else .055,.35 if k%2 else -.35)
for k,b in enumerate(np.arange(B[11],END,Q)):
    notes,_=chord_at(b+.001); add(pluck(notes[k%3]+12,.8,4),b,.05,.3*(-1)**k)
def kick():
    t=np.arange(int(.35*SR))/SR; fr=50+90*np.exp(-t*30); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*9)
for b in np.arange(B[3],B[11],BAR/2): add(kick(),b,.22)
for b in np.arange(B[4],B[11],Q):
    nz=rng.standard_normal(int(.06*SR)); nz=nz-smooth(nz,6); add(nz*np.exp(-np.arange(len(nz))/SR*70),b+E8,.018,.4)
def whoosh(t0,d=1.0,g=.10):
    n=int(d*SR); nz=smooth(rng.standard_normal(n),int(SR*.0012)); add(nz*np.sin(np.linspace(0,np.pi,n))**2,t0-d/2,g)
for s_ in B[1:12]: whoosh(s_,1.2,.08)
ping=lambda t0,m=81,g=.05:add(pluck(m,.6,6),t0,g,.3)
for i,a in enumerate([2.9,3.7,4.5,5.7]): ping(mp(0,a),[69,72,74,76][i],.04)
for a in [9.9,11.4,14.2]: add(pluck(57,.4,8,.5),mp(0,a),.045)
for i,a in enumerate([2.4,3.7,5.0,6.2,7.7]): ping(mp(1,a),[78,81,83,86,88][i],.045)
for i,a in enumerate([3.4,3.9,4.7,6.3,6.9]): ping(mp(2,a),[78,81,83,81,86][i],.04)
ping(mp(2,8.2),88)
for i,a in enumerate([1.2,3.1,5.5]): ping(mp(3,a),[81,83,88][i],.045)
for i,a in enumerate([2.0,3.9,6.2,7.0]): ping(mp(4,a),[78,81,86,88][i],.045)
for i,a in enumerate([1.7,4.6]): ping(mp(5,a),[81,86][i],.045)
for i,a in enumerate([3.0,4.8,6.8,7.8,9.0]): ping(mp(6,a),[76,78,81,83,86][i],.04)
for i,a in enumerate([1.07,3.2,5.0,5.7]): ping(mp(7,a),[78,81,83,86][i],.04)
for i,a in enumerate([1.2,3.5,5.9,6.9]): ping(mp(8,a),[76,78,81,83][i],.04)
for i,a in enumerate([8.3,9.1,9.6]): ping(mp(8,a),[81,83,86][i],.05)
for i,a in enumerate([5.0,6.2,7.5,8.9,10.2]): ping(np_(1,a),[76,78,81,83,86][i],.045)
for i,a in enumerate([11.7,12.2,12.6,12.9,13.2]): ping(np_(1,a),[78,81,83,86,88][i],.035)
ping(np_(1,14.1),88,.05)
for i,a in enumerate([4.4,5.8,7.1,8.5,12.7]): ping(np_(8,a),[76,78,81,83,86][i],.04)
for i,a in enumerate([3.3,5.7,7.5,9.3,11.6,12.9,13.9]): ping(np_(10,a),[76,78,81,83,86,83,88][i],.04)
for i,a in enumerate([15.6,16.9,18.4]): ping(np_(10,a),[74,78,81][i],.035)
n=int(3*SR); add(tone(f(74),3,(1,.2),.004)*np.linspace(0,1,n)**2*env(n,.01,.4),END-3.0,.05)
for m in [62,66,69,74,78]: add(pluck(m,4,1.2,.3),END,.05,(m%3-1)*.3)
mix=np.stack([L,R])
raw=subprocess.run(['ffmpeg','-loglevel','error','-i','vo/vo.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
x=np.frombuffer(raw,'<i2').astype(float)/32768
vo=np.zeros(N); vo[:min(N,len(x))]=x[:N]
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
