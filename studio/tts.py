import numpy as np, soundfile as sf, json, re
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
from pocketsphinx import Decoder
L=["This popcorn was designed so nobody buys it.",
"Small: three dollars. Large: seven. Big gap, so you grab the small.",
"Now add a medium, for six fifty.",
"Suddenly, the large is only fifty cents more. And you feel smart for buying it.",
"The medium did its job. It never had to sell.",
"One researcher tested this on a hundred students, with magazine subscriptions.",
"With a useless option on the list, eighty-four percent chose the expensive one.",
"Then he deleted the option nobody picked. And it crashed to thirty-two.",
"That's the decoy effect.",
"So when one choice looks pointless, ask what it's really selling."]
k=Kokoro('k.onnx','voices.bin'); SR=24000; t=0.12; parts=[np.zeros(int(.12*SR),'f4')]; out=[]
gap=[.16,.14,.2,.2,.32,.12,.2,.3,.28,.5]
for i,s in enumerate(L):
    a,_=k.create(s,voice='am_michael',speed=1.12,lang='en-us')
    n=np.where(abs(a)>.012)[0]; a=a[max(0,n[0]-300):n[-1]+1500]
    words=s.replace('M.I.T.','MIT').split()
    al=[]
    for w in words:
        c=re.sub(r"[^a-z']",' ',w.lower()).split()
        al.append(['m.','i.','t.'] if c==['mit'] else c)
    d=Decoder(samprate=16000,lm=None,loglevel='FATAL')
    flat=[x for g in al for x in g]
    miss=[x for x in flat if d.lookup_word(x) is None]
    if miss: print('missing',miss)
    for x in miss: d.add_word(x,{'decoy':'D IY K OY'}.get(x,'AH'),True)
    d.set_align_text(' '.join(flat))
    p=np.concatenate([np.zeros(3200),resample_poly(a,2,3),np.zeros(6400)]); d.start_utt(); d.process_raw((np.clip(p,-1,1)*32000).astype('<i2').tobytes(),full_utt=True); d.end_utt()
    seg=[(re.sub(r'\(\d+\)','',g.word),g.start_frame/100-.2,(g.end_frame+1)/100-.2) for g in (d.seg() or []) if not re.match(r'[<\[]',g.word)]
    if len(seg)==len(flat)-1 and [s[0] for s in seg]==flat[:-1]: e=seg[-1][2]-.12; seg[-1]=(seg[-1][0],seg[-1][1],e); seg.append((flat[-1],e,len(a)/SR))
    if len(seg)!=len(flat): print('ALIGN',i,len(seg),len(flat),seg,flat)
    j=0; W=[]
    for w,g in zip(words,al):
        q=seg[j:j+len(g)] if len(seg)==len(flat) else [(w,len(a)/SR*sum(len(x)+1 for x in words[:words.index(w)])/sum(len(x)+1 for x in words),len(a)/SR*(sum(len(x)+1 for x in words[:words.index(w)])+len(w))/sum(len(x)+1 for x in words))]
        j+=len(g); W.append([w,round(t+q[0][1],3),round(t+q[-1][2],3)])
    out.append(dict(start=t,end=t+len(a)/SR,words=W)); print(i,round(t,2),round(t+len(a)/SR,2),W)
    parts+= [a,np.zeros(int(gap[i]*SR),'f4')]; t+=len(a)/SR+gap[i]*1
sf.write('vo.wav',np.concatenate(parts),SR); json.dump(dict(lines=out,dur=t),open('t.json','w')); print(t)
