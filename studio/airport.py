from kit import *
F=Film('airport'); w,L=F.w,F.L
NAV=(.07,.16,.34); SKY=(.55,.82,.95); FLO=(.90,.93,.96); MINT=(.45,.88,.72)
F.cap=dict(F.cap,hi=(.45,1,.80),out=NAV)
def bag(c,x,y,k,col,r=0):
    with at(c,x,y,k,r):
        rr(c,-34,-128,68,60,16); c.set_source_rgb(*NAV); c.set_line_width(13); c.stroke()
        rr(c,-85,-85,170,130,22); fs(c,col,10,NAV); c.rectangle(-45,-85,16,130); c.rectangle(29,-85,16,130); c.set_source_rgb(*NAV); c.fill()
def hall(c,top=SKY,bot=(.80,.91,.97)):
    g=C.LinearGradient(0,0,0,1150); g.add_color_stop_rgb(0,*top); g.add_color_stop_rgb(1,*bot); c.set_source(g); c.paint()
    for i in range(6): line(c,[(i*230-40,-100),(i*230-40,820)],16,(.98,1,1),False)
    c.rectangle(-200,820,W+400,30); c.set_source_rgb(.98,1,1); c.fill(); c.rectangle(-200,850,W+400,1300); c.set_source_rgb(*FLO); c.fill()
def carousel(c,t,y=1090,bags=0,x0=0):
    rr(c,-60+x0,y,1200,150,75); fs(c,(.30,.36,.46),14,NAV); rr(c,-30+x0,y+28,1140,78,39); c.set_source_rgb(.18,.23,.32); c.fill()
    for i in range(12):
        x=((i*110+t*150)%1240)-80+x0; line(c,[(x,y+32),(x+26,y+100)],7,(.34,.41,.52))
    for i in range(bags):
        x=((i*300+t*150)%1260)-90+x0; bag(c,x,y+30,1,[ORG,RED,TEAL,VIO][i%4])
def plane(c,x,y,k,r=0):
    with at(c,x,y,k,r):
        c.move_to(-60,-10); c.line_to(-190,-150); c.line_to(-120,-150); c.line_to(70,-10); c.close_path(); fs(c,(.75,.83,.92),12,NAV)
        c.move_to(-250,-20); c.line_to(-320,-140); c.line_to(-255,-140); c.line_to(-180,-30); c.close_path(); fs(c,RED,12,NAV)
        rr(c,-300,-55,600,110,55); fs(c,(1,1,1),13,NAV)
        for i in range(7): rr(c,-170+i*52,-26,28,30,9); c.set_source_rgb(.30,.60,.85); c.fill()
        c.move_to(-40,20); c.line_to(-160,170); c.line_to(-85,170); c.line_to(90,20); c.close_path(); fs(c,(.85,.90,.96),12,NAV)
def clock(c,x,y,r,mins,k=1,col=(1,1,1)):
    with at(c,x,y,k):
        c.arc(0,0,r,0,7); fs(c,col,r*.09,NAV)
        c.move_to(0,0); c.arc(0,0,r*.84,-math.pi/2,-math.pi/2+2*math.pi*mins/12); c.close_path(); c.set_source_rgba(*RED,.35); c.fill()
        for i in range(12): a=i*math.pi/6; line(c,[(r*.76*math.cos(a),r*.76*math.sin(a)),(r*.88*math.cos(a),r*.88*math.sin(a))],r*.05,NAV)
        a=-math.pi/2+2*math.pi*mins/12; line(c,[(0,0),(r*.70*math.cos(a),r*.70*math.sin(a))],r*.09,RED); c.arc(0,0,r*.08,0,7); c.set_source_rgb(*NAV); c.fill()
def bubble(c,x,y,k,s,col=RED):
    if k<=0: return
    with at(c,x,y,k): rr(c,-78,-62,156,112,40); fs(c,(1,1,1),9,NAV); c.move_to(-20,46); c.line_to(-4,88); c.line_to(26,46); c.close_path(); c.set_source_rgb(1,1,1); c.fill(); text(c,s,0,26,78,col)
