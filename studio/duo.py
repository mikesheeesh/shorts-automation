"""Ronaldo/Messi story acted by the channel's own duo: Blaze (runs) and Sage (walks). They must NOT look like real players."""
from kit import *
F=Film('football'); w,L=F.w,F.L
NV=(.07,.08,.20); YEL=(1,.82,.18); WHT=(1,1,1); SKYA=(.24,.62,.98); SKYB=(.72,.92,1); G1=(.28,.76,.36); G2=(.23,.69,.32); PUR=(.45,.30,.85); FIRE=(1,.45,.12); GRY=(.62,.68,.78)
F.cap=dict(F.cap,hi=YEL,lo=WHT,out=NV,ow=30); F.zoom=.03
WHO=dict(blaze=dict(sk=(1,.80,.66),kit=FIRE,sh=WHT,so=FIRE,bo=(.15,.75,.60)),sage=dict(sk=(.50,.32,.22),kit=PUR,sh=NV,so=PUR,bo=YEL),coach=dict(sk=(.93,.70,.54),kit=GRY,sh=(.35,.40,.52),so=WHT,bo=NV))
HEADP=[0,0]
def ol(c,pts,lw,col,o=13): line(c,pts,lw+o,NV); line(c,pts,lw,col)
def face(c,x,y,k,who,mood='smile',look=(0,0),t=0,r=0,eyes=None):
    """head, radius about 100. mood: smile grin focus wow calm"""
    P=WHO[who]; sk=P['sk']
    with at(c,x,y,k,r):
        dx=14+look[0]*8
        if who=='sage':
            for i in range(9): a=math.pi*(1.02+i*.12); c.arc(96*math.cos(a),-14+96*math.sin(a),26,0,7); fs(c,(.10,.07,.10),9,NV)
            for i in range(5): ol(c,[(-20+i*10,-100),(-52+i*26,-165-12*math.sin(i*1.57))],20,(.13,.09,.12),8)
            rr(c,-34,-122,68,26,12); fs(c,YEL,8,NV)
        if who=='blaze':
            for i in range(12): a=math.pi*(.93+i*.104); c.arc(100*math.cos(a),-26+98*math.sin(a),36+5*(i%3),0,7); fs(c,(.86,.26,.10),10,NV)
        c.arc(-84,18,22,0,7); fs(c,sk,9,NV)
        rr(c,-92,-92,190,196,88); fs(c,sk,11,NV)
        if who=='blaze':
            for i in range(7): c.arc(-78+i*28,-84+8*(i%2),26,0,7); c.set_source_rgb(.93,.33,.13); c.fill()
            c.rectangle(-91,-64,188,26); fs(c,(.15,.75,.60),7,NV)
            for i,(a,b) in enumerate([(-34,36),(-20,46),(-46,48),(66,36),(78,46)]): c.arc(a+dx*.4,b,4.5,0,7); c.set_source_rgb(.85,.50,.36); c.fill()
        elif who=='sage':
            for i in range(6): ol(c,[(-76+i*30,-66),(-70+i*27,-98)],16,(.16,.11,.14),6)
        else:
            c.arc(0,-46,97,math.pi*1.0,0); c.close_path(); fs(c,(.35,.40,.52),10,NV); rr(c,10,-62,118,22,11); fs(c,(.28,.32,.44),8,NV)
        bl=(t+len(who)*.4)%3.1<.11
        for s in(-1,1):
            ex,ey=dx+s*36,-6; h=26 if mood!='calm' else 19
            if mood=='wow': h=34
            if bl or mood=='shut': c.arc(ex,ey-6,20,.3,math.pi-.3); c.set_source_rgb(*NV); c.set_line_width(8); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
            else:
                c.save(); c.translate(ex,ey); c.scale(1,h/22); c.arc(0,0,22,0,7); c.restore(); fs(c,WHT,6,NV)
                c.arc(ex+look[0]*10,ey+look[1]*9,12,0,7); c.set_source_rgb(*NV); c.fill(); c.arc(ex+look[0]*10-4,ey+look[1]*9-5,4.5,0,7); c.set_source_rgb(1,1,1); c.fill()
                if mood=='calm': c.rectangle(ex-25,ey-32,50,18); c.set_source_rgb(*sk); c.fill(); line(c,[(ex-22,ey-14),(ex+22,ey-14)],7,NV)
            if who=='sage': c.new_path(); c.arc(ex,ey,33,0,7); c.set_source_rgb(.20,.85,.80); c.set_line_width(9); c.stroke()
            by=-42 if mood not in('wow',) else -56; q=-8*s if mood in('focus',) else 5*s; line(c,[(ex-19,by-q),(ex+19,by+q)],11,(.60,.16,.07) if who=='blaze' else (.10,.07,.10))
        if who=='sage': line(c,[(dx-4,-6),(dx+4,-6)],9,(.20,.85,.80))
        c.arc(dx+6,24,11,-.6,2.4); c.set_source_rgb(*NV); c.set_line_width(7); c.stroke()
        if who=='coach': c.move_to(dx-44,58); c.curve_to(dx-30,30,dx+34,30,dx+50,58); c.curve_to(dx+20,48,dx-14,48,dx-44,58); fs(c,(.45,.25,.12),7,NV)
        elif mood=='grin': c.arc(dx+3,46,36,0,math.pi); c.close_path(); fs(c,(.62,.12,.16),8,NV); c.rectangle(dx-26,48,58,12); c.set_source_rgb(1,1,1); c.fill()
        elif mood=='wow': c.save(); c.translate(dx+3,66); c.scale(.8,1); c.arc(0,0,19,0,7); c.restore(); fs(c,(.62,.12,.16),8,NV)
        elif mood=='focus': line(c,[(dx-16,62),(dx+26,58)],9,NV)
        else: c.arc(dx+3,42,27,.35,math.pi-.35); c.set_source_rgb(*NV); c.set_line_width(9); c.set_line_cap(C.LINE_CAP_ROUND); c.stroke()
