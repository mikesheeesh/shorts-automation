from kit import *
F=Film('football'); w,L=F.w,F.L
NT=(.015,.05,.06); LIME=(.72,1,.20); MAG=(1,.22,.55); CY=(.25,.90,1); WH=(.95,1,.97); GR=(.03,.20,.13); G2=(.04,.25,.16)
F.cap=dict(F.cap,hi=LIME,lo=WH,out=NT,ow=26); F.zoom=.035
def neon(c,pts,lw,col,a=1):
    for k,o in((3.6,.10),(2.1,.20),(1,1)):
        c.new_path(); [c.line_to(*p) for p in pts]; c.set_line_width(lw*k); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(*col,o*a); c.stroke()
def glow(c,x,y,r,col,a=1):
    g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*col,a); g.add_color_stop_rgba(1,*col,0); c.set_source(g); c.arc(x,y,r,0,7); c.fill()
def fig(c,x,y,k,pose,col=WH,flip=1,a=1):
    """faceless pictogram; pose = degrees from straight down: thighL,shinL,thighR,shinR,armL,foreL,armR,foreR,lean"""
    p=[math.radians(q) for q in pose]
    with at(c,x,y,k):
        c.scale(flip,1); c.rotate(p[8]); d=lambda o,an,l:(o[0]+l*math.sin(an),o[1]+l*math.cos(an)); hip=(0,0); nk=(0,-150)
        for th,sh in((p[0],p[1]),(p[2],p[3])): kn=d(hip,th,95); neon(c,[hip,kn,d(kn,sh,95)],36,col,a)
        for th,sh in((p[4],p[5]),(p[6],p[7])): kn=d((0,-138),th,68); neon(c,[(0,-138),kn,d(kn,sh,62)],27,col,a)
        neon(c,[hip,nk],58,col,a); c.arc(6,-222,41,0,7); c.set_source_rgba(*col,a); c.fill()
def lerp(a,b,k): return [p+(q-p)*k for p,q in zip(a,b)]
STAND=(6,2,-6,-2,14,20,-14,-6,0); KICKB=(10,4,-55,-120,60,80,-50,-30,-8); KICKF=(-6,-4,75,68,-60,-30,60,90,-14); VOL=(-12,-30,88,84,-95,-70,95,60,-38)
def run_(t,s=9,amp=1): q=math.sin(t*s)*amp; r=math.cos(t*s)*amp; return (48*q,48*q-38-34*max(0,-r),-48*q,-48*q-38-34*max(0,r),-46*q,-46*q+70,46*q,46*q+70,9*amp)
def walk_(t): q=math.sin(t*4.2); return (22*q,22*q-8-10*max(0,-math.cos(t*4.2)),-22*q,-22*q-8-10*max(0,math.cos(t*4.2)),-16*q,-12*q+8,16*q,12*q+8,1)
def ball(c,x,y,r,a=1,rot=0):
    glow(c,x,y,r*2.6,WH,.25*a)
    with at(c,x,y,1,rot):
        c.arc(0,0,r,0,7); c.set_source_rgba(1,1,1,a); c.fill(); c.save(); c.arc(0,0,r,0,7); c.clip(); c.set_source_rgba(*NT,a)
        for i in range(6):
            q=(i-1)*2*math.pi/5 if i else 0; ox,oy=(0,0) if not i else (r*.95*math.cos(q),r*.95*math.sin(q)); c.new_path(); [c.line_to(ox+r*.34*math.cos(j*1.2566+.3),oy+r*.34*math.sin(j*1.2566+.3)) for j in range(5)]; c.close_path(); c.fill()
        c.restore()
def goal(c,x,y,a=1,b=0):
    """goal seen from the side front; b = net bulge"""
    for i in range(9): 
        u=x+i*42; c.move_to(u,y-430); c.curve_to(u+90*b,y-300,u+110*b,y-150,u,y); c.set_source_rgba(*WH,.30*a); c.set_line_width(4); c.stroke()
    for i in range(10): v=y-i*46; c.move_to(x,v); c.curve_to(x+110+90*b,v-12*b,x+220+90*b,v-12*b,x+336,v); c.set_source_rgba(*WH,.30*a); c.set_line_width(4); c.stroke()
    neon(c,[(x,y),(x,y-430),(x+336,y-430),(x+336,y)],16,WH,a)
