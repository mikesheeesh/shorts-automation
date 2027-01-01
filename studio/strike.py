# Transit-diagram world: everything is drawn with thick rounded lines, 45 degree corners and station rings. The hero is a dot on a map.
# The London Tube strike of February 2014 (Larcom, Rauch, Willems). The map is invented; no real map, roundel or line colours are copied.
from kit import *
import kit
def _font(c,s): c.select_font_face('Barlow ExtraBold'); c.set_font_size(s)
kit.font=_font
pi=math.pi
PAP=(.965,.96,.93); BLK=(.07,.08,.11); NIGHT=(.045,.055,.12); MAG=(.93,.16,.48); COB=(.10,.36,.93); LIM=(.20,.70,.36); SUN=(1,.79,.10); VIOL=(.50,.33,.84); SKY=(.40,.78,.93); TAN=(.95,.50,.22); WHT=(1,1,1); GREY=(.72,.73,.76)
class Metro(Film):
    def frame(s,t):
        s.zoom=s.punch=0; return super().frame(t)
F=Metro('strike'); w,L=F.w,F.L
F.cap=dict(F.cap,y=1420,size=106,hi=SUN,lo=WHT,out=BLK,ow=1,plate=BLK); F.crf=18
# ---- lines
def rt(pts,r=70,step=6):
    """polyline with round corners, sampled evenly"""
    o=[pts[0]]
    for i in range(1,len(pts)-1):
        a,b,d=pts[i-1],pts[i],pts[i+1]; la,lb=math.dist(a,b),math.dist(b,d); q=min(r,la/2,lb/2)
        p=(b[0]+(a[0]-b[0])*q/la,b[1]+(a[1]-b[1])*q/la); z=(b[0]+(d[0]-b[0])*q/lb,b[1]+(d[1]-b[1])*q/lb)
        for k in range(9): u=k/8; o.append(((1-u)**2*p[0]+2*u*(1-u)*b[0]+u*u*z[0],(1-u)**2*p[1]+2*u*(1-u)*b[1]+u*u*z[1]))
    o.append(pts[-1]); P=np.array(o,float); D=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(D[-1]/step)); s=np.linspace(0,D[-1],n)
    return np.stack([np.interp(s,D,P[:,0]),np.interp(s,D,P[:,1])],1)
def on(P,p): i=cl(p)*(len(P)-1); j=min(int(i),len(P)-2); q=i-j; return tuple(P[j]*(1-q)+P[j+1]*q)
def tl(c,P,col,lw=34,a=0,b=1):
    if b<=a: return
    i,j=int(cl(a)*(len(P)-1)),max(int(cl(a)*(len(P)-1))+1,int(math.ceil(cl(b)*(len(P)-1)))); line(c,[tuple(q) for q in P[i:j+1]],lw,col)
def ring(c,x,y,r=26,f=WHT,s=BLK,lw=11): c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgb(*f); c.fill_preserve(); c.set_source_rgb(*s); c.set_line_width(lw); c.stroke()
def disc(c,x,y,r,col): c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgb(*col); c.fill()
def you(c,x,y,k=1,t=0,look=(0,0),mood=1,col=SUN,lid=0,r=0):
    """the dot. mood 1 smile, 0 flat, -1 alarmed"""
    if k<=0: return
    with at(c,x,y,k,r):
        ring(c,0,0,60,col,BLK,13); b=.1 if (t+x*.001)%2.3<.09 else 1
        for s in(-1,1):
            X,Y=s*22+look[0]*9,-8+look[1]*9
            if lid: line(c,[(X-12,Y),(X+12,Y)],8,BLK)
            else:
                R=17 if mood<0 else 13
                with at(c,X,Y,1,0,b): disc(c,0,0,R,WHT if mood<0 else BLK); (disc(c,look[0]*5,look[1]*5,8,BLK) if mood<0 else None)
        c.new_path(); X,Y=look[0]*9,16+look[1]*9
        if mood>0: c.arc(X,Y,17,.15*pi,.85*pi); c.set_line_width(8); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*BLK); c.stroke()
        elif mood==0: line(c,[(X-11,Y+12),(X+11,Y+12)],8,BLK)
        else: disc(c,X,Y+14,9,BLK)