def toon(c,x,y,k,pose,who,mood='smile',look=(1,0),t=0,flip=1,a=1):
    """x,y is the hip; feet are about 190*k below. pose as in football.py"""
    P=WHO[who]; p=[math.radians(q) for q in pose]
    if a<1: c.push_group()
    with at(c,x,y,k):
        c.scale(flip,1); d=lambda o,an,l:(o[0]+l*math.sin(an),o[1]+l*math.cos(an)); R=lambda q:(q[0]*math.cos(p[8])-q[1]*math.sin(p[8]),q[0]*math.sin(p[8])+q[1]*math.cos(p[8]))
        sh=R((0,-122)); hd=R((6,-222))
        def arm(th,f): e=d(sh,th+0,62); h=d(e,f,56); ol(c,[sh,e],36,P['kit']); ol(c,[e,h],27,P['sk']); c.arc(*h,19,0,7); fs(c,P['sk'],8,NV)
        def leg(th,s,ox):
            hp=(ox,0); kn=d(hp,th,92); an=d(kn,s,84); ol(c,[kn,an],34,P['so']); ol(c,[hp,kn],42,P['sk']); m=d(hp,th,52); ol(c,[hp,m],58,P['sh'])
            with at(c,an[0],an[1],1,-s*.9): rr(c,-24,-14,76,36,17); fs(c,P['bo'],9,NV)
        arm(p[4],p[5]); leg(p[0],p[1],-12); leg(p[2],p[3],12)
        c.save(); c.rotate(p[8]); c.move_to(-46,-128); c.curve_to(-30,-152,30,-152,46,-128); c.line_to(42,14); c.line_to(-42,14); c.close_path(); fs(c,P['kit'],12,NV)
        if who=='blaze': c.rectangle(-41,-78,82,20); c.set_source_rgb(1,1,1); c.fill()
        if who=='sage': c.move_to(-42,-40); c.line_to(42,-92); c.line_to(42,-70); c.line_to(-42,-18); c.close_path(); c.set_source_rgb(*YEL); c.fill()
        if who=='coach': line(c,[(0,-138),(0,8)],7,NV)
        c.restore(); face(c,hd[0],hd[1],.86,who,mood,look,t,p[8]*.6); HEADP[:]=c.user_to_device(*hd); arm(p[6],p[7])
    if a<1: c.pop_group_to_source(); c.paint_with_alpha(a)