def studio(c,on=1):
    full(c,NT)
    if on>0:
        g=C.LinearGradient(0,0,0,1300); g.add_color_stop_rgba(0,.10,.32,.34,on); g.add_color_stop_rgba(1,.03,.14,.15,on); c.set_source(g); c.paint()
        for x in(170,540,910):
            c.move_to(x-60,150); c.line_to(x+60,150); c.line_to(x+330,1190); c.line_to(x-330,1190); c.close_path(); c.set_source_rgba(1,1,.85,.09*on); c.fill()
            for j in range(3): c.arc(x-62+j*62,140,24,0,7); c.set_source_rgba(1,1,.88,on); c.fill(); glow(c,x-62+j*62,140,95,(1,1,.8),.35*on)
        c.rectangle(-200,1190,1500,900); c.set_source_rgba(*G2,on); c.fill()
    neon(c,[(-200,1190),(1300,1190)],7,CY if on<.5 else WH,.35+.4*on)
A0,B0=(150,1120),(560,860)
def arc(k,p0=A0,p1=B0,h=560): return p0[0]+(p1[0]-p0[0])*k,p0[1]+(p1[1]-p0[1])*k-4*h*k*(1-k)
def dash(c,f,a,b,col,lw=9,al=1):
    n=26
    for i in range(int(n*a),int(n*b)):
        if i%2==0: c.move_to(*f(i/n)); c.line_to(*f((i+1)/n)); c.set_source_rgba(*col,al); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def s_lights(c,t,u,d):
    off=w(0,'off'); k=1 if t<off else (.0 if (t-off)>.16 or int((t-off)*40)%2 else .7); studio(c,k); dk=1-k
    q=cl(t/1.5); goal(c,690,1190,.35+.65*k)
    fig(c,430,930-60*math.sin(math.pi*cl((t-.6)/1.5)),1.05,lerp(STAND,VOL,ease((t-.7)/.7)),WH if k>.5 else LIME,1)
    ball(c,*arc(.35+.62*q,h=470),36,.12+.88*k,t*5)
def s_scored(c,t,u,d):
    studio(c,0); q=cl(u/.28); b=max(0,math.sin(cl((u-.24)/.5)*math.pi)); goal(c,690,1190,1,b); fig(c,430,890,1.05,VOL,LIME); ball(c,560+330*q,860+110*q,36,1,t*9); 
    for i in range(5): c.move_to(560+330*q-60-i*34,850+90*q-i*10); c.line_to(560+330*q-84-i*34,843+90*q-i*10); c.set_source_rgba(*LIME,.7-.13*i); c.set_line_width(14); c.stroke()
    if u>.3:
        with at(c,540,430,back(cl((u-.3)/.25)),-.05): text(c,'GOAL',0,0,280,LIME,NT,30)
def crosser(c,t,hit,x=170,y=985,k=1.05,col=MAG):
    q=(t-hit)/.18; fig(c,x,y,k,lerp(STAND,KICKB,ease((t-hit+.55)/.35)) if q<-.6 else lerp(KICKB,KICKF,cl(q+.8)),col)
def s_test(c,t,u,d):
    studio(c,1); hit=w(1,'crosses'); goal(c,690,1190); fig(c,590,985,1.05,lerp(STAND,run_(0),.3)); crosser(c,t,hit); q=cl((t-hit)/1.5)
    ball(c,*arc(q*.62,(260,1130),(600,860),620),34,1,t*6)
    if t<w(1,'a')-.05: tag(c,540,420,'2011',pop(u,.2),-.04,LIME,150)
def s_black(c,t,u,d):
    studio(c,0); f=lambda k:arc(k,(260,1130),(600,860),620); c.set_source_rgba(0,0,0,.35); c.paint(); fig(c,590,985,1.05,STAND,LIME,1,.9); goal(c,690,1190,.25)
    k=pop(u,.25)
    if k>0:
        with at(c,*f(.62),k*(1+.05*math.sin(t*7))): text(c,'?',0,60,220,MAG)
