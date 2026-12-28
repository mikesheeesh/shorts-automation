from kit import *
F=Film('franklin'); w,L=F.w,F.L
BK=(.10,.06,.07); AM=(1,.80,.42)
F.cap=dict(F.cap,hi=(1,.78,.28),lo=(1,.96,.86),out=BK); F.zoom=.045
def sky(c,a,b,sun=None):
    g=C.LinearGradient(0,0,0,1350); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.paint()
    if sun:
        x,y,r=sun
        for k,o in((2.6,.10),(1.9,.14),(1.35,.22),(1,1)): c.arc(x,y,r*k,0,7); c.set_source_rgba(1,.95,.74,o); c.fill()
def vign(c):
    g=C.RadialGradient(540,760,500,540,860,1350); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,.12,.03,.05,.75); c.set_source(g); c.paint()
def sil(c,col=BK): c.set_source_rgb(*col); c.fill()
def hills(c,y,col,s=1):
    c.move_to(-200,2100); c.line_to(-200,y)
    for i in range(8): c.curve_to(-200+i*200+70,y-s*(60+40*(i%3)),-200+i*200+130,y+s*(30-30*(i%2)),-200+(i+1)*200,y-s*20*(i%2))
    c.line_to(1400,2100); c.close_path(); sil(c,col)
def town(c,y,col,seed=1):
    q=random.Random(seed); x=-150
    while x<1250:
        a=q.randint(90,170); h=q.randint(110,260); c.rectangle(x,y-h,a,h+900); c.move_to(x-12,y-h); c.line_to(x+a/2,y-h-q.randint(50,120)); c.line_to(x+a+12,y-h); c.close_path(); c.rectangle(x+a*.68,y-h-90,20,70); sil(c,col)
        for i in range(2):
            if q.random()<.6: c.rectangle(x+18+i*42,y-h+38,22,34); c.set_source_rgba(1,.82,.42,.85); c.fill()
        x+=a+q.randint(-6,16)
def bust(c,x,y,k,who,face,flip=1,look=0,t=0,lean=0):
    """paper-cut profile facing right; face: calm angry smile"""
    c.save(); c.translate(x,y); c.scale(k*flip,k); c.rotate(lean+.012*math.sin(t*2.3))
    c.move_to(-210,1100); c.line_to(-200,420); c.curve_to(-205,290,-185,205,-75,165); c.line_to(-70,60); c.line_to(-60,-120)
    c.curve_to(-40,-200,60,-205,88,-130); c.curve_to(94,-108,90,-92,96,-80); c.curve_to(112,-52,130,-32,132,-22); c.curve_to(130,-8,106,-10,102,-4)
    if face=='smile': c.curve_to(112,8,106,14,90,16); c.curve_to(110,18,110,32,100,38)
    elif face=='angry': c.curve_to(108,8,104,18,84,24); c.curve_to(104,28,108,38,98,44)
    else: c.curve_to(112,6,112,14,94,18); c.curve_to(110,22,110,34,100,40)
    c.curve_to(110,62,96,90,66,88); c.curve_to(40,92,26,104,26,150); c.curve_to(70,185,150,205,178,300); c.curve_to(192,360,196,420,205,1100); c.close_path(); sil(c)
    if who=='ben':
        c.move_to(-10,-168); c.curve_to(-105,-175,-135,-90,-128,0); c.curve_to(-150,60,-140,135,-92,160); c.curve_to(-55,150,-40,100,-34,40); c.curve_to(-20,-20,-20,-90,-10,-168); c.close_path(); sil(c)
        for i in range(3): c.move_to(-112+i*20,-60+i*8); c.curve_to(-128+i*20,20,-116+i*20,70,-100+i*18,130); c.set_source_rgba(*AM,.75); c.set_line_width(5); c.stroke()
    else:
        for i in range(3): c.arc(-62,-40+i*52,38-i*3,0,7); sil(c); c.new_sub_path(); c.arc(-62,-40+i*52,20,.4,5.6); c.set_source_rgba(*AM,.75); c.set_line_width(5); c.stroke()
        c.move_to(-90,70); c.curve_to(-150,110,-170,190,-150,250); c.line_to(-115,240); c.curve_to(-120,180,-100,120,-70,90); c.close_path(); sil(c); c.move_to(-112,98); c.line_to(-165,70); c.line_to(-160,128); c.close_path(); c.move_to(-112,98); c.line_to(-75,60); c.line_to(-62,120); c.close_path(); sil(c)
        c.move_to(-178,-232); c.curve_to(-120,-110,100,-110,186,-214); c.curve_to(130,-222,95,-262,20,-268); c.curve_to(-60,-268,-110,-238,-178,-232); c.close_path(); sil(c); c.move_to(-150,-206); c.curve_to(-90,-122,80,-122,156,-192); c.set_source_rgba(*AM,.8); c.set_line_width(6); c.stroke()
    # cut-out eye, brow, cheek, collar
    c.set_source_rgb(*AM); c.save(); c.translate(62,-72); c.scale(1,.75 if (t+look)%3>.12 else .1); c.arc(0,0,15,0,7); c.restore(); c.fill(); c.arc(67,-72,7,0,7); sil(c)
    c.set_source_rgb(*AM); c.set_line_width(7); c.set_line_cap(C.LINE_CAP_ROUND)
    if face=='angry': c.move_to(38,-108); c.line_to(84,-88)
    elif face=='smile': c.move_to(40,-100); c.curve_to(52,-114,70,-112,82,-100)
    else: c.move_to(40,-104); c.line_to(82,-104)
    c.stroke()
    if who=='ben': c.arc(62,-70,28,0,7); c.move_to(34,-72); c.line_to(-14,-82); c.set_line_width(6); c.stroke()
    c.move_to(20,165); c.curve_to(50,200,40,240,75,262); c.move_to(20,165); c.curve_to(10,215,28,250,30,290); c.set_line_width(6); c.stroke()
    for i in range(3): c.arc(88,320+i*52,9,0,7); c.fill()
    c.restore()
