# Captions from the script text, timed by the whisper words of each scene (≤8 words, ≤44 chars, one line)
import json,re
W=json.load(open('vo11/words_tl.json'));B=json.load(open('timing.json'))['NB']
lines=open('vo/lines.txt').read().strip().split('\n')
CL=open('vo/cap_lines.txt').read().strip().split('\n')
caps=[]
for i,l in enumerate(lines):
    ws=[w for w in W if B[i]-.3<=w[1]<B[i+1]-.3]
    t0,t1=ws[0][1],ws[-1][2]
    toks=l.split()
    chunks=[c.split() for c in CL[i].split('|')]
    toks=[w for c in chunks for w in c]
    # map char position -> time through whisper words
    tot=sum(len(c) for c in toks); wc=[(sum(len(x[0]) for x in ws[:k])/max(1,sum(len(x[0]) for x in ws)),ws[k][1]) for k in range(len(ws))]
    def at(fr):
        for k in range(len(wc)-1,-1,-1):
            if wc[k][0]<=fr+1e-6: return wc[k][1]
        return t0
    pos=0
    for c in chunks:
        a=at(pos/tot); pos+=sum(len(x) for x in c); caps.append([round(a,2),None,' '.join(c)])
    for k in range(len(caps)-len(chunks),len(caps)-1): caps[k][1]=caps[k+1][0]
    caps[-1][1]=round(t1+.4,2)
open('captions.js','w').write('window.__CAP='+json.dumps(caps,ensure_ascii=False)+';')
for c in caps: print(c)
