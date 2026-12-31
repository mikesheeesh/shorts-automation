# Cut-paper diorama: layered card with soft shadows. The viewer adapts to a paper waterfall, then a frozen picture seems to move.
# The shots of the test never zoom, so the still picture really is still.
from kit import *
import kit, cv2
def _font(c,s): c.select_font_face('Lilita One'); c.set_font_size(s)
kit.font=_font
pi=math.pi
PINE=(.07,.20,.21); DEEP=(.05,.31,.35); SEA=(.12,.50,.54); AQ=(.42,.76,.76); FOAM=(.93,.98,.95); MOSS=(.42,.55,.25); FERN=(.24,.42,.24); SLT=(.40,.38,.47); SLL=(.56,.53,.60); SLD=(.27,.26,.35)
SAND=(.97,.87,.68); CARD=(.99,.95,.86); DOT=(1,.45,.08); COR=(.96,.42,.34); DUSK=(.98,.72,.50); ROSE=(.93,.60,.55); WOOD=(.55,.34,.22)
DX,DY=540,700
class Paper(Film):
    still=('s_test','s_rocks','s_back')
    def frame(s,t):
        i=max(j for j,(a,_) in enumerate(s.S) if a<=t+1e-6); q=s.S[i][1].__name__ in s.still
        s.zoom=0 if q else .035; s.punch=0 if q else .05; s.cap=dict(s.cap,y=930 if q else 1420,size=84 if q else 100); return super().frame(t)
F=Paper('falls'); w,L=F.w,F.L
F.cap=dict(F.cap,hi=(.88,.27,.02),lo=PINE,out=CARD,ow=1,plate=CARD); F.crf=23
# ---- paper
def spl(c,p,closed=True):
    n=len(p); c.new_path(); c.move_to(*p[0]); g=(lambda i:p[i%n]) if closed else (lambda i:p[int(cl(i,0,n-1))])
    for i in range(n if closed else n-1):
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if closed: c.close_path()
def poly(c,p):
    c.new_path(); [c.line_to(*q) for q in p]; c.close_path()
def cut(c,col,sh=16):
    """turn the current path into a piece of card lying above whatever is below"""
    p=c.copy_path(); c.new_path()
    for o,a in((.35,.13),(.7,.10),(1,.08),(1.35,.05)):
        c.save(); c.translate(sh*o*.35,sh*o); c.append_path(p); c.set_source_rgba(.02,.05,.10,a); c.fill(); c.restore()
    c.append_path(p); c.set_source_rgb(*col); c.fill_preserve(); c.save(); c.clip_preserve(); c.set_source_rgba(1,1,1,.30); c.set_line_width(5); c.stroke(); c.restore()
def circ(c,x,y,r,col,sh=12): c.new_path(); c.arc(x,y,r,0,7); cut(c,col,sh)
def dot(c,x,y,r,col): c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgb(*col); c.fill()
def strip(c,pts,lw,col,sh=10):
    """a paper ribbon"""
    for o,a in((.5,.12),(1,.10)):
        c.save(); c.translate(sh*o*.35,sh*o); spl(c,pts,False); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgba(.02,.05,.10,a); c.stroke(); c.restore()
    spl(c,pts,False); c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND); c.set_source_rgb(*col); c.stroke()
def arrow(c,x,y,k,up,col,sh=14):
    s=-1 if up else 1
    with at(c,x,y,k): poly(c,[(-34,-90*s),(34,-90*s),(34,5*s),(88,5*s),(0,105*s),(-88,5*s),(-34,5*s)]); cut(c,col,sh)
def letters(c,s,x,y,z,col,k=1,maxw=None):
    if k<=0: return
    with at(c,x,y,k):
        a=tw(c,s,z)
        if maxw and a>maxw: z*=maxw/a; a=maxw
        kit.font(c,z); c.new_path(); c.move_to(-a/2,0); c.text_path(s); cut(c,col,10)
def surf(w_,h_,f):
    s=C.ImageSurface(C.FORMAT_ARGB32,w_,h_); c=C.Context(s); f(c); return s