def lerp(a,b,k): return [p+(q-p)*k for p,q in zip(a,b)]
STAND=(8,3,-8,-2,24,14,-24,-10,0); READY=(18,-14,-26,-44,48,96,-40,30,6); KICKB=(10,4,-55,-120,60,80,-50,-30,-8); KICKF=(-6,-4,75,68,-60,-30,60,90,-14); VOL=(-12,-26,86,80,-95,-70,95,60,-34); WIN=(20,-25,-34,-70,118,160,-118,-160,0)
def run_(t,s=9,amp=1): q=math.sin(t*s)*amp; r=math.cos(t*s)*amp; return (48*q,48*q-38-34*max(0,-r),-48*q,-48*q-38-34*max(0,r),-46*q,-46*q+70,46*q,46*q+70,10*amp)
def walk_(t): q=math.sin(t*4.4); r=math.cos(t*4.4); return (24*q,24*q-8-12*max(0,-r),-24*q,-24*q-8-12*max(0,r),-18*q,-14*q+10,18*q,14*q+10,1)
def ball(c,x,y,r,a=1,rot=0):
    if a<1: c.push_group()
    with at(c,x,y,1,rot):
        c.arc(0,0,r,0,7); fs(c,WHT,r*.2,NV); c.save(); c.arc(0,0,r*.95,0,7); c.clip(); c.set_source_rgb(*NV)
        for i in range(6):
            q=(i-1)*2*math.pi/5 if i else 0; ox,oy=(0,0) if not i else (r*.95*math.cos(q),r*.95*math.sin(q)); c.new_path(); [c.line_to(ox+r*.33*math.cos(j*1.2566+.3),oy+r*.33*math.sin(j*1.2566+.3)) for j in range(5)]; c.close_path(); c.fill()
        c.restore()
    if a<1: c.pop_group_to_source(); c.paint_with_alpha(a)
def goal(c,x,y,b=0):
    for i in range(10): u=x+i*36; c.move_to(u,y-450); c.curve_to(u+80*b,y-310,u+110*b,y-150,u,y); c.set_source_rgba(1,1,1,.75); c.set_line_width(5); c.stroke()
    for i in range(11): v=y-i*44; c.move_to(x,v); c.curve_to(x+110+90*b,v-12*b,x+220+90*b,v-12*b,x+324,v); c.set_source_rgba(1,1,1,.75); c.set_line_width(5); c.stroke()
    ol(c,[(x,y),(x,y-450),(x+336,y-450),(x+336,y)],20,WHT)
def hall(c):
    g=C.LinearGradient(0,0,0,1190); g.add_color_stop_rgb(0,.30,.36,.72); g.add_color_stop_rgb(1,.55,.70,.95); c.set_source(g); c.paint()
    for i in range(6): c.rectangle(i*220-60,-200,110,1400); c.set_source_rgba(1,1,1,.06); c.fill()
    for x in(170,540,910):
        c.move_to(x-70,150); c.line_to(x+70,150); c.line_to(x+300,1190); c.line_to(x-300,1190); c.close_path(); c.set_source_rgba(1,1,.80,.16); c.fill(); rr(c,x-110,95,220,70,24); fs(c,NV,8,NV)
        for j in range(3): c.arc(x-66+j*66,130,25,0,7); c.set_source_rgb(1,1,.82); c.fill()
    c.rectangle(-200,1185,1500,1000); fs(c,G1,12,NV)
    for i in range(6): c.rectangle(i*260-150,1191,130,900); c.set_source_rgb(*G2); c.fill()
