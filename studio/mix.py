import numpy as np, soundfile as sf, json, draw
from draw import S,w,L,DUR
from scipy.signal import butter,sosfilt,resample_poly
SR=48000; N=int(DUR*SR); r=np.random.default_rng(3)
mus=np.zeros((N,2)); fx=np.zeros((N,2))
def put(b,x,t,g=1,p=0):
    i=int(t*SR)
    if i<0 or i>=N: return
    x=x[:N-i]; b[i:i+len(x),0]+=x*g*(1-max(0,p)); b[i:i+len(x),1]+=x*g*(1+min(0,p))
T=lambda d:np.arange(int(d*SR))/SR
flt=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=.35): q=T(d); f=hz(m); return (np.sin(2*np.pi*f*q)+.45*np.sin(4*np.pi*f*q)*np.exp(-q*14)+.2*np.sin(6*np.pi*f*q)*np.exp(-q*25))*np.exp(-q*9)*np.minimum(1,q/.003)
def bass(m,d=.3): q=T(d); f=hz(m); return np.tanh(1.8*np.sin(2*np.pi*f*q)+.4*np.sin(4*np.pi*f*q))*np.exp(-q*6)*np.minimum(1,q/.004)
def kick(): q=T(.25); return np.sin(2*np.pi*(48*q+7*(1-np.exp(-q*32))))*np.exp(-q*14)
def snap(): q=T(.14); return flt(r.normal(size=len(q)),[1200,5200],'band')*np.exp(-q*34)
def hat(): q=T(.05); return flt(r.normal(size=len(q)),7500,'high')*np.exp(-q*80)
bpm=116; s8=30/bpm; prog=[(45,[57,60,64,69]),(41,[57,60,65,69]),(38,[57,62,65,69]),(40,[56,59,64,68])]
pat=[0,None,2,1,None,3,2,None]; brk=(L(7)+.9,w(7,'crashed'))   # music drops out before the reveal
for i in range(int(DUR/s8)+1):
    t=i*s8; root,ch=prog[(i//8)%4]; k=i%8
    if brk[0]<t<brk[1]: continue
    if pat[k] is not None: put(mus,pluck(ch[pat[k]]+(12 if (i//32)%2 else 0)),t,.17,.35*(-1)**k)
    if k in(0,3,6): put(mus,bass(root-12*(root>44)+0),t,.24)
    if t>L(1):
        if k in(0,4) : put(mus,kick(),t,.42)
        if k in(2,6): put(mus,snap(),t,.30)
        put(mus,hat(),t+(.018 if k%2 else 0),.10 if k%2 else .06,.3)
def whoosh(d=.28):
    q=T(d); n=r.normal(size=len(q)); a=flt(n,[500,2200],'band'); b=flt(n,[2000,7000],'band'); e=np.sin(np.pi*q/d)**2; return (a*(1-q/d)+b*q/d)*e
def pp(f=500): q=T(.11); return np.sin(2*np.pi*(f*q+f*3*q*q))*np.exp(-q*32)
def thud(): q=T(.4); return np.sin(2*np.pi*(52*q+6*(1-np.exp(-q*28))))*np.exp(-q*9)+.35*flt(r.normal(size=len(q)),900,'low')*np.exp(-q*24)
def ding(): q=T(.7); return sum(a*np.sin(2*np.pi*f*q) for f,a in((1568,.6),(2093,.5),(3136,.2)))*np.exp(-q*7)
def tick(): q=T(.03); return np.sin(2*np.pi*1900*q)*np.exp(-q*170)
for i,(a,f) in enumerate(S[1:]): put(fx,whoosh(),a-.17,.38,.3*(-1)**i)
for t,f in [(w(1,'three'),520),(w(1,'seven'),430),(w(1,'gap'),600),(w(2,'six'),560),(w(5,'hundred'),500),(w(6,'useless')+.1,620)]: put(fx,pp(f),t,.4)
for t in (w(2,'medium'),w(4,'job'),L(8)+.05): put(fx,thud(),t,.75)
put(fx,ding(),w(3,'fifty'),.22); put(fx,ding(),w(6,'eighty')+.7,.22); put(fx,ding(),w(9,'ask')+.2,.18)
for j in range(20): put(fx,tick(),L(4)+1.65+j*.05,.16); put(fx,tick(),w(6,'eighty')+.035*j,.2); put(fx,tick(),w(7,'crashed')+.035*j,.2)
q=T(.75); put(fx,np.sin(2*np.pi*(700*q-330*q*q))*np.exp(-q*2.2),w(7,'crashed'),.16); q=T(.18); put(fx,flt(r.normal(size=len(q)),[1500,6000],'band')*np.exp(-q*12),w(7,'deleted'),.5)
v,sr=sf.read('vo.wav'); v=resample_poly(v,2,1)[:N]; v=np.pad(v,(0,N-len(v))); v=flt(v,75,'high'); v/=abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)*.82
e=np.convolve(abs(v),np.ones(4800)/4800,'same'); duck=1-.50*np.clip(e/.09,0,1)
m=mus*duck[:,None]*.95+fx*.55+v[:,None]; m[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))[:,None]
sf.write('mix.wav',np.tanh(m*.95),SR)
for n,x in(('voice',v),('music',mus*duck[:,None]*.95),('fx',fx*.55)): print(n,round(20*np.log10(np.sqrt((x**2).mean())),1))