def mini(c,x,y,r,col): ring(c,x,y,r,col,BLK,r*.22); [disc(c,x+s*r*.36,y-r*.1,r*.15,BLK) for s in(-1,1)]
def sign(c,x,y,s,z=70,col=BLK,fg=WHT,k=1,r=0,maxw=None):
    if k<=0: return
    with at(c,x,y,k,r):
        a=tw(c,s,z)
        if maxw and a>maxw: z*=maxw/a; a=maxw
        rr(c,-a/2-z*.42,-z*.68,a+z*.84,z*1.36,z*.24); c.set_source_rgb(*col); c.fill(); text(c,s,0,z*.35,z,fg)
# ---- the map
HOME,WORK=(170,900),(900,900)
OLD=rt([HOME,(170,520),(330,360),(740,360),(900,520),WORK],80); NEW=rt([HOME,(290,1030),(770,1030),WORK],70)
BG=[(LIM,rt([(540,-500),(540,560),(420,680),(420,2400)])),(VIOL,rt([(-300,640),(300,640),(700,1180),(1500,1180)])),(SKY,rt([(-300,180),(640,180),(700,240),(700,760),(840,1200),(840,2400)])),(TAN,rt([(-300,1240),(600,1240),(1020,760),(1020,-400)])),(LIM,rt([(-300,1560),(700,1560),(1400,1000)])),(VIOL,rt([(180,-400),(180,120),(60,260),(60,2400)]))]
ST=[[(540,180),(540,480),(420,800),(420,1120)],[(80,640),(300,640),(625,1078)],[(300,180),(700,600)],[(200,1240),(480,1240),(1020,560)],[(240,1560),(560,1560)],[(180,40),(60,420)]]
def cam(c,x,y,z): c.translate(540,690); c.scale(z,z); c.translate(-x,-y)
def house(c,x,y,k=1,col=BLK):
    with at(c,x,y,k): line(c,[(-46,8),(0,-38),(46,8)],15,col); line(c,[(-32,4),(-32,48),(32,48),(32,4)],15,col); line(c,[(0,48),(0,24)],15,col)
def office(c,x,y,k=1,col=BLK):
    with at(c,x,y,k):
        line(c,[(-36,50),(-36,-46),(36,-46),(36,50),(-36,50)],15,col)
        for i in range(2): [disc(c,-14+28*i,-18+27*j,7,col) for j in range(2)]
def net(c,t=0,dark=0,wave=None,old=(0,1),new=0,icons=1):
    """wave: radius of the daylight coming back"""
    full(c,mix(PAP,NIGHT,dark)); tint=lambda col:mix(mix(col,PAP,.66),mix(NIGHT,(1,1,1),.11),dark)
    if wave is not None: disc(c,540,700,wave,PAP)
    def lines(T,ic):
        for col,P in BG: tl(c,P,T(col),20)
        for q in ST:
            for x,y in q: ring(c,x,y,13,mix(WHT,NIGHT,ic),mix(GREY,mix(NIGHT,WHT,.18),ic),7)
    lines(tint,dark)
    if wave is not None: c.save(); c.new_path(); c.arc(540,700,wave,0,7); c.clip(); lines(lambda col:mix(col,PAP,.66),0); c.restore()
    if old[1]>old[0]:
        tl(c,OLD,MAG,38,*old)
        for p in(.17,.34,.5,.66,.83):
            if old[0]<=p<=old[1]: ring(c,*on(OLD,p))
    if new>0:
        tl(c,NEW,COB,38,0,new)
        for p in(.33,.66):
            if p<new: ring(c,*on(NEW,p))
    ic=WHT if dark>.5 else BLK
    if icons: ring(c,*HOME,30); ring(c,*WORK,30); house(c,70,900,.95,ic) if 0 else house(c,170,1010,.95,ic); office(c,985,905,.95,ic)
