# Two-ink poster print: navy and coral on cream paper, halftone shading. Coral is only used for what somebody imagines.
from kit import *
import kit
def _font(c,s): c.select_font_face('Dela Gothic One'); c.set_font_size(s)
kit.font=_font
F=Film('scar'); w,L=F.w,F.L
PAP=(.96,.92,.83); NV=(.10,.13,.36); BL=(.36,.50,.86); PB=(.70,.80,.94); SK=(1,.965,.89); CO=(1,.30,.33); DN=(.06,.08,.24)
F.cap=dict(F.cap,size=90,hi=(1,.45,.45),lo=(1,.97,.90),out=DN,ow=30); F.zoom=.035; F.punch=.04; F.crf=22
pi=math.pi
# ---- print texture
_r=np.random.default_rng(11)
def _a8(m):
    h,wd=m.shape; st=C.ImageSurface.format_stride_for_width(C.FORMAT_A8,wd); o=np.zeros((h,st),'u1'); o[:,:wd]=(np.clip(m,0,1)*255); return C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_A8,wd,h)
def _half(den,p=19,a=.5):
    """dots that grow with den(x,y), both 0..1"""
    y,x=np.mgrid[0:1000,0:1000].astype('f4'); u=(x*math.cos(a)+y*math.sin(a))/p; v=(-x*math.sin(a)+y*math.cos(a))/p; d=np.hypot(u-np.round(u),v-np.round(v))*p; return _a8(np.clip(np.clip(den(x/1000,y/1000),0,1)**.6*p*.62-d+.5,0,1))
HT=dict(r=_half(lambda x,y:(x-.45)*1.5),b=_half(lambda x,y:(y-.35)*1.3),t=_half(lambda x,y:(.6-y)*1.3),o=_half(lambda x,y:(np.hypot(x-.5,y-.5)-.22)*1.6),f=_half(lambda x,y:x*0+.22))
import cv2
_n=cv2.GaussianBlur(_r.normal(size=(H,W)).astype('f4'),(0,0),1.1); _n/=_n.std(); GRAIN=_a8(np.clip((_n-1.55)*.9,0,.55))
def tone(c,k,x,y,a,b,col,al=1):
    """fill the current path's inside with halftone k stretched over the box (dots stay round if a==b)"""
    c.save(); c.clip(); q=C.SurfacePattern(HT[k]); q.set_matrix(C.Matrix(1000/a,0,0,1000/b,-x*1000/a,-y*1000/b)); c.set_source_rgba(*col,al); c.mask(q); c.restore()
def paper(c,col,k=None,col2=None,al=1):
    full(c,col)
    if k: c.rectangle(-60,-60,1200,2050); tone(c,k,-420,-20,1960,1960,col2,al)