def bub(c,x,y,a,b,k,tail=-1,col=(1,.95,.82)):
    c.save(); c.translate(x,y); c.scale(max(k,.001),max(k,.001)); rr(c,-a/2,-b/2,a,b,44); c.set_source_rgb(*col); c.fill(); c.move_to(tail*a*.22,b/2-6); c.line_to(tail*a*.40,b/2+70); c.line_to(tail*a*.05,b/2-6); c.close_path(); c.fill(); c.restore()
def book(c,x,y,k,r=0,op=0):
    with at(c,x,y,k,r): rr(c,-120,-155,240,310,16); sil(c); rr(c,-104,-140,212,280,8); c.set_source_rgb(.62,.13,.16); c.fill(); c.rectangle(-104,-140,30,280); c.set_source_rgb(.45,.08,.12); c.fill(); rr(c,-52,-105,140,210,6); c.set_source_rgb(*AM); c.set_line_width(7); c.stroke(); c.move_to(18,-50); c.line_to(52,0); c.line_to(18,50); c.line_to(-16,0); c.close_path(); c.set_source_rgb(*AM); c.fill()
def s_riv(c,t,u,d):
    sky(c,(.55,.10,.14),(1,.60,.25)); town(c,1040,(.42,.10,.13),3); bust(c,270,900,1.35,'ben','calm',1,0,t); bust(c,830,900,1.35,'riv','angry',-1,.8,t,.05*math.sin(t*14)*(t>w(0,"couldn't")))
    if t>w(0,"couldn't")-.1:
        z=t*7; c.new_path(); 
        for i in range(8): c.line_to(548+(38 if i%2 else -38)+8*math.sin(z*3+i),330+i*82)
        c.set_source_rgb(1,.95,.70); c.set_line_width(20); c.set_line_join(C.LINE_JOIN_MITER); c.stroke()
    vign(c)