def night(c,eyes=True,a=.86,look=(0,0),t=0,hit=1):
    hx,hy=c.device_to_user(*HEADP); c.set_source_rgba(.02,.03,.10,a); c.paint()
    if eyes:
        o=.12 if t%2.3<.12 else 1
        for s in(-1,1): 
            c.save(); c.translate(hx+14+s*32,hy-6); c.scale(1,1.2*o); c.arc(0,0,22,0,7); c.restore(); c.set_source_rgb(1,1,1); c.fill(); c.arc(hx+14+s*32+look[0]*9,hy-6+look[1]*9,11*o,0,7); c.set_source_rgb(*NV); c.fill()
def arc(k,p0,p1,h): return p0[0]+(p1[0]-p0[0])*k,p0[1]+(p1[1]-p0[1])*k-4*h*k*(1-k)
def dash(c,f,a,b,col,lw=11):
    for i in range(int(26*a),int(26*b)):
        if i%2==0: line(c,[f(i/26),f((i+1)/26)],lw,col)
OP=lambda q:arc(.35+.62*q,(150,1120),(590,900),500)
def s_lights(c,t,u,d):
    off=w(0,'off'); hall(c); goal(c,715,1190); q=cl(t/1.5); lk=(-.8,-.8)
    toon(c,420,985-60*math.sin(math.pi*cl((t-.65)/1.6)),1.08,lerp(READY,VOL,ease((t-.75)/.7)),'blaze','focus' if t<off else 'wow',lk,t+1); ball(c,*OP(q),38,1,t*5)
    k=t-off
    if k>0 and not(.05<k<.10): night(c,True,.86,(.2,-.6),1)
def s_scored(c,t,u,d):
    on=u>.62; hall(c); b=max(0,math.sin(cl((u-.2)/.55)*math.pi)); goal(c,715,1190,b); q=cl(u/.24)
    if not on: toon(c,420,930,1.08,VOL,'blaze','focus',(1,0),t)
    else: toon(c,400,960-90*abs(math.sin((u-.62)*6.5)),1.15,WIN,'blaze','grin',(0,0),t)
    ball(c,590+290*q,895+230*cl(q),38,1,t*9)
    if not on: night(c,True,.80,(1,0),1)
    else:
        with at(c,540,400,back(cl((u-.62)/.2)),-.05): text(c,'GOAL!',0,0,270,YEL,NV,40)
def s_test(c,t,u,d):
    hall(c); hit=w(1,'crosses'); goal(c,730,1190); q=(t-hit)/.18; f=lambda k:arc(k,(250,1140),(600,860),560)
    toon(c,560,985+5*math.sin(t*9),1.0,READY,'blaze','smile' if q<0 else 'focus',(-1,-.2 if q<0 else -.8),t,-1); toon(c,165,985,1.0,lerp(STAND,KICKB,ease((t-hit+.55)/.35)) if q<-.6 else lerp(KICKB,KICKF,cl(q+.8)),'coach','smile',(1,0),t)
    ball(c,*f(.62*cl((t-hit)/1.5)),36,1,t*6)
    if t<w(1,'a')-.05: tag(c,540,420,'2011',pop(u,.2),-.04,YEL,150)
def s_black(c,t,u,d):
    hall(c); goal(c,730,1190); toon(c,540,985,1.15,STAND,'blaze','wow',(0,0),t); night(c,True,.95,(.8*math.sin(t*7),-.4),t); k=pop(u,.3)
    if k>0:
        with at(c,540,480,k*(1+.05*math.sin(t*7))): text(c,'?',0,70,260,YEL,NV,20)