# ---- fixed scenery, drawn once
_n=np.random.default_rng(4); _g=cv2.GaussianBlur(_n.normal(size=(H,W)).astype('f4'),(0,0),1.0); _g/=_g.std(); _f=cv2.GaussianBlur(_n.normal(size=(H,W)).astype('f4'),(9,1),0); _f/=_f.std()
def _a8(m): st=C.ImageSurface.format_stride_for_width(C.FORMAT_A8,W); o=np.zeros((H,st),'u1'); o[:,:W]=np.clip(m,0,1)*255; return C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_A8,W,H)
GD=_a8(.03+.028*_g+.022*_f); GL=_a8(.03-.028*_g-.022*_f)
F.over=lambda c,t:(c.set_source_rgb(0,.02,.08),c.mask_surface(GD),c.set_source_rgb(1,1,1),c.mask_surface(GL))
TW_,TH_=760,2160
def rock(c,x,y,r,q,m=SLT):
    n=q.randint(6,8); p=[(x+r*q.uniform(.80,1.12)*1.12*math.cos(i*2*pi/n+q.uniform(-.2,.2)),y+r*q.uniform(.80,1.12)*.86*math.sin(i*2*pi/n+q.uniform(-.2,.2))) for i in range(n)]
    b=mix(mix(SLD,SLL,q.uniform(.15,.9)),MOSS if q.random()<.16 else m,.35); poly(c,p); cut(c,b,18)
    k=min(range(n),key=lambda i:p[i][1]); a=(x+r*q.uniform(-.2,.2),y+r*q.uniform(-.15,.2)); poly(c,[p[k-1],p[k],p[(k+1)%n],a]); c.set_source_rgba(1,1,1,.17); c.fill(); poly(c,[p[(k+3)%n],p[(k+4)%n],a]); c.set_source_rgba(.05,.04,.14,.20); c.fill()
def _wall(c):
    c.set_source_rgb(*SLD); c.paint(); q=random.Random(8); R=[]
    for j in range(18):
        for i in range(8): R.append((i*112-20+(j%2)*56+q.uniform(-18,18),j*120+60+q.uniform(-16,16),q.uniform(66,92),q.randint(0,9**6)))
    for x,y,r,z in sorted(R,key=lambda a:a[1]):
        for o in(-TH_,0,TH_): rock(c,x,y+o,r,random.Random(z))
WALL=surf(TW_,TH_,_wall)
def _water(n,cols,seed,wd,back=None):
    def f(c):
        if back: c.set_source_rgb(*back); c.paint()
        q=random.Random(seed); R=[]
        for i in range(n): R.append(((i*0.618034%1)*TW_,q.uniform(0,TH_),q.uniform(90,260),q.uniform(*wd),q.choice(cols),q.uniform(-14,14)))
        for x,y,h,l,co,b in sorted(R,key=lambda a:a[1]):
            for o in(-TH_,0,TH_): strip(c,[(x,y+o),(x+b,y+o+h*.5),(x,y+o+h)],l,co,12)
    return surf(TW_,TH_,f)
WB=_water(120,[SEA,AQ,(.20,.60,.63),DEEP],3,(26,50),(.10,.42,.47)); WFR=_water(72,[FOAM,(.78,.93,.92),FOAM,AQ],9,(18,38))
def tile(c,s,x,y,off,wd=TW_,h=H):
    c.save(); c.rectangle(x,y,wd,h); c.clip(); o=round(off)%TH_
    for k in(-1,0,1): 
        if y+o+k*TH_<y+h and y+o+(k+1)*TH_>y: c.set_source_surface(s,x,y+o+k*TH_); c.paint()
    c.restore()
def pine(c,x,y,k,col):
    with at(c,x,y,k):
        c.rectangle(-9,-10,18,60); cut(c,WOOD,6)
        for i in range(3): r=92-22*i; poly(c,[(-r,-i*62),(0,-120-i*62),(r,-i*62),(r*.4,-14-i*62),(0,-2-i*62),(-r*.4,-14-i*62)]); cut(c,mix(col,(1,1,1),.05*i),9)