def ask(c,t,mode,k):
    sky(c,(.96,.62,.26),(1,.86,.55)); hills(c,1160,(.72,.36,.18)); bust(c,300,1010,1.45,'ben','smile' if mode==2 else 'calm',1,0,t); bub(c,730,480,520,360,k,-1)
    if k>.5:
        if mode==0:
            c.new_path()
            for i in range(60): a=i*.55; c.line_to(730+(30+i*2.4)*math.cos(a),480+(18+i*1.7)*math.sin(a))
            c.set_source_rgb(*BK); c.set_line_width(12); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
        elif mode==1:
            for i in range(3):
                x,y,s=(600+i*130,480+20*(i%2),1+.1*math.sin(t*6+i)); 
                with at(c,x,y,s): c.move_to(0,50); c.curve_to(-85,-10,-50,-75,0,-32); c.curve_to(50,-75,85,-10,0,50); c.set_source_rgb(.80,.16,.22); c.fill()
        else: book(c,650,480,.85,-.08); text(c,'?',840,570,280,BK)
        if mode<2:
            q=eo((k-.5)*2); 
            with at(c,730,480,1,-.12): c.rectangle(-240,-15,480*q,30); c.set_source_rgb(.75,.10,.16); c.fill()
def s_arg(c,t,u,d): ask(c,t,0,back(cl(u/.25))); vign(c)
def s_flat(c,t,u,d): ask(c,t,1,back(cl(u/.25))); vign(c)
def s_fav(c,t,u,d): ask(c,t,2,back(cl(u/.3))); vign(c)
def s_book(c,t,u,d):
    sky(c,(.16,.08,.16),(.45,.20,.20)); 
    c.save(); c.translate(540,690); c.rotate(t*.2)
    for i in range(12): a=i*math.pi/6; c.move_to(0,0); c.line_to(1500*math.cos(a),1500*math.sin(a)); c.line_to(1500*math.cos(a+.2),1500*math.sin(a+.2)); c.close_path()
    c.set_source_rgba(1,.80,.42,.20); c.fill(); c.restore()
    for y in(420,980): c.rectangle(-200,y,1500,34); sil(c)
    q=random.Random(5); x=-60
    while x<1150:
        a=q.randint(44,84); h=q.randint(200,330)
        if not 370<x+a/2<710: c.rectangle(x,980-h,a,h); sil(c); c.rectangle(x+8,980-h+40,a-16,8); c.set_source_rgba(1,.8,.42,.5); c.fill()
        x+=a+5
    book(c,540,690,1.45,.03*math.sin(t*3)); vign(c)
def s_let(c,t,u,d):
    sky(c,(.96,.62,.26),(1,.86,.55)); 
    with at(c,520,730,1,-.03): rr(c,-370,-430,740,820,10); c.set_source_rgba(.2,.05,.05,.3); c.fill(); rr(c,-390,-450,740,820,10); c.set_source_rgb(1,.95,.80); c.fill(); font(c,1)
    k=cl(u/(d*.85)); pos=None
    for i in range(6):
        f=cl(k*6-i); y=390+i*105; ln=[540,600,500,580,420,300][i]
        if f>0:
            c.new_path()
            for j in range(int(70*f)+1): xx=215+ln*j/70; yy=y+13*math.sin(j*1.35)*(.6+.4*math.sin(j*.37+i))-j*.25; c.line_to(xx,yy); pos=(xx,yy)
            c.set_source_rgb(*BK); c.set_line_width(8); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
    if pos:
        with at(c,pos[0],pos[1],1,.5): c.move_to(0,0); c.curve_to(40,-160,10,-330,60,-470); c.curve_to(140,-330,120,-150,12,-40); c.close_path(); sil(c); c.move_to(6,-20); c.line_to(62,-430); c.set_source_rgb(*AM); c.set_line_width(5); c.stroke()
    vign(c)