def s_brain(c,t,u,d):
    bg(c,(.99,.62,.30),(.80,.22,.20)); rays(c,540,820,t,WHT,.10); face(c,520,960,2.75,'blaze','shut',(0,0),1.0)
    f=lambda k:(60+880*k,560-1000*k*(1-k)+60*k); k=ease((t-w(2,'finished')+.1)/1.1); on=t>w(2,'finished')-.1; s=cl(u/.8)*.45; dash(c,f,0,.45,WHT,14); dash(c,f,.45,.45+.55*k,YEL,18)
    x,y=f(.45+.55*k if on else s); ball(c,x,y,56,1 if not on else .75,t*4)
    if on: c.new_path(); c.arc(x,y,78,0,7); c.set_source_rgb(*YEL); c.set_line_width(10); c.set_dash([18,14]); c.stroke(); c.set_dash([])
def s_clue(c,t,u,d):
    bg(c,(.55,.78,1),(.22,.40,.86)); c.rectangle(-200,1165,1500,900); fs(c,G1,12,NV); a,b=w(3,'hips'),w(3,'legs'); toon(c,520,850,1.72,lerp(STAND,KICKB,ease(u/2.2)),'coach','focus',(1,.3),t); ball(c,790,1140,54)
    if t>a-.1: k=pop(t,a-.1); c.new_path(); c.arc(520,850,125*k,0,7); c.set_source_rgb(*YEL); c.set_line_width(17); c.stroke(); tag(c,860,790,'HIPS',k,.05,YEL,80)
    if t>b-.05: tag(c,170,1080,'LEGS',pop(t,b-.05),-.05,YEL,80)
def pitch(c):
    full(c,G1)
    for i in range(6): c.rectangle(-200,i*320-60,1500,160); c.set_source_rgb(*G2); c.fill()
    for p in([(70,130),(1010,130),(1010,1290),(70,1290),(70,130)],[(70,710),(1010,710)],[(290,130),(290,330),(790,330),(790,130)]): line(c,p,9,WHT)
    c.new_path(); c.arc(540,710,135,0,7); c.set_source_rgb(1,1,1); c.set_line_width(9); c.stroke()
R_=random.Random(8); PL=[(R_.uniform(150,930),R_.uniform(250,1170),R_.uniform(0,6),R_.uniform(1.6,2.6),i%2) for i in range(15)]
def mini(c,x,y,col,r=30): c.arc(x+4,y+10,r,0,7); c.set_source_rgba(0,0,0,.2); c.fill(); rr(c,x-r*1.25,y-r*.6,r*2.5,r*1.2,r*.6); fs(c,col,8,NV); c.arc(x,y,r*.62,0,7); fs(c,(.35,.22,.15),7,NV)
def others(c,t):
    for x,y,p,s,m in PL: mini(c,x+95*math.sin(t*s+p),y+80*math.cos(t*s*1.3+p),(.95,.30,.35) if m else (.30,.60,1))
def sagem(c,x,y,t,lab=True):
    c.new_path(); c.arc(x,y,86+6*math.sin(t*6),0,7); c.set_source_rgba(*YEL,.55); c.fill(); face(c,x,y,.60,'sage','calm',(math.sin(t*2.6),0),t)
def s_pitch(c,t,u,d): pitch(c); others(c,t); sagem(c,480,780,t)
def s_half(c,t,u,d):
    g=C.LinearGradient(0,0,0,1000); g.add_color_stop_rgb(0,*SKYA); g.add_color_stop_rgb(1,*SKYB); c.set_source(g); c.paint(); c.rectangle(-200,900,1500,1200); fs(c,G1,12,NV)
    for i in range(8): x=(i*200-t*110)%1500-200; c.rectangle(x,907,100,700); c.set_source_rgb(*G2); c.fill()
    for i in range(9): x=(i*170-t*60)%1500-200; c.arc(x,860,46,math.pi,0); c.set_source_rgba(1,1,1,.35); c.fill()
    toon(c,540,760,1.15,walk_(t),'sage','calm',(.9*math.sin(t*2),0),t); a=w(4,'almost'); f=ease((t-a+.1)/1.0); text(c,'WORLD CUP 2026',540,250,72,WHT,NV,16)
    rr(c,100,1005,880,96,48); fs(c,WHT,10,NV); c.save(); rr(c,106,1011,868,84,42); c.clip(); c.rectangle(106,1011,868*.47*f,84); c.set_source_rgb(*PUR); c.fill(); c.restore()
    if f>0: text(c,f'{round(47*f)}% WALKING',540,1212,92,YEL,NV,22)