def spl(c,p,closed=True):
    n=len(p); c.new_path(); c.move_to(*p[0]); g=(lambda i:p[i%n]) if closed else (lambda i:p[int(cl(i,0,n-1))])
    for i in range(n if closed else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if closed: c.close_path()
def fill(c,col,al=1): c.set_source_rgba(*col,al); c.fill()
def blob(c,p,col,k=None,col2=None,box=None):
    spl(c,p); c.set_source_rgb(*col); c.fill_preserve()
    if k: x0,y0,x1,y1=c.path_extents(); s=max(x1-x0,y1-y0); tone(c,k,x0,y0,s,s,col2)
    c.new_path()
def cur(c,p,lw,col=NV,al=1): spl(c,p,False); c.set_source_rgba(*col,al); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def dot(c,x,y,r,col): c.new_path(); c.arc(x,y,r,0,7); fill(c,col)
def box(c,x,y,a,b,r,col,k=None,col2=None): 
    rr(c,x,y,a,b,r); c.set_source_rgb(*col); c.fill_preserve()
    if k: s=max(a,b); tone(c,k,x,y,s,s,col2)
    c.new_path()
SC=[(-172,38),(-150,78),(-128,100),(-112,140),(-80,168)]
def scar(c,p=1,al=1,crack=0):
    """p: how much of it is painted"""
    if p<=0 or al<=0: return
    c.save(); c.rectangle(-230,0,400,20+180*p); c.clip(); c.push_group(); cur(c,SC,24,CO)
    for (x,y),a in zip([(-158,66),(-134,94),(-117,126),(-94,157)],(.5,.55,.35,.6)): cur(c,[(x-30*math.cos(a-.9),y-30*math.sin(a-.9)),(x+30*math.cos(a-.9),y+30*math.sin(a-.9))],11,CO)
    if crack: 
        for x,y in((-150,78),(-122,112),(-104,148)): cur(c,[(x-9,y-6),(x+1,y+1),(x-3,y+8),(x+9,y+13)],6*crack,SK)
    c.pop_group_to_source(); c.paint_with_alpha(cl(al)); c.restore()
def eye(c,x,y,k,look=(0,0),op=1,col=SK,iris=BL,lash=1,rot=0,lid=NV):
    with at(c,x,y,k,rot):
        q=[(-100,8),(-50,-42*op),(10,-56*op),(70,-34*op),(104,4),(50,40*op),(-10,48*op),(-60,34*op)]
        if op>.12:
            spl(c,q); c.set_source_rgb(*col); c.fill_preserve(); c.save(); c.clip(); X,Y=look[0]*40,look[1]*22-4; dot(c,X,Y,46,iris); dot(c,X,Y,25,DN); dot(c,X-14,Y-15,9,col); c.restore()
        cur(c,[(-104,10),(-50,-44*op+(1-op)*22),(10,-58*op+(1-op)*30),(72,-36*op+(1-op)*22),(112,2)],17,lid)
        if lash: [cur(c,[(a,-b*op+(1-op)*26),(a+d,-b*op+(1-op)*60-26*op)],10,lid) for a,b,d in((-52,46,-16),(8,60,2),(66,42,18))]
HAIR=dict(bob=0,bun=1,crop=2,long=3)
def woman(c,x,y,k,t,hair='bob',sc=0,look=(0,0),mood=0,flip=1,al=1,crack=0,brow=0,neck=1,top=BL,lid=1,i=0):
    """front view. mood -1 worried, 0 calm, 1 smile"""
    with at(c,x,y,k):
        c.scale(flip,1); hc=NV; h=HAIR[hair]
        if h==0: blob(c,[(-262,-60),(-240,-250),(-110,-352),(60,-356),(215,-270),(266,-80),(272,120),(236,236),(120,250),(-120,250),(-232,236),(-268,120)],hc,'o',BL)
        if h==1: dot(c,20,-395,112,hc); blob(c,[(-240,-60),(-225,-240),(-110,-335),(60,-340),(205,-260),(244,-80),(225,60),(-220,60)],hc,'t',BL)
        if h==3: blob(c,[(-268,-60),(-245,-250),(-110,-350),(60,-354),(220,-270),(272,-80),(300,180),(290,470),(150,500),(-150,500),(-290,470),(-300,180)],hc,'b',BL)
        if h==2: blob(c,[(-248,-40),(-262,-200),(-170,-330),(-30,-372),(130,-350),(246,-230),(250,-40)],hc,'t',BL)
        if neck: 
            blob(c,[(-385,2500),(-383,1500),(-379,950),(-372,640),(-325,440),(-180,372),(0,355),(180,372),(325,440),(372,640),(379,950),(383,1500),(385,2500)],top,'b',NV)
            c.new_path(); c.move_to(-88,200); c.line_to(-96,372); c.curve_to(-60,440,60,440,96,372); c.line_to(88,200); c.close_path(); c.set_source_rgb(*SK); c.fill_preserve(); tone(c,'t',-120,200,260,260,BL)
        blob(c,[(-212,-60),(-190,-215),(-70,-290),(70,-290),(190,-215),(212,-60),(200,90),(130,222),(0,282),(-130,222),(-200,90)],SK,'r',PB)
        if h==0: blob(c,[(-224,-20),(-226,-200),(-90,-318),(90,-318),(226,-200),(224,-20),(196,-120),(120,-150),(0,-146),(-120,-150),(-196,-120)],hc)
        if h==1: blob(c,[(-222,-60),(-210,-230),(-80,-318),(90,-318),(214,-220),(222,-60),(180,-170),(60,-235),(-60,-190),(-170,-130)],hc)
        if h==3: blob(c,[(-226,-10),(-220,-220),(-80,-318),(90,-318),(222,-220),(226,-10),(170,-150),(20,-262),(-60,-190),(-180,-110)],hc)
        if h==2: blob(c,[(-224,-40),(-216,-220),(-80,-322),(90,-322),(216,-220),(224,-40),(190,-140),(90,-205),(-60,-215),(-180,-150)],hc)
        bl=1 if (t+i*.63)%2.9>.12 else .08
        for s in(-1,1): 
            with at(c,s*98,-28,1): c.scale(s,1); eye(c,0,0,.72,(look[0]*s,look[1]),bl*lid,(1,1,1))
            cur(c,[(s*38,-104-brow*16+(18 if mood>=0 else -14)*0),(s*100,-122-(8*mood)),(s*160,-100+(8 if mood>=0 else 14))] if mood>=0 else [(s*36,-124),(s*100,-116),(s*160,-90)],15)
        cur(c,[(12,-20),(26,60),(34,84),(6,98),(-14,92)],10); 
        if mood>0: blob(c,[(-66,152),(-20,146),(0,152),(20,146),(66,152),(36,190),(0,200),(-36,190)],NV); cur(c,[(-50,158),(0,166),(50,158)],9,SK)
        elif mood<0: blob(c,[(-44,176),(-16,156),(0,162),(16,156),(44,176),(18,184),(0,182),(-18,184)],NV)
        else: blob(c,[(-52,164),(-16,150),(0,157),(16,150),(52,164),(20,186),(0,190),(-20,186)],NV)
        if h in(1,2): [dot(c,s*214,70,20,PB) for s in(-1,1)]
        scar(c,sc,al,crack)
def side(c,x,y,k,t,flip=1,hair='bob',mouth=0,sc=0,top=BL,op=1):
    """profile, looks right"""
    with at(c,x,y,k):
        c.scale(flip,1); m=9*mouth
        if hair=='bob': blob(c,[(60,-262),(-60,-300),(-190,-230),(-240,-60),(-236,130),(-180,236),(-60,226),(20,60)],NV,'o',BL)
        else: dot(c,-215,-190,92,NV); blob(c,[(60,-262),(-60,-296),(-180,-220),(-214,-60),(-170,90),(-60,100),(20,40)],NV,'o',BL)
        blob(c,[(-340,900),(-330,640),(-300,440),(-180,360),(-30,372),(90,450),(130,640),(140,900)],top,'b',NV)
        c.new_path(); c.move_to(-96,60); c.curve_to(-100,200,-110,300,-150,385); c.curve_to(-90,430,0,430,40,392); c.curve_to(10,330,0,270,20,170); c.close_path(); c.set_source_rgb(*SK); c.fill_preserve(); tone(c,'t',-150,50,440,440,BL)
        blob(c,[(20,-262),(84,-214),(104,-120),(98,-76),(128,-24),(152,16),(120,38),(110,46),(130,66-m*.3),(112,82),(126,102+m),(104,122+m),(112,164+m),(70,206+m),(-10,190),(-110,110),(-150,-60),(-90,-220)],SK,'b',PB)
        if hair=='bob': blob(c,[(92,-176),(70,-262),(-60,-300),(-200,-200),(-226,60),(-150,160),(-70,120),(-50,-20),(0,-130)],NV)
        else: blob(c,[(92,-190),(60,-268),(-60,-300),(-190,-190),(-190,10),(-120,60),(-90,-40),(-20,-170)],NV)
        o=op if t%3.1>.12 else .1
        spl(c,[(28,-52),(58,-52-26*o),(90,-44-10*o),(84,-30),(56,-26)]); fill(c,(1,1,1)); dot(c,72,-46,15*max(o,.3),NV); cur(c,[(22,-54),(58,-54-28*o),(98,-46-12*o)],12); cur(c,[(30,-120),(66,-136),(100,-122)],13)
        cur(c,[(72,84),(100,78),(122,82)],9) if not m else blob(c,[(74,86),(104,76),(126,82),(118,100+m),(96,104+m)],NV)
        if sc: 
            with at(c,176,-30,.86): scar(c,1,sc)
def hand(c,x,y,k,r=0,sl=BL):
    """a closed hand coming from the lower right, holding something at its origin"""
    with at(c,x,y,k,r):
        c.new_path(); c.move_to(120,40); c.line_to(620,560); c.set_line_width(190); c.set_line_cap(C.LINE_CAP_BUTT); c.set_source_rgb(*sl); c.stroke(); c.new_path(); c.move_to(50,0); c.line_to(210,165); c.set_line_width(128); c.set_source_rgb(*SK); c.stroke()
        blob(c,[(-60,-60),(20,-95),(110,-60),(150,30),(110,115),(10,120),(-60,60)],SK,'b',PB)
        for i in range(4): cur(c,[(-10+i*5,-62+i*42),(-62+i*7,-50+i*42)],44,NV); cur(c,[(-10+i*5,-62+i*42),(-62+i*7,-50+i*42)],34,SK)
def mirror(c,x,y,k,f,r=0,back=PB):
    """hand mirror; f draws what is reflected, in mirror coordinates"""
    with at(c,x,y,k,r):
        box(c,-46,380,92,520,40,PAP,'r',BL); dot(c,10,12,440,DN); dot(c,0,0,436,PAP); c.new_path(); c.arc(0,0,436,0,7); tone(c,'r',-436,-436,872,872,BL); c.save(); c.arc(0,0,384,0,7); c.clip(); c.set_source_rgb(*back); c.paint(); f(c)
        for a,b in((-300,60),(-215,26)): c.new_path(); c.move_to(a,420); c.line_to(a+560,-420); c.set_line_width(b); c.set_source_rgba(1,1,1,.20); c.stroke()
        c.restore()
EY=[(180,300,.95,-.1),(520,215,.85,.05),(885,310,.95,.12),(132,600,.72,.05),(948,620,.72,-.05),(140,930,.76,.08),(940,950,.76,-.1),(230,1190,.86,-.1),(850,1200,.86,.1)]
def crowd(c,t,op,tx=470,ty=800,iris=BL):
    for i,(x,y,k,r) in enumerate(EY):
        a=math.atan2(ty-y,tx-x); o=cl(op(i))*(1 if (t+i*.77)%2.6>.1 else .1); eye(c,x,y,k*1.02,(math.cos(a)*1.1,math.sin(a)*1.3),o,PAP,iris,1,r,BL)
# ---- shots
def s_hook(c,t,u,d):
    paper(c,NV,'o',DN); a=w(0,"isn't"); q=cl((t-a)/.16); crowd(c,t,lambda i:1-cl((t-a-.04*i)/.12))
    woman(c,540,760,1.12,t,'bob',1,(-.7 if t<a else 0,.7 if t<a else 0),-1 if t<a else 0,al=1-q)
    if 0<q and t<a+.5:
        for i in range(9): b=i*.7; r=60+260*eo((t-a)/.5); cur(c,[(395+r*math.cos(b),878+r*math.sin(b)),(395+(r+46)*math.cos(b),878+(r+46)*math.sin(b))],13*(1-cl((t-a)/.5))+.1,CO)
def s_1980(c,t,u,d):
    paper(c,PAP,'t',PB); 
    with at(c,540,400,.9+.1*back(cl(u/.25))): text(c,'1980',0,0,280,NV,maxw=850)
    c.rectangle(-60,1080,1200,900); fill(c,NV); 
    for i in range(5): x=130+i*205; box(c,x-62,930,124,150,16,[BL,PB,SK,BL,PB][i],'r',NV); box(c,x-70,892,140,52,14,NV)
    for i in range(5):
        with at(c,472+i*34,740,1,-.24+.12*i): box(c,-9,-190,18,260,8,NV); blob(c,[(-15,-185),(-17,-225),(0,-268),(17,-225),(15,-185)],BL if i%2 else NV)
    box(c,440,770,200,310,24,PB,'r',BL)
def s_paint(c,t,u,d):
    paper(c,PB); p=ease((t-w(1,'painted'))/1.0); k=2.3; ox,oy=850,480; woman(c,ox,oy,k,t,'bob',p,(0,-.3),0,neck=0)
    j=min(int(p*4),3); f=p*4-j; bx,by=[SC[j][n]+(SC[j+1][n]-SC[j][n])*cl(f) for n in(0,1)]; bx,by=ox+bx*k,oy+by*k; by+=12*math.sin(t*22)*(p<1)
    if p>=1: g=ease((t-w(1,'painted')-1.0)/.3); bx+=330*g; by+=260*g
    with at(c,bx,by,1): cur(c,[(28,38),(230,262)],30,NV); blob(c,[(0,0),(40,16),(62,48),(48,66),(14,46)],CO); hand(c,205,230,.95)
def s_studs(c,t,u,d):
    paper(c,PAP,'b',PB)
    for i,(h,x,co) in enumerate((('bun',215,NV),('long',540,PB),('crop',865,BL))): woman(c,x,800+90*(i%2)-10*math.sin(t*5+i),.62*pop(u+.2,i*.07,.25),t,h,1,(0,0),0,top=co,i=i)
def s_mirror(c,t,u,d):
    paper(c,NV,'b',BL); f=lambda c:woman(c,0,50,1.12,t,'bob',1,(.6*math.sin(t*2.2),.5),-1,flip=-1); y=700+500*(1-eo(u/.35)); mirror(c,500,y,1,f,.04*math.sin(t*2)); hand(c,560,y+520,1.25,.1,PB)
def s_touch(c,t,u,d):
    paper(c,BL,'o',NV); k=back(cl((t-w(2,'one')+.25)/.3))
    with at(c,540,820,1+.02*math.sin(t*4)):
        box(c,-330,-60,660,430,60,SK,'r',PB); c.save(); c.translate(0,-60); c.scale(1,.26); dot(c,0,0,330,PB); dot(c,0,10,296,(1,1,1)); c.restore(); blob(c,[(-150,-70),(-90,-130),(0,-190+8*math.sin(t*5)),(40,-150),(130,-110),(170,-66),(0,-40)],(1,1,1),'r',PB); text(c,'CREAM',0,210,150,NV,maxw=560)
    y=560-60*math.sin(cl((t-w(2,'little'))/.6)*pi) if t>w(2,'little') else 560-160*(1-k)
    with at(c,600,y,1,-.1): hand(c,60,-20,1.0,-.95,NV)
def pad(c,x,y,k,col=(1,1,1),st=0):
    with at(c,x,y,k): 
        dot(c,8,12,142,NV); dot(c,0,0,138,col); c.new_path(); c.arc(0,0,138,0,7); tone(c,'r',-138,-138,276,276,PB)
        if st>0: 
            with at(c,122*1.0,-104,1): scar(c,1,st)
        hand(c,130,110,1.15)
def s_crack(c,t,u,d):
    paper(c,PB); k=2.3; woman(c,850,480,k,t,'bob',1,(0,-.3),0,neck=0,crack=cl((t-w(2,'crack'))/.15)); e=ease(u/d); pad(c,1000-90*e,1190-60*e,1.0)
def s_wipe(c,t,u,d):
    paper(c,PB); k=2.3; a=w(3,'took')-.05; p=ease((t-a)/.55); ox,oy=850,480; X=930-560*0-(930-560)*ease((t-a+.55)/.5); Y=1060-(1060-725)*ease((t-a+.55)/.5); 
    if t>a: X+=26*math.sin((t-a)*17)*(p<1); Y+=26*math.cos((t-a)*17)*(p<1)
    g=ease((t-a-.62)/.4); X+=300*g; Y+=250*g
    woman(c,ox,oy,k,t,'bob',1,(0,-.3),0,neck=0,al=1-cl((t-a)/.45)); pad(c,X,Y,1.12+.06*math.sin(p*pi),(1,1,1),cl((t-a-.3)/.3))
def s_trick(c,t,u,d):
    paper(c,CO,'o',NV); k=back(cl(u/.22)); 
    with at(c,540,620,k,-.05): text(c,'THE',0,-90,190,SK); text(c,'TRICK',0,150,260,SK,maxw=880)
    pad(c,560,1040+20*math.sin(t*6),.95)
def s_told(c,t,u,d):
    paper(c,PAP,'b',PB); woman(c,400,900,.86,t,'bob',0,(.7,-.8),-1); k=back(cl((t-w(3,'nobody')+.1)/.25))
    if k>0:
        for x,y,r in((610,640,22),(680,565,34)): dot(c,x,y,r*k,NV)
        with at(c,745,390,k*.93): 
            for q,(co,g) in enumerate(((NV,14),(SK,0))): [dot(c,a,b,r+g,co) for a,b,r in((-120,0,130),(0,-80,150),(120,0,135),(0,70,150))]
            woman(c,0,10,.40,t,'bob',1,(0,0),-1,neck=0)
def table(c,y,t): c.rectangle(-60,y,1200,900); c.set_source_rgb(*NV); c.fill(); 
def s_chat(c,t,u,d):
    paper(c,PAP,'t',BL); m=lambda a:max(0,math.sin(t*13+a))*(1 if (t*1.1+a/3)%2<1 else 0); side(c,262,730,.80,t,1,'bob',m(0)); side(c,818,730,.80,t,-1,'bun',m(3),top=PB); table(c,1090,t)
    for x in(420,660): box(c,x-52,1000,104,92,20,SK,'r',PB); cur(c,[(x-14,980),(x-4+8*math.sin(t*4+x),940),(x-12,905)],9,BL)
    a=w(4,'six')-.05; k=pop(t,a)
    if k>0:
        with at(c,540,330,k): text(c,'6 MIN',0,60,190,NV)
def s_normal(c,t,u,d):
    paper(c,BL,'b',NV); woman(c,540,760,1.32,t,'bob',0,(0,0),1 if t>w(4,'normal')-.1 else 0,top=PAP)
def s_tense(c,t,u,d):
    paper(c,PB,'o',BL); j=4*math.sin(t*46) if t>w(5,'tense')-.1 else 0; woman(c,540+j,890,1.0,t,'bun',0,(.0,.0),-1 if t>w(5,'seemed') else 0,top=PAP); a=w(5,'seemed')
    if t>a:
        for s in(-1,1):
            for i in range(3): r=eo((t-a-.08*i)/.25); x=540+s*300; y=620+i*130; cur(c,[(x,y),(x+s*36*r,y-34),(x+s*72*r,y+8),(x+s*(108*r+.1),y-26)],16,CO)
        k=pop(t,w(5,'tense')-.05); 
        with at(c,540,265,k if k>0 else .001): text(c,'TENSE',0,0,170,CO,NV,26)
def s_eyes(c,t,u,d):
    paper(c,NV,'o',DN); a=w(5,'where')-.1; q=(math.sin(t*2)*.3,0) if t<a else ((-1.0,.9) if (t-a)%.9<.5 else (1,-.4))
    for s in(-1,1): 
        with at(c,540+s*245,560,1): c.scale(s,1); eye(c,0,0,2.1,(q[0]*s,q[1]),1 if u>.1 else .1,PAP,BL,1,0,PB)
        cur(c,[(540+s*90,370),(540+s*250,310),(540+s*430,370)],34,PB)
    if t>a:
        g=eo((t-a)/.3); c.set_dash([10,36]); 
        for s in(-1,1): cur(c,[(540+s*245-70,610),(540+s*245-70+(540-(540+s*245-70))*g*.99,610+430*g)],16,CO)
        c.set_dash([]); 
        with at(c,540+126*1.25,1120-104*1.25-20,1.25*max(.01,g)): scar(c,1,g)
def s_calm(c,t,u,d):
    paper(c,PAP,'b',PB); woman(c,540,820,1.15,t,'bun',0,(0,0),0,brow=1,top=BL); k=pop(t,w(6,'nothing')-.05)
    if k>0:
        with at(c,215,330,k,-.15): text(c,'?',0,90,300,NV)
        with at(c,880,350,k,.15): text(c,'?',0,90,240,BL)
def s_glass(c,t,u,d):
    paper(c,PB); k=2.3; ox,oy=850,480; woman(c,ox,oy,k,t,'bob',0,(0,-.2),0,neck=0); X,Y=560+70*math.sin(u*3.2),720+60*math.cos(u*3.2)
    cur(c,[(X+190,Y+190),(X+430,Y+440)],74,NV); c.new_path(); c.arc(X,Y,262,0,7); c.set_source_rgb(*NV); c.fill(); c.save(); c.arc(X,Y,226,0,7); c.clip(); c.set_source_rgb(*SK); c.paint(); c.rectangle(X-226,Y-226,452,452); tone(c,'f',X-400,Y-400,1500,1500,PB); c.restore()
    c.new_path(); c.arc(X,Y,180,3.4,4.3); c.set_source_rgb(1,1,1); c.set_line_width(20); c.stroke()
def tv(c,x,y,k,t,g=0):
    with at(c,x,y,k):
        cur(c,[(-30,-330),(-210,-520)],16); cur(c,[(30,-330),(190,-540)],16); dot(c,-210,-520,18,NV); dot(c,190,-540,18,NV)
        box(c,-460,-340,920,700,56,NV,'r',BL); c.save(); rr(c,-410,-290,640,600,60); c.clip(); c.set_source_rgb(*PB); c.paint(); c.rectangle(-410,-290,640,600); tone(c,'b',-410,-290,640,640,BL)
        side(c,-270,-20,.62,t,1,'bob',max(0,math.sin(t*12))*(t*.9%2<1)); side(c,90,-20,.62,t,-1,'bun',max(0,math.sin(t*12+2))*(t*.9%2>1),top=PAP)
        for i in range(20): c.rectangle(-410,-290+i*30,640,5)
        fill(c,NV,.13); yb=-290+(t*260)%600; c.rectangle(-410,yb,640,34); fill(c,(1,1,1),.25); c.restore()
        for i in range(2): dot(c,345,-190+i*150,54,PB); cur(c,[(345,-190+i*150),(345+36*math.cos(1+i*2),-190+i*150+36*math.sin(1+i*2))],12)
        for i in range(5): box(c,290,90+i*40,112,16,8,PB)
        if g>0:   # what the viewers now see
            c.set_dash([8,26]); cur(c,[(38,-50),(38-190*g,-14+20*g)],13,CO); c.set_dash([]); c.new_path(); c.arc(42,-50,56,0,2*pi*g); c.set_source_rgb(*CO); c.set_line_width(14); c.stroke()
def heads(c,t,up=0):
    for i,(x,r,co) in enumerate(((180,120,NV),(540,132,DN),(900,122,NV))):
        y=1130-10*math.sin(t*3+i)-up*18; blob(c,[(x-r*1.6,2200),(x-r*1.6,1700),(x-r*1.55,y+330),(x-r*1.4,y+190),(x,y+120),(x+r*1.4,y+190),(x+r*1.55,y+330),(x+r*1.6,1700),(x+r*1.6,2200)],[BL,PAP,BL][i],'b',NV); blob(c,[(x-r,y),(x-r*.7,y-r),(x,y-r*1.25),(x+r*.7,y-r),(x+r,y),(x+r*.8,y+r),(x,y+r*1.2),(x-r*.8,y+r)],co,'o',BL)
        if i==1: dot(c,x+20,y-r*1.45,62,co)
def s_tapes(c,t,u,d): paper(c,PAP,'t',PB); tv(c,540,660,1.02,t); heads(c,t)
def s_told2(c,t,u,d):
    paper(c,CO,'b',NV); k=back(cl((t-w(7,"there's")+.25)/.25))
    with at(c,540,640,max(k,.01),-.03): rr(c,-420+14,-300+18,840,600,30); fill(c,DN); box(c,-420,-300,840,600,30,SK); text(c,"THERE'S",0,-120,130,NV); text(c,'A SCAR',0,60,170,CO,maxw=720); 
    with at(c,640,850,1): hand(c,60,80,1.15,0,NV)
def s_see(c,t,u,d): paper(c,PB,'o',BL); tv(c,540,660,1.02,t,eo((t-w(7,'eyes')+.35)/.4)); heads(c,t,ease((t-w(7,'eyes'))/.2))
def s_you(c,t,u,d):
    paper(c,NV,'o',DN); crowd(c,t,lambda i:cl((u-.05*i)/.15),540,740); a=w(8,'staring')-.1
    def f(c):
        c.arc(0,0,384,0,7); tone(c,'r',-384,-384,768,768,BL); 
        if t<a: text(c,'YOU',0,85,230,NV)
        else: woman(c,0,60,1.10,t,'bob',cl((t-a-.1)/.3),(.5,.6),-1,flip=1)
    mirror(c,540,760+300*(1-eo(u/.3)),.86,f,.03*math.sin(t*3))
F.S=[(0,s_hook),(L(1),s_1980),(w(1,'researchers')-.05,s_paint),(w(1,'on')-.05,s_studs),(w(1,'and')-.05,s_mirror),(L(2),s_touch),(w(2,'so')-.05,s_crack),(L(3),s_trick),(w(3,'the',1)-.05,s_wipe),(w(3,'and')-.05,s_told),(L(4),s_chat),(w(4,'with',1)-.05,s_normal),(L(5),s_tense),(w(5,'they',1)-.05,s_eyes),(L(6),s_calm),(w(6,'there')-.05,s_glass),(L(7),s_tapes),(w(7,'tell')-.05,s_told2),(w(7,'and')-.05,s_see),(L(8),s_you)]
def _over(c,t): c.set_source_rgba(*PAP,.75); c.mask_surface(GRAIN)
F.over=_over
_wk=[38,41,45,48,46,45,43,40,38,36,34,41,45,43,40,37, 38,41,45,50,43,46,50,53,45,49,52,55,45,43,40,37]
MUS=dict(style='noir',bpm=126,walk=_wk,cut=.13,vol=.68,hush=((w(0,"isn't")-.05,L(1)-.05),(L(6)-.1,w(6,'there')-.1)),inst='vibes',
 vibes={0:((0,74),(0,77)),2:((.667,81),),6:((0,79),(.667,77)),9:((0,74),(0,69)),13:((.667,73),),16:((0,77),(0,81)),19:((.667,84),),21:((0,82),),24:((0,79),(0,73)),27:((.667,76),),30:((0,73),)})
SFX=[(w(0,"isn't"),'thud'),(w(1,'nineteen'),'pop'),(w(1,'mirror')-.1,'ding'),(w(3,'trick')-.15,'thud'),(w(3,'took'),'whoosh'),(w(3,'nobody'),'pop'),(w(4,'six'),'pop'),(w(4,'normal'),'ding'),(w(5,'tense'),'boing'),(w(5,'where'),'pop'),(w(6,'nothing'),'pop'),(w(7,'tapes'),'tick8'),(w(7,"there's"),'thud'),(w(7,'eyes')-.2,'whoosh'),(w(8,'staring')-.1,'pop')]
if __name__=='__main__': run(F)
