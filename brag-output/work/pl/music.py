# Upbeat music bed + UI chimes for the DoubleTick x PL Capital cut, under the ElevenLabs voiceover.
# Chime times are authored on each scene's original clock and mapped through the voice warp (SM).
import numpy as np, wave, json, subprocess
TJ=json.load(open('timing.json')); B=TJ['NB']; SM=TJ['SM']
def inv(i,a):  # authored scene-local time -> new scene-local time
    an=SM[i]
    for k in range(1,len(an)):
        (n0,o0),(n1,o1)=an[k-1],an[k]
        if a<=o1 or k==len(an)-1: return n0+(a-o0)*(n1-n0)/(o1-o0)
OLD=[0,2,3,4,5,6,7,9,11]
mp=lambda i,a:B[OLD[i]]+inv(OLD[i],a)
np_=lambda i,a:B[i]+inv(i,a)
SR=44100; DUR=B[-1]; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(5)
f=lambda m:440*2**((m-69)/12)
def add(sig,t0,g=1.0,pan=0.0):
    i=int(t0*SR); j=min(N,i+len(sig))
    if j<=i or i<0: return
    s=sig[:j-i]*g; L[i:j]+=s*np.sqrt((1-pan)/2); R[i:j]+=s*np.sqrt((1+pan)/2)
smooth=lambda x,w:np.convolve(x,np.ones(w)/w,'same')
def saw(fr,d,br=6):
    t=np.arange(int(d*SR))/SR; return sum(np.sin(2*np.pi*fr*k*t)/k for k in range(1,br+1))
def pluck(m,d=.5,dec=5.0,br=.3):
    t=np.arange(int(d*SR))/SR; s=(np.sin(2*np.pi*f(m)*t)+br*np.sin(2*np.pi*f(m)*2*t)*np.exp(-t*12))*np.exp(-t*dec); s[:60]*=np.linspace(0,1,60); return s
def kick():
    t=np.arange(int(.32*SR))/SR; fr=48+110*np.exp(-t*34); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*10)
def noise(d,dec,hp=6):
    nz=rng.standard_normal(int(d*SR)); nz=nz-smooth(nz,hp); return nz*np.exp(-np.arange(len(nz))/SR*dec)
def clap():
    s=noise(.18,22,4); s[:int(.012*SR)]*=1.6; return s
BPM=116; BT=60/BPM; BAR=4*BT; E8=BT/2; S16=BT/4
START=B[1]; END=mp(8,11.0)
# chords: tense minor intro (scene 0), then a bright I-V-vi-IV in D
minor=[[62,65,69],[58,62,65],[55,58,62],[57,61,64]]
maj=[[62,66,69],[57,61,64],[59,62,66],[55,59,62]]
def chord_at(t):
    if t<START: return minor[int(t/BAR)%4]
    return maj[int((t-START)/BAR)%4]
# pad (side-chained to the kick after the drop)
t=np.arange(N)/SR
for b0 in np.arange(0,END,BAR/2):
    notes=chord_at(b0+.001); d=BAR/2+.3; n=int(d*SR)
    e=np.minimum(1,np.arange(n)/(.08*SR))*np.minimum(1,(n-np.arange(n))/(.25*SR))
    for m in notes: add(saw(f(m),d,4)*e,b0,.012 if b0<START else .016,(m%5-2)*.2)
# bass: root 8ths after the drop, held notes before
for b0 in np.arange(0,END,E8):
    notes=chord_at(b0+.001); r=notes[0]-24
    if b0<START:
        if abs((b0/BT)%2)<1e-6: add(pluck(r,BT*2,2.5,.6),b0,.10)
    else: add(pluck(r+(12 if int(b0/E8)%2 else 0),E8*.95,9,.8),b0,.13)
# arp: 16ths, gentle, brighter in the middle section
pat=[0,1,2,1,2,0,1,2]
for k,b0 in enumerate(np.arange(START,END,S16)):
    notes=chord_at(b0+.001); add(pluck(notes[pat[k%8]]+12+(12 if k%16 in (6,14) else 0),.28,11),b0,.028,.4 if k%2 else -.4)
# drums
for b0 in np.arange(0,START,BT*2): add(kick(),b0,.16)
for b0 in np.arange(START,END,BT): add(kick(),b0,.30)
for b0 in np.arange(START+BT,END,2*BT): add(clap(),b0,.06,.1)
for b0 in np.arange(START,END,E8):
    off=abs(((b0-START)/E8)%2-1)<1e-6
    add(noise(.09 if off else .03,40 if off else 120),b0,.03 if off else .018,.35)
for b0 in np.arange(0,START,E8): add(noise(.03,120),b0,.012,.35)
# side-chain pump on everything musical after the drop
sc=np.ones(N)
for b0 in np.arange(START,END,BT):
    i=int(b0*SR); n=int(.22*SR); j=min(N,i+n); sc[i:j]=np.minimum(sc[i:j],.55+.45*np.linspace(0,1,j-i)**1.5)
L*=sc; R*=sc
def whoosh(t0,d=1.0,g=.10):
    n=int(d*SR); nz=smooth(rng.standard_normal(n),int(SR*.0012)); add(nz*np.sin(np.linspace(0,np.pi,n))**2,t0-d/2,g)
for s_ in B[1:12]: whoosh(s_,.9,.07)
add(np.concatenate([np.zeros(int(.1*SR)),noise(1.2,2,3)])*np.linspace(0,1,int(1.3*SR))**2,START-1.3,.04)
ping=lambda t0,m=81,g=.05:add(pluck(m,.6,6),t0,g*1.2,.3)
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
# ending: sustained D major + soft hit
n=int(4*SR)
for m in [50,62,66,69,74,78]: add(pluck(m,4,1.0,.3),END,.07,(m%3-1)*.3)
add(kick(),END,.3); add(noise(1.5,3,3),END,.03)
mix=np.stack([L,R])
raw=subprocess.run(['ffmpeg','-loglevel','error','-i','vo11/vo_placed.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout
x=np.frombuffer(raw,'<i2').astype(float)/32768
vo=np.zeros(N); vo[:min(N,len(x))]=x[:N]
act=np.clip(smooth(np.abs(vo),int(.25*SR))/0.02,0,1); act=smooth(act,int(.3*SR))
mix=mix*(1-0.5*act)
mix=np.tanh(mix*1.5)/np.tanh(1.5); mix=mix/np.abs(mix).max()*0.46
vo=vo/np.abs(vo).max()*0.88
mix=mix+vo[None,:]
mix[:,:int(.3*SR)]*=np.linspace(0,1,int(.3*SR))
fo=int(2.2*SR); mix[:,-fo:]*=np.linspace(1,0,fo)**1.5
mix=np.tanh(mix*1.05)/np.tanh(1.05); mix=mix/np.abs(mix).max()*.89
with wave.open('audio.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix.T*32767).astype('<i2').tobytes())
print('ok',DUR,'END',round(END,2))