def fern(c,x,y,k,r,col):
    with at(c,x,y,k,r):
        for i in range(7):
            for s in(-1,1): z=70-7*i; spl(c,[(0,-i*26),(s*z*.55,-i*26-26),(s*z,-i*26-14),(s*z*.5,-i*26+2)]); cut(c,col,5)
def _sides(c):
    q=random.Random(21)
    for lay,(ed,col) in enumerate(((205,SLD),(158,mix(SLT,PINE,.35)),(104,FERN))):
        for s in(0,1):
            p=[(-80,-80)]+[(ed+q.uniform(-26,26)+(14 if j%2 else -14),-60+j*150) for j in range(15)]+[(-80,2060)]
            if s: p=[(W-x,y+40) for x,y in p]
            poly(c,p); cut(c,col,26)
    for x,y,k,r in((72,520,1,.5),(60,900,1.2,.7),(84,1240,1,.45),(1008,420,1.1,-.5),(1020,800,1,-.7),(1000,1150,1.2,-.5)): fern(c,x,y,k,r,mix(MOSS,FERN,q.random()*.6))
    pine(c,70,330,.95,FERN); pine(c,1000,270,1.05,(.18,.36,.26)); 
    for j,(y,col) in enumerate(((1610,AQ),(1690,SEA),(1780,DEEP))):
        p=[(-80,2000)]+[(x,y+(26 if (i+j)%2 else -26)) for i,x in enumerate(range(-80,1200,90))]+[(1200,2000)]; spl(c,p); cut(c,col,22)
    for i in range(12): circ(c,150+i*72,1590+22*(i%3),48+10*(i%2),FOAM if i%3 else (.82,.94,.93),12)
SIDES=surf(W,H,_sides)
T0=L(4)-.06
def target(c,p=None):
    c.new_path(); c.arc(DX,DY,66,0,7); cut(c,CARD,16)
    if p: c.new_path(); c.arc(DX,DY,52,-pi/2,-pi/2+2*pi*p); c.set_source_rgb(*SEA); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_BUTT); c.stroke()
    circ(c,DX,DY,33,DOT,6)
def scene(c,t,water=1):
    if water: tile(c,WB,160,0,t*5*TH_/F.DUR); tile(c,WFR,160,0,t*7*TH_/F.DUR)   # whole turns, so the last frame meets the first
    else: tile(c,WALL,160,0,0)
    c.set_source_surface(SIDES,0,0); c.paint()
# ---- people and cells
def addams(c,x,y,k,t,flip=1,arm=0,mouth=0):
    """an 1830s walker in profile, looks right"""
    with at(c,x,y,k):
        c.scale(flip,1); NV=(.16,.17,.33); SK=(.95,.76,.62)
        spl(c,[(-210,1300),(-190,760),(-200,430),(-150,230),(-40,170),(80,190),(150,300),(180,760),(200,1300)]); cut(c,NV,20)
        poly(c,[(-40,160),(70,170),(110,290),(30,250),(-60,250)]); cut(c,CARD,8); poly(c,[(20,196),(96,176),(100,250),(24,238)]); cut(c,COR,7)
        spl(c,[(-130,-110),(20,-140),(112,-100),(116,-50),(152,8),(122,34),(126,64+mouth*4),(106,84),(112,112+mouth*26),(70,158+mouth*18),(-40,170),(-118,90)]); cut(c,SK,12)
        if mouth: spl(c,[(70,78),(118,70),(110,104+mouth*20),(80,100+mouth*14)]); c.set_source_rgb(.35,.10,.14); c.fill()
        spl(c,[(-150,-90),(-40,-130),(6,-90),(-10,0),(10,80),(-20,120),(-70,60),(-130,110),(-165,10)]); cut(c,WOOD,9)
        e=.15 if t%2.6<.1 else 1; c.save(); c.translate(72,-34); c.scale(1,e); dot(c,0,0,24,(1,1,1)); dot(c,9,0,13,PINE); c.restore(); strip(c,[(44,-84),(78,-96),(106,-78)],11,WOOD,3)
        poly(c,[(-150,-120),(-138,-360),(110,-372),(104,-130)]); cut(c,(.13,.13,.24),14); poly(c,[(-147,-160),(-144,-205),(106,-212),(105,-165)]); cut(c,COR,3); spl(c,[(-230,-120),(-60,-142),(180,-128),(190,-104),(-40,-104),(-225,-94)]); cut(c,(.13,.13,.24),12)
        if arm: a=arm; strip(c,[(20,330),(150,330-60*a),(290,250-170*a)],88,mix(NV,(1,1,1),.08),16); circ(c,318,232-184*a,50,SK,10); strip(c,[(330,226-184*a),(400,196-196*a)],26,SK,6)