# ---- shots
X0=372
def px(t): return X0+125*min(t,w(0,'disappeared')-.05)
SEG=[]   # the old line in pieces
for i in range(0,len(OLD)-9,9): SEG.append((OLD[i],OLD[i+9],random.Random(i),OLD[i:i+10],[p for p in(.17,.34,.5,.66,.83) if i<=p*(len(OLD)-1)<i+9]))
def first_cam(c,t): z=2.05-.85*ease((t-1.2)/1.1); cam(c,px(t)+(540-px(t))*ease((t-1.2)/1.1)*.8,360+230*ease((t-1.2)/1.1),z)
def s_you(c,t,u,d):
    T=w(0,'disappeared')-.05; X=px(t); dk=ease((t-T-.15)/.45); full(c,mix(PAP,NIGHT,dk)); first_cam(c,t); 
    net(c,t,dk,old=(0,0),icons=1)
    late=[]
    for i,(a,b,q,pp,sts) in enumerate(SEG):
        m=(a+b)/2; up=m[1]<364
        if m[0]<X-95: tb=.16+max(0,(m[0]-X0+95))/125 if m[0]>X0-95 else .16+(X0-95-m[0])*.0016
        elif m[0]<X+62 and up and t<T: tb=99
        else: tb=T+abs(m[0]-px(T))*.0011+max(0,m[1]-370)*.0006
        v=t-tb
        if v<0: line(c,[tuple(z) for z in pp],38,MAG); late+=sts
        elif v<1.4:
            with at(c,m[0]+q.uniform(-70,70)*v,m[1]+1150*v*v-140*v,1,q.uniform(-6,6)*v): line(c,[tuple(z-m) for z in pp],38,MAG)
    for p in late: ring(c,*on(OLD,p))
    for p,ic in((HOME,0),(WORK,0)): ring(c,*p,30,WHT,BLK)
    e=t-T; fall=max(0,e-.62); Y=360+2300*fall**2-10*abs(math.sin(t*9))*(e<0)
    you(c,X,Y,1,t,(0,.9) if e>.15 else (.9,0),1 if t<1.3 else (0 if e<0 else -1),r=0 if fall<=0 else fall*2)
def tower(c,k,t):
    g=lambda a,b:cl((k-a)/(b-a))
    for a,b,P,col,lw in((0,.55,[(430,1330),(430,560)],WHT,30),(0,.55,[(650,1330),(650,560)],WHT,30),(.4,.7,[(430,560),(390,560),(390,290),(690,290),(690,560),(650,560)],SUN,30),(.6,.9,[(390,290),(470,200),(540,60)],MAG,30),(.6,.9,[(690,290),(610,200),(540,60)],MAG,30),(.3,.7,[(505,1330),(505,620)],SKY,18),(.3,.7,[(575,1330),(575,620)],SKY,18),(.5,.8,[(430,600),(650,600)],WHT,24),(.5,.8,[(430,900),(650,900)],WHT,24)): tl(c,rt(P,18),col,lw,0,g(a,b))
    q=back(g(.55,.9))
    if q>0:
        ring(c,540,425,100*q,PAP,BLK,14); 
        for i in range(12): a=i*pi/6; disc(c,540+78*q*math.sin(a),425-78*q*math.cos(a),6,BLK)
        for l,a,lw in((46,t*.5+2,13),(68,t*6,9)): line(c,[(540,425),(540+l*q*math.sin(a),425-l*q*math.cos(a))],lw,BLK)
def s_london(c,t,u,d):
    full(c,COB); [tl(c,rt([(-100,1180+j*75),(1200,1180+j*75)]),mix(COB,BLK,.18+.1*j),44) for j in range(6)]; tower(c,cl((u+.25)/1.1),t)
    k=pop(t,w(1,'twenty')-.05); 
    for s,x in(('20',200),('14',880)):
        if k>0:
            with at(c,x,790,k): text(c,s,0,100,310,WHT)