def s_land(c,t,u,d):
    g=C.LinearGradient(0,0,0,1300); g.add_color_stop_rgb(0,.30,.62,.90); g.add_color_stop_rgb(1,.85,.95,1); c.set_source(g); c.paint()
    for i,(x,y,k) in enumerate([(200,300,1),(850,520,1.3),(420,760,.8)]):
        with at(c,x-u*90*k,y,k):
            for a,b,r in((-70,0,50),(0,-25,70),(75,0,52)): c.arc(a,b,r,0,7); c.set_source_rgb(1,1,1); c.fill()
    c.rectangle(-200,1130,W+400,900); c.set_source_rgb(.36,.42,.50); c.fill()
    for i in range(8): rr(c,i*240-(u*500)%240-100,1200,130,16,8); c.set_source_rgb(1,1,1); c.fill()
    k=ease(u/d); plane(c,240+330*k,560+430*k,1.15,.16*(1-k)); 
    if k>.5: text(c,'as told in The New York Times, 2012',540,250,40,NAV)
def s_angry(c,t,u,d):
    hall(c); 
    for i,x in enumerate((190,540,890)): person(c,x+3*math.sin(t*20+i),700,.92,t,i,0); bubble(c,x+75,470,pop(t,F.w(0,'hated')+i*.15),['!','?!','!!'][i])
    carousel(c,t)
def s_staff(c,t,u,d):
    hall(c,(.98,.80,.45),(1,.93,.75)); carousel(c,t*2.2,1090,5)
    for i in range(3):
        k=back(cl((u-.15*i)/.3)); person(c,200+i*340,1500-790*k,.85,t,i+1,1)
        with at(c,200+i*340,1500-790*k-108,.85): c.arc(0,0,118,math.pi,0); c.close_path(); fs(c,BUT,12,NAV); rr(c,-140,-14,280,30,14); fs(c,BUT,12,NAV)
def s_eight(c,t,u,d):
    hall(c,MINT,(.88,.98,.93)); k=ease(u/.9); clock(c,540,560,300,12-4*k,pop(t,F.w(1,'wait')-.2)); text(c,f'{round(20-12*k)} MIN',540,1130,170,(1,1,1),NAV,34)
def s_keep(c,t,u,d):
    hall(c,(1,.55,.50),(1,.85,.80)); carousel(c,t,1090,2)
    for i,x in enumerate((190,540,890)): person(c,x+5*math.sin(t*26+i),700,.92,t,i,0); bubble(c,x+75,470+10*math.sin(t*9+i),1,['?!','!!','!'][i])
    n=int(cl(u/d)*37)+48; tag(c,540,260,f'COMPLAINTS: {n}',1,-.03,(1,1,1),66)
def bar(c,t,walk,kw,ks,y=700):
    X,wd=90,900; seg=wd/8
    rr(c,X-8,y-88,wd+16,176,34); fs(c,(1,1,1),12,NAV)
    a=walk*seg*kw; c.save(); rr(c,X,y-80,wd,160,28); c.clip(); c.rectangle(X,y-80,a,160); c.set_source_rgb(.20,.76,.58); c.fill(); c.rectangle(X+walk*seg,y-80,(8-walk)*seg*ks,160); c.set_source_rgb(*RED); c.fill()
    for i in range(1,8): line(c,[(X+i*seg,y-80),(X+i*seg,y+80)],5,(1,1,1),False)
    c.restore()
def walker(c,x,y,k,t,i=0,go=True):
    with at(c,x,y,k):
        for s in(-1,1): 
            a=.55*math.sin(t*11)*s if go else .08*s; line(c,[(0,250),(150*math.sin(a),250+190*math.cos(a))],52,NAV)
    person(c,x,y-(abs(math.sin(t*11))*10 if go else 0),k*.8,t,i,go)
