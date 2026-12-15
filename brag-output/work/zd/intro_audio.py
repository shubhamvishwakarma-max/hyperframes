# Soft D-minor pad + rising whoosh for the 3.2 s intro card, prepended to audio.wav -> audio_full.wav
import numpy as np, wave, json
SR=44100; I=json.load(open('timing.json'))['I']; n=int(SR*I); t=np.arange(n)/SR
f=lambda m:440*2**((m-69)/12)
pad=sum(np.sin(2*np.pi*f(m)*t+k)*(.5 if m<60 else .3) for k,m in enumerate([50,57,62,65,69]))
env=np.minimum(1,t/1.2)*np.minimum(1,(I-t)/0.25+.6)
pad=pad*env*.045
rng=np.random.default_rng(7); nz=rng.standard_normal(n); 
from numpy.fft import rfft,irfft
w=np.clip((t-(I-1.6))/1.6,0,1)**2; wh=np.convolve(nz,np.ones(40)/40,'same')*w*.06
L=pad+wh; st=np.stack([L,L])
with wave.open('audio.wav','rb') as r: a=np.frombuffer(r.readframes(r.getnframes()),'<i2').reshape(-1,2).T/32767
full=np.concatenate([st,a],axis=1); full=np.clip(full,-1,1)
with wave.open('audio_full.wav','wb') as w_:
    w_.setnchannels(2); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((full.T*32767).astype('<i2').tobytes())
print(full.shape[1]/SR)