def cell(c,x,y,k,t,up,tired=0,i=0):
    """a brain cell with one favourite direction"""
    col=COR if up else (.30,.58,.86); 
    with at(c,x,y,k,(.16*tired)*(1 if i%2 else -1)):
        for j in range(5): a=pi*(.12+.19*j)+(0 if up else pi)*0; q=8*math.sin(t*4+j+i)*(1-tired); strip(c,[(100*math.cos(a),70*math.sin(a)),(150*math.cos(a)+q,120*math.sin(a)+20*tired),(176*math.cos(a)-q,168*math.sin(a)+34*tired)],20,mix(col,PINE,.25),6)
        spl(c,[(-124,10),(-96,-96),(0,-132),(96,-96),(124,10),(84,96+18*tired),(0,116+18*tired),(-84,96+18*tired)]); cut(c,mix(col,(.62,.64,.70),.55*tired),16)
        bl=.1 if (t+i*.7)%2.8<.1 else 1
        for s in(-1,1):
            c.save(); c.translate(s*42,-46); 
            if tired>.5: strip(c,[(-24,0),(0,12),(24,0)],9,PINE,2)
            else: c.scale(1,bl*(1-.7*tired)); dot(c,0,0,26,(1,1,1)); dot(c,0,-9 if up else 9,14,PINE)
            c.restore()
        arrow(c,0,48,.46,up,CARD,7)
def hills(c,a,cols,seed=1,y0=560):
    full(c,a); q=random.Random(seed)
    for j,co in enumerate(cols): y=y0+j*260; spl(c,[(-200,2300)]+[(x,y+q.uniform(-70,70)) for x in range(-200,1400,200)]+[(1300,2300)]); cut(c,co,30)
def hole(c,cols,cx=540,cy=690,r=560):
    """a tunnel of cut-out sheets"""
    full(c,cols[-1])
    for j in range(len(cols)-2,-1,-1):
        R=r*(1-.14*(len(cols)-2-j)*0+.17*(j-(len(cols)-2))*-0)+(-90*(len(cols)-2-j)*0+95*(-j))+95*(len(cols)-2)
        def path(): c.new_path(); c.rectangle(-300,-300,1700,2600); c.new_sub_path(); [c.line_to(cx+(R+22*math.sin(a*5/20*2*pi+j*1.3)+14*math.cos(a*3/20*2*pi+j))*math.cos(-a*2*pi/80),cy+1.05*(R+22*math.sin(a*5/20*2*pi+j*1.3)+14*math.cos(a*3/20*2*pi+j))*math.sin(-a*2*pi/80)) for a in range(80)]; c.close_path()
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); path(); cut(c,cols[j],30); c.set_fill_rule(C.FILL_RULE_WINDING)
# ---- shots
def s_test(c,t,u,d): scene(c,t); target(c,1-cl((t-L(1))/(T0-L(1))) if t>L(1) else 1)
def s_rocks(c,t,u,d): scene(c,0,0); target(c)
def s_saw(c,t,u,d):
    hills(c,DUSK,[ROSE,(.62,.42,.50),SLD],3,520); circ(c,800,400,150,CARD,20); r=eo((t-w(5,'saw'))/.35); addams(c,430,720,1.12,t,1,0,r)
    for i,(a,b) in enumerate(((-.9,.0),(-.45,.05),(0,.1))): 
        if r>0: q=.5*i-.55; x,y=700+130*math.cos(q),690+190*math.sin(q); strip(c,[(x,y),(x+110*r*math.cos(q)+.1,y+110*r*math.sin(q))],22,DOT,6)