def s_arr(c,t,u,d):
    sky(c,(.95,.45,.24),(1,.80,.48),(760,430,120)); hills(c,1010,(.62,.22,.18)); hills(c,1130,BK,.5); x=-250+1200*u/d*1.0; b=abs(math.sin(t*9))*26
    with at(c,x,1040-b,1.15):  # rider delivering the book
        c.save(); c.scale(1,.55); c.arc(0,0,150,0,7); c.restore(); sil(c); c.move_to(100,-50); c.line_to(205,-190); c.line_to(290,-160); c.line_to(285,-120); c.line_to(225,-115); c.line_to(150,30); c.close_path(); sil(c); c.move_to(205,-190); c.line_to(212,-230); c.line_to(232,-185); c.close_path(); sil(c)
        for s,p in((-95,0),(-70,2.6),(80,1.2),(105,3.9)): a=.75*math.sin(t*9+p); line(c,[(s,30),(s+75*math.sin(a),105),(s+130*math.sin(a)-20,165)],24,BK)
        c.move_to(-140,-30); c.curve_to(-250,-60,-260,20,-250,70); c.curve_to(-210,40,-190,10,-130,10); c.close_path(); sil(c)
        line(c,[(0,-60),(20,-190)],64,BK); c.arc(32,-262,44,0,7); sil(c); c.move_to(-45,-318); c.curve_to(-10,-270,75,-270,115,-314); c.curve_to(75,-322,60,-345,32,-346); c.curve_to(0,-345,-10,-320,-45,-318); c.close_path(); sil(c); line(c,[(20,-190),(110,-120)],26,BK); book(c,-65,-150,.34,-.2)
    vign(c)
def s_week(c,t,u,d):
    sky(c,(.24,.35,.42),(.62,.62,.50)); n=min(7,1+int(cl(u/1.1)*7)); f=(cl(u/1.1)*7)%1 if u<1.1 else 1
    with at(c,540,640,1): rr(c,-250,-270,500,560,20); sil(c); rr(c,-228,-150,456,418,10); c.set_source_rgb(1,.95,.80); c.fill(); text(c,'DAY',0,-180,78,AM); text(c,str(n),0,170,330,BK)
    if f<1:
        with at(c,540+260*f,520-280*f,1-.3*f,f*1.1): rr(c,-228,-60,456,418,10); c.set_source_rgba(1,.95,.80,1-f); c.fill()
    vign(c)
def s_note(c,t,u,d):
    sky(c,(.96,.62,.26),(1,.86,.55)); k=back(cl(u/.35)); book(c,360,700,1.2,-.12); 
    with at(c,680,820,k,.08): rr(c,-290,-190,580,380,16); c.set_source_rgba(.2,.05,.05,.35); c.fill(); rr(c,-305,-205,580,380,16); c.set_source_rgb(1,.96,.84); c.fill(); text(c,'THANK',-15,-20,130,BK); text(c,'YOU',-15,115,130,(.75,.12,.18))
    vign(c)
def s_meet(c,t,u,d):
    sm=t>w(4,'kindly')-.1; sky(c,(.95,.50,.24) if sm else (.62,.40,.30),(1,.84,.50),(540,560,170 if sm else 90)); town(c,1040,(.66,.30,.18),3); bust(c,270,930,1.35,'ben','smile' if sm else 'calm',1,0,t); bust(c,810,930,1.35,'riv','smile' if sm else 'calm',-1,.8,t); vign(c)
def s_life(c,t,u,d):
    sky(c,(.30,.14,.32),(1,.58,.32),(540,900,230)); hills(c,1060,BK,.45)
    for i in range(16): q=random.Random(i); a=.5+.5*math.sin(t*3+i); c.arc(q.uniform(40,1040),q.uniform(120,600),4+3*a,0,7); c.set_source_rgba(1,.95,.8,a); c.fill()
    for s,wh in((-1,'ben'),(1,'riv')): bust(c,540+s*150,905+5*math.sin(t*4+s),.55,wh,'smile',-s,s*.7,t)
    vign(c)
