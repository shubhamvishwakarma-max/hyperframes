# Swaps the RM sentences in vo11/vo_rm.wav for the re-recorded ones in vo11/rm_fix.mp3
# (correct "RM" pronunciation). Writes vo11/vo_fix.wav, vo11/words.json, vo11/splice.json.
import subprocess, numpy as np, wave, json
SR=44100
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,'<i2').astype(float)/32768
x=rd('vo11/vo_rm.wav'); c=rd('vo11/rm_fix.mp3')
W=json.load(open('vo11/words_rm.json')); NW=json.load(open('vo11/rm_fix_words.json'))
# (first word, last word) in the current voice  ->  (start, end) in the new file
REP=[(('Five',16.0),('partners.',24.74),(0.0,9.5)),
     (('A',64.04),('&M.',72.72),(10.4,19.16)),
     (('And',82.91),('up.',85.49),(23.82,26.64)),
     (('Later,',106.89),('launch.',111.39),(27.12,31.84))]
g=np.sqrt(np.mean(x**2)/np.mean(c[c!=0]**2))*0.98
parts=[];words=[];pos=0.0;cur=0.0;shift=lambda t:t
def seg(a,b):
    return x[int(a*SR):int(b*SR)]
def put(arr):
    global pos; parts.append(arr); pos+=len(arr)/SR
for (fw,ft),(lw,lt),(ns,ne) in REP:
    i0=min(range(len(W)),key=lambda k:abs(W[k][1]-ft)); i1=min(range(len(W)),key=lambda k:abs(W[k][1]-lt))
    a=W[i0-1][2]+.06; b=W[i1+1][1]-.04          # silence just after the previous word / before the next
    off=pos-cur
    words+=[[w[0],round(w[1]+off,2),round(w[2]+off,2)] for w in W if cur<=w[1]<a]
    put(seg(cur,a))
    lead=max(.25,W[i0][1]-a); put(np.zeros(int(lead*SR)))
    cs=max(0,ns-.06); ce=min(len(c)/SR,ne+.12); clip=c[int(cs*SR):int(ce*SR)]*g
    f=int(.01*SR); clip[:f]*=np.linspace(0,1,f); clip[-f:]*=np.linspace(1,0,f)
    o=pos-cs; words+=[[w[0],round(w[1]+o,2),round(w[2]+o,2)] for w in NW if ns-.01<=w[1]<=ne]
    put(clip); put(np.zeros(int(.3*SR))); cur=b
off=pos-cur
words+=[[w[0],round(w[1]+off,2),round(w[2]+off,2)] for w in W if w[1]>=cur]; put(x[int(cur*SR):])
y=np.concatenate(parts)
with wave.open('vo11/vo_fix.wav','wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
json.dump(words,open('vo11/words.json','w'))
th=[w for w in words if w[0]=='Then'][0]; prev=words[words.index(th)-1]; fu=[w for w in words if w[0]=='follow-up.'][0]
json.dump({'then':th[1],'prev_end':prev[2],'fu_end':fu[2]},open('vo11/splice.json','w'))
print('len',len(y)/SR,'then',th,prev,fu)