def s_most(c,t,u,d):
    bg(c,(.62,.48,1),(.28,.14,.62)); rays(c,540,760,t,WHT,.12)
    for i,(x,h) in enumerate([(250,150),(830,110),(540,250)]): rr(c,x-140,1200-h,280,h+300,18); fs(c,[GRY,(.85,.55,.30),YEL][i],12,NV)
    for x,h,q in((250,150,0),(830,110,2)): toon(c,x,1200-h-178,.82,STAND,'coach','focus',(1 if q==0 else -1,-.4),t+q)
    toon(c,540,1200-250-215,.98,lerp(STAND,WIN,.0),'sage','smile',(0,0),t); text(c,'1',540,1115,140,NV); text(c,'WALKED THE MOST',540,215,92,WHT,NV,22,maxw=940); text(c,'outfield players, share of distance',540,282,42,WHT)
def s_read(c,t,u,d):
    bg(c,(.36,.86,.70),(.08,.45,.46)); r=t<w(5,"he's"); lx=math.sin(t*3.4); face(c,520,860,3.0,'sage','calm' if r else 'smile',(lx if not r else .1,0),t if not r else 1)
    if not r:
        for s in(-1,1):   # the pitch in his glasses
            ex,ey=520+3*(14+lx*8+s*36),860-18; c.save(); c.new_path(); c.arc(ex,ey,84,0,7); c.clip(); c.set_source_rgba(*G1,.42); c.paint()
            for i in range(3): line(c,[(ex-90,ey-50+i*48),(ex+90,ey-50+i*48)],4,WHT)
            for i in range(4): c.arc(ex-60+((i*47+t*60)%140),ey-40+i*28,9,0,7); c.set_source_rgb(*((.95,.3,.35) if i%2 else (.3,.6,1))); c.fill()
            c.restore()
    tag(c,540,275,'RESTING' if r else 'READING',1,-.03,GRY if r else YEL,120)
    if r and t>w(5,'resting'): line(c,[(230,290),(230+620*ease((t-w(5,'resting'))/.25),260)],22,RED)
def s_ask(c,t,u,d):
    pitch(c); b,g=w(6,"where's",1)-.05,w(6,'where',2)-.05; x,y=330,1020; mv=ease((t-g)/1.0) if t>g else 0
    for i,(a,e) in enumerate([(300,690),(430,560),(720,600),(850,740)]):
        a2=a+(150*mv if i<2 else 40*mv)
        if t<b: c.new_path(); c.arc(a,e,72*pop(u,.12*i),0,7); c.set_source_rgb(*YEL); c.set_line_width(11); c.stroke()
        mini(c,a2,e,(.95,.30,.35),36)
    if t>=b:
        gx=575-280*mv; c.save(); c.translate(gx,600); c.scale(1,1.25); c.arc(0,0,92,0,7); c.restore(); c.set_source_rgba(*YEL,.55+.2*math.sin(t*9)); c.fill_preserve(); c.set_source_rgb(1,1,1); c.set_line_width(9); c.set_dash([20,15]); c.stroke(); c.set_dash([])
        if t>g: text(c,'NEXT',gx+10,440,84,YEL,NV,20); f=lambda k:(x+(gx-x)*k,y+(680-y)*k); dash(c,f,.25,.25+.75*ease((t-g-.4)/.6),YEL,16)
    sagem(c,x,y,t)
