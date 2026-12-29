from kit import *
import kit
def _font(c,s): c.select_font_face('Cabin Sketch',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(s)
kit.font=_font   # chalk letters in the drawings
def _cap(c,s): c.select_font_face('Cabin Condensed',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(s)
class Chalk(Film):
    def caption(s,c,t):   # solid letters so the captions stay easy to read
        kit.font=_cap; super().caption(c,t); kit.font=_font
F=Chalk('hans'); w,L=F.w,F.L
WH=(.96,.96,.92); YE=(1,.86,.38); PK=(1,.56,.60); BL=(.52,.82,1); GR=(.60,.92,.58); OR=(1,.68,.38)
GREEN=(.10,.24,.20); SLATE=(.12,.17,.27); PLUM=(.24,.13,.23)
F.cap=dict(F.cap,size=128,hi=YE,lo=(1,1,1),out=(.04,.09,.08),ow=34); F.zoom=.025; F.punch=.05
TAP=[5.10+.33*i for i in range(5)]; Tt=0
# ---- the board: old smears behind, chalk grain over every stroke
import cv2
_r=np.random.default_rng(7)
def _bd():
    n=cv2.GaussianBlur(_r.normal(size=(H,W)).astype('f4'),(0,0),1); a=cv2.resize(_r.normal(size=(30,7)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC); a=cv2.warpAffine(a,cv2.getRotationMatrix2D((540,960),24,1.5),(W,H),borderMode=cv2.BORDER_REFLECT)
    m=np.clip((a-a.min())/(a.max()-a.min())*34+n*9,0,60).astype('u1'); o=np.zeros((H,W,4),'u1'); o[...]=m[...,None]; return C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_ARGB32,W,H)
def _gr():
    n=_r.normal(size=(H,W)).astype('f4'); n=cv2.GaussianBlur(n,(0,0),1.5); n/=n.std(); b=cv2.GaussianBlur(_r.normal(size=(H,W)).astype('f4'),(0,0),7); b/=b.std(); a=np.clip(.90+.24*n+.07*b,.30,1); m=(a*255).astype('u1'); st=C.ImageSurface.format_stride_for_width(C.FORMAT_A8,W); o=np.zeros((H,st),'u1'); o[:,:W]=m; return C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_A8,W,H)
BD,GRN_=_bd(),_gr()
class chalk:
    def __init__(s,c,col=GREEN): s.c=c; s.col=col
    def __enter__(s): full(s.c,s.col); s.c.set_source_surface(BD); s.c.paint(); s.c.push_group()
    def __exit__(s,*a): s.c.pop_group_to_source(); s.c.mask_surface(GRN_)
def wob(p,k=0,a=2.2):
    q=random.Random(int(Tt*7)*977+k); return [(x+q.uniform(-a,a),y+q.uniform(-a,a)) for x,y in p]
def spl(c,p,closed=True):
    n=len(p); c.new_path(); c.move_to(*p[0]); g=(lambda i:p[i%n]) if closed else (lambda i:p[cl(i,0,n-1)])
    for i in range(n if closed else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if closed: c.close_path()
def ink(c,col=WH,lw=11,al=1): c.set_source_rgba(*col,al); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def wipe(c): c.save(); c.set_operator(C.OPERATOR_DEST_OUT); c.set_source_rgba(0,0,0,1); c.fill_preserve(); c.restore()
def body(c,col=WH,lw=11,tint=None,ta=.22,hatch=24):
    """close the current path as a chalk shape: hides what is behind it, soft fill, side-of-the-chalk hatching, outline"""
    p=c.copy_path(); wipe(c); tint=tint or col; c.set_source_rgba(*tint,ta); c.fill_preserve()
    if hatch:
        x0,y0,x1,y1=c.path_extents(); c.save(); c.clip(); c.new_path(); s=x0-(y1-y0)
        while s<x1: c.move_to(s,y1); c.line_to(s+(y1-y0)*.8,y0); s+=hatch
        c.set_source_rgba(*tint,ta*1.15); c.set_line_width(hatch*.42); c.stroke(); c.restore()
    c.new_path(); c.append_path(p); ink(c,col,lw)
def shp(c,p,col=WH,lw=11,tint=None,ta=.22,hatch=24,k=0): spl(c,wob(p,k)); body(c,col,lw,tint,ta,hatch)
def crv(c,p,col=WH,lw=11,k=0,al=1): spl(c,wob(p,k),False); ink(c,col,lw,al)
def cir(c,x,y,r,col=WH,lw=11,tint=None,ta=.22,hatch=24,k=0): shp(c,[(x+r*math.cos(i*math.pi/4),y+r*math.sin(i*math.pi/4)) for i in range(8)],col,lw,tint,ta,hatch,k)
def dot(c,x,y,r,col=WH): c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgb(*col); c.fill()
def wr(c,s,x,y,z,col=WH,al=.5,k=1,r=0,maxw=None):
    if k>0:
        with at(c,x,y,k,r): text(c,s,0,0,z,col,al=al,maxw=maxw)
def reveal(c,s,x,y,z,col,p):
    a=tw(c,s,z); c.save(); c.rectangle(x-a/2-20,y-z*1.2,(a+40)*cl(p),z*1.7); c.clip(); text(c,s,x,y,z,col); c.restore()
# ---- Hans
def leg(c,p,col=WH,k=0):
    p=wob(p,k,1.5); spl(c,p,False); ink(c,col,66); spl(c,p,False); c.save(); c.set_operator(C.OPERATOR_DEST_OUT); c.set_line_width(46); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke(); c.restore(); spl(c,p,False); ink(c,OR,46,.26)
    x,y=p[-1]; c.new_path(); c.move_to(x-32,y); c.line_to(x+30,y); c.line_to(x+44,y+46); c.line_to(x-42,y+46); c.close_path(); body(c,col,10,WH,.75,0)
def horse(c,x,y,k,t,lift=0,look=0,flip=1):
    with at(c,x,y,k):
        c.scale(flip,1); sw=10*math.sin(t*3)
        crv(c,[(-262,-80),(-330,-60),(-352+sw,40),(-330+sw*2,150),(-365+sw*2,215)],YE,16,1); crv(c,[(-262,-80),(-310,-40),(-318+sw,60),(-300+sw*2,190)],YE,16,2); crv(c,[(-262,-85),(-350,-70),(-388+sw,40),(-380+sw*2,150)],YE,16,3)
        leg(c,[(-170,0),(-160,130),(-165,265)],WH,4); leg(c,[(95,20),(100,140),(95,265)],WH,5)
        leg(c,[(-232,-20),(-262,120),(-236,275)],WH,6)
        leg(c,[(170,0),(172+100*lift,135-45*lift),(172+38*lift,275-85*lift)],WH,7)
        h=look
        B_=[(-262,-85),(-200,-132),(-80,-112),(30,-125),(95,-200),(140,-300),(195,-378+h),(250,-372+h),(296,-300+h),(345,-225+h),(350,-180+h),(312,-160+h),(262,-196+h),(228,-205+h),(212,-120),(214,-30),(170,45),(60,72),(-90,66),(-205,45),(-275,0)]
        for s,q in((0,8),(34,9)): shp(c,[(188+s,-360+h),(186+s*1.1,-440+h),(224+s,-372+h)],WH,10,OR,.3,0,q)
        shp(c,B_,WH,12,OR,.26,26,10)
        for i in range(8): f=i/7; crv(c,[(212-190*f**.8,-398+262*f+h*(1-f)),(170-190*f**.8,-372+262*f+h*(1-f)+4*math.sin(t*4+i)),(148-178*f**.8,-318+262*f+h*(1-f))],YE,15,20+i)
        crv(c,[(214,-400+h),(250,-372+h),(256,-335+h)],YE,15,30)
        dot(c,252,-302+h,24,WH); dot(c,259,-300+h,13,(.05,.10,.10)); 
        if t%2.7<.1: crv(c,[(230,-302+h),(276,-302+h)],WH,12,31)
        dot(c,328,-208+h,7); crv(c,[(300,-172+h),(318,-186+h),(338,-186+h)],WH,8,32)
def face(c,x,y,k,t,look=0):
    """Hans from the front"""
    with at(c,x,y,k):
        for s in(-1,1): shp(c,[(s*85,-255),(s*165,-430),(s*205,-300),(s*160,-190)],WH,12,OR,.3,0,40+s)
        shp(c,[(-165,-190),(-90,-285),(90,-285),(165,-190),(168,-60),(130,80),(135,200),(95,290),(0,315),(-95,290),(-135,200),(-130,80),(-168,-60)],WH,13,OR,.26,28,43)
        shp(c,[(0,-200),(42,-110),(30,60),(0,130),(-30,60),(-42,-110)],WH,6,WH,.5,0,44)
        for i in range(7): crv(c,[(-60+20*i,-300),(-70+24*i+5*math.sin(t*3+i),-215),(-50+17*i,-150-14*abs(3-i))],YE,18,45+i)
        for s in(-1,1):
            e=.12 if t%2.3<.11 else 1
            with at(c,s*112,-85,1,0,e): dot(c,0,0,50); dot(c,look*14,4,30,(.05,.10,.10)); dot(c,look*14-10,-8,9)
            crv(c,[(s*60,-150),(s*112,-165),(s*160,-138)],WH,11,55+s); shp(c,[(s*48,205),(s*72,190),(s*84,215),(s*62,232)],WH,8,WH,.4,0,58+s)
        crv(c,[(-70,268),(0,284),(70,268)],WH,9,60)
# ---- people
HATS=('bowl','top','none','cap','bun','bald')
def man(c,x,y,k,t,i=0,dy=0,col=BL,hat=None,mood=0,spec=None,look=0,sh=1):
    hat=hat or HATS[i%6]; spec=(i%3==1) if spec is None else spec
    with at(c,x,y,k):
        if sh: shp(c,[(-190,330),(-175,190),(-90,125),(0,115),(90,125),(175,190),(190,330)],WH,11,col,.34,24,70+i); crv(c,[(-55,125),(0,185),(55,125)],WH,9,71+i)
        c.translate(0,dy)
        if hat=='bun': cir(c,0,-150,48,WH,10,col,.4,14,72+i)
        shp(c,[(-100,-20),(-85,-100),(0,-128),(85,-100),(100,-20),(80,62),(0,104),(-80,62)],WH,12,WH,.14,0,73+i)
        if hat=='bowl': shp(c,[(-92,-78),(-80,-160),(0,-196),(80,-160),(92,-78)],WH,11,col,.45,18,74+i); crv(c,[(-135,-72),(0,-88),(135,-72)],WH,16,75+i)
        elif hat=='top': c.new_path(); c.move_to(-78,-84); c.line_to(-88,-250); c.line_to(88,-250); c.line_to(78,-84); c.close_path(); body(c,WH,11,col,.45,18); crv(c,[(-130,-78),(0,-90),(130,-78)],WH,16,76+i)
        elif hat=='cap': shp(c,[(-100,-70),(-60,-148),(60,-148),(100,-70)],WH,11,col,.45,18,77+i); crv(c,[(20,-74),(80,-72),(140,-58)],WH,15,78+i)
        elif hat in('none','bun'): 
            for j in range(7): crv(c,[(-88+27*j,-62-10*(j%2)),(-80+26*j,-118+3*abs(j-3)**2)],WH,15,79+i+j)
        for s in(-1,1):
            dot(c,s*38+look*9,-20,11 if (t+i*.41)%2.9>.1 else 3)
            if spec: cir(c,s*40,-20,31,YE,7,YE,.1,0,86+s+i)
        if spec: crv(c,[(-10,-22),(10,-22)],YE,7,89+i)
        if i%6 in(0,3) or hat=='top': shp(c,[(0,24),(38,20),(74,42),(30,48),(0,40),(-30,48),(-74,42),(-38,20)],WH,8,WH,.55,0,90+i)
        elif mood==2: cir(c,0,55,17,WH,8,WH,.0,0,91+i)
        elif mood==1: crv(c,[(-34,44),(0,64),(34,44)],WH,9,92+i)
        else: crv(c,[(-26,54),(26,54)],WH,9,92+i)
def arrow(c,x,y,l,k,col=YE,lw=15):
    if k>0: y2=y-l*k; crv(c,[(x,y),(x,y2)],col,lw,95); crv(c,[(x-32,y2+36),(x,y2),(x+32,y2+36)],col,lw,96)
def ground(c,y,col=WH):
    crv(c,[(-60,y),(300,y+5),(700,y-4),(1140,y+3)],col,9,99)
    for i in range(12): crv(c,[(20+i*95,y+18),(-10+i*95,y+46)],col,6,100+i,.6)
SUMS=[('7 x 8',190,300,96,YE),('12 - 5',800,235,92,BL),('½ + ¼',210,560,88,PK),('49',565,250,110,GR),('9 + 6',500,480,90,WH)]
def tapf(t):
    """hoof height: up, then down exactly on every tap"""
    for a in TAP:
        if a-.17<t<=a: return math.sin(cl((a-t)/.17)*math.pi*.75+.0)
    return 0
def clk(f,col=GREEN):
    def g(c,t,u,d):
        global Tt; Tt=t
        with chalk(c,col): f(c,t,u,d)
    g.__name__=f.__name__; return g
def s_hook(c,t,u,d):
    for i,(s,x,y,z,co) in enumerate(SUMS): wr(c,s,x,y+(0 if s=='49' else 8*math.sin(t*2+i)),z,co,r=0 if s=='49' else .08*(-1)**i)
    crv(c,[(462,215),(482,205),(500,256)],GR,10,1); crv(c,[(500,256),(518,155)],GR,10,2); crv(c,[(518,155),(632,152)],GR,10,3)
    ground(c,1190); horse(c,500,870,1.12,t,.5+.5*math.sin(t*9),6*math.sin(t*4))
def s_ask(c,t,u,d):
    reveal(c,'2 + 3 = ?',540,420,220,YE,(t-w(1,'two')+.15)/.75); ground(c,1190); horse(c,490,905,.98,t,.75*ease((t-w(1,"he'd"))/.4),0)
def s_tap(c,t,u,d):
    n=sum(t>=a for a in TAP); lf=tapf(t); ground(c,1130)
    with at(c,330,1080,1):
        for k_ in(0,): 
            p=wob([(-30,-700),(30-10*lf,-420-60*lf),(20+60*lf,-190-120*lf),(0+50*lf,-70-130*lf)],1); spl(c,p,False); ink(c,WH,190); spl(c,p,False); c.save(); c.set_operator(C.OPERATOR_DEST_OUT); c.set_line_width(164); c.stroke(); c.restore(); spl(c,p,False); ink(c,OR,164,.28)
            x,y=p[-1]; c.new_path(); c.move_to(x-92,y); c.line_to(x+88,y); c.line_to(x+128,y+118); c.line_to(x-118,y+118); c.close_path(); body(c,WH,14,WH,.6,0)
            for i in range(6): crv(c,[(x-85+34*i,y-25),(x-92+36*i,y+34)],YE,14,5+i)
    if n:
        u2=t-TAP[n-1]
        for i in range(7):
            a=math.pi+math.pi*i/6; r1=150+260*u2; al=1-cl(u2/.28)
            if al>0: c.new_path(); c.move_to(330+r1*math.cos(a),1130+r1*.5*math.sin(a)); c.line_to(330+(r1+70)*math.cos(a),1130+(r1+70)*.5*math.sin(a)); ink(c,YE,14,al)
        wr(c,str(n),760,720,560,YE if n<5 else GR,k=.8+.2*back(u2/.15))
        for i in range(min(n,4)): crv(c,[(600+i*85,850),(592+i*85,1030)],WH,20,60+i)
        if n==5: crv(c,[(560,1010),(900,870)],WH,20,66)
def s_berlin(c,t,u,d):
    wr(c,'BERLIN',540,330,190,WH); reveal(c,'1904',540,560,250,YE,(t-w(2,'nineteen')+.1)/.7); ground(c,1190)
    for i in range(6): x=170+i*148; c.new_path(); c.rectangle(x-26,860,52,320); body(c,WH,10,BL,.25,16)
    c.new_path(); c.rectangle(110,780,860,82); body(c,WH,11,BL,.35,22); c.new_path(); c.rectangle(270,690,540,90); body(c,WH,11,BL,.25,22)
    for i in range(3): x=470+i*70; crv(c,[(x-30,685),(x-22,650),(x+16,648),(x+30,625)],YE,11,30+i); crv(c,[(x+18,650),(x+22,686)],YE,10,34+i)
def s_exp(c,t,u,d):
    wr(c,'13 EXPERTS',540,300,150,YE); P_=[(i,j) for j,n in enumerate((4,5,4)) for i in range(n)]
    for q,(i,j) in enumerate(P_):
        n=(4,5,4)[j]; k=pop(t,w(2,'thirteen')+q*.055-.05,.2)
        if k>0: man(c,540+(i-(n-1)/2)*215,540+j*235,.66*k,t,q,8*math.sin(t*5+q),[BL,PK,GR,OR][q%4],look=math.sin(t*2+q))
def s_none(c,t,u,d):
    ground(c,1190); horse(c,480,900,1.0,t,0,0); x=540+190*math.cos(u*3.2+2); y=660+110*math.sin(u*3.2+2); crv(c,[(x+150,y+150),(x+300,y+330)],YE,44,3); crv(c,[(x+205*math.cos(i*math.pi/6),y+205*math.sin(i*math.pi/6)) for i in range(13)],YE,22,4); c.new_path(); c.arc(x,y,195,0,7); c.set_source_rgba(*BL,.14); c.fill(); crv(c,[(x-140,y-40),(x-105,y-105),(x-40,y-140)],WH,14,5)
    k=pop(t,w(2,'nothing')-.05); 
    if k>0: wr(c,'NO TRICK',540,345,200,PK,k=k,r=-.05)
def s_card(c,t,u,d):
    a=ease((t-w(3,'without')+.05)/.35); ground(c,1190); horse(c,300,935,.72,t,0,0)
    man(c,800,860,1.05,t,1,0,PK,hat='bald',spec=1,look=-1+2*a); 
    if a>0:
        for s in(-1,1): crv(c,[(800+s*18,842),(800+s*42,850),(800+s*68,842)],WH,13,8)
        c.new_path(); c.rectangle(708,800,184,62); body(c,WH,9,WH,.8,0); k=pop(t,w(3,'looking')); wr(c,"CAN'T",865,520,110,YE,k=k); wr(c,'SEE IT',865,625,110,YE,k=k)
    crv(c,[(690,1010),(610,900),(585,640)],WH,34,9)
    with at(c,560,470,1,-.07+.02*math.sin(t*4)): c.new_path(); c.rectangle(-130,-190,260,340); body(c,WH,13,WH,.10,0); wr(c,'7',0,88,300,YE)
def s_drop(c,t,u,d):
    a=w(3,'to')-.1; 
    if t<a: 
        wr(c,'CORRECT ANSWERS',540,330,92,WH); wr(c,'98%',540,800,440,GR,k=.9+.1*back(u/.3)); 
        for i in range(10): c.new_path(); c.rectangle(120+i*86,930,66,130); body(c,WH,8,GR,.55 if u*14>i else .05,0)
    else:
        q=ease((t-a)/.3); wr(c,'CORRECT ANSWERS',540,330,92,WH); wr(c,'98%',540,800,440,GR)
        c.save(); c.set_operator(C.OPERATOR_DEST_OUT); c.set_source_rgba(0,0,0,.93); c.rectangle(0,440,1080*q,680); c.fill(); c.restore()
        for i in range(10): c.new_path(); c.rectangle(120+i*86,930,66,130); ink(c,WH,8); 
        c.new_path(); c.rectangle(120,930,53,130); c.set_source_rgba(*PK,.75); c.fill()
        k=pop(t,w(3,'eight')-.06)
        if k>0: wr(c,'8%',540,820,520,PK,k=k)
        if q<1: 
            with at(c,1080*q,720,1,.25+.2*math.sin(t*40)): rr(c,-70,-190,140,380,20); body(c,WH,12,YE,.7,20)
def s_count(c,t,u,d):
    face(c,540,860,1.05,t,math.sin(t*2)*.6); reveal(c,'1 2 3 4 5',540,380,170,YE,2); k=ease((t-w(4,"wasn't"))/.4)
    if k>0: crv(c,[(110,365),(110+430*k,335),(110+860*k,320)],PK,34,3)
def s_eye(c,t,u,d):
    k=1+.12*ease(u/d); c.translate(540,730); c.scale(k,k); c.translate(-540,-730)
    shp(c,[(95,760),(270,500),(560,410),(840,530),(985,780),(820,970),(540,1040),(260,970)],WH,20,WH,.10,0,1)
    for i in range(6): crv(c,[(230+i*125,470-60*math.sin((i+.5)/6*math.pi)),(200+i*135,350-90*math.sin((i+.5)/6*math.pi))],YE,22,3+i)
    cir(c,540,730,280,WH,14,OR,.42,20,12); dot(c,540,730,215,(.03,.07,.08)); man(c,540,740,.92,t,2,-14*(math.sin(t*5)>0),BL,mood=1,sh=1); dot(c,690,600,34)
def s_up(c,t,u,d):
    k=ease((t-w(5,'moves')+.05)/.16); n=5 if t>w(5,'tap')-.1 else 4 if u>.12 else 3
    wr(c,str(n),850,480,330,GR if n==5 else YE); wr(c,'TAP',850,600,90,WH); man(c,420,850,1.3,t,0,-62*k,BL,hat='bowl'); arrow(c,800,960,250,k,YE,20); 
    c.set_dash([24,20]); crv(c,[(190,990),(650,990)],PK,9,5,k); c.set_dash([])
def s_mm(c,t,u,d):
    x0,sx=150,240; wr(c,'1 mm',540,470,270,YE,k=pop(t,w(5,'one')-.05)); c.new_path(); c.rectangle(-60,800,1200,330); body(c,WH,14,YE,.20,30)
    for i in range(0,41): h=150 if i%10==0 else 110 if i%5==0 else 70; x=x0+i*sx/10; c.new_path(); c.move_to(x,800); c.line_to(x,800+h) if i%10==0 else None; ink(c,WH,13)
    for i in range(4): wr(c,str(i),x0+i*sx,1060,96,WH)
    k=pop(t,w(5,'one')); 
    if k>0: crv(c,[(x0+sx,700),(x0+2*sx,700)],PK,24,7); crv(c,[(x0+sx,640),(x0+sx,770)],PK,18,8); crv(c,[(x0+2*sx,640),(x0+2*sx,770)],PK,18,9)
def s_who(c,t,u,d):
    man(c,540,770,1.5,t,2,-6*(math.sin(t*9)>0),GR,mood=2); wr(c,'?',170,560,260,PK,r=-.2); wr(c,'?',910,520,300,YE,r=.2+.05*math.sin(t*5)); 
def s_play(c,t,u,d):
    k=ease((t-w(6,'played'))/.35); ph=(t*3.1)%1; hd=abs(math.sin(t*9.7))
    man(c,470,700,1.45,t,1,0,PK,hat='bald',spec=1,mood=1)
    if k>0:
        with at(c,470,540-420*(1-k),1.45): 
            for s in(-1,1): shp(c,[(s*28,-6),(s*62,-135),(s*98,-10)],WH,10,OR,.55,14,2+s)
            crv(c,[(-105,0),(0,-26),(105,0)],YE,18,5)
            for i in range(5): crv(c,[(-26+13*i,-20),(-22+11*i,28)],YE,14,6+i)
    c.new_path(); c.rectangle(-60,1090,1200,300); wipe(c); c.new_path(); c.rectangle(-60,1090,1200,80); body(c,WH,12,OR,.35,30)
    crv(c,[(715,1010),(800,930),(880,985-40*hd)],WH,62,11); crv(c,[(880,985-40*hd),(925,1068-60*hd)],WH,30,12)
    if hd<.35: [crv(c,[(965,1050-20*i),(1010,1035-40*i)],YE,12,14+i) for i in range(3)]
    wr(c,'tap tap',850,800,96,YE,r=-.1)
def s_25(c,t,u,d):
    a=w(6,'all')-.05; 
    for q in range(25):
        i,j=q%5,q//5; no=q in(8,16); k=pop(u,q*.022,.18); up=0 if no else ease((t-a-.25-.012*q)/.12)
        if k>0: man(c,540+(i-2)*192,300+j*192,.52*k,t,q*5%6 if q*5%6!=1 else 2,-46*up,PK if no and t>a else (GR if t>a+.25 else BL),sh=1)
        if up>0: arrow(c,540+(i-2)*192+82,320+j*192,70,up,YE,11)
def s_pick(c,t,u,d):
    face(c,540,1010,.72,t,math.sin(t*3)); 
    for i in range(9):
        a=math.pi*(1.02+.96*i/8); r=470; k=pop(u,.04*i,.2)
        if k>0: wr(c,str(i+1),540+r*.92*math.cos(a),1000+r*1.45*math.sin(a)+10*math.sin(t*4+i),170,[YE,BL,PK,GR,OR][i%5],k=k)
def s_watch(c,t,u,d):
    z=1.1+.35*ease(u/max(d-.1,.1)); face(c,540,820,z,t+.6,0)
F.S=[(0,s_hook,GREEN),(L(1),s_ask,GREEN),(4.98,s_tap,GREEN),(L(2),s_berlin,SLATE),(w(2,'thirteen')-.05,s_exp,SLATE),(w(2,'they')-.05,s_none,SLATE),(L(3),s_card,PLUM),(w(3,'hans')-.1,s_drop,PLUM),(L(4),s_count,GREEN),(w(4,'he',1)-.05,s_eye,GREEN),(L(5),s_up,SLATE),(w(5,'about')-.05,s_mm,SLATE),(w(5,'you',1)-.05,s_who,SLATE),(L(6),s_play,PLUM),(w(6,'twenty')-.05,s_25,PLUM),(L(7),s_pick,GREEN),(w(7,"he's")-.05,s_watch,GREEN)]
F.S=[(a,clk(f,col)) for a,f,col in F.S]
MUS=dict(style='waltz',bpm=168,prog=[(43,[59,62,67]),(38,[57,60,66]),(43,[59,62,67]),(36,[60,64,67]),(40,[59,64,67]),(45,[57,60,64]),(38,[60,62,66]),(43,[59,62,67])],
 tune=[79,None,83,81,None,78,79,83,86,88,None,None,83,None,79,81,79,76,78,81,84,83,79,None],hush=(4.95,TAP[-1]+.35),inst='tuba')
SFX=[(a,'hoof') for a in TAP]+[(w(2,'nothing'),'thud'),(w(3,'to')-.05,'whoosh'),(w(3,'eight'),'thud'),(w(5,'up'),'pop'),(w(5,'one'),'ding'),(w(6,'played')+.3,'pop'),(w(6,'all')+.25,'tick8'),(w(7,'pick'),'pop')]+[(w(6,'the')+.35*i,'hoof') for i in range(4)]
if __name__=='__main__': run(F)
