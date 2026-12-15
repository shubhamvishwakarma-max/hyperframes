import numpy as np, wave
SR=44100; DUR=90.0; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def f(m): return 440*2**((m-69)/12)
def add(sig,t0,gain=1.0,pan=0.0):
    i=int(t0*SR); j=min(N,i+len(sig))
    if j<=i: return
    s=sig[:j-i]*gain; L[i:j]+=s*np.sqrt((1-pan)/2); R[i:j]+=s*np.sqrt((1+pan)/2)
def tone(freq,d,harm=(1,.0),det=0.0):
    t=np.arange(int(d*SR))/SR; s=np.sin(2*np.pi*freq*t)
    if det: s=.5*s+.5*np.sin(2*np.pi*freq*(1+det)*t)
    for k,a in enumerate(harm[1:],2): s+=a*np.sin(2*np.pi*freq*k*t)
    return s
def env(n,a,r,total):
    e=np.ones(n); A=int(a*SR); Rr=int(r*SR)
    e[:A]=np.linspace(0,1,A); e[-Rr:]*=np.linspace(1,0,Rr); return e
def pluck(m,d=.5,dec=5.0,bright=.3):
    t=np.arange(int(d*SR))/SR; s=(np.sin(2*np.pi*f(m)*t)+bright*np.sin(2*np.pi*f(m)*2*t)*np.exp(-t*12))*np.exp(-t*dec)
    s[:60]*=np.linspace(0,1,60); return s
def smooth(x,w): return np.convolve(x,np.ones(w)/w,'same')
BAR=2.4
# chord timeline (midi notes, root)
prog=[]
minor=[([62,65,69],50),([58,62,65],46),([55,58,62],43),([57,61,64],45),([57,61,64],45)]
for k,c in enumerate(minor): prog.append((k*BAR,c))
t=12.0; maj=[([62,66,69],50),([61,64,69],45),([59,62,66],47),([59,62,67],43)]
k=0
while t<80-1e-6: prog.append((t,maj[k%4])); t+=BAR; k+=1
# fix: S1 is 5 bars = 12s exactly. closing
prog+= [(80,([59,62,67],43)),(82.4,([61,64,69],45)),(84.8,([62,66,69],50))]
def chord_at(tt):
    c=prog[0][1]
    for s,cc in prog:
        if s<=tt: c=cc
    return c
# pads
for i,(s,(notes,root)) in enumerate(prog):
    e_=prog[i+1][0] if i+1<len(prog) else DUR
    d=e_-s+0.8
    n=int(d*SR); en=env(n,.5,.9,n)
    g=.05 if s<12 else .06
    if s>=84.8: en=env(n,.5,3.0,n); 
    for m in notes+[notes[0]+12]:
        add(tone(f(m),d,(1,.15,.05),det=.003)*en,s,g,pan=(m%5-2)*.15)
    # bass
    add(tone(f(root-12),d,(1,.3))*en,s,.10)
# S1 tension pulse: 8th-note low bass + tick
for b in np.arange(0,12,0.3):
    n=chord_at(b)[1]; add(pluck(n-12,.3,9,.5),b,.10*min(1,b/4+.3))
for b in np.arange(0,12,0.6): add(tone(2400,.03)*np.exp(-np.arange(int(.03*SR))/SR*150),b,.03,.3)
# arps from 12s
pat=[0,1,2,1,0,2,1,2]
for k,b in enumerate(np.arange(12,80,0.3)):
    notes,_=chord_at(b+.001); m=notes[pat[k%8]]+12
    g=.045 if b<24 else .055
    add(pluck(m,.45,7),b,g,pan=.35 if k%2 else -.35)
# closing arp slower
for k,b in enumerate(np.arange(80,87,0.6)):
    notes,_=chord_at(b+.001); add(pluck(notes[k%3]+12,.8,4),b,.05,pan=.3*(-1)**k)
# kick 24-80
def kick():
    t=np.arange(int(.35*SR))/SR; fr=50+90*np.exp(-t*30); ph=2*np.pi*np.cumsum(fr)/SR
    return np.sin(ph)*np.exp(-t*9)
for b in np.arange(24,80,1.2): add(kick(),b,.22)
for b in np.arange(39,80,0.6):
    nz=rng.standard_normal(int(.06*SR)); nz=nz-smooth(nz,6); add(nz*np.exp(-np.arange(len(nz))/SR*70),b+.3,.018,.4)
# SFX
def ping(m,g=.06,pan=0): add(pluck(m,.6,6,.5),0,0); return lambda t0: add(pluck(m,.6,6,.5)+.5*pluck(m+7,.6,8,.2),t0,g,pan)
for i,a in enumerate([0.5,1.5,2.4,3.2,5.0,5.8,6.5,7.9,8.4,8.8,9.2,9.6]):
    add(pluck([81,77,74,81,76,74][i%6],.5,8,.4),a,.07,pan=.4)
for a in [3.7,7.0]: add(pluck(73,.6,6,.5)+pluck(74,.6,6,.5),a,.05,.4)  # tense "exposed" cluster
def whoosh(t0,d=1.0,g=.10):
    n=int(d*SR); nz=rng.standard_normal(n); nz=smooth(nz,int(SR*.0012)); e=np.sin(np.linspace(0,np.pi,n))**2
    add(nz*e,t0-d/2,g)
for s in [12,24,39,53,64,80]: whoosh(s,1.2,.08)
for a in [24+1.9,24+8.35]: whoosh(a+.6,1.1,.06)
add(pluck(86,.3,20,.2),24+8.25,.04)
for a,m in [(24+9.45,78),(24+9.6,81)]: add(pluck(m,.7,5),a,.06,.2)
for k in range(5): add(pluck([74,76,78,81,86][k],.6,6),39+10.6+.2*k,.06,.3)
for a,m in [(39+2.0,81),(39+3.4,78),(39+5.9,81),(39+8.2,83),(39+11.9,86)]: add(pluck(m,.6,6),a,.05,.3)
add(pluck(57,1.2,2.5,.6)+pluck(58,1.2,2.5,.6),53+4.2,.06)   # breach alert, soft dissonance
for a in [53+6.0,53+7.5]: add(pluck(90,.15,30,.1),a,.05)
for k,m in enumerate([74,78,81]): add(pluck(m,.8,4),53+8.4+k*.12,.06,.2)
for a in [64+2.4,64+5.4,64+8.3,64+11.2]: add(pluck(81,.7,5)+.6*pluck(86,.7,6),a,.05,.3)
# final swell
n=int(3*SR); add(tone(f(74),3,(1,.2),.004)*np.linspace(0,1,n)**2*env(n,.01,.4,n),84.2,.05)
for m in [62,66,69,74,78]: add(pluck(m,4,1.2,.3),87,.05,(m%3-1)*.3)
mix=np.stack([L,R])
mix[:, :int(.3*SR)]*=np.linspace(0,1,int(.3*SR))
fo=int(1.8*SR); mix[:,-fo:]*=np.linspace(1,0,fo)**1.5
mix=np.tanh(mix*1.6)/np.tanh(1.6)
mix=mix/np.abs(mix).max()*.89
pcm=(mix.T*32767).astype('<i2')
with wave.open('music.wav','wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
