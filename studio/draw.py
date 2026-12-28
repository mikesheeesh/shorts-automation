import cairocffi as C, json, math, random, sys, subprocess, os
W,H,FPS=1080,1920,30
J=json.load(open('t.json')); LN=J['lines']; DUR=J['dur']
def w(l,s,n=0):
    c=[x for x in LN[l]['words'] if x[0].lower().startswith(s)]; return c[n][1]
def L(i): return LN[i]['start']-.05
INK=(.09,.06,.17); CREAM=(1,.95,.84); BUT=(1,.80,.27); RED=(.86,.17,.25); TEAL=(.07,.62,.60); VIO=(.20,.12,.40); ORG=(1,.52,.20); GRN=(.22,.75,.42); PINK=(1,.55,.62); BLUE=(.20,.42,.92)
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3
def back(x):
    x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def pop(t,t0,d=.28): return max(0,back((t-t0)/d)) if t>t0 else 0
def rr(c,x,y,a,b,r):
    c.new_sub_path(); c.arc(x+a-r,y+r,r,-math.pi/2,0); c.arc(x+a-r,y+b-r,r,0,math.pi/2); c.arc(x+r,y+b-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def fs(c,f,lw=9,s=INK):
    c.set_source_rgb(*f); c.fill_preserve(); c.set_source_rgb(*s); c.set_line_width(lw); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def font(c,s): c.select_font_face('Archivo Black'); c.set_font_size(s)
def tw(c,s,z): font(c,z); return c.text_extents(s)[4]
def text(c,s,x,y,z,col=CREAM,out=None,ow=0,al=.5,maxw=None):
    a=tw(c,s,z)
    if maxw and a>maxw: z*=maxw/a; a=tw(c,s,z)
    c.move_to(x-a*al,y); c.text_path(s)
    if out: c.set_source_rgb(*out); c.set_line_width(ow); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
class at:
    def __init__(s,c,x,y,k=1,r=0,ky=None): s.c=c; s.v=(x,y,max(k,1e-3),r,max(ky if ky is not None else k,1e-3))
    def __enter__(s): c=s.c; x,y,k,r,ky=s.v; c.save(); c.translate(x,y); c.rotate(r); c.scale(k,ky)
    def __exit__(s,*a): s.c.restore()
def bg(c,a,b,cy=760):
    g=C.RadialGradient(W/2,cy,60,W/2,cy,1250); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.paint()
def rays(c,x,y,t,col,al,n=14):
    c.save(); c.translate(x,y); c.rotate(t*.25)
    for i in range(n):
        a=i*2*math.pi/n; c.move_to(0,0); c.line_to(2000*math.cos(a),2000*math.sin(a)); c.line_to(2000*math.cos(a+math.pi/n),2000*math.sin(a+math.pi/n)); c.close_path()
    c.set_source_rgba(*col,al); c.fill(); c.restore()
rnd=random.Random(4)
K=[]
for row,(n,y,s) in enumerate([(7,-14,1.),(6,-62,.86),(4,-108,.6)]):
    for i in range(n): K.append(((i-(n-1)/2)*(1/(n-1))*s*1.02+rnd.uniform(-.02,.02),y+rnd.uniform(-9,9),rnd.uniform(.85,1.12),rnd.uniform(0,6)))
K.sort(key=lambda k:k[1])
def kern(c,x,y,r,a):
    with at(c,x,y,r/40,a):
        for p in range(4):
            q=p*math.pi/2; c.new_sub_path(); c.arc(19*math.cos(q),19*math.sin(q),24,0,7)
        c.set_source_rgb(*INK); c.set_line_width(15); c.stroke()
        for p in range(4):
            q=p*math.pi/2; c.arc(19*math.cos(q),19*math.sin(q),24,0,7); c.set_source_rgb(*(CREAM if p%2 else (1,.91,.66))); c.fill()
        c.arc(2,3,9,0,7); c.set_source_rgb(*BUT); c.fill()
def tub(c,x,y,wd,ht,col,t,face=None,look=(0,0),lab='',sq=0,rot=0,blinkat=None,shadow=True):
    """x,y is the centre of the base. face: sad smug happy flat wink None"""
    with at(c,x,y,1+sq*.5,rot,1-sq):
        if shadow:
            c.save(); c.scale(1,.13); c.arc(0,0,wd*.56,0,7); c.restore(); c.set_source_rgba(0,0,0,.28); c.fill()
        b=wd*.38; T=wd*.5
        for kx,ky,ks,ka in K: kern(c,kx*wd*.92,-ht+ky*wd/330,wd*.105*ks,ka)
        def body(): c.move_to(-b,0); c.line_to(b,0); c.line_to(T,-ht); c.line_to(-T,-ht); c.close_path()
        body(); c.set_source_rgb(*CREAM); c.fill()
        c.save(); body(); c.clip(); n=7
        for i in range(0,n,2):
            u,v=-1+2*i/n,-1+2*(i+1)/n; c.move_to(u*b,0); c.line_to(v*b,0); c.line_to(v*T,-ht); c.line_to(u*T,-ht); c.close_path()
        c.set_source_rgb(*col); c.fill()
        c.rectangle(T*.55,-ht,T,ht); c.set_source_rgba(0,0,0,.10); c.fill(); c.restore()
        body(); c.set_source_rgb(*INK); c.set_line_width(wd*.03); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
        rr(c,-T*1.05,-ht-wd*.035,T*2.1,wd*.085,wd*.04); fs(c,CREAM,wd*.026)
        if face:
            rr(c,-wd*.31,-ht*.80,wd*.62,ht*.50,wd*.14); fs(c,CREAM,wd*.022)
            ey=-ht*.62; ex=wd*.145; r=wd*.075
            bl=((t+1)%2.7)<.1
            for s in(-1,1):
                if bl or (face=='wink' and s==1) :
                    c.arc(s*ex,ey+r*.4,r*.9,math.pi*1.1,math.pi*1.9); c.set_source_rgb(*INK); c.set_line_width(wd*.024); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke(); continue
                c.arc(s*ex,ey,r,0,7); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(wd*.016); c.stroke()
                c.arc(s*ex+look[0]*r*.42,ey+look[1]*r*.42,r*.55,0,7); c.set_source_rgb(*INK); c.fill()
                c.arc(s*ex+look[0]*r*.42-r*.17,ey+look[1]*r*.42-r*.2,r*.17,0,7); c.set_source_rgb(1,1,1); c.fill()
                c.set_line_width(wd*.026); c.set_source_rgb(*INK); c.set_line_cap(C.LINE_CAP_ROUND)
                if face=='sad': c.move_to(s*(ex+r),ey-r*1.15); c.line_to(s*(ex-r*.8),ey-r*1.75); c.stroke()
                if face in('smug','wink'): c.move_to(s*(ex+r),ey-r*1.75); c.line_to(s*(ex-r*.8),ey-r*1.15); c.stroke()
            my=-ht*.42; c.set_source_rgb(*INK); c.set_line_width(wd*.026)
            if face=='sad': c.arc(0,my+wd*.07,wd*.075,math.pi*1.15,math.pi*1.85); c.stroke()
            elif face in('smug','wink'): c.move_to(-wd*.07,my); c.curve_to(-wd*.02,my+wd*.05,wd*.07,my+wd*.04,wd*.10,my-wd*.035); c.stroke()
            elif face=='happy': c.arc(0,my-wd*.03,wd*.085,0,math.pi); c.close_path(); fs(c,RED,wd*.02)
            else: c.move_to(-wd*.06,my); c.line_to(wd*.06,my); c.stroke()
        if lab: text(c,lab,0,-ht*.10,wd*.15,CREAM,INK,wd*.05)
def tag(c,x,y,s,k=1,r=0,col=BUT,z=92):
    if k<=0: return
    with at(c,x,y,k,r):
        a=tw(c,s,z)+70; rr(c,-a/2+8,-z*.72+12,a,z*1.44,26); c.set_source_rgba(0,0,0,.25); c.fill()
        rr(c,-a/2,-z*.72,a,z*1.44,26); fs(c,col,9); text(c,s,0,z*.36,z,INK)
def counter(c,y=1190,col=(.55,.25,.17)):
    c.rectangle(-300,y,W+600,900); fs(c,col,10); c.rectangle(-300,y,W+600,44); fs(c,(.78,.42,.26),10)
def curtain(c,t):
    n=9
    for i in range(n):
        x=i*W/n+8*math.sin(t*1.2+i); g=C.LinearGradient(x,0,x+W/n,0); g.add_color_stop_rgb(0,.42,.05,.13); g.add_color_stop_rgb(.5,.76,.13,.22); g.add_color_stop_rgb(1,.36,.04,.11)
        c.rectangle(x-12,-200,W/n+24,H+400); c.set_source(g); c.fill()
def spot(c,x,y,r=430):
    c.move_to(x-60,-250); c.line_to(x+60,-250); c.line_to(x+r,y); c.line_to(x-r,y); c.close_path()
    g=C.LinearGradient(0,-200,0,y); g.add_color_stop_rgba(0,1,.95,.7,.5); g.add_color_stop_rgba(1,1,.95,.7,.12); c.set_source(g); c.fill()
def hand(c,x,y,k=1):
    with at(c,x,y,k):
        rr(c,-85,150,170,2200,50); fs(c,BLUE,12); rr(c,-95,130,190,80,30); fs(c,CREAM,11)
        rr(c,-105,-40,210,200,80); fs(c,(.96,.70,.52),12)
        for i,(dx,l) in enumerate([(-82,120),(-28,150),(26,150),(80,120)]):
            rr(c,dx-27,-40-l+60,54,l,27); fs(c,(.96,.70,.52),11)
        c.rectangle(-90,20,180,70); c.set_source_rgb(.96,.70,.52); c.fill()
def person(c,x,y,k,t,i=0,mood=1,look=0):
    sk=[(.98,.76,.58),(.62,.40,.27),(.85,.60,.42),(.45,.28,.19)][i%4]; hr=[(.25,.13,.10),(.08,.06,.09),(.80,.45,.15),(.10,.08,.12)][i%4]; sh=[BLUE,ORG,GRN,PINK][(i*7+i//4)%4]
    with at(c,x,y,k):
        rr(c,-150,150,300,420,110); fs(c,sh,14)
        rr(c,-40,90,80,110,30); fs(c,sk,12)
        c.arc(0,-10,142,math.pi*.95,math.pi*2.05); c.close_path(); fs(c,hr,14)
        rr(c,-120,-110,240,250,105); fs(c,sk,13)
        c.move_to(-122,-30); c.curve_to(-110,-170,110,-170,122,-30); c.curve_to(60,-90,-20,-60,-122,-30); fs(c,hr,10)
        for s in(-1,1): c.arc(s*48+look*8,12,15 if (t+i*.37)%3>.12 else 3,0,7); c.set_source_rgb(*INK); c.fill()
        c.set_line_width(11); c.set_line_cap(C.LINE_CAP_ROUND)
        if mood: c.arc(0,50,42,0,math.pi); c.close_path(); fs(c,(1,1,1),9)
        else: c.move_to(-28,72); c.line_to(28,72); c.stroke()
def crowd(c,t,lit,t0,fall=None):
    """10x10 students; lit = how many are gold"""
    for i in range(100):
        r,q=divmod(i,10); x=135+q*90; y=560+r*78; k=pop(t,t0+(r+q)*.022,.22)
        o=(i*37)%100; on=o<lit
        if k<=0: continue
        with at(c,x,y,k):
            col=BUT if on else (.36,.29,.56)
            c.arc(0,22,31,math.pi,0); c.close_path(); fs(c,col,5); c.arc(0,-18,19,0,7); fs(c,col,5)
def mag(c,x,y,rowt,t,name,price,col,k=1,r=0,hot=0,eyes=False):
    if k<=0: return
    with at(c,x,y,k,r):
        rr(c,-430+10,-105+14,860,210,34); c.set_source_rgba(0,0,0,.28); c.fill()
        rr(c,-430,-105,860,210,34); fs(c,CREAM if not hot else BUT,11)
        if 'WEB' in name:
            rr(c,-385,-62,150,104,12); fs(c,col,8); rr(c,-405,44,190,20,8); fs(c,INK,4)
        if 'PRINT' in name:
            with at(c,-268 if 'WEB' in name else -310,6,1,.12): rr(c,-48,-68,96,136,8); fs(c,RED,8); c.rectangle(-30,-46,60,16); c.rectangle(-30,-14,60,44); c.set_source_rgb(*CREAM); c.fill()
        text(c,name,-190,24,62,INK,al=0,maxw=340); text(c,price,395,28,80,RED,al=1)
def studio(c,t): bg(c,(.33,.22,.62),(.11,.07,.24))
# ---------- shots
MED=ORG; LG=RED; SM=TEAL
def s_open(c,t,u,d):
    curtain(c,t); spot(c,540,1230); counter(c,1230)
    tub(c,540,1240,640,720,MED,t,'sad',(math.sin(t*1.7)*.5,.2),'MEDIUM',sq=.012*math.sin(t*5))
def s_sold(c,t,u,d):
    curtain(c,t); spot(c,540,1200,360); counter(c,1200)
    tub(c,540,1215,390,440,MED,t,'sad',(0,-1),'MEDIUM')
    k=back(cl(u/.25)); y=-150+k*400
    c.set_source_rgb(*INK); c.set_line_width(12)
    for s in(-1,1): c.move_to(540+s*220,-300); c.line_to(540+s*220,y-100); c.stroke()
    with at(c,540,y,1,.02*math.sin(t*5)):
        rr(c,-350,-125,700,270,40); fs(c,INK,14,BUT); text(c,'SOLD TODAY',0,-30,66,CREAM); text(c,'0',0,112,150,BUT)
def pair(c,t,kS,kL,lift=0,xs=300,xl=760):
    if kS>0: tub(c,xs,1200-lift,300,300,SM,t,None,lab='SMALL',sq=1-kS if kS<1 else (1-kS))
    if kL>0: tub(c,xl,1200,470,620,LG,t,None,lab='LARGE',sq=(1-kL))
def s_two(c,t,u,d):
    bg(c,(.24,.75,.72),(.04,.36,.42)); counter(c)
    pair(c,t,pop(t,w(1,'small')-.03),pop(t,w(1,'large')-.03)); tag(c,300,680,'$3',pop(t,w(1,'three')),-.06); tag(c,760,400,'$7',pop(t,w(1,'seven')),.05)
def s_gap(c,t,u,d):
    bg(c,(.24,.75,.72),(.04,.36,.42)); counter(c); tg=w(1,'grab'); q=eo((t-tg)/.5)
    pair(c,t,1,1,q*760)
    h=1750-eo((t-tg+.32)/.32)*430-q*760
    if t>tg-.35: hand(c,300,h,1)
    if t<tg: tag(c,300,680,'$3',1,-.06)
    tag(c,760,400,'$7',1,.05); k=pop(t,w(1,'gap')-.05)
    if t<tg+.1: tag(c,480,520,'+$4',k*1.15,-.10,PINK,110)
def s_drop(c,t,u,d):
    bg(c,(1,.72,.30),(.86,.32,.16)); t0=w(2,'medium')
    sh=max(0,1-(t-t0)/.3) if t>t0 else 0; c.translate(16*sh*math.sin(t*90),20*sh*math.cos(t*80)); counter(c)
    tub(c,205,1200,260,265,SM,t,lab='SMALL',sq=-.10*sh); tub(c,870,1200,390,560,LG,t,lab='LARGE',sq=-.08*sh)
    f=cl((t-t0+.22)/.22); y=1200-(1-f*f)*1500
    if f>0: tub(c,525,y,330,425,MED,t,'flat' if t<t0+.45 else 'smug',(0,.2) if t<t0+.45 else (1,-.2),'MEDIUM',sq=.28*sh*math.cos((t-t0)*20) if t>t0 else -.1)
    tag(c,205,755,'$3',1,-.05,z=74); tag(c,870,420,'$7',1,.04,z=84); tag(c,525,570,'$6.50',pop(t,w(2,'six')),-.04,z=80)
def s_fifty(c,t,u,d):
    bg(c,(.98,.35,.36),(.48,.06,.20)); rays(c,745,850,t,BUT,.20*eo((t-w(3,'only'))/.4)); counter(c)
    tub(c,280,1200,410,520,MED,t,'smug',(1,-.1),'MEDIUM'); g=1+.05*pop(t,w(3,'only'))
    tub(c,765,1200,510*g,720*g,LG,t,lab='LARGE'); tag(c,265,470,'$6.50',1,-.05,z=84); tag(c,770,300,'$7',1,.04,z=92)
    k=pop(t,w(3,'fifty')); 
    if k>0:
        with at(c,520,690,k,-.12):
            c.new_path()
            for i in range(28):
                a=i*math.pi/14; r=215 if i%2 else 178; c.line_to(r*math.cos(a),r*math.sin(a))
            c.close_path(); fs(c,BUT,11); text(c,'ONLY',0,-50,56,INK); text(c,'+50¢',0,52,108,RED)
def s_smart(c,t,u,d):
    bg(c,(1,.83,.40),(.95,.50,.16)); rays(c,540,700,t,(1,1,1),.25); b=14*math.sin(t*9)
    person(c,540,560+b,1.7,t,0,1); tub(c,540,1330+b,430,430,LG,t,lab='LARGE',shadow=False)
    for s in(-1,1):
        with at(c,540+s*215,1130+b,1,s*-.35): rr(c,-60,-75,120,150,55); fs(c,(.98,.76,.58),12)
    for i,(x,y) in enumerate([(170,420),(910,380),(130,820),(950,800)]):
        k=pop(t,L(3)+0*i+w(3,'smart')-L(3)+i*.07)*(1+.12*math.sin(t*8+i))
        if k>0:
            with at(c,x,y,k,t*.6): 
                for j in range(8): a=j*math.pi/4; r=62 if j%2==0 else 20; c.line_to(r*math.cos(a),r*math.sin(a))
                c.close_path(); fs(c,CREAM,8)
def s_job(c,t,u,d):
    curtain(c,t); spot(c,540,1230); counter(c,1230); tub(c,540,1240,560,640,MED,t,'wink' if t>w(4,'job') else 'smug',(0,0),'MEDIUM',rot=.03*math.sin(t*4))
    k=t-w(4,'job')
    if k>0:
        z=1+1.6*(1-eo(k/.14))
        with at(c,560,430,z,-.12): rr(c,-370,-105,740,210,26); fs(c,CREAM,18,RED); text(c,'JOB DONE',0,46,126,RED,maxw=680)
def s_race(c,t,u,d):
    studio(c,t); f=eo(u/d*1.1); n=int(99*f); base=1160
    for x,h,col,l,v in[(320,10,ORG,'MEDIUM',0),(760,10+400*f,RED,'LARGE',n)]:
        rr(c,x-130,base-h,260,h+30,16); fs(c,col,11); text(c,l,x,base+110,64)
        text(c,str(v),x,base-h-(270 if col==RED else 250),130,BUT)
        tub(c,x,base-h,170,190,col,t,'smug' if v==0 else None,(1,-.6),shadow=False)
    c.rectangle(110,base+24,860,12); c.set_source_rgb(*CREAM); c.fill(); text(c,'SOLD',540,300,130)
def s_100(c,t,u,d):
    studio(c,t); crowd(c,t,0,L(5)+.05); k=pop(t,w(5,'hundred')); 
    if k>0:
        with at(c,540,400,k): text(c,'100 STUDENTS',0,0,112,BUT,INK,20,maxw=900)
    text(c,'Dan Ariely, MIT',540,490,44,CREAM)
def rows(c,t,t0,cut=None,hot=0,shake=0):
    text(c,'SUBSCRIBE',540,380,120,BUT,INK,20)
    mag(c,540,570,0,t,'WEB','$59',BLUE,pop(t,t0))
    if cut is None or t<cut: mag(c,540+shake*math.sin(t*50),820,1,t,'PRINT','$125',BLUE,pop(t,t0+.16),hot=shake>0)
    else:
        q=t-cut; mag(c,540+q*160,820-420*q+2600*q*q,1,t,'PRINT','$125',BLUE,1,q*1.6)
    up=250*eo((t-cut-.25)/.35) if cut and t>cut+.25 else 0
    mag(c,540,1070-up,2,t,'WEB + PRINT','$125',BLUE,pop(t,t0+.32))
def s_mag(c,t,u,d): bg(c,(.16,.55,.60),(.04,.20,.33)); rows(c,t,w(5,'magazine')-.25)
def s_useless(c,t,u,d):
    bg(c,(.16,.55,.60),(.04,.20,.33)); on=t>w(6,'useless'); rows(c,t,-9,shake=9 if on and t<w(6,'useless')+.4 else (.01 if on else 0)); k=pop(t,w(6,'useless')+.1)
    if k>0:
        tag(c,690,945,'SAME PRICE?!',k,-.07,PINK,64)
def big(c,s,k,col):
    with at(c,540,400,k): text(c,s,0,0,300,col,INK,34)
def s_84(c,t,u,d):
    t0=w(6,'eighty'); f=eo((t-t0)/.8); n=round(84*f); studio(c,t); crowd(c,t,n,-9); big(c,f'{n}%',1+.12*max(0,1-abs(t-t0-.7)/.15),BUT); text(c,'chose WEB + PRINT',540,490,52)
def s_cut(c,t,u,d): bg(c,(.16,.55,.60),(.04,.20,.33)); rows(c,t,-9,cut=w(7,'deleted'))
def s_32(c,t,u,d):
    t0=w(7,'crashed'); f=eo((t-t0)/.75); n=round(84-52*f); sh=12*max(0,1-abs(t-t0-.35)/.4); bg(c,(.55,.13,.27),(.16,.04,.14)); c.translate(sh*math.sin(t*85),sh*math.cos(t*70))
    crowd(c,t,n,-9); big(c,f'{n}%',1,BUT if f<.2 else PINK); text(c,'chose WEB + PRINT',540,490,52)
def s_title(c,t,u,d):
    bg(c,(1,.72,.30),(.86,.32,.16)); rays(c,540,800,t,(1,1,1),.16); y=1010+520*(1-back(cl((u-.25)/.35)))
    c.save(); c.rectangle(-300,-300,W+600,1110); c.clip(); tub(c,540,y,470,520,MED,t,'wink' if u>.85 else 'smug',(0,.7),shadow=False); c.restore()
    with at(c,540,800,back(cl(u/.25))): rr(c,-470,0,940,460,44); fs(c,INK,14,CREAM); text(c,'DECOY',0,215,230,BUT,maxw=860); text(c,'EFFECT',0,410,200,CREAM,maxw=860)
def phone(c,t,look,arrow):
    rr(c,150,250,780,1010,80); fs(c,INK,20,CREAM); text(c,'CHOOSE A PLAN',540,370,66,CREAM)
    for i,(n,p,col) in enumerate([('BASIC','$5',TEAL),('PLUS','$14',ORG),('PRO','$15',RED)]):
        y=490+i*255; g=1+.05*arrow*(i==2)*(1+.4*math.sin(t*10))
        with at(c,540,y,g):
            rr(c,-335,-95,670,205,34); fs(c,BUT if i==2 and arrow>.5 else CREAM,10,col); text(c,n,-300,38,76,INK,al=0,maxw=250); text(c,p,300,38,84,col,al=1)
            if i==1:
                for s in(-1,1):
                    x=15+s*36; c.arc(x,-90,34,0,7); fs(c,(1,1,1),8); c.arc(x+look[0]*13,-90+look[1]*13,15,0,7); c.set_source_rgb(*INK); c.fill()
def s_phone(c,t,u,d): bg(c,(.42,.55,1),(.13,.13,.50)); phone(c,t,(math.sin(t*4),0),0)
def s_arrow(c,t,u,d):
    bg(c,(.42,.55,1),(.13,.13,.50)); k=eo(u/.35); phone(c,t,(0,1),k)
    c.save(); c.set_line_width(30); c.set_line_cap(C.LINE_CAP_ROUND); c.move_to(905,770); c.curve_to(905+90*k,800,905+90*k,960,900,1000) ; c.set_source_rgb(*PINK); c.set_dash([520*k+1,2000]); c.stroke()
    if k>.8: c.move_to(850,1010); c.line_to(935,950); c.line_to(950,1055); c.close_path(); fs(c,PINK,6,PINK)
    c.restore()
def s_end(c,t,u,d):
    # same framing as the first frame so the Short loops cleanly
    curtain(c,t); spot(c,540,1230); counter(c,1230); tub(c,540,1240,640,720,MED,t,'smug' if u<d-.45 else 'sad',(0,0),'MEDIUM')
S=[(0,s_open),(w(0,'so')-.05,s_sold),(L(1),s_two),(w(1,'big')-.05,s_gap),(L(2),s_drop),(L(3),s_fifty),(w(3,'and')-.08,s_smart),(L(4),s_job),(w(4,'it',0)-.05 if w(4,'it',0)>w(4,'job') else w(4,'it',1)-.05,s_race),(L(5),s_100),(w(5,'with')-.03,s_mag),(L(6),s_useless),(w(6,'eighty')-.08,s_84),(L(7),s_cut),(w(7,'and')-.05,s_32),(L(8),s_title),(L(9),s_phone),(w(9,'ask')-.08,s_arrow),(w(9,'really')-.03,s_end)]
E_=[a for a,_ in S[1:]]+[DUR]
G=[]
for l in LN:
    cur=[]
    for x in l['words']:
        if cur and sum(len(y[0])+1 for y in cur)+len(x[0])>16: G.append(cur); cur=[]
        cur.append(x)
        if len(cur)==3 or x[0][-1] in '.,:': G.append(cur); cur=[]
    if cur: G.append(cur)
def caption(c,t):
    for i,g in enumerate(G):
        e=min(G[i+1][0][1] if i+1<len(G) else 99,g[-1][2]+.35)
        if g[0][1]-.03<=t<e-.03:
            ws=[x[0].strip('.,:').upper() for x in g]; z=104; sp=30
            tot=sum(tw(c,s,z) for s in ws)+sp*(len(ws)-1)
            if tot>920: z*=920/tot; sp*=920/tot; tot=920
            k=.86+.14*back(cl((t-g[0][1]+.03)/.12)); 
            with at(c,540,1420,k):
                x=-tot/2
                for s,q in zip(ws,g):
                    a=tw(c,s,z); on=q[1]-.03<=t<max(q[2],q[1]+.12)
                    text(c,s,x,0,z,BUT if on else (1,1,1),INK,30,al=0); x+=a+sp
            return
def frame(t):
    sf=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(sf)
    i=max(j for j,(a,_) in enumerate(S) if a<=t+1e-6); a,f=S[i]; u=t-a; d=E_[i]-a
    c.save(); z=1+.03*u/d+(.10*(1-eo(u/.2)) if i else 0)
    if f is s_end: z=1+.03*(1-u/d)*0+.10*(1-eo(u/.2))
    c.translate(540,800); c.scale(z,z); c.translate(-540,-800); f(c,t,u,d); c.restore(); caption(c,t); return sf
if __name__=='__main__':
    if sys.argv[1]=='still':
        for x in sys.argv[2:]: frame(float(x)).write_to_png(f's_{float(x):05.2f}.png')
    elif sys.argv[1]=='shots':
        for a,f in S: print(round(a,2),f.__name__)
    else:
        n,m=int(sys.argv[2]),int(sys.argv[3]); N=round(DUR*FPS); a,b=N*n//m,N*(n+1)//m; o=f'part{n}.mp4'
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','tmp_'+o],stdin=subprocess.PIPE)
        for i in range(a,b): p.stdin.write(bytes(frame(i/FPS).get_data()))
        p.stdin.close(); assert p.wait()==0; os.rename('tmp_'+o,o)