def s_rise(c,t,u,d):
    full(c,PINE); a=w(5,'as'); v=t*330
    tile(c,WALL,520,0,-v,560); tile(c,WB,0,0,v,520); tile(c,WFR,0,0,v*1.2,520)
    poly(c,[(500,-50)]+[(520+(16 if i%2 else -16),i*110) for i in range(19)]+[(560,2000)]+[(556+(16 if i%2 else -12),(18-i)*110) for i in range(19)]); cut(c,FERN,20)
    b=14*math.sin(t*9); arrow(c,790,640-b,2.0*pop(t,F.S[3][0]-.02),1,DOT,20); arrow(c,255,640+b,2.0*pop(t,a),0,CARD,20)
def s_down(c,t,u,d):
    hole(c,[DEEP,SEA,AQ,(.78,.92,.90)]); 
    for i,(x,y) in enumerate(((330,520),(750,520),(540,850))): cell(c,x,y+18*abs(math.sin(t*6+i)),1.25*pop(u+.3,i*.10),t,0,0,i)
def s_up(c,t,u,d):
    hole(c,[(.55,.20,.25),COR,DUSK,SAND]); 
    for i,(x,y) in enumerate(((540,480),(330,810),(750,810))): cell(c,x,y-18*abs(math.sin(t*6+i)),1.25*pop(u+.3,i*.08),t,1,0,i)
def scale_(c,t,r,tired=0,hop=0):
    hills(c,SAND,[(.90,.72,.52),(.70,.52,.42),(.45,.32,.36)],6,800)
    poly(c,[(540,900),(410,1210),(670,1210)]); cut(c,MOSS,22); X,Y=410*math.cos(r),410*math.sin(r)
    with at(c,540,900,1,r): rr(c,-470,-24,940,48,24); cut(c,WOOD,20)
    circ(c,540,900,34,CARD,10); 
    cell(c,540-X*.72,900-Y*.72-172,1.2,t,0,tired,0); cell(c,540+X*.72,900+Y*.72-172-hop,1.2,t,1,0,1)
def s_rest(c,t,u,d): scale_(c,t,.10*math.exp(-u*3)*math.cos(u*9))
def s_eye(c,t,u,d):
    hole(c,[PINE,(.10,.30,.31),FERN,SAND],540,690,600); y=690; o=eo((u+.1)/.25)
    P=[(90,y),(300,y-235*o),(540,y-300*o),(780,y-235*o),(990,y),(780,y+225*o),(540,y+280*o),(300,y+225*o)]
    spl(c,P); cut(c,(1,1,.97),24); c.save(); spl(c,P); c.clip(); circ(c,540,y,250,WOOD,10); c.save(); c.arc(540,y,222,0,7); c.clip(); tile(c,WB,310,y-240,t*300,460,480); tile(c,WFR,310,y-240,t*390,460,480); c.restore(); dot(c,540,y,84,PINE); dot(c,505,y-40,26,(1,1,1)); c.restore()
    strip(c,P[:5],34,PINE,14)
    for i in range(5): a=-pi/2+(i-2)*.42; strip(c,[(540+470*math.sin((i-2)*.42)*.9,y-300*math.cos((i-2)*.5)-10),(540+600*math.sin((i-2)*.42)*.95,y-300*math.cos((i-2)*.5)-105)],24,PINE,8)