def s_odd(c,t,u,d):
    full(c,(.93,.96,1)); 
    for i in range(20): line(c,[(-100,i*110),(1200,i*110)],3,(.82,.89,.96)); line(c,[(i*110,-100),(i*110,2000)],3,(.82,.89,.96))
    tw_,ts=F.w(3,'walking'),F.w(3,'standing'); text(c,'8 MINUTES',540,300,130,NAV); bar(c,t,1,ease((t-tw_)/.6),ease((t-ts)/1.0))
    if t<ts: walker(c,120+900*cl((t-tw_)/3)*.12,960,.62,t,0,t>tw_)
    else: walker(c,600,960,.62,t,0,False); clock(c,850,1000,95,(t*2.4)%12)
    k=pop(t,tw_+.3); 
    if k>0:
        with at(c,175,560,k): text(c,'WALK',0,0,72,(.10,.55,.40))
        with at(c,175,560,1): pass
    k=pop(t,ts+.2)
    if k>0:
        with at(c,600,560,k): text(c,'STAND 7',0,0,84,RED)
def mapv(c,t,k,run=None):
    full(c,(.12,.30,.36)); 
    for i in range(9):
        for j in range(16): c.arc(60+i*120,60+j*120,5,0,7); c.set_source_rgb(.18,.38,.44); c.fill()
    # terminal seen from above: gate slides away from the carousel
    gy=880-560*k; line(c,[(300,1110),(300,gy)],120,(.86,.92,.95)); 
    if k>.02: line(c,[(300,gy),(300+430*cl(k*2-.6),gy)],120,(.86,.92,.95))
    gx=300+430*cl(k*2-.6)
    rr(c,130,1010,820,240,50); fs(c,(.86,.92,.95),14,NAV); rr(c,560,1070,330,110,55); fs(c,(.30,.36,.46),10,NAV); text(c,'BAGS',725,1150,56,(1,1,1))
    with at(c,gx,gy,1+.06*math.sin(t*6)): rr(c,-120,-75,240,150,34); fs(c,BUT,13,NAV); text(c,'GATE',0,27,76,NAV)
    p=[(gx,gy+80),(300,gy),(300,1110),(540,1125)] if k>.4 else [(300,gy+80),(300,1110),(540,1125)]
    if gx>420: p[0]=(gx-130,gy)
    if run is not None:
        ds=[math.dist(p[i],p[i+1]) for i in range(len(p)-1)]; tot=sum(ds)
        for n in range(7):
            q=((run+n*.14)%1)*tot
            for i,dd in enumerate(ds):
                if q<=dd: f=q/dd; x=p[i][0]+(p[i+1][0]-p[i][0])*f; y=p[i][1]+(p[i+1][1]-p[i][1])*f; break
                q-=dd
            c.arc(x+12*math.sin(n*9),y+12*math.cos(n*5),25,0,7); fs(c,[ORG,RED,BLUE,GRN,VIO,PINK,TEAL][n],8,NAV)
def s_belt(c,t,u,d):
    hall(c,(.72,.76,.92),(.90,.92,.98)); carousel(c,t*.8,1090,4); k=pop(t,F.w(4,'speed')-.1); clock(c,540,560,230,(t*3)%12)
    if k>0:
        for a in(-.7,.7):
            with at(c,540,560,k,a): rr(c,-330,-34,660,68,30); fs(c,RED,12,NAV)
def s_move(c,t,u,d): mapv(c,t,ease((t-F.w(4,'moved'))/1.5))
def s_walk(c,t,u,d): mapv(c,t,1,u*.16); tag(c,780,640,'x6',pop(t,F.w(5,'six')),.08,BUT,190)
def s_there(c,t,u,d):
    hall(c,(.45,.88,.72),(.88,.98,.93)); carousel(c,t,1090,4)
    for i,x in enumerate((180,540,900)): person(c,x,700+10*math.sin(t*8+i),.92,t,i,1)
