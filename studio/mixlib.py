import numpy as np, soundfile as sf, importlib, sys
from scipy.signal import butter,sosfilt,resample_poly,fftconvolve
SR=48000
def go(name):
    M=importlib.import_module(name); F=M.F; mu=M.MUS; N=int(F.DUR*SR); r=np.random.default_rng(3); mus=np.zeros((N,2)); fx=np.zeros((N,2)); T=lambda d:np.arange(int(d*SR))/SR
    def put(b,x,t,g=1,p=0):
        i=int(t*SR)
        if i<0 or i>=N: return
        x=x[:N-i]; b[i:i+len(x),0]+=x*g*(1-max(0,p)); b[i:i+len(x),1]+=x*g*(1+min(0,p))
    flt=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x); hz=lambda m:440*2**((m-69)/12); sn=lambda f,q:np.sin(2*np.pi*f*q)
    def note(m,k):
        q=T(1.4 if k in('bell','harpsi') else .45); f=hz(m); at=np.minimum(1,q/.003)
        if k=='marimba': return (sn(f,q)*np.exp(-q*8)+.35*sn(4*f,q)*np.exp(-q*26))*at
        if k=='bell': return (sn(f*2,q)*np.exp(-q*3.2)+.4*sn(f*5.4,q)*np.exp(-q*7)+.5*sn(f,q)*np.exp(-q*3))*at*.7
        if k=='harpsi': return sum(sn(f*h,q)/h**.8*np.exp(-q*(3+h*1.6)) for h in range(1,9))*at*.55
        return (sn(f,q)+.45*sn(2*f,q)*np.exp(-q*14)+.2*sn(3*f,q)*np.exp(-q*25))*np.exp(-q*9)*at
    def bass(m,d=.32): q=T(d); f=hz(m); return np.tanh(1.8*sn(f,q)+.4*sn(2*f,q))*np.exp(-q*6)*np.minimum(1,q/.004)
    kick=lambda:(lambda q:np.sin(2*np.pi*(48*q+7*(1-np.exp(-q*32))))*np.exp(-q*14))(T(.25)); snap=lambda:(lambda q:flt(r.normal(size=len(q)),[1200,5200],'band')*np.exp(-q*34))(T(.14)); hat=lambda:(lambda q:flt(r.normal(size=len(q)),7500,'high')*np.exp(-q*80))(T(.05))
    if mu.get('style')=='ambient':
        ch=[(38,[50,57,62,65]),(34,[46,53,58,65]),(41,[53,57,60,65]),(36,[48,55,60,64])]; d=5.2
        for i in range(int(F.DUR/d)+2):
            ro,cs=ch[i%4]; q=T(d+3); e=np.minimum(1,q/1.8)*np.clip((d+3-q)/3,0,1)
            for j,m in enumerate(cs):
                for de in(-.08,.07): put(mus,sum(sn(hz(m+de)*h,q+j)/h**1.7 for h in(1,2,3,4))*e*(1+.2*np.sin(q*1.1+j)),i*d-.6 if i else 0,.030,(j-1.5)*.35)
            put(mus,sn(hz(ro),q)*e,max(0,i*d-.6),.12)
        for k,(t) in enumerate(np.arange(F.L(2),F.L(8),.62)): q=T(1.6); m=[74,69,77,72,81,76,69,72][k%8]; put(mus,(sn(hz(m),q)+.3*sn(hz(m)*2,q))*np.exp(-q*3.5)*np.minimum(1,q/.01),t,.034,.6*(-1)**k)
        for t in np.arange(F.L(4),F.L(8),1.24): q=T(.7); put(mus,sn(44,q)*np.exp(-q*7)*np.minimum(1,q/.01),t,.22); put(mus,sn(44,q)*np.exp(-q*8)*np.minimum(1,q/.01),t+.28,.13)
        n=r.normal(size=N); tt=np.arange(N)/SR; wv=flt(n,650,'low')*(.55+.45*np.sin(tt*.9)); en=np.interp(tt,[0,F.L(2)-.5,F.L(2)+.3,F.L(8)-.2,F.L(8)+.4,F.DUR],[1,1,0,0,1,1]); mus+= (wv*en*.16)[:,None]
        boom=lambda:(lambda q:(np.sin(2*np.pi*(34*q+5*(1-np.exp(-q*9))))+.4*flt(r.normal(size=len(q)),260,'low'))*np.exp(-q*1.9)*np.minimum(1,q/.004))(T(2.6))
        for t,g in((M.V0+.62,.95),(F.w(2,'without'),.5),(F.w(5,'up'),.55),(F.L(6),.45),(F.w(6,'and'),.4)): put(fx,boom(),t,g)
        q=T(1.1); put(fx,flt(r.normal(size=len(q)),[900,6000],'band')*(q/1.1)**3,M.V0-.4,.30)
        ir=r.normal(size=(int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR*2.6)[:,None]; ir/=np.sqrt((ir**2).sum(0)); mus=mus+.35*np.stack([fftconvolve(mus[:,k],ir[:,k])[:N] for k in(0,1)],1); mg,fg=1.15,.75
    else:
        s8=30/mu.get('bpm',120); dr=mu.get('drop',(1e9,1e9)); wz=mu.get('style')=='waltz'
        if wz:   # oom-pah-pah: tuba on one, plucked chord on two and three, a reed tune on top
            b=60/mu['bpm']; hu=mu['hush']
            for i in range(int(F.DUR/b)+1):
                t=i*b; ro,ch=mu['prog'][(i//3)%len(mu['prog'])]; m=mu['tune'][i%len(mu['tune'])]
                if hu[0]<t<hu[1]: continue
                if i%3==0: q=T(.5); f=hz(ro); put(mus,np.tanh(1.5*sn(f,q)+.6*sn(2*f,q)+.35*sn(3*f,q))*np.exp(-q*5)*np.minimum(1,q/.015),t,.22)
                else: [put(mus,note(x,'pluck'),t+.006*j,.07,.3*(j-1)) for j,x in enumerate(ch)]
                if m and t>F.L(1)-.1: q=T(.42); f=hz(m)*(1+0*q); ph=2*np.pi*f*q+.05*np.sin(2*np.pi*5.5*q); put(mus,sum(np.sin(h*ph)/h**1.6 for h in(1,3,5,7))*np.minimum(1,q/.02)*np.clip((.42-q)/.12,0,1),t,.05,-.25)
        if mu.get('style')=='noir':   # finger-snap jazz: walking bass, brushed ride, a few vibraphone notes
            wz=True; b=60/mu['bpm']; hu=mu['hush']; ok=lambda t:not any(p<t<q for p,q in hu)
            for i in range(int(F.DUR/b)+1):
                t=i*b
                if not ok(t): continue
                m=mu['walk'][i%len(mu['walk'])]; q=T(.55); f=hz(m); put(mus,(np.tanh(2*sn(f,q))+.5*sn(2*f,q)*np.exp(-q*9)+.2*sn(3*f,q)*np.exp(-q*16))*np.exp(-q*4.2)*np.minimum(1,q/.008),t,.27)
                for o,g in((0,.10),)+(((.667,.07),) if i%2 else ()): q=T(.16); put(mus,flt(r.normal(size=len(q)),[5000,11000],'band')*np.exp(-q*22),t+o*b,g,.35)
                if i%2: q=T(.09); put(mus,flt(r.normal(size=len(q)),[1500,3800],'band')*np.exp(-q*60)+.5*sn(2100,q)*np.exp(-q*90),t,.24,-.3)
                for o,x in mu['vibes'].get(i%32,()):
                    q=T(1.9); f=hz(x); put(mus,(sn(f,q)+.22*sn(4*f,q)*np.exp(-q*7))*(1+.35*np.sin(2*np.pi*5*q))*np.exp(-q*2.1)*np.minimum(1,q/.004),t+o*b,.075,-.2)
        if mu.get('style')=='harp':   # plucked harp in six-eight over a fiddle drone, frame drum, falling water
            wz=True; e8=.205; st=mu['still']; r2=np.random.default_rng(5); tt=np.arange(N)/SR
            def harp(m):
                f=hz(m); n=int(SR/f); y=np.zeros(int(1.5*SR)); y[:n]=np.convolve(r2.uniform(-1,1,n),np.ones(9)/9,'same')
                for i in range(n,len(y),n): b=y[i-n:i]; k=len(y[i:i+n]); y[i:i+n]=(.996*(.5*b+.5*np.roll(b,1)))[:k]
                return y/abs(y).max()*np.minimum(1,np.arange(len(y))/60)
            H={m:harp(m) for m in(50,52,55,57,59,62,64,66,67,69,71,74,76,78,79,81,83,86)}
            bars=[(50,(62,69,74,78,74,69)),(55,(62,67,71,74,71,67)),(57,(64,69,71,76,71,69)),(50,(62,66,69,74,69,66))]; tune=[86,0,83,81,0,78, 79,0,81,83,0,0, 81,0,78,76,0,74, 76,78,0,74,0,0]
            for i in range(int(F.DUR/e8)+1):
                t=i*e8; ro,ar=bars[(i//6)%4]; k=i%6; full_=t>st[1]-.05
                if st[0]<t<st[1]-.05: continue
                if full_ or k in(0,2,4): put(mus,H[ar[k]],t,.17,.3*(-1)**k)
                if k==0: put(mus,H[ro],t,.22)
                if full_:
                    if tune[i%24]: put(mus,H[tune[i%24]],t,.15,-.2)
                    if k in(0,3,5): q=T(.32); put(mus,(np.sin(2*np.pi*(74*q+2.5*(1-np.exp(-q*30))))*np.exp(-q*13)+.18*flt(r.normal(size=len(q)),1500,'low')*np.exp(-q*50)),t,{0:.42,3:.26,5:.14}[k])
            on=np.interp(tt,[0,1,st[0]-.05,st[0]+.05,st[1]-.1,st[1]+.6,F.DUR],[.6,1,1,0,0,.8,.8])
            for m,g in((50,.05),(57,.04),(62,.022)): f=hz(m); ph=2*np.pi*f*tt+.03*np.sin(2*np.pi*5*tt); mus+=(sum(np.sin(h*ph)/h**1.3 for h in range(1,7))*g*on*(1+.15*np.sin(tt*1.7+m)))[:,None]
            q=T(st[1]-st[0]); x=sum(np.sin(2*np.pi*hz(m)*q+m)*(1+.3*np.sin(q*(2+m%3))) for m in(81,86,88))*np.minimum(1,q/.5)*np.clip((st[1]-st[0]-q)/.5,0,1); put(mus,x,st[0],.016)   # near silence while the picture is still
            wv=flt(r.normal(size=(N)),[250,1800],'band')+.35*flt(r.normal(size=N),[1800,7000],'band'); en=np.zeros(N)
            for a,b in mu['water']: en=np.maximum(en,np.clip((tt-a)/.15+(a==0),0,1)*np.clip((b-tt)/.06,0,1))
            mus+=(wv*en*.10*(1+.2*np.sin(tt*2.3)))[:,None]
        if mu.get('style')=='metro':   # night-train electronica: pumping pads, sixteenth-note arpeggio, rails clacking
            wz=True; b=60/mu['bpm']; a0,a1=mu['hush']; tt=np.arange(N)/SR; pad=np.zeros((N,2)); ch=[(38,(62,65,69,76)),(34,(58,65,69,74)),(41,(60,65,69,77)),(36,(60,64,67,74))]
            saw=lambda f,q,n,p=1.:sum(np.sin(2*np.pi*f*h*q+h*p)/h for h in range(1,n)); hush=lambda t:a0<t<a1-.02
            for i in range(int(F.DUR/(4*b))+1):
                ro,cs=ch[i%4]; t=i*4*b; q=T(4*b); e=np.minimum(1,q/.05)*np.clip((4*b-q)/.05,0,1)
                for j,x in enumerate(cs): [put(pad,saw(hz(x+de),q,7,j)*e,t,.030,(j-1.5)*.4+de) for de in(-.07,.08)]
                for k in range(16):
                    u=t+k*b/4
                    if hush(u): continue
                    q=T(.22); x=cs[(0,2,1,3,2,1,3,0)[k%8]]+12*(k%3==0); put(mus,saw(hz(x),q,2+int(5*(.5+.5*np.sin(u*.9))))*np.exp(-q*15)*np.minimum(1,q/.003),u,.075,.5*(-1)**k)
                    if k%4==2 or k%8==7: q=T(.17); f=hz(ro); put(mus,np.tanh(2*saw(f,q,6))*np.exp(-q*9)*np.minimum(1,q/.004),u,.20)
                    if u>F.L(1)-.05:
                        if k%4==0: put(mus,kick(),u,.46)
                        if k%4==2: put(mus,hat(),u,.13,.3)
                    if k in(6,7): q=T(.09); put(mus,(sn(310,q)+.6*flt(r.normal(size=len(q)),[400,2400],'band'))*np.exp(-q*52),u-(.04 if k==7 else 0),.17,-.35)   # rails
            pump=.35+.65*np.clip((tt%b)/(b*.7),0,1); gate=np.where((tt>a0)&(tt<a1),.0,1.); gate=np.convolve(gate,np.ones(960)/960,'same'); mus+=pad*(pump*gate)[:,None]
        if mu.get('style')=='chip':   # game-console music: pulse-wave tune, triangle bass, noise drums, fast broken chords
            wz=True; e8=30/mu['bpm']; hu=mu['hush']; ch=[(38,(62,65,69,72)),(43,(59,65,67,71)),(36,(60,64,67,71)),(45,(61,64,67,70))]
            pul=lambda f,q,du:np.where((f*q)%1<du,1.,-1.)-(2*du-1); tri=lambda f,q:np.round((4*abs((f*q)%1-.5)-1)*8)/8
            tune=[81,0,77,79,0,77,74,0, 71,74,0,79,77,0,74,0, 76,0,79,84,0,83,79,0, 76,0,73,76,79,0,82,0, 81,0,86,84,0,81,77,0, 79,0,77,74,0,71,74,77, 76,79,0,76,72,0,71,72, 73,0,76,0,79,76,73,0]
            for i in range(int(F.DUR/e8)+1):
                t=i*e8; ro,cs=ch[(i//8)%4]; k=i%8
                if hu[0]<t<hu[1]: continue
                lo=any(a<=t<b for a,b in mu['low']); m=tune[i%64]
                for j in range(4): q=T(e8/4+.01); put(mus,pul(hz(cs[j]+12*(k in(3,6))),q,.5)*np.clip((e8/4+.01-q)/.01,0,1),t+j*e8/4,.022,.45*(-1)**j)
                q=T(e8*.8); put(mus,tri(hz(ro+(12 if k in(2,5,7) else 0)),q)*np.clip((e8*.8-q)/.02,0,1),t,.20 if not lo or k%2==0 else 0)
                if lo: continue
                if m: q=T(.26); put(mus,pul(hz(m)*(1+.004*np.sin(2*np.pi*6*q)*(q>.1)),q,.25)*np.exp(-q*7)*np.minimum(1,q/.002),t,.072,-.15); put(mus,pul(hz(m),q,.25)*np.exp(-q*8),t+e8*1.5,.020,.5)
                nz=lambda d,h:(lambda q:np.repeat(r.uniform(-1,1,len(q)//h+1),h)[:len(q)]*np.exp(-q*d))(T(.13))
                if k in(0,3,4): q=T(.12); put(mus,tri(1,150*q*np.exp(-q*9))*np.exp(-q*14),t,.34)
                if k in(2,6): put(mus,nz(28,6),t,.13)
                put(mus,nz(75,2),t,.045,.3)
        for i in range(0 if wz else int(F.DUR/s8)+1):
            t=i*s8; ro,ch=mu['prog'][(i//8)%4]; k=i%8; p=mu['pat'][k]
            if dr[0]<t<dr[1]: continue
            if p is not None: put(mus,note(ch[p]+(12 if (i//32)%2 else 0),mu['inst']),t,.17,.35*(-1)**k)
            if k in(0,3,6): put(mus,bass(ro-(12 if ro>44 else 0)),t,.24)
            if t>F.L(1)-.1 and mu['inst']!='bell':
                if k in(0,4): put(mus,kick(),t,.40)
                if k in(2,6): put(mus,snap(),t,.26 if mu['inst']!='harpsi' else .15)
                put(mus,hat(),t,.09 if k%2 else .05,.3)
            elif mu['inst']=='bell' and k in(0,3): put(mus,kick(),t,.30)
        mg,fg=.95*mu.get('vol',1),.55
        for i,(a,f) in enumerate(F.S[1:]): q=T(.28); n=r.normal(size=len(q)); put(fx,(flt(n,[500,2200],'band')*(1-q/.28)+flt(n,[2000,7000],'band')*q/.28)*np.sin(np.pi*q/.28)**2,a-.17,mu.get('cut',.32),.3*(-1)**i)
        for t,k in M.SFX:
            if k=='pop': q=T(.11); put(fx,np.sin(2*np.pi*(520*q+1500*q*q))*np.exp(-q*32),t,.4)
            elif k=='thud': q=T(.4); put(fx,np.sin(2*np.pi*(52*q+6*(1-np.exp(-q*28))))*np.exp(-q*9)+.35*flt(r.normal(size=len(q)),900,'low')*np.exp(-q*24),t,.7)
            elif k=='ding': q=T(.7); put(fx,sum(a*sn(f,q) for f,a in((1568,.6),(2093,.5),(3136,.2)))*np.exp(-q*7),t,.22)
            elif k=='tick8': [put(fx,(lambda q:sn(1900,q)*np.exp(-q*170))(T(.03)),t+.07*j,.2) for j in range(12)]
            elif k=='fall': q=T(.75); put(fx,np.sin(2*np.pi*(700*q-330*q*q))*np.exp(-q*2.2),t,.16)
            elif k=='whoosh': q=T(.45); put(fx,flt(r.normal(size=len(q)),[700,4000],'band')*np.sin(np.pi*q/.45)**2,t-.1,.45)
            elif k=='boing': q=T(.20); put(fx,np.sin(2*np.pi*(250*q+190*q*q))*np.exp(-q*19)+.3*flt(r.normal(size=len(q)),1200,'low')*np.exp(-q*60),t,.75)
            elif k=='hoof': q=T(.16); put(fx,(sn(620,q)*np.exp(-q*55)+.7*sn(290,q)*np.exp(-q*32)+.3*flt(r.normal(size=len(q)),1800,'low')*np.exp(-q*90)),t,.62)
            elif k=='chime': [put(fx,(lambda q:(sn(f,q)+.3*sn(2*f,q))*np.exp(-q*4.5)*np.minimum(1,q/.004))(T(.9)),t+.16*j,.26) for j,f in enumerate((587.3,880,1174.7))]
            elif k=='crumble': [put(fx,(lambda q:(flt(r.normal(size=len(q)),[300,2600],'band')+.8*sn(r.uniform(140,420),q))*np.exp(-q*38))(T(.13)),t+.045*j+r.uniform(0,.03),.5*(1-j/16),r.uniform(-.6,.6)) for j in range(13)]
            elif k in('blip','coins','up','buzz'):   # console sounds
                S={'blip':[(740,.05),(988,.07)],'coins':[(f,.045) for f in(1047,1319,1175,1480,1319,1760)],'up':[(f,.055) for f in(392,494,587,698,880,1109)],'buzz':[(185,.11),(139,.2)]}[k]; o=0
                for f,d in S: q=T(d); put(fx,np.where((f*q)%1<(.5 if k!='coins' else .25),1.,-1.)*np.clip((d-q)/.01,0,1),t+o,.17); o+=d
            elif k=='bounce': q=T(.14); put(fx,sn(165,q)*np.exp(-q*30),t,.32,.3)
    v,_=sf.read(f'{name}/vo.wav'); v=resample_poly(v,2,1)[:N]; v=np.pad(v,(0,N-len(v))); v=flt(v,75,'high'); v/=abs(v).max(); v=np.tanh(1.5*v)/np.tanh(1.5)*.82
    e=np.convolve(abs(v),np.ones(4800)/4800,'same'); duck=1-.5*np.clip(e/.09,0,1); m=mus*duck[:,None]*mg+fx*fg+v[:,None]; k=int(.12*SR); m[-k:]*=np.linspace(1,0,k)[:,None]
    sf.write(f'{name}/mix.wav',np.tanh(m*.95),SR); db=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1); print(name,'voice',db(v),'music',db(mus*duck[:,None]*mg),'fx',db(fx*fg))
for n in sys.argv[1:]: go(n)
