# Pixel-game world: every picture is drawn on a 216x384 grid without smoothing and blown up five times. The hero (and narrator) is a see-through wallet.
# Civic Honesty Around the Globe (Cohn, Marechal, Tannenbaum, Zund, Science 2019). 40 / 51 percent are all 40 countries; 46 / 61 / 72 are US, UK and Poland only.
from kit import *
import kit
def _font(c,s): c.select_font_face('Jersey 10'); c.set_font_size(s)
kit.font=_font
LW,LH,PX=216,384,5
K=(.11,.06,.18); D=(.20,.12,.33); M=(.38,.25,.56); LV=(.66,.55,.86); DT=(.05,.24,.29); TL=(.10,.49,.48); MT=(.52,.88,.70); CR=(1,.96,.84); GO=(1,.77,.25); OR=(.95,.47,.22); PK=(.94,.33,.46); CY=(.66,.91,.95); WH=(1,1,1); GN=(.33,.74,.38); DG=(.13,.45,.27); GY=(.60,.58,.68)
SKN=[(.98,.78,.60),(.58,.37,.25),(.86,.62,.43),(.43,.27,.19)]; HAR=[(.36,.18,.12),(.10,.07,.11),(.78,.42,.16),(.86,.72,.40)]
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16+1/32; BAY=np.tile(B4,(LH//4,LW//4))
def R(c,x,y,a,b,col): c.rectangle(round(x),round(y),round(a),round(b)); c.set_source_rgb(*col); c.fill()
def RR(c,x,y,a,b,col,r=2):
    """box with stepped corners"""
    for i in range(r+1): R(c,x+i,y+(r-i),a-2*i,b-2*(r-i),col)
def tx(c,s,x,y,z=16,col=CR,al=.5,sh=K):
    """letters sit on the pixel grid when z is a multiple of 16"""
    x=round(x-tw(c,s,z)*al); c.set_font_size(z); o=z//16
    if sh:
        for a,b in((o,0),(-o,0),(0,o),(0,-o),(o,o),(-o,o),(0,2*o)): c.move_to(x+a,y+b); c.set_source_rgb(*sh); c.show_text(s)
    c.move_to(x,y); c.set_source_rgb(*col); c.show_text(s)
def low():
    sf=C.ImageSurface(C.FORMAT_ARGB32,LW,LH); c=C.Context(sf); c.set_antialias(C.ANTIALIAS_NONE); o=C.FontOptions(); o.set_antialias(C.ANTIALIAS_NONE); o.set_hint_style(C.HINT_STYLE_NONE); c.set_font_options(o); return sf,c
def ol(c,f,col=K):
    """draw f with a one pixel outline"""
    sf,q=low(); q.set_matrix(c.get_matrix()); f(q); c.save(); c.identity_matrix(); c.set_source_rgb(*col)
    for a,b in((1,0),(-1,0),(0,1),(0,-1)): c.mask_surface(sf,a,b)
    c.set_source_surface(sf); c.get_source().set_filter(C.FILTER_NEAREST); c.paint(); c.restore()
_G={}
def sky(c,cols,y0=0,y1=LH):
    """dithered vertical bands"""
    k=(tuple(cols),y0,y1)
    if k not in _G:
        v=np.clip((np.arange(LH)-y0)/(y1-y0),0,.9999)[:,None]*(len(cols)-1)+np.zeros((1,LW)); i=v.astype(int); j=np.minimum(i+((v-i)>BAY),len(cols)-1); a=np.array(cols)[j]; b=np.zeros((LH,LW,4),'u1'); b[:,:,0:3]=(a[:,:,::-1]*255).astype('u1'); b[:,:,3]=255; _G[k]=(C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_ARGB32,LW,LH))
    c.set_source_surface(_G[k]); c.paint()
NT=(K,D,M,(.62,.34,.60),OR); DAY=((.33,.70,.78),CY,CR)
class Pix(Film):
    def frame(s,t):
        i=max(j for j,(a,_) in enumerate(s.S) if a<=t+1e-6); a,f=s.S[i]; u=t-a; E=s.ends()[i]; lo,c=low(); c.save(); f(c,t,u,E-a); c.restore()
        for b in WIPE:      # the picture breaks into blocks
            v=(t-b)/.13 if t>=b else (b-t)/.10
            if v<1:
                for q,(x,y) in enumerate(BLK):
                    if q/len(BLK)>v: R(c,x*12,y*12,12,12,K)
        lo.flush(); p=np.frombuffer(lo.get_data(),'u1').reshape(LH,LW,4).repeat(PX,0).repeat(PX,1); sf=C.ImageSurface.create_for_data(bytearray(p.tobytes()),C.FORMAT_RGB24,W,H); s.caption(C.Context(sf),t); return sf
BLK=[(x,y) for x in range(18) for y in range(32)]; random.Random(2).shuffle(BLK)
F=Pix('wallet'); w,L=F.w,F.L
F.cap=dict(F.cap,y=1425,size=150,hi=GO,lo=WH,out=K,ow=34)
# ---- sprites
def key(c,x,y,k=1):
    with at(c,x,y,k): R(c,0,1,7,5,GO); R(c,1,0,5,7,GO); R(c,2,2,3,3,K); R(c,7,3,9,2,GO); R(c,11,5,2,2,GO); R(c,14,5,2,3,GO)
def note(c,x,y,a=26,b=14,sh=0):
    R(c,x,y,a,b,GN if not sh else (.24,.62,.34)); R(c,x+1,y+1,a-2,1,MT); R(c,x+a//2-3,y+3,6,b-6,MT); R(c,x+3,y+b//2-1,3,2,MT); R(c,x+a-6,y+b//2-1,3,2,MT)
def coin(c,x,y,t=0):
    a=max(1,round(5*abs(math.cos(t*5)))); RR(c,x-a,y-5,2*a,10,GO,1); 
    if a>2: R(c,x-1,y-3,2,6,OR)
def wal(c,x,y,a=64,t=0,mood=1,cash=0,walk=0,legs=1,look=(0,0),arms=0,sq=0):
    """x middle, y feet. mood 1 smile, 0 flat, -1 scared, 2 proud. cash 0 none, 1 thirteen dollars, 2 stuffed"""
    x=round(x); y=round(y); s=a/64; b=round(a*.68)-sq; a=a+2*(sq//2); lg=round(9*s) if legs else 0; X=x-a//2; Y=y-lg-b; n=lambda v:max(1,round(v*s))
    def f(c):
        if legs:
            for q in(-1,1): h=round(2*math.sin(t*16+q*1.57)) if walk else 0; R(c,x+q*n(13)-n(2),y-lg,n(4),lg-max(0,h),M); R(c,x+q*n(13)-n(3),y-n(3)-max(0,h),n(8),n(3),PK)
        if arms:
            for q in(-1,1): 
                if arms==1: R(c,x+q*(a//2+n(3))-n(3),Y+n(20),n(6),n(4),M); R(c,x+q*(a//2+n(6))-n(2),Y+n(6)+round(2*math.sin(t*14)),n(4),n(16),M)
                else: R(c,x+q*(a//2+n(2))-n(3),Y+n(22),n(5),n(4),M); R(c,x+q*(a//2+n(3))-n(2),Y+n(22),n(4),n(15),M)
        if cash==1: note(c,X+n(12),Y-n(12),n(40),n(24))
        if cash==2:
            for i in range(5): note(c,X+n(3+i*9),Y-n(22-abs(i-2)*4),n(26),n(36),i%2)
        RR(c,X,Y,a,b,CY,n(3))
    ol(c,f); R(c,X+n(3),Y+n(3),n(5),b-n(6),TL); R(c,X+n(11),Y+n(5),a-n(15),b-n(10),CR)   # spine, card
    R(c,X+a-n(3),Y+n(4),n(1),b-n(8),WH); R(c,X+n(11),Y+b-n(4),a-n(18),n(1),WH)
    if a>40: [R(c,X+n(15),Y+b-n(13)+n(3)*i,n(15-4*i),n(1),GY) for i in range(2)]; key(c,X+a-n(24),Y+b-n(14),n(1))
    ex,ey=x+n(4)+round(look[0]*n(3)),Y+n(16)+round(look[1]*n(3)); bl=(t+x*.01)%2.7<.1
    for q in(-1,1):
        e=ex+q*n(10)
        if bl: R(c,e-n(3),ey,n(6),n(2),K)
        elif mood==-1: R(c,e-n(4),ey-n(6),n(8),n(11),K); R(c,e-n(3),ey-n(5),n(6),n(9),WH); R(c,e-n(1)+round(look[0]*n(1)),ey-n(1)+round(look[1]*n(3)),n(3),n(3),K)
        else: R(c,e-n(3),ey-n(5),n(5),n(9),K); R(c,e-n(2),ey-n(4),n(2),n(3),WH)
    m=ey+n(7)
    if mood==1: R(c,ex-n(4),m,n(8),n(2),K); R(c,ex-n(6),m-n(2),n(2),n(2),K); R(c,ex+n(4),m-n(2),n(2),n(2),K)
    elif mood==2: R(c,ex-n(6),m-n(2),n(12),n(3),K); R(c,ex-n(4),m+n(1),n(8),n(3),PK)
    elif mood==0: R(c,ex-n(4),m,n(8),n(2),K)
    else: R(c,ex-n(3),m-n(1),n(6),n(6),K); R(c,ex-n(2),m+n(2),n(4),n(2),PK)
def mini(c,x,y,i=0): R(c,x,y,15,11,K); R(c,x+1,y+1,13,9,(CY,MT,LV)[i%3]); R(c,x+1,y+1,2,9,TL); R(c,x+4,y+2,9,6,CR); R(c,x+6,y+3,1,2,K); R(c,x+10,y+3,1,2,K); R(c,x+10,y+8,3,1,GO)
def man(c,x,y,t,i=0,shirt=OR,arms=0,run=0,flip=1,k=1,mood=0,coat=0,pants=D,legs=1,blink=1,glass=0,bun=0,col=None):
    """x middle, y feet; looks right. arms 0 down, 1 shrug, 2 holds forward, 3 up. col: one flat colour (a shadow)"""
    sk,hr=SKN[i%4],HAR[i%4]; G=lambda v:col or v; bob=round(abs(math.sin(t*15))*2) if run else 0
    def f(c):
        q=lambda x,y,a,b,v:R(c,x,y,a,b,G(v)); c.translate(0,-bob)
        if bun: q(-14,-84,10,9,hr)
        if legs:
            if run: h=math.sin(t*15); q(-8+6*h,-21,7,15,pants); q(1-6*h,-21,7,15,pants); q(-8+12*h,-8,8,4,K if col else CR); q(1-12*h,-8,8,4,K if col else CR)
            else: q(-9,-21,8,18,pants); q(1,-21,8,18,pants); q(-9,-4,9,4,K); q(1,-4,10,4,K)
        sh=WH if coat else shirt
        if arms in(0,2): q(-15,-48,6,22,sh); q(-15,-26,6,5,sk)
        q(-11,-50,23,30,sh)
        if coat: q(-1,-50,5,30,CY); q(0,-50,3,12,PK); q(-11,-20,9,8,WH); q(3,-20,9,8,WH)
        else: q(-11,-23,23,3,mix(sh,K,.35))
        if arms==0: q(8,-48,6,22,mix(sh,K,.15)); q(8,-26,6,5,sk)
        if arms==2: q(8,-46,17,7,mix(sh,K,.15)); q(24,-46,6,7,sk)
        if arms==1:
            for s in(-1,1): q(*((11,-46,13,6) if s>0 else (-23,-46,13,6)),sh); q(*((20,-54,6,10) if s>0 else (-25,-54,6,10)),sh); q(*((20,-60,8,6) if s>0 else (-27,-60,8,6)),sk)
        if arms==3:
            for s in(-1,1): q(s*14-3+(s>0),-66,6,22,sh); q(s*14-3+(s>0),-72,6,6,sk)
        q(-3,-54,7,5,mix(sk,K,.2)); q(-10,-76,22,23,sk); q(-12,-80,23,9,hr); q(-13,-76,6,14,hr); q(-10,-82,18,3,hr)
        if col: return
        b=blink and (t+i*.7)%2.9<.1
        for e in(0,7): q(e,-67,3,1 if b else (6 if mood<0 else 4),K)
        if glass: [q(e-2,-69,7,1,GO) or q(e-2,-62,7,1,GO) or q(e-2,-69,1,8,GO) or q(e+5,-69,1,8,GO) for e in(0,7)]
        if mood>0: q(1,-59,8,2,K); q(0,-60,1,1,K); q(9,-60,1,1,K)
        elif mood<0: q(3,-59,5,4,K)
        else: q(3,-58,6,1,K)
    with at(c,round(x),round(y),k): c.scale(flip,1); ol(c,f,col or K)
def bub(c,x,y,s,z=16,tail=-1,col=CR,fg=K):
    a=round(tw(c,s,z))+12; b=z+2; x=round(x); y=round(y)
    def f(c): RR(c,x-a//2,y-b,a,b,col,2); [R(c,x+tail*(8+i),y-1+i*2,4-i,2,col) for i in range(4)]
    ol(c,f); tx(c,s,x+1,y-round(z*.28),z,fg,sh=None)
def hand(c,x,y,op=0,t=0):
    """a lab coat sleeve from above; x,y is where it pinches"""
    def f(c): R(c,x-9,y-420,26,384,WH); R(c,x+10,y-420,7,384,CY); R(c,x-11,y-40,30,7,CY); R(c,x-5,y-33,18,17,SKN[2]); R(c,x-8-op,y-20,7,20,SKN[2]); R(c,x+2+op,y-20,7,23,SKN[2]); R(c,x+9+op,y-22,5,15,mix(SKN[2],K,.15))
    ol(c,f)
_r=random.Random(8); WIN=[(x,y) for x in range(40) for y in range(40) if _r.random()<.33]
TWR=[(-6,86,38),(30,58,34),(62,98,30),(90,44,36),(124,78,32),(154,104,28),(180,62,42)]
def city(c,t,base=214,cols=NT,dx=0,a=D,b=K):
    sky(c,cols,0,base)
    for i in range(26): R(c,(i*53)%216,(i*29)%90,1,1,CR if (t*2+i)%3>.4 else M)
    for l,(co,dy,sh) in enumerate(((mix(a,M,.55),-16,24),(b,0,0))):
        for n,(x,h,wd) in enumerate(TWR):
            X=(x+sh+round(dx*(.5+.5*l)))%(LW+44)-44; Y=h+dy+(0 if l else 20); R(c,X,Y+30,wd,base-Y,co)
            if l: [R(c,X+4+i*6,Y+36+j*8,3,4,GO if (i+j+n)%3 else OR) for i,j in WIN if 4+i*6<wd-5 and Y+36+j*8<base-10 and (i*7+j*3+n)%4]
def street(c,y=214):
    R(c,0,y,LW,LH-y,(.30,.24,.42)); R(c,0,y,LW,3,LV); R(c,0,y+3,LW,2,K)
    for i in range(8): R(c,i*30-8,y+5,1,25,D)
    R(c,0,y+30,LW,200,D); R(c,0,y+30,LW,4,K)
    for i in range(5): R(c,i*52-10,y+120,28,5,LV)
def dust(c,x,y,v):
    if 0<v<1:
        for s in(-1,1):
            for i in range(4): r=max(1,round(6*(1-v))); R(c,x+s*(20+i*7+26*eo(v)),y-3-i*5*v-r,r,r,CR)
def hud(c,n,col=CR): tx(c,'LOST WALLETS',108,42,16,col); tx(c,f'{n:05d}',108,72,32,GO)
# ---- shots
DROP=w(0,'lost')-.02; HX,HY=108,118
def s_drop(c,t,u,d,end=0):
    city(c,t); street(c); e=t-DROP; g=214+26; y0=HY+56
    if end or e<0: hand(c,HX,HY-20); wal(c,HX,y0+round(2*math.sin(t*5)) if not end else y0,76,t if t>.2 else 1,-1,1,look=(0,1),arms=1); hand2(c)
    else:
        T=.42; q=e/T; y=y0+(g-y0)*min(1,q*q); z=e-T
        if z>0: y=g-round(20*abs(math.sin(z*8))*max(0,1-z*2.2)); 
        hand(c,HX,HY-20-round(260*ease((e-.25)/.6)),5); wal(c,HX,y,76,t,-1 if z<.45 else 0,1,sq=round(8*max(0,1-z*9)) if z>0 else 0,look=(0,-1 if z>0 else 1),arms=1 if z<0 else 2); dust(c,HX,g,z/.5)
def hand2(c): R(c,HX-8,HY-20,7,3,SKN[2]); 
PIL=[]; _q=random.Random(4); _h=[0]*15
for i in range(330): x=min(range(15),key=lambda j:_h[j]+_q.random()*26); PIL.append((x*15-5+_q.randint(-3,3),_h[x],i)); _h[x]+=8
def s_rain(c,t,u,d):
    sky(c,((.12,.40,.47),TL,MT),0,300)
    v=cl((u+.25)/(d+.0)); 
    for x,h,i in PIL:
        tb=(i/330)**.8*1.5-.45; y=384-11-h; e=u-tb
        if e<0: continue
        mini(c,x,min(y,-20+620*e*e+160*e),i)
    ol(c,lambda c:RR(c,50,26,116,54,DT,3),MT); hud(c,round(17303*ease((u+.1)/1.45)))
import cv2
_gj=json.load(open('geo/land.json')); _m=np.zeros((134,LW),'u1'); mp=lambda lo,la:((lo+170)/352*LW,(76-la)/134*134)
for ft in (_gj['features'] if 'features' in _gj else [_gj]):
    g=ft['geometry']
    for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        if len(p[0])>5: cv2.fillPoly(_m,[np.array([[mp(*q[:2]) for q in p[0]]]).round().astype('i4')],1)
LAND=[(x,y) for y in range(134) for x in range(LW) if _m[y,x]]; LS=set(LAND)
PIN=[(-64,-34),(134,-25),(-52,-10),(-106,56),(-71,-30),(104,35),(16,45.5),(15,50),(9,56),(2,47),(10,51),(-1,8),(22,39),(78,22),(114,-1),(35,31),(12,43),(67,48),(38,0),(102,4),(-102,23),(-6,32),(5,52),(172,-42),(9,61),(-75,-10),(19,52),(-8,39),(25,46),(95,61),(21,44),(24,-29),(-4,40),(15,62),(8,47),(101,15),(33,39),(54,24),(-2,53),(-98,39)]
_o=list(range(40)); random.Random(3).shuffle(_o)
def s_map(c,t,u,d):
    sky(c,(DT,(.08,.34,.40),TL),0,340); oy=92
    for i in range(18): R(c,(i*47+round(t*6))%230-10,40+(i*37)%230,8,1,TL)
    for x,y in LAND: R(c,x,y+oy+2,1,1,K)
    for x,y in LAND: R(c,x,y+oy,1,1,MT if (x,y-1) not in LS else (GN if (x+y)%2 or y%3 else MT))
    n=0
    for j,i in enumerate(_o):
        v=(u+.12-j*.019)/.14
        if v<=0: continue
        n+=1; x,y=mp(*PIN[i]); y+=oy-round(10*(1-eo(v))); R(c,x-3,y-6,7,6,K); R(c,x-2,y-5,5,4,PK if j%2 else GO); R(c,x-1,y-4,1,1,WH); R(c,x,y,1,2,K)
    tx(c,f'{n}',108,72,48,GO); tx(c,'COUNTRIES',108,88,16,CR)
def lobby(c,t):
    R(c,0,0,LW,LH,(.80,.42,.38)); 
    for i in range(14): R(c,i*18,0,8,214,(.74,.36,.36))
    R(c,0,150,LW,4,K); R(c,0,154,LW,64,(.46,.22,.34)); [R(c,i*36+4,160,28,50,(.54,.27,.37)) for i in range(7)]
    def door(c): R(c,10,92,48,122,DT); R(c,14,96,40,118,CY); R(c,33,96,2,118,DT); R(c,18,104,3,40,WH); R(c,40,120,3,30,WH)
    ol(c,door); 
    def rack(c): R(c,124,66,80,52,(.34,.17,.25)); [(R(c,129+i*18,71+j*22,14,18,K),key(c,128+i*18,77+j*22) if (i+j)%3 else 0) for i in range(4) for j in range(2)]
    ol(c,rack); tx(c,'HOTEL',164,54,32,GO); R(c,0,214,LW,170,(.24,.13,.28)); [R(c,(i*24+(j%2)*12)-12,214+j*12,12,12,(.30,.17,.33)) for i in range(11) for j in range(15)]
def counter(c,x=112,y=178):
    def f(c): R(c,x,y,110,8,GO); R(c,x+4,y+8,110,60,(.58,.28,.20)); R(c,x+4,y+8,110,4,(.36,.16,.16)); [R(c,x+12+i*26,y+18,18,42,(.68,.36,.24)) for i in range(4)]
    ol(c,f)
    def b(c): R(c,x+88,y-3,14,3,K); R(c,x+90,y-8,10,5,GO); R(c,x+94,y-10,2,2,GO)
    ol(c,b)
def s_desk(c,t,u,d):
    lobby(c,t); a=w(2,'front'); p=ease((u+.15)/(a-.15-L(2))); x=-18+96*p; man(c,178,206,t,1,TL,flip=-1,mood=1 if t<a else -1,bun=1); counter(c); mv=p<.98
    j=cl((t-a+.12)/.22); man(c,x,240,t,2,OR,arms=2,run=mv)
    if j<1: wal(c,x+38+j*26,206-round(abs(math.sin(t*15))*2)*mv-34*math.sin(j*math.pi)-27*j,38,t,0,1,look=(1,0))
    else: wal(c,136,178,38,t,1,1,sq=round(5*max(0,1-(t-a-.1)*8)),look=(-.5,0)); dust(c,136,178,(t-a-.1)/.3)
def s_run(c,t,u,d):
    lobby(c,t); man(c,178,206,t,1,TL,flip=-1,mood=-1 if t<w(2,'run')+.2 else 0,arms=1 if t>w(2,'run') else 0,bun=1); counter(c); a=w(2,'gotta')+.02; wal(c,136,178,38,t,1 if t<a else -1,1,look=(-1,0))
    x=78-190*ease((t-a)/.75)**1.3; man(c,x,240,t,2,OR,run=t>a,flip=1 if t<a else -1,mood=1,arms=0 if t>a else 3)
    if t<a: bub(c,82,134,'FOUND THIS!',16,-1)
    else:
        bub(c,max(x+14,56),134,'GOTTA RUN!',16,-1,GO)
        for i in range(3): dust(c,x+20+i*18,240,((t-a)*3+i*.33)%1)
def s_inv(c,t,u,d):
    sky(c,(K,D,M),60,330); 
    def f(c): RR(c,12,34,192,212,D,4)
    ol(c,f,LV); R(c,18,62,180,1,LV); tx(c,'INSIDE ME',108,56,16,GO); wal(c,108,134,70,t,2 if u>.4 else 1,0,arms=1)
    IT=[(w(3,'email')-.08,'EMAIL'),(0,'LIST'),(w(3,'key')-.1,'KEY')]; cur=0 if t<IT[2][0] else 2
    for i,(a,s) in enumerate(IT):
        X=22+i*60; on=i==cur and t>IT[0][0]; RR(c,X-1,159,54,54,GO if on else LV,2); RR(c,X+1,161,50,50,K,2); k=cl((t-a)/.1) if i!=1 else 1; dy=round(8*(1-back((t-a)/.22))) if i!=1 and k>0 else 0
        if k>0:
            if i==0:
                RR(c,X+6,171+dy,40,28,CR,1); R(c,X+10,176+dy,7,8,LV); R(c,X+20,177+dy,20,2,K); R(c,X+20,182+dy,14,2,GY); tx(c,'@',X+15,197+dy,16,PK,sh=None); R(c,X+24,191+dy,18,2,GY)
            elif i==1: R(c,X+13,165,26,40,CR); [(R(c,X+17,170+j*7,3,3,PK),R(c,X+22,171+j*7,12-j%2*4,1,K)) for j in range(5)]
            else: key(c,X+2,174+dy,3)
        tx(c,s,X+26,232,16,GO if on else CR)
def s_two(c,t,u,d):
    b=w(4,'some',1)-.06; on=t>b; R(c,0,0,108,LH,M); R(c,108,0,108,LH,TL if on else K)
    for s in range(2):
        x=54+108*s; 
        if s and not on: continue
        for i in range(12): y=(i*36+round(t*30)*(1 if s else -1))%420-24; R(c,s*108+8+(i%3)*36,y,10,10,mix(M if not s else TL,K,.13))
        def f(c): RR(c,x-42,214,84,14,D if s else DT,2); RR(c,x-34,206,68,8,GO if s else GY,1)
        ol(c,f); z=u if not s else t-b; y=206-round(90*max(0,1-z/.18)) ; wal(c,x,y,66,t,2 if s else 0,s,arms=1 if s else 2,sq=round(6*max(0,1-(z-.18)*8)) if z>.18 else 0,look=(.0,0))
    tx(c,'NO',54,82,48,CR); tx(c,'CASH',54,112,32,CR)
    if on: tx(c,'$13',162,98,64,GO) if t>w(4,'thirteen')-.1 else tx(c,'CASH',162,98,32,CR); [coin(c,130+i*32,126-round(8*abs(math.sin(t*6+i*2))),t+i) for i in range(3)]
    else: tx(c,'?',162,170,96,M)
    R(c,107,0,3,LH,K)
def s_guess(c,t,u,d):
    sky(c,((.36,.14,.36),PK,OR),0,260); a=w(5,'kept')-.1
    for i in range(7): R(c,i*34-4,30,20,4,K); R(c,i*34+2,34,8,5,GO if (int(t*5)+i)%2 else CR)
    for i in range(3):
        x=38+i*70; man(c,x-2,214,t+i*.4,(0,3,1)[i],(TL,GO,MT)[i],legs=0,mood=1 if t>a else 0,bun=i==1,arms=3 if t>a and i==1 else 0); y=196
        def f(c): RR(c,x-29,y,58,60,D,2)
        ol(c,f); R(c,x-25,y+6,50,26,K); k=t>a+i*.09-.05
        if k: R(c,x-25,y+6,50,26,PK); tx(c,'KEPT',x,y+24,16,CR)
        else: [R(c,x-14+j*11,y+17,4,4,GO if (int(t*6)+j)%3 else M) for j in range(3)]
        R(c,x-25,y+38,50,2,M)
    wal(c,108,100,48,t,0 if t<a else -1,1,arms=2)
def s_econ(c,t,u,d):
    sky(c,(DT,TL,MT),0,330); a=w(5,'wrong')-.05
    def f(c): R(c,86,52,118,112,(.36,.20,.22)); R(c,90,56,110,104,CR)
    ol(c,f); R(c,98,64,2,86,K); R(c,98,148,94,2,K); ok=t>a+.38
    for i in range(round(28*cl((u+.1)/.55)) if not ok else round(28*cl((t-a-.38)/.2))+1): y=(86+i*1.5) if not ok else (128-i*1.5); R(c,104+i*3,y,4,4,PK if not ok else GN)
    tx(c,'RETURNED',145,79,16,K,sh=None); tx(c,'MORE CASH >',148,145,16,K,sh=None)
    man(c,44,246,t,3,M,k=2,mood=1 if t<a else -1,glass=1,arms=0)
    if a<t and not ok:
        q=round(2*math.sin(t*60)); 
        for i in range(22): R(c,110+i*3+q,70+i*3,8,8,K); R(c,173-i*3+q,70+i*3,8,8,K)
        for i in range(22): R(c,111+i*3+q,71+i*3,6,6,PK); R(c,174-i*3+q,71+i*3,6,6,PK)
def env(c,x,y,on,new=0):
    x,y=round(x),round(y)
    if on: R(c,x,y,15,11,K); R(c,x+1,y+1,13,9,GO if new else CR); [R(c,x+1+i,y+1+i,1,1,K) or R(c,x+13-i,y+1+i,1,1,K) for i in range(6)]; R(c,x+7,y+6,1,1,K)
    else: R(c,x+1,y+1,13,9,mix(D,K,.5))
def s_mail(c,t,u,d,n=40,a0=0):
    B=n==51; sky(c,(DT,TL) if B else (D,M),0,300); wal(c,46,92,58,t,2 if B else 0,B,arms=1 if B else 2); a=w(6,'fifty') if B else w(6,'forty'); v=cl((t-a+.45)/.5) if B else cl((t-a+.1)/.55); m=round(n*v)
    tx(c,f'{m}%' if m else '?',146,74,64,GO if B else CR); tx(c,'$13' if B else 'NO CASH',146,99,32,CR)
    def f(c): RR(c,16,106,184,144,K,2)
    ol(c,f,MT if B else LV)
    for i in range(100): x,y=21+(i%10)*17.5,110+(9-i//10)*13.8; env(c,x,y,i<m,i>=40)
def s_51(c,t,u,d): s_mail(c,t,u,d,51)
def s_94(c,t,u,d):
    sky(c,((.10,.32,.24),DG,GN,GO),0,330); a=w(7,'ninety')-.08; z=t-a
    for i in range(14):
        an=i*math.pi/7+t*.6
        if z>0: [R(c,108+r*math.cos(an)-3,150+r*math.sin(an)-3,6,6,GO) for r in range(70,230,14)]
    for i in range(16): y=(u*190+i*71)%330-40; x=(i*61)%200; (note(c,x,y,24,13,i%2) if z>-.5 and y<232 else 0)
    R(c,0,240,LW,150,DG); R(c,0,240,LW,4,MT); [R(c,i*18+(j%2)*9,250+j*12,4,3,(.10,.34,.22)) for i in range(13) for j in range(10)]
    big=z>.0 and (z>.24 or int(z*24)%2); q=round(6*max(0,1-abs(z-.3)*6)); wal(c,108,240-(round(10*abs(math.sin(t*7))) if big else 0),118 if big else 60,t,2 if big else -1,2 if big else 1,arms=1)
    if z>0: tx(c,'$94',108,102,96,GO)
    else:
        for i,(s,b) in enumerate((('US','three'),('UK','countries'),('POLAND','they'))):
            if t>w(7,b)-.05: bub(c,(52,164,108)[i],(84,84,142)[i],s,48 if i<2 else 32,0,(PK,GO,CY)[i])
STP=[(46,M,'$0'),(61,TL,'$13'),(72,OR,'$94')]
def s_72(c,t,u,d):
    sky(c,(K,D,(.38,.16,.40)),0,330); [R(c,(i*53)%216,(i*31)%200,1,1,CR) for i in range(24)]; g=w(7,'seventy')-.04; z=t-g
    for i,(n,col,s) in enumerate(STP):
        x,wd=((6,52),(62,52),(118,92))[i]; v=eo((u+.1-i*.0)/.25) if i<2 else eo((z+.1)/.3); h=round((n*1.75)*v); y=246-h
        def f(c): R(c,x,y,wd,h+200,col)
        ol(c,f); R(c,x,y,wd,4,CR)
        for j in range(0,max(0,h-52),12): [R(c,x+6+q*18+(j//12%2)*6,y+50+j,8,3,mix(col,K,.25)) for q in range(3+(i==2))]
        if v>.3: tx(c,f'{n}%',x+wd//2,y+(26 if i<2 else 32),32 if i<2 else 48,CR if i<2 else GO); tx(c,s,x+wd//2,y+42 if i<2 else y+46,16,CR)
    P=[(32,246-round(46*1.75)),(88,246-round(61*1.75)),(164,246-round(72*1.75))]; q=cl((u+.1)/.35); a,b=(P[0],P[1]) if z<-.12 else (P[1],P[2]); j=cl((u-.02)/.25) if z<-.12 else cl((z+.12)/.26); wal(c,a[0]+(b[0]-a[0])*ease(j),a[1]+(b[1]-a[1])*j-30*math.sin(j*math.pi),50,t,2 if z>.1 else 1,2 if z>.1 else 1,arms=1 if z>.1 else 2)
    tx(c,'US + UK + POLAND',108,48,16,CR)
    if z>.15: [R(c,164+round(math.cos(i*.7)*r),70+round(math.sin(i*.7)*r),3,3,(GO,PK,CY)[i%3]) for i in range(9) for r in(round(20+46*eo((z-.15)/.5)),) if z<.9]
def s_lab(c,t,u,d):
    sky(c,(LV,CY,CR),0,300); R(c,0,214,LW,180,(.45,.36,.62)); R(c,0,214,LW,3,K)
    def f(c): R(c,118,60,86,100,DT); R(c,122,64,78,92,K)
    ol(c,f)
    k=t>w(8,'reason')-.05; tx(c,'WHY?',161,120,32,MT) if k else [R(c,140+j*18,108,5,5,MT) for j in range(3)]
    man(c,58,262,t,0,WH,k=2,coat=1,glass=1,mood=1,arms=2); wal(c,140,214,44,t,1,1,look=(-1,-.5))
def lamp(c,x):
    def f(c): R(c,x,92,5,124,D); R(c,x-14,88,34,6,D); R(c,x-12,94,30,5,GO)
    ol(c,f)
def s_shrug(c,t,u,d):
    city(c,t); street(c); a=w(8,'shrug')-.08; z=t>a; man(c,92,262,t,0,PK,k=2,arms=1 if z else 2,mood=0,blink=1)
    if not z: wal(c,160,186,46,t,0,0,look=(-1,-.3),arms=2)
    else: q=t-a; wal(c,160+round(18*min(1,q*3)),min(244,186+round(300*q*q)),46,t,0,0,look=(-1,-.6),arms=2)
    if z: bub(c,92,80,'MEH.',32,1)
def s_thief(c,t,u,d):
    a=w(8,'thief')-.12; z=t>a; WL=(.55,.44,.62) if not z else (.93,.45,.36); R(c,0,0,LW,LH,WL); SHD=mix(WL,K,.18)
    for j in range(18): R(c,0,j*13,LW,1,SHD); [R(c,i*26+(j%2)*13,j*13,1,13,SHD) for i in range(9)]
    R(c,0,226,LW,160,(.24,.16,.34)); R(c,0,226,LW,3,K); sc=mix(WL,K,.72)
    # the shadow on the wall
    man(c,150,232,t,0,k=2,col=sc,arms=2 if not z else 0,flip=1)
    if z:
        g=lambda x,y,a_,b_,v=sc:R(c,x,y,a_,b_,v); q=eo((t-a)/.15); g(127,58,48,18*q); g(121,74,60,6); g(150,92,28,12,WL); [g(x,95,6,6,sc) for x in(154,166)]; 
        RR(c,176,128,44,66,sc,8); g(186,118,18,12); tx(c,'$',199,178,48,WL,sh=None); [g(128,136+i*14,46,6,mix(WL,K,.5)) for i in range(4)]
    man(c,62,262,t,0,PK,k=2,arms=2,mood=-1 if z else 0,blink=0); wal(c,128,190,46,t,-1 if z else 2,2,look=(-1,0) if not z else (1,-.5),arms=0)
    if z: [R(c,30+i*9+round(math.sin(t*40+i)),96-i%2*5,3,7,CY) for i in range(3)]
GR=F.DUR-.42
def s_you(c,t,u,d):
    if t>GR: return s_drop(c,t,0,1,1)
    city(c,t); street(c); e=ease((t-GR+.28)/.24); wal(c,HX,240,96 if t<GR-.05 else 84,t,1 if t<w(9,'what')-.05 else 0,1,look=(.6*math.sin(t*2.4),-1),arms=2)
    if e>0: hand(c,HX,round(-60+150*e))
    a=w(9,'you')-.1
    if t>a and t<w(9,'what')-.05: bub(c,108,120,'HEY! YOU!',32,0,GO)
    a=w(9,'what')-.05
    if t>a and e<=0:
        def f(c): RR(c,22,60,172,74,D,3)
        ol(c,f,CR); s=int((t-a)/.24)%2
        for i,x in enumerate(('EMAIL OWNER','KEEP IT')): tx(c,x,48,93+i*30,32,GO if s==i else CR,al=0); (R(c,34,80+i*30,3,11,GO),R(c,37,82+i*30,3,7,GO),R(c,40,84+i*30,3,3,GO)) if s==i else 0
F.S=[(0,s_drop),(L(1),s_rain),(w(1,'in')-.05,s_map),(L(2),s_desk),(w(2,'found')-.06,s_run),(L(3),s_inv),(L(4),s_two),(L(5),s_guess),(w(5,'even')-.05,s_econ),(L(6),s_mail),(w(6,'with')-.05,s_51),(L(7),s_94),(w(7,'seventy')-.35,s_72),(L(8),s_lab),(w(8,'keep')-.05,s_shrug),(w(8,'keep',1)-.05,s_thief),(L(9),s_you)]
WIPE=[F.S[i][0] for i in(1,3,5,6,7,9,11,13,16)]
MUS=dict(style='chip',bpm=150,hush=(DROP,L(1)-.02),low=((L(4),w(4,'thirteen')-.05),(L(8),w(8,'keep',1)-.05)),cut=.10,vol=.9)
SFX=[(DROP,'fall'),(DROP+.42,'thud'),(w(1,'seventeen'),'tick8'),(w(1,'forty'),'tick8'),(w(2,'front')+.1,'boing'),(w(2,'found'),'blip'),(w(2,'gotta'),'whoosh'),(w(3,'email')-.08,'blip'),(w(3,'key')-.1,'blip'),(w(4,'some',1)-.02,'blip'),(w(4,'thirteen')-.1,'coins'),(w(5,'kept')-.1,'blip'),(w(5,'wrong')-.05,'buzz'),(w(5,'wrong')+.33,'up'),(w(6,'forty'),'tick8'),(w(6,'fifty')-.2,'coins'),(w(7,'ninety')-.08,'up'),(w(7,'seventy')+.02,'coins'),(w(8,'shrug')+.3,'thud'),(w(8,'thief')-.12,'buzz'),(w(9,'what'),'blip'),(GR-.25,'whoosh')]
if __name__=='__main__': run(F)