def s_two(c,t,u,d):
    c.rectangle(-200,-200,1500,900); c.set_source_rgb(1,.72,.25); c.fill()
    for i in range(8): x=1100-((t*1000+i*190)%1500); line(c,[(x,200+i*58),(x+150,200+i*58)],12,(1,.86,.55))
    toon(c,540,470,.98,run_(t,13),'blaze','grin',(1,0),t)
    c.rectangle(-200,700,1500,1500); c.set_source_rgb(*((.55,.45,.95) if t>w(7,'one',1)-.05 else NV)); c.fill()
    if t>w(7,'one',1)-.05: toon(c,540,1112,.90,walk_(t),'sage','calm',(math.sin(t*3),0),t)
    line(c,[(-200,700),(1300,700)],18,WHT)
def s_ahead(c,t,u,d):
    g=C.LinearGradient(0,0,0,1000); g.add_color_stop_rgb(0,*SKYA); g.add_color_stop_rgb(1,*SKYB); c.set_source(g); c.paint(); c.rectangle(-200,1030,1500,1000); fs(c,G1,12,NV); k=ease((t-w(7,'a')+.1)/.9)
    for j in (1,2,3): toon(c,200+610*k*j/3,850,.92,run_(t+j*.12,9),'blaze','focus',(1,0),t,1,(.30,.50,1)[j-1] if j<3 else .35+.65*k)
    toon(c,200,850,.92,run_(t,9),'blaze','focus',(1,0),t); text(c,'NOW',200,1180,76,WHT,NV,18); 
    if k>.6: text(c,'NEXT',810,1180,76,YEL,NV,18)
    text(c,'SAME TRICK' if t<w(7,'they') else 'PLAYING AHEAD',540,350,104,YEL,NV,24,maxw=920)
def s_now(c,t,u,d):
    bg(c,(.99,.62,.30),(.80,.22,.20)); f=lambda k:arc(k,(60,900),(1000,560),330); q=.16+.14*u/d; dash(c,f,0,q,WHT,13); x,y=f(q); face(c,560,980,2.4,'blaze','focus',(-.9,-.7),t); ball(c,x,y,62,1,t*4)
    if t>w(8,'show')-.05:
        with at(c,680,420,back(cl((t-w(8,'show')+.05)/.25))): text(c,'NOW',0,0,200,WHT,NV,32)
def s_next(c,t,u,d):
    if u>d-.55:   # last beat is the opening frame, so the Short loops
        hall(c); goal(c,715,1190); toon(c,420,985,1.08,READY,'blaze','focus',(-.8,-.8),1); ball(c,*OP(0),38,1,0); return
    bg(c,(.62,.48,1),(.28,.14,.62)); f=lambda k:arc(k,(60,900),(1000,560),330); m=.3+.6*ease(u/.6); dash(c,f,0,.3,WHT,13); dash(c,f,.3,m,YEL,17); face(c,430,990,2.4,'sage','smile',(1,-.7),t); ball(c,*f(.3),56,.45); x,y=f(m); ball(c,x,y,62); c.new_path(); c.arc(x,y,90,0,7); c.set_source_rgb(*YEL); c.set_line_width(11); c.set_dash([22,16]); c.stroke(); c.set_dash([])
    with at(c,480,330,back(cl(u/.25))): text(c,'NEXT',0,0,200,YEL,NV,32)
def over(c,t):
    if t>L(1): text(c,'acted by Blaze and Sage, original characters',540,1560,32,WHT,NV,8)
F.over=over
F.S=[(0,s_lights),(w(0,'ronaldo')+.15,s_scored),(L(1),s_test),(w(1,'then')-.03,s_black),(L(2),s_brain),(L(3),s_clue),(L(4),s_pitch),(w(4,'at',1)-.05,s_half),(L(5),s_most),(w(5,'but')-.05,s_read),(L(6),s_ask),(L(7),s_two),(w(7,'same')-.05,s_ahead),(L(8),s_now),(w(8,'great')-.05,s_next)]
if __name__=='__main__': run(F)