def head(c,x,y,k,col):
    with at(c,x,y,k):
        c.move_to(-190,300); c.curve_to(-160,190,-175,120,-185,40); c.curve_to(-215,-150,-60,-250,70,-230); c.curve_to(190,-205,205,-90,196,-30); c.curve_to(205,10,235,50,228,70); c.curve_to(215,85,198,84,196,96); c.curve_to(204,120,196,150,186,170); c.curve_to(165,215,110,205,70,205); c.line_to(76,300); c.close_path(); c.set_source_rgba(*col,.14); c.fill_preserve()
        for kk,o in((3,.15),(1,1)): c.set_source_rgba(*col,o); c.set_line_width(13*kk); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke_preserve()
        N_=[(-95,-20),(-60,-125),(20,-165),(100,-120),(120,-30),(40,10),(10,-70)]
        for i,j in((0,1),(1,2),(2,3),(3,4),(4,5),(5,0),(6,1),(6,2),(6,3),(6,4),(6,5)): c.move_to(*N_[i]); c.line_to(*N_[j]); c.set_source_rgba(*col,.7); c.set_line_width(7); c.stroke()
        for n in N_: c.arc(*n,17,0,7); c.set_source_rgb(*col); c.fill()
def s_brain(c,t,u,d):
    full(c,NT); glow(c,330,820,620,LIME,.16); head(c,330,860,1.25,LIME); f=lambda k:(60+880*k,470+4*-250*k*(1-k)+260*k*k); k=ease((t-w(2,'finished')+.1)/1.1); s=cl(u/.7)*.45
    dash(c,f,0,1,WH,6,.18); dash(c,f,0,.45,WH,12); dash(c,f,.45,.45+.55*k,LIME,16)
    q=.45+.55*k; x,y=f(q if t>w(2,'finished')-.1 else s); ball(c,x,y,44,1 if q<.46 else .55,t*4)
    if q>.5: c.arc(x,y,62,0,7); c.set_source_rgb(*LIME); c.set_line_width(7); c.set_dash([16,12]); c.stroke(); c.set_dash([])
def s_clue(c,t,u,d):
    full(c,NT); glow(c,540,850,700,MAG,.18); a=w(3,'hips'); b=w(3,'legs'); q=ease(u/2.2); 
    pose=lerp(STAND,KICKB,q); fig(c,540,770,2.0,pose,MAG)
    if t>a-.1: 
        k=pop(t,a-.1); c.arc(540,770,120*k,0,7); c.set_source_rgb(*LIME); c.set_line_width(14); c.stroke(); neon(c,[(660,745),(790,690)],9,LIME); text(c,'HIPS',900,705,80,LIME)
    if t>b-.05: neon(c,[(470,960),(300,1010)],9,LIME,cl((t-b)*5)); text(c,'LEGS',190,1040,80,LIME)
    if t<a-.1: text(c,'BEFORE THE KICK',540,195,84,WH,maxw=900)
def pitch(c,sh=0):
    full(c,GR)
    for i in range(10): 
        if i%2: c.rectangle(-200,i*160-80+sh,1500,160); c.set_source_rgb(*G2); c.fill()
    neon(c,[(70,130),(1010,130),(1010,1290),(70,1290),(70,130)],6,WH,.55); neon(c,[(70,710),(1010,710)],6,WH,.55)
    c.new_path(); c.arc(540,710,135,0,7); c.set_source_rgba(*WH,.55); c.set_line_width(6); c.stroke(); neon(c,[(290,130),(290,330),(790,330),(790,130)],6,WH,.55)
R_=random.Random(8); PL=[(R_.uniform(130,950),R_.uniform(230,1180),R_.uniform(0,6),R_.uniform(1.6,2.6),i%2) for i in range(17)]
def dot(c,x,y,col,r=26,a=1): glow(c,x,y,r*2.4,col,.35*a); c.arc(x,y,r,0,7); c.set_source_rgba(*col,a); c.fill()
def others(c,t,a=1):
    for x,y,p,s,m in PL:
        q=[(x+95*math.sin((t-j*.05)*s+p),y+80*math.cos((t-j*.05)*s*1.3+p)) for j in range(9)]
        for j in range(8): c.move_to(*q[j]); c.line_to(*q[j+1]); c.set_source_rgba(*(MAG if m else CY),.30*a*(1-j/8)); c.set_line_width(20); c.stroke()
        dot(c,*q[0],MAG if m else CY,22,a)