ORD=list(range(270)); random.Random(6).shuffle(ORD); RANK={n:i for i,n in enumerate(ORD)}; COLS=[MAG,COB,LIM,SUN,VIOL,SKY,TAN]
def s_grid(c,t,u,d):
    full(c,NIGHT); a,b=w(1,'shut'),w(1,'tube')+.1; n=round(171*ease((t-a+.05)/(b-a)))
    for j in range(18):
        y=455+j*45; col=COLS[j%7]; line(c,[(106,y),(974,y)],9,mix(col,NIGHT,.62))
        for i in range(15):
            r=RANK[j*15+i]; off=r<n; x=106+i*62
            if off: ring(c,x,y,10,NIGHT,(.27,.29,.38),5)
            else: ring(c,x,y,13,WHT,col,8)
    text(c,str(n),400,350,250,WHT,al=.5); text(c,'OF 270',630,258,86,GREY,al=0); text(c,'STATIONS',630,345,86,GREY,al=0)
    if t<a+.1: sign(c,540,830,'2-DAY STRIKE',130,MAG,WHT,pop(t,w(1,'two-day')-.12)*(1-ease((t-a+.12)/.2)),-.06)
    k=pop(t,w(1,'fully')-.05); sign(c,540,830,'FOR ALL OR PART OF THE STRIKE',62,SUN,BLK,k,-.04,860)