def s_zero(c,t,u,d):
    full(c,NAV); bar(c,t,6,1,1,420); text(c,'WALK 6',430,300,66,(.45,1,.80)); text(c,'STAND 2',875,300,66,PINK,maxw=210)
    t0=F.w(6,'complaints'); f=ease((t-t0-.1)/.8); hs=[1,.94,1.05,.98]+[.06]*3
    for i,h in enumerate(hs):
        hh=430*h*(cl((u-.05*i)/.2) if i<4 else 1); 
        if i>=4 and t<t0+.12*(i-4): continue
        c.rectangle(120+i*122,1190-hh,96,hh); fs(c,RED if i<4 else (.45,1,.80),8,(1,1,1))
    line(c,[(90,1195),(990,1195)],12,(1,1,1)); text(c,'COMPLAINTS',540,680,74,(1,1,1))
def s_brain(c,t,u,d):
    full(c,(1,.80,.32)); e=t>F.w(7,'empty')-.25
    for i in range(8):
        x,y=210+(i%4)*220,480+(i//4)*330; fil=i<6; k=pop(u,.05*i)
        with at(c,x,y,k*(1.12 if e and not fil else 1)):
            c.arc(0,0,92,0,7); fs(c,(1,1,1) if not(e and not fil) else RED,13,NAV)
            if fil: 
                with at(c,0,-22,.33): walker(c,0,0,1,t+i*.2,i)
            else: text(c,'...',0,8,88,NAV if not e else (1,1,1))
    text(c,'BUSY MINUTES' if not e else 'EMPTY MINUTES',540,300,100,NAV if not e else RED,maxw=900)
def s_lift(c,t,u,d):
    full(c,(.80,.74,.88)); c.rectangle(-200,1190,W+400,900); c.set_source_rgb(.48,.40,.60); c.fill()
    rr(c,120,330,390,860,20); fs(c,(.62,.68,.76),16,NAV); line(c,[(315,340),(315,1180)],10,NAV); rr(c,215,235,200,70,20); fs(c,NAV,8,NAV); text(c,'7',340,292,54,BUT); c.move_to(272,288); c.line_to(290,254); c.line_to(308,288); c.close_path(); c.set_source_rgb(*BUT); c.fill()
    rr(c,610,330,350,620,30); fs(c,(.70,.90,.97),20,BUT); c.save(); rr(c,620,340,330,600,24); c.clip()
    person(c,785,610,.85,t,0,1); c.move_to(640,940); c.line_to(800,330); c.line_to(870,330); c.line_to(710,940); c.close_path(); c.set_source_rgba(1,1,1,.30); c.fill(); c.restore()
    with at(c,650,1210,1): 
        rr(c,-210,95,340,900,130); fs(c,BLUE,14); rr(c,-85,40,90,95,20); fs(c,(.98,.76,.58),12); rr(c,-175,-225,270,290,125); fs(c,(.25,.13,.10),14)
F.S=[(0,s_land),(w(0,'passengers')-.05,s_angry),(L(1),s_staff),(w(1,'the',1)-.03,s_eight),(L(2),s_keep),(L(3),s_odd),(L(4),s_belt),(w(4,'they',1)-.05,s_move),(L(5),s_walk),(w(5,'and')-.05,s_there),(L(6),s_zero),(L(7),s_brain),(L(8),s_lift)]
MUS=dict(bpm=112,prog=[(43,[59,62,67,71]),(40,[59,64,67,71]),(48,[60,64,67,72]),(38,[57,62,66,69])],pat=[0,None,1,None,3,2,None,1],inst='marimba')
SFX=[(w(1,'wait'),'tick8'),(w(3,'walking'),'pop'),(w(3,'standing'),'pop'),(w(4,'speed'),'thud'),(w(5,'six'),'thud'),(w(6,'complaints')+.15,'fall'),(L(8)+.2,'ding')]+[(w(0,'hated')+i*.15,'pop') for i in range(3)]
if __name__=='__main__': run(F)