def head(c,t,s1,s2,k):
    sky(c,(.20,.42,.44),(.80,.78,.55)); 
    c.save(); c.translate(560,720); c.scale(3.1,3.1); c.move_to(-190,470); c.curve_to(-215,300,-185,205,-75,165); c.curve_to(-120,90,-165,30,-160,-60); c.curve_to(-150,-190,60,-215,88,-130); c.curve_to(94,-108,90,-92,96,-80); c.curve_to(112,-52,130,-32,132,-22); c.curve_to(130,-8,106,-10,102,-4); c.curve_to(112,6,112,14,94,18); c.curve_to(110,22,110,34,100,40); c.curve_to(110,62,96,90,66,88); c.curve_to(40,92,26,104,26,150); c.curve_to(70,185,150,205,178,300); c.line_to(188,470); c.close_path(); sil(c); c.restore()
    for x,y,r,s in((230,840,64,1),(360,890,50,-1)):
        with at(c,x,y,1,s*t*1.5): 
            for i in range(8): 
                with at(c,0,0,1,i*math.pi/4): c.rectangle(-r*.2,-r*1.28,r*.4,r*.5)
            c.set_source_rgb(*AM); c.fill(); c.arc(0,0,r,0,7); c.fill(); c.arc(0,0,r*.4,0,7); sil(c)
    text(c,s1[0],470,440,96,AM); text(c,s1[1],470,560,120 if not s2 else 96,AM)
    if s2: c.rectangle(190,520,560*k,20); c.set_source_rgb(.90,.22,.22); c.fill()
def s_why(c,t,u,d): head(c,t,('I DID HIM','A FAVOR'),None,0); vign(c)
def s_edit(c,t,u,d):
    a=w(5,'must'); 
    if t<a-.1: head(c,t,('I HATE','THIS GUY'),1,ease((t-w(5,'edits'))/.4) if t>w(5,'edits') else 0)
    else: head(c,t,('I LIKE','THIS GUY'),None,0)
    vign(c)
def s_side(c,t,u,d):
    sky(c,(.55,.20,.22),(1,.66,.34)); hills(c,1160,(.40,.12,.15)); k=back(cl(u/.3)); 
    with at(c,540,640,k): rr(c,-230,-130,460,300,24); c.set_source_rgb(*AM); c.fill(); c.rectangle(-30,-130,60,300); c.set_source_rgb(.75,.12,.18); c.fill(); c.rectangle(-255,-175,510,90); c.set_source_rgb(1,.88,.60); c.fill(); c.rectangle(-30,-175,60,90); c.set_source_rgb(.75,.12,.18); c.fill()
    q=cl((t-w(6,"don't"))/.25)
    if t>w(6,"don't"):
        for a in(-.7,.7):
            with at(c,540,640,1,a): c.rectangle(-330*q,-26,660*q,52); sil(c)
    vign(c)
def s_small(c,t,u,d):
    sky(c,(.96,.62,.26),(1,.88,.60),(540,500,150)); hills(c,1160,(.72,.36,.18)); bust(c,250,1010,1.3,'ben','smile',1,0,t); bust(c,860,1010,1.3,'riv','smile',-1,.8,t); k=back(cl(u/.3)); bub(c,540,390,660,250,k,-1)
    if k>.5: text(c,'CAN I BORROW',540,385,72,BK); text(c,'A PEN?',540,470,84,(.75,.12,.18))
    vign(c)
F.S=[(0,s_riv),(L(1),s_arg),(w(1,'he',1)-.05,s_flat),(w(1,'he',2)-.05,s_fav),(L(2),s_book),(w(2,'franklin')-.05,s_let),(L(3),s_arr),(w(3,'a',2)-.05,s_week),(w(3,'he')-.05,s_note),(L(4),s_meet),(w(4,'they',1)-.05,s_life),(L(5),s_why),(w(5,'so')-.05,s_edit),(L(6),s_side),(w(6,'ask')-.05,s_small)]
MUS=dict(bpm=96,prog=[(43,[55,59,62,67]),(38,[57,62,66,69]),(40,[55,59,64,67]),(36,[55,60,64,67])],pat=[0,1,2,3,2,1,2,1],inst='harpsi')
SFX=[(w(0,"couldn't"),'thud'),(L(1)+.2,'whoosh'),(w(1,'favor'),'ding'),(w(3,'a',2)+.05,'tick8'),(w(3,'he')+.1,'thud'),(w(4,'kindly'),'ding'),(w(5,'edits'),'whoosh'),(w(5,'must'),'ding'),(w(6,"don't"),'thud'),(w(6,'ask'),'pop')]
if __name__=='__main__': run(F)