def s_tired(c,t,u,d):
    hole(c,[(.16,.20,.34),(.26,.33,.50),(.46,.55,.70),(.72,.79,.87)]); z=ease((t-w(7,'down')+.1)/.6)
    for i,(x,y) in enumerate(((330,560),(750,560),(540,890))): cell(c,x,y+34*z,1.25,t,0,z,i)
    for i in range(3): 
        k=cl((t-w(7,'team')-.12*i)/.2)
        if k>0: letters(c,'Z',800+i*62,370-i*74-10*math.sin(t*3+i),96+26*i,CARD,k)
def s_wins(c,t,u,d): e=back(cl((t-w(7,'up')+.05)/.4)); scale_(c,t,-.27*e,1,26*abs(math.sin(t*8))*(e>.9))
def s_strange(c,t,u,d):
    full(c,SEA); tile(c,WALL,-40,-40,-u*260,600,2000); tile(c,WALL,560,-40,-u*260+700,600,2000)
    poly(c,[(120,330),(960,300),(985,1050),(95,1085)]); cut(c,CARD,34); letters(c,'?',540,900,640,DOT,back(cl((u+.12)/.3)))
def s_climb(c,t,u,d):
    # the climber works hard on a rope that slides away under it: motion without progress
    hills(c,AQ,[(.30,.64,.66),SEA,DEEP],9,760); v=u*330; a=w(8,'never')-.1
    strip(c,[(540,-60),(540,2050)],40,WOOD,14)
    for i in range(16): y=(i*120+v)%1920-120; strip(c,[(430,y),(650,y)],34,(.72,.48,.30),10)
    if t>a:
        g=eo((t-a)/.3); c.save(); c.set_dash([34,26])
        for col,o in(((.02,.05,.10),7),(CARD,0)): c.new_path(); c.move_to(60,846+o); c.line_to(60+960*g,846+o); c.set_line_width(14); c.set_source_rgba(*col,.25 if o else 1); c.stroke()
        c.restore()
    s=math.sin(u*330/120*pi); rock(c,540,690,205,random.Random(5)); 
    for q in(-1,1): 
        strip(c,[(540+q*150,720),(540+q*200,640-q*s*50),(540+q*84,560-q*s*62)],40,SLL,8); strip(c,[(540+q*80,830),(540+q*110,890+q*s*26),(540+q*66,930+q*s*40)],40,SLL,8)
        dot(c,540+q*58,660,36,(1,1,1)); dot(c,540+q*58,648,18,PINE); strip(c,[(540+q*26,606+8*q*0),(540+q*88,590)],13,PINE,3)
    strip(c,[(500,752),(540,738),(580,752)],13,PINE,2)
    for q in(-1,1): 
        k=(u*2.2+.5*(q>0))%1; spl(c,[(540+q*(235+60*k),560+90*k),(540+q*(222+60*k),592+90*k),(540+q*(248+60*k),592+90*k)]); cut(c,CARD,4)
    k=pop(t,a+.1)
    if k: letters(c,'SAME SPOT',540,1080,130,CARD,k,maxw=820)
def s_back(c,t,u,d): scene(c,t); target(c,1)
F.S=[(0,s_test),(T0,s_rocks),(L(5),s_saw),(w(5,'rocks')-.05,s_rise),(L(6),s_down),(w(6,'others')-.05,s_up),(w(6,'at')-.05,s_rest),(L(7),s_eye),(w(7,'tires')-.05,s_tired),(w(7,'so')-.05,s_wins),(L(8),s_strange),(w(8,'it')-.05,s_climb),(L(9),s_back)]
MUS=dict(style='harp',water=((0,T0),(w(5,'rocks'),L(6)),(L(9)-.1,F.DUR)),still=(T0,L(5)),vol=.95,cut=.16)
SFX=[(w(0,'orange'),'pop'),(T0,'thud'),(w(5,'saw'),'pop'),(w(5,'rising'),'whoosh'),(w(6,'some'),'pop'),(w(6,'others'),'pop'),(w(6,'balance'),'ding'),(w(7,'down'),'fall'),(w(7,'up'),'boing'),(w(8,'strangest'),'thud'),(w(8,'never'),'ding')]
if __name__=='__main__': run(F)