def me(t): return 470+22*(t-L(4)),760-14*(t-L(4))
def star(c,x,y,t,lab=True):
    c.arc(x,y,50+7*math.sin(t*6),0,7); c.set_source_rgb(*LIME); c.set_line_width(8); c.stroke(); dot(c,x,y,LIME,30)
    if lab: tag(c,x,y-110,'MESSI',1,0,LIME,58)
def s_pitch(c,t,u,d): pitch(c); others(c,t,.75); star(c,*me(t),t)
def s_half(c,t,u,d):
    full(c,NT); glow(c,540,700,760,LIME,.13); a=w(4,'almost'); f=ease((t-a+.1)/1.0); fig(c,540,640,1.25,walk_(t),LIME)
    text(c,'WORLD CUP 2026',540,250,72,WH); X,Wd=100,880; rr(c,X,960,Wd,96,48); c.set_source_rgba(*WH,.14); c.fill(); c.save(); rr(c,X,960,Wd,96,48); c.clip(); c.rectangle(X,960,Wd*.47*f,96); c.set_source_rgb(*LIME); c.fill(); c.restore()
    if f>0: text(c,f'{round(47*f)}% WALKING',100,1190,100,LIME,al=0)
def s_most(c,t,u,d):
    full(c,NT); glow(c,540,560,760,LIME,.15); k=back(cl(u/.3))
    with at(c,540,640,k): text(c,'#1',0,0,430,LIME,NT,30)
    text(c,'OUTFIELD PLAYERS,',540,790,72,WH); text(c,'SHARE OF DISTANCE WALKED',540,870,60,WH,maxw=900)
    for i in range(7): fig(c,120+i*140,1110,.42,walk_(t+i*.4),LIME if i==3 else CY,1,1 if i==3 else .4)
def s_read(c,t,u,d):
    pitch(c); others(c,t*.55,.6); x,y=540,800; a=math.sin(t*2.6)*1.9-math.pi/2; g=C.RadialGradient(x,y,0,x,y,620); g.add_color_stop_rgba(0,*LIME,.55); g.add_color_stop_rgba(1,*LIME,0); c.move_to(x,y); c.arc(x,y,620,a-.42,a+.42); c.close_path(); c.set_source(g); c.fill(); star(c,x,y,t,False)
    s='RESTING' if t<w(5,"he's") else 'READING'; r=s=='RESTING'; tag(c,540,430,s,1,0,(.55,.62,.62) if r else LIME,100)
    if r: 
        q=ease((t-w(5,'resting'))/.25); 
        if q>0: neon(c,[(290,440),(290+500*q,420)],16,MAG)
def s_ask(c,t,u,d):
    pitch(c); b,g=w(6,"where's",1)-.05,w(6,'where',2)-.05; x,y=330,1010; DF=[(300,690),(430,560),(700,600),(840,730)]
    mv=ease((t-g)/1.0) if t>g else 0
    for i,(a,e) in enumerate(DF): 
        a2=a+(150*mv if i<2 else 40*mv); dot(c,a2,e,MAG,32)
        if t<b: 
            k=pop(u,.12*i); c.arc(a,e,58*k,0,7); c.set_source_rgb(1,1,1); c.set_line_width(8); c.stroke()
    if t>=b:
        gx=565-270*mv; gy=590+10*mv; al=.35+.15*math.sin(t*9); c.save(); c.translate(gx,gy); c.scale(1,1.25); c.arc(0,0,92,0,7); c.restore(); c.set_source_rgba(*LIME,al); c.fill_preserve(); c.set_source_rgb(*LIME); c.set_line_width(8); c.set_dash([18,14]); c.stroke(); c.set_dash([])
        if t>g: 
            text(c,'+2 SEC',gx+10,gy-160,76,LIME,NT,16); f=lambda k:(x+(gx-x)*k,y+(gy+90-y)*k); dash(c,f,.12,.12+.88*ease((t-g-.4)/.6),LIME,14)
    star(c,x,y,t); 