def s_force(c,t,u,d):
    g=ease((t-w(2,'forced')+.1)/.8); cam(c,540,700,1.0+.06*u/d); net(c,t,1,old=(0,0),new=g)
    for i in range(6):
        p=(t-w(2,'forced')-.05-i*.13)/1.05
        if p<=0: x,y=170+(i%3-1)*84,800-(i//3)*88; you(c,x,y-abs(math.sin(t*10+i))*8,.58,t+i,(.5,-.7),0)
        elif p<1: you(c,*on(NEW,ease(p)),.58,t+i,(1,0),1)
        else: you(c,900+((i%3)-1)*72,800-(i//3)*84,.58,t+i,(0,0),1)
def s_open(c,t,u,d):
    a=w(3,'reopened')-.12; v=eo((t-a)/.8)*1500; cam(c,540,700,1.06-.06*ease(u/d)); net(c,t,1,wave=max(1,v) if t>a else None,old=(0,ease((t-a-.1)/.7)),new=0); 
    if v>420: house(c,170,1010,.95); office(c,985,905,.95)
    sign(c,540,700,'OPEN',150,LIM,WHT,pop(t,a+.02),-.05)
def s_train(c,t,u,d):
    full(c,LIM); k=.62+.5*ease(u/d); y0=560
    for s in(-1,1):
        line(c,[(540+s*30,y0),(540+s*560,2000)],30,mix(LIM,BLK,.55))
    for i in range(9): z=((i/9+u*.9)%1)**2; line(c,[(540-(40+560*z),y0+1450*z),(540+(40+560*z),y0+1450*z)],8+30*z,mix(LIM,BLK,.35))
    with at(c,540+5*math.sin(t*34),740,k):
        rr(c,-300,-420,600,820,110); c.set_source_rgb(*PAP); c.fill_preserve(); c.set_source_rgb(*BLK); c.set_line_width(26); c.stroke()
        rr(c,-240,-250,215,270,40); c.set_source_rgb(*BLK); c.fill(); rr(c,25,-250,215,270,40); c.fill()
        for s in(-1,1): disc(c,s*132,-110,46,WHT); disc(c,s*132+6,-98,24,BLK); disc(c,s*195,220,38,SUN); ring(c,s*195,220,38,SUN,BLK,13)
        rr(c,-292,90,584,56,4); c.set_source_rgb(*MAG); c.fill(); sign(c,0,-335,'SAME AS EVER',56,BLK,SUN); line(c,[(-80,250),(80,250)],20,BLK)
def s_same(c,t,u,d): cam(c,540,700,1.0+.05*u/d); net(c,t,0); you(c,*on(OLD,.02+.2*u/d),.8,t,(.3,-.8),1)
STEM=[(540,2300),(540,930)]; LP=rt(STEM+[(290,680),(290,-200)],70); RP=rt(STEM+[(790,680),(790,-200)],70); ODD=12
def s_twenty(c,t,u,d):
    full(c,PAP); tl(c,RP,COB,46); tl(c,LP,MAG,46); ring(c,540,960,42,WHT,BLK,16); g=0
    for i in range(20):
        v=(t-F.w(4,'about')+.05-i*.045)/.5; P=RP if i==ODD else LP
        if v<=0: j=-v*.5/.045; you(c,540,1215+j*80,.55,t+i,(0,-1),1); continue
        if i==ODD: slot=(790,470)
        else: n=g; g+=1; slot=(160+(n%4)*92,310+(n//4)*92)
        x,y=on(P,(1100+780*min(1,v))/(len(P)*6)); e=ease((v-.55)/.6); k=.58 if i!=ODD else .58+.9*back(cl((v-.9)/.4))*(v>.9)
        you(c,x+(slot[0]-x)*e,y+(slot[1]-y)*e,k,t+i*.3,(0,-.6) if v<1 else (0,0),1,SUN)
    k=pop(t,w(4,'kept')-.1)
    if k>0: sign(c,298,830,'19 WENT BACK',54,MAG,WHT,k,0,400); sign(c,790,690,'1 DIDN\u2019T',74,COB,WHT,k)
def s_race(c,t,u,d):
    cam(c,540,700,1.0+.05*u/d); net(c,t,0,new=1); v=(u+.15)/1.25; p=ease(v) if v<1 else 1; o=cl(u/d*.72)
    x,y=on(OLD,o); you(c,x,y,.86,t,(.8,-.3),0); x,y=on(NEW,p); you(c,x,y-(50*abs(math.sin((v-1)*9)) if v>1 else 0),.86,t,(.8,0) if v<1 else (-.3,-.6),1,SKY)
    sign(c,535,475,'OLD WAY',60,MAG,WHT,pop(t,w(5,'old')-.1)); sign(c,535,905,'NEW WAY',60,COB,WHT,pop(t,w(5,'best')-.1))
def s_never(c,t,u,d):
    full(c,(.30,.07,.22)); P=rt([(300,700),(300,960),(440,1100),(620,1100),(760,960),(760,440),(620,300),(440,300),(300,440),(300,700)],90)
    a=w(5,'never')-.1; B=rt([(760,700),(880,580),(1200,580)],50); tl(c,P,MAG,46); tl(c,B,COB,46,0,1)
    for p in(.1,.3,.55,.8): ring(c,*on(P,p),30)
    ring(c,760,700,40,WHT,BLK,15); you(c,*on(P,(.55+u*.42)%1),1.15,t,(0,0),0,lid=1)
    k=pop(t,a); 
    if k>0: 
        with at(c,930,455,k,.08*math.sin(t*6)): text(c,'?',0,70,260,SUN)
    for i in range(3): text(c,'Z',470+i*60,770-i*70-12*math.sin(t*3+i),80+i*28,mix(MAG,WHT,.45))
def chart(c,f=lambda x,y:(x,y),lw=26):
    for col,P in((LIM,rt([(540,150),(540,560),(420,680),(420,1230)])),(VIOL,rt([(80,560),(300,560),(700,960),(1000,960)])),(SKY,rt([(80,320),(640,320),(760,440),(760,1230)])),(TAN,rt([(80,1120),(640,1120),(960,800),(960,200)])),(MAG,rt([(170,1230),(170,800),(330,640),(760,640),(1000,400)]))): line(c,[f(*q) for q in P[::2]],lw,col)
    for x,y in((540,320),(540,560),(420,680),(420,1120),(300,560),(700,960),(760,640),(640,320),(960,800),(170,900),(200,1120),(960,480),(200,320),(760,960),(540,1120),(640,640)):
        X,Y=f(x,y); ring(c,X,Y,lw*.72,WHT,BLK,lw*.33)
def s_map(c,t,u,d):
    full(c,SUN); rr(c,0,1150,1080,800,0); c.set_source_rgb(*mix(SUN,BLK,.16)); c.fill()
    k=.9+.1*back(cl((u+.1)/.3)); 
    with at(c,540,560,k):
        rr(c,-400,-400,800,830,26); c.set_source_rgb(*BLK); c.fill(); rr(c,-368,-368,736,766,10); c.set_source_rgb(*PAP); c.fill(); c.save(); rr(c,-368,-368,736,766,10); c.clip(); c.scale(.70,.66); c.translate(-540,-680); chart(c); c.restore()
    you(c,300,1140,1.5,t,(.7,-1),0); you(c,760,1160,1.25,t+1,(-.5,-1),0,SKY)
def real(x,y,k):
    """the neat plan, pulled towards true distances (only an illustration)"""
    dx,dy=x-540,y-680; r=math.hypot(dx,dy)/560; s=.30+.72*r**1.1; X=540+dx*s*1.02+46*math.sin(y*.011+1)+20*math.sin(y*.031); Y=690+dy*s*1.0+40*math.sin(x*.012)+20*math.sin(x*.027+2); return x+(X-x)*k,y+(Y-y)*k
def s_morph(c,t,u,d):
    a=w(6,'not')-.05; v=cl((t-a)/.55); k=(1+2.2*(v-1)**3+1.2*(v-1)**2) if v>0 else 0; full(c,mix(PAP,(.80,.90,.84),ease(v)))
    for i in range(12):
        for o in(0,1): line(c,[real(*((60+i*88,90+j*60) if o else (20+j*52,110+i*100)),k) for j in range(20)],4,mix(PAP,BLK,.13))
    with at(c,540,700,.97): c.translate(-540,-650); chart(c,lambda x,y:real(x,y,k),30)
    sign(c,540,215,'THE MAP',84,BLK,WHT,pop(u+.3,0)*(t<a+.15)); sign(c,540,215,'THE REAL CITY',84,LIM,WHT,pop(t,a+.15))
def s_bend(c,t,u,d):
    full(c,VIOL); q=ease((t-w(7,'bends')+.1)/.6); z=t-w(7,'more')+.1
    for s,(cx,amt,nsw,lab) in enumerate(((285,.18,(7,),'BENT A LITTLE'),(795,1,(3,12),'BENT A LOT'))):
        rr(c,cx-235,190,470,1020,40); c.set_source_rgb(*PAP); c.fill(); c.save(); rr(c,cx-235,190,470,1020,40); c.clip()
        def g(x,y): 
            dx,dy=(x-cx)/200,(y-480)/200; r=math.hypot(dx,dy); f=1-amt*q*.62*math.exp(-r*r*1.3); return cx+dx*200*f+amt*q*26*math.sin(y*.022),480+dy*200*f+amt*q*26*math.sin(x*.02)
        for i in range(9):
            e=-200+50*i; line(c,[g(cx+e,280+j*10) for j in range(41)],9 if i%4 else 16,GREY if i%4 else VIOL); line(c,[g(cx-200+j*10,480+e) for j in range(41)],9 if i%4 else 16,GREY if i%4 else MAG)
        c.restore(); sign(c,cx,755,lab,46,BLK,WHT)
        n=0
        for i in range(20):
            x,y=cx-164+(i%5)*82,870+(i//5)*84; sw=i in nsw; k=0
            if sw: k=back(cl((z-.12*n)/.3)) if z>.12*n else 0; n+=1
            mini(c,x,y-(14*k*abs(math.sin(t*6+i)) if sw else 0),31+7*k,mix(SUN,COB,cl(k)) if sw else SUN)
GR=rt([(90,620),(250,620),(330,930),(420,930),(960,300)],60); 
def s_math(c,t,u,d):
    full(c,(.06,.20,.24)); a=L(8); p=ease((t-a+.1)/(w(8,'lost')-a)); Z=620
    for i in range(7): line(c,[(90,260+i*120),(990,260+i*120)],4,(.12,.28,.32))
    X,Y=on(GR,p); i0=int(p*(len(GR)-1))+1; G=GR[:i0+1]
    for lo,col in((1,MAG),(0,LIM)):
        c.save(); c.rectangle(0,Z if lo else 0,1080,1300 if lo else Z); c.clip(); c.new_path(); c.move_to(G[0][0],Z); [c.line_to(*q) for q in G]; c.line_to(G[-1][0],Z); c.close_path(); c.set_source_rgba(*col,.75); c.fill(); c.restore()
    line(c,[(90,Z),(990,Z)],12,WHT); tl(c,GR,WHT,30,0,p); you(c,X,Y-34,.95,t,(.8,.4 if p<.35 else -.6),-1 if .1<p<.4 else 1)
    sign(c,360,1060,'TIME LOST',74,MAG,WHT,pop(t,a+.55)); sign(c,420,330,'TIME SAVED',88,LIM,WHT,pop(t,w(8,'minutes')-.05)); text(c,'strike',330,1180,64,GREY); text(c,'afterwards',860,715,64,GREY)
def s_last(c,t,u,d):
    e=ease((t-F.DUR+.55)/.5); z=2.7+(2.05-2.7)*e; cam(c,X0,360+40*(1-e),z); net(c,t,0); b=cl((t-w(9,'last'))/.5)*(1-e); B=rt([(430,360),(520,450),(900,450)],40)
    if b>0: tl(c,B,COB,30,0,b); tl(c,OLD,MAG,38,.36,.62)
    for p in(.34,.5): ring(c,*on(OLD,p))
    if b>.6: 
        with at(c,508,372+110,(b-.6)/.4): text(c,'?',-50,40,110,COB)
    lk=mix((0,0,0),(.9,0,0),e); q=ease((t-w(9,'check'))/.25)*(1-e); you(c,X0,360,1,t if e<.5 else 1,(lk[0]+.7*q,.6*q),1)
F.S=[(0,s_you),(L(1),s_london),(w(1,'two-day')-.1,s_grid),(L(2),s_force),(L(3),s_open),(w(3,'same')-.08,s_train),(w(3,'same',1)-.06,s_same),(L(4),s_twenty),(L(5),s_race),(w(5,'they')-.06,s_never),(L(6),s_map),(w(6,'it')-.05,s_morph),(L(7),s_bend),(L(8),s_math),(L(9),s_last)]
SW=[F.S[i][0] for i in(1,3,7,10,13)]   # a train passes across the picture at these cuts
def over(c,t):
    for n,a in enumerate(SW):
        v=(t-a)/.17
        if -1<v<1:
            x=540+v*2150
            c.new_path()
            for j,col in enumerate((COLS[n],BLK,PAP,BLK,COLS[(n+3)%7])): 
                y0,y1=((0,620),(620,660),(660,900),(900,940),(940,1920))[j]; c.rectangle(x-900,y0,1800,y1-y0); c.set_source_rgb(*col); c.fill()
            for j in range(7): rr(c,x-840+j*250,180,180,300,36); c.set_source_rgb(*mix(PAP,SKY,.4)); c.fill()
F.over=over
T=w(0,'disappeared')-.05
MUS=dict(style='metro',bpm=126,hush=(T,L(1)),cut=.16,vol=1.0)
SFX=[(T,'crumble'),(T+.62,'fall'),(w(1,'twenty'),'pop'),(w(1,'shut'),'tick8'),(w(1,'seventy'),'tick8'),(w(1,'tube')+.1,'thud'),(w(2,'forced'),'whoosh'),(w(3,'reopened')-.1,'chime'),(w(4,'kept')-.1,'pop'),(w(5,'best')-.1,'ding'),(w(5,'never')-.1,'pop'),(w(6,'not')-.05,'boing'),(w(7,'more'),'pop'),(w(7,'people'),'pop'),(w(8,'minutes'),'ding')]+[(a-.1,'whoosh') for a in SW]
if __name__=='__main__': run(F)