def s_two(c,t,u,d):
    full(c,NT); c.rectangle(-200,-200,1500,900); c.set_source_rgb(.09,.03,.10); c.fill(); on=t>w(7,'one',1)-.05
    for i in range(7): x=1100-((t*900+i*190)%1400); line(c,[(x,250+i*62),(x+120,250+i*62)],8,(.42,.10,.26))
    fig(c,480,470,1.0,run_(t,13),MAG); text(c,'RONALDO',980,640,72,MAG,al=1)
    if on: 
        c.rectangle(-200,700,1500,1500); c.set_source_rgb(.03,.12,.08); c.fill(); fig(c,480,1010,1.0,walk_(t),LIME); text(c,'MESSI',980,1200,72,LIME,al=1)
    neon(c,[(-200,700),(1300,700)],9,WH)
def s_ahead(c,t,u,d):
    full(c,NT); glow(c,700,700,700,CY,.13); neon(c,[(90,1060),(990,1060)],9,WH,.7); k=ease((t-w(7,'a')+.1)/.9)
    for i in range(5): x=130+i*205; neon(c,[(x,1035),(x,1085)],8,WH,.7); text(c,'NOW' if not i else f'+{i}s',x,1170,58,WH if i else CY)
    fig(c,130+40,850,.85,run_(t,8),CY,1,.35+.4*(1-k)); 
    for j in range(1,4): fig(c,170+615*k*j/3,850,.85,run_(t+j*.12,8),LIME,1,(.18,.35,1)[j-1])
    text(c,'SAME TRICK' if t<w(7,'they') else 'PLAYING AHEAD',540,350,100,LIME,maxw=900)
def s_now(c,t,u,d):
    studio(c,1); f=lambda k:arc(k,(120,1130),(900,700),480); q=.18+.10*u/d; dash(c,f,0,q,WH,10,.5); ball(c,*f(q),62,1,t*4)
    if t>w(8,'show')-.05:
        with at(c,540,350,back(cl((t-w(8,'show')+.05)/.25))): text(c,'NOW',0,0,220,WH,NT,26)
def s_next(c,t,u,d):
    # returns to the opening frame so the Short loops
    k=1-ease((u-d+.75)/.45); studio(c,1); f=lambda k_:arc(k_,(120,1130),(900,700),480)
    if k>0:
        dash(c,f,0,.28,WH,10,.5*k); ball(c,*f(.28),62,k,t*4); m=.28+.6*ease(u/.7); dash(c,f,.28,m,LIME,14,k); x,y=f(m); ball(c,x,y,62,.35*k); c.arc(x,y,86,0,7); c.set_source_rgba(*LIME,k); c.set_line_width(10); c.set_dash([22,16]); c.stroke(); c.set_dash([])
        with at(c,540,350,back(cl(u/.25))): 
            if k>.5: text(c,'NEXT',0,0,220,LIME,NT,26)
    if k<1:
        a=1-k; goal(c,690,1190,a); fig(c,430,930,1.05,STAND,WH,1,a); ball(c,*arc(.35,h=470),36,a,0)
F.S=[(0,s_lights),(w(0,'ronaldo')+.15,s_scored),(L(1),s_test),(w(1,'then')-.03,s_black),(L(2),s_brain),(L(3),s_clue),(L(4),s_pitch),(w(4,'at',1)-.05,s_half),(L(5),s_most),(w(5,'but')-.05,s_read),(L(6),s_ask),(L(7),s_two),(w(7,'same')-.05,s_ahead),(L(8),s_now),(w(8,'great')-.05,s_next)]
MUS=dict(bpm=126,prog=[(40,[59,64,67,71]),(36,[60,64,67,72]),(43,[59,62,67,71]),(38,[57,62,66,69])],pat=[0,None,1,2,None,1,3,None],inst='pluck',drop=(w(1,'then'),L(2)))
SFX=[(w(0,'off'),'thud'),(w(0,'ronaldo')+.4,'thud'),(w(0,'ronaldo')+.5,'ding'),(w(1,'crosses'),'boing'),(w(1,'then'),'thud'),(w(2,'finished'),'whoosh'),(w(3,'hips'),'pop'),(w(3,'legs'),'pop'),(w(4,'almost'),'tick8'),(w(5,"he's"),'ding'),(w(6,"where's",1),'pop'),(w(6,'where',2),'pop'),(w(7,'one',1),'pop'),(w(8,'next'),'ding')]
if __name__=='__main__': run(F)
