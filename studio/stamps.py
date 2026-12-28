from kit import *
F=Film('stamps'); w,L=F.w,F.L
PAP=(.97,.93,.85); BLU=(.13,.27,.62); PNK=(.95,.33,.45); DK=(.13,.13,.25)
F.cap=dict(F.cap,hi=(1,.88,.30),lo=(1,1,1),out=DK)
rg=random.Random(2); SP=[(rg.uniform(0,W),rg.uniform(0,H),rg.uniform(1,3.5)) for _ in range(260)]
def paper(c,col):
    full(c,col); 
    for x,y,r in SP: c.arc(x,y,r,0,7); c.set_source_rgba(0,0,0,.06); c.fill()
def drop(c,x,y,r,col):
    c.move_to(x,y-r*1.15); c.curve_to(x+r*.35,y-r*.45,x+r*.85,y-r*.05,x+r*.8,y+r*.3); c.arc(x,y+r*.28,r*.8,0,math.pi); c.curve_to(x-r*.85,y-r*.05,x-r*.35,y-r*.45,x,y-r*1.15); c.set_source_rgb(*col); c.fill()
def stamp(c,x,y,r,k,rot=0,col=PNK):
    if k<=0: return
    with at(c,x,y,1+1.2*(1-cl(k)),rot): c.arc(0,0,r,0,7); c.set_source_rgba(*col,cl(k)); c.set_line_width(r*.14); c.stroke(); c.arc(0,0,r*.80,0,7); c.set_source_rgba(*col,cl(k)*.16); c.fill(); drop(c,0,0,r*.5,col)
def card(c,x,y,n,done,rot=0,k=1,free=0,col=BLU,hl=0):
    """n slots; done stamps (list of appear values)"""
    if k<=0: return
    with at(c,x,y,k,rot):
        rr(c,-440+14,-235+18,880,470,36); c.set_source_rgba(0,0,0,.22); c.fill(); rr(c,-440,-235,880,470,36); fs(c,PAP,8,DK)
        c.save(); rr(c,-436,-231,872,462,32); c.clip(); c.rectangle(-440,-235,880,105); c.set_source_rgb(*col); c.fill(); c.restore(); text(c,'CAR WASH CLUB',-400,-158,54,PAP,al=0); drop(c,375,-180,34,PAP)
        q=n//2; sx=800/q; r=min(68,sx*.42)
        for i in range(n):
            cx=-400+sx*(i%q+.5); cy=-40+150*(i//q); c.arc(cx,cy,r,0,7); c.set_source_rgb(.80,.77,.72); c.set_line_width(6); c.set_dash([15,11]); c.stroke(); c.set_dash([])
            if i<len(done): stamp(c,cx,cy,r*.92,done[i],(-1)**i*.2)
            if hl and i>=free: 
                g=cl((hl-(i-free)*.09)/.12)
                if g>0: 
                    c.arc(cx,cy,r*g*.9,0,7); c.set_source_rgb(1,.84,.28); c.fill(); text(c,str(i-free+1),cx,cy+r*.32,r*.95,DK)
def s_which(c,t,u,d):
    paper(c,(.34,.72,.83)); card(c,540,440,8,[],-.04+.01*math.sin(t*3),back(cl(u/.3+.4))); card(c,540,990,10,[1,1],.035,back(cl((u-.18)/.3)),col=(.10,.50,.42))
def s_eight(c,t,u,d):
    paper(c,(.55,.66,.95)); card(c,540,760,8,[],-.03+.012*math.sin(t*3),1.1); k=pop(t,w(1,'eight')); 
    if k>0:
        with at(c,540,390,k): text(c,'NEEDS 8',0,0,170,(1,1,1),DK,30)
def s_ten(c,t,u,d):
    paper(c,(.36,.80,.66)); a=w(1,'two'); card(c,540,760,10,[(t-a)/.12,(t-a-.3)/.12],.025,1.1,col=(.10,.50,.42)); 
    with at(c,540,390,1): text(c,'NEEDS 10',0,0,160,(1,1,1),DK,30)
    if t>a+.1: tag(c,250,1130,'2 FREE',pop(t,a+.2),-.08,(1,.84,.28),84)
def s_same(c,t,u,d):
    paper(c,(.98,.74,.36)); h=max(.001,t-w(2,'eight')); card(c,540,430,8,[],0,1,0,hl=h); card(c,540,980,10,[1,1],0,1,2,(.10,.50,.42),hl=h); k=pop(t,w(2,"it's")); 
    if k>0:
        with at(c,540,705,k,-.05): rr(c,-290,-62,580,124,40); fs(c,DK,8,DK); text(c,'SAME DEAL',0,32,88,(1,.84,.28))
def car(c,x,y,k,col,wob=0):
    with at(c,x,y,k,wob):
        c.move_to(-190,-60); c.curve_to(-150,-170,110,-175,170,-60); c.close_path(); fs(c,(.75,.92,1),13,DK); line(c,[(0,-145),(0,-60)],13,DK); rr(c,-270,-72,540,130,55); fs(c,col,13,DK)
        for s in(-150,150): c.arc(s,62,56,0,7); fs(c,DK,8,DK); c.arc(s,62,24,0,7); c.set_source_rgb(.85,.85,.9); c.fill()
def s_wash(c,t,u,d):
    paper(c,(.45,.70,.98)); c.rectangle(-200,1140,1500,900); c.set_source_rgb(.30,.36,.50); c.fill(); x=-150+1400*ease(u/d)
    rr(c,250,430,580,730,50); fs(c,(.92,.95,1),16,DK); rr(c,330,560,420,620,30); c.set_source_rgb(.18,.24,.42); c.fill(); text(c,'WASH',540,528,88,PNK)
    car(c,x,1070,1.05,PNK if x<540 else (1,.40,.52),.01*math.sin(t*30))
    for i in range(3):
        cx=390+i*150
        for j in range(9): line(c,[(cx+22*math.sin(t*14+j+i),590+j*52),(cx+22*math.sin(t*14+j+1+i),640+j*52)],34,[TEAL,BUT,ORG][i])
    for i in range(16): a=i*2.4+t*2; c.arc(540+380*math.cos(a)*((i%5)/5+.35),820+340*math.sin(a*1.3),14+i%4*9,0,7); c.set_source_rgba(1,1,1,.75); c.fill()
def s_300(c,t,u,d):
    paper(c,(.62,.46,.88)); n=int(300*ease(u/d*1.15))
    for i in range(0,n,6):
        q=random.Random(i); x,y=q.uniform(60,1020),q.uniform(620,1230); 
        with at(c,x,y,.24,q.uniform(-1,1)): card(c,0,0,8 if i%12 else 10,[1,1] if i%12==0 else [],0,1,col=BLU if i%12 else (.10,.50,.42))
    text(c,str(n),540,480,330,(1,1,1),DK,40)
def s_res(c,t,u,d):
    paper(c,(.13,.16,.34)); a,b=w(4,'nineteen'),w(4,'thirty')
    for x,t0,v,col,l in((300,a,19,(.45,.62,1),'0 / 8'),(780,b,34,(.35,.88,.68),'2 / 10')):
        f=eo((t-t0)/.7); h=f*v*17; rr(c,x-150,1130-h,300,h+4,24); fs(c,col,10,(1,1,1)); text(c,l,x,1235,92,(1,1,1))
        if t>t0: text(c,f'{round(v*f)}%',x,1130-h-45,190,col if v<30 else (1,.84,.28))
        else: text(c,'?',x,1090,190,(.4,.45,.7))
    text(c,'FINISHED THE CARD',540,300,82,(1,1,1)); 
def s_dbl(c,t,u,d):
    paper(c,(1,.84,.28)); k=t-w(5,'two'); 
    for i,x in enumerate((330,750)): stamp(c,x,700,190,(k-.18*i)/.12,(-1)**i*.22)
    text(c,'NEARLY x2',540,360,150,DK); j=pop(t,w(5,'nothing')-.1); 
    if j>0:
        with at(c,540,1080,j,-.06): text(c,'$0',0,0,230,PNK,DK,30)
def hill(c,t,prog,mood,col):
    paper(c,col); c.move_to(-200,1230); c.line_to(100,1230); c.curve_to(400,1200,700,620,1000,520); c.line_to(1400,520); c.line_to(1400,2100); c.line_to(-200,2100); c.close_path(); fs(c,(.30,.62,.42),14,DK)
    line(c,[(960,520),(960,270)],16,DK); c.move_to(960,275); c.line_to(1090,320+8*math.sin(t*8)); c.line_to(960,372); c.close_path(); fs(c,PNK,10,DK)
    s=prog; x=(1-s)**3*100+3*(1-s)**2*s*400+3*(1-s)*s*s*700+s**3*1000; y=(1-s)**3*1230+3*(1-s)**2*s*1200+3*(1-s)*s*s*620+s**3*520; 
    for q in(-1,1): line(c,[(x+q*28,y-90),(x+q*36,y-4)],26,DK)
    person(c,x,y-345,.5,t,0,mood)
def s_zero(c,t,u,d): hill(c,t,.02,0,(.72,.78,.86)); text(c,'0%',250,560,220,(1,1,1),DK,30)
def s_half(c,t,u,d): hill(c,t,.5+.03*u/d,1,(.55,.84,.98)); text(c,'50%',300,470,220,(1,.84,.28),DK,30)
def s_list(c,t,u,d):
    paper(c,(.95,.45,.42)); 
    with at(c,540,720,1,-.03+.01*math.sin(t*2)):
        rr(c,-380,-430,790,980,30); c.set_source_rgba(0,0,0,.2); c.fill(); rr(c,-400,-450,790,980,30); fs(c,PAP,9,DK); text(c,'MY GOAL',-330,-310,110,DK,al=0)
        for i in range(5):
            y=-190+i*140; rr(c,-330,y,86,86,18); fs(c,(1,1,1),9,DK); a=w(7,'two')+i*.42; tw_=[500,430,480,460,400][i]
            k=cl((t-a)/.18) if i<2 else 0; rr(c,-200,y+26,tw_ if i>1 else tw_,34,17); c.set_source_rgb(*((.84,.80,.72) if i>1 or t<a else (.35,.80,.62))); c.fill()
            if k>0: line(c,[(-315,y+42),(-315+28*min(1,k*2),y+42+28*min(1,k*2))]+([(-287+70*(k*2-1),y+70-90*(k*2-1))] if k>.5 else []),18,(.16,.62,.46))
F.S=[(0,s_which),(L(1),s_eight),(w(1,'this',1)-.05,s_ten),(L(2),s_same),(L(3),s_wash),(w(3,'three')-.05,s_300),(L(4),s_res),(L(5),s_dbl),(L(6),s_zero),(w(6,'but')-.05,s_half),(L(7),s_list)]
MUS=dict(bpm=122,prog=[(48,[60,64,67,72]),(45,[60,64,69,72]),(41,[60,65,69,72]),(43,[59,62,67,71])],pat=[0,2,None,3,None,2,1,None],inst='pluck')
SFX=[(w(1,'eight'),'pop'),(w(1,'two'),'thud'),(w(1,'two')+.3,'thud'),(w(2,'eight'),'tick8'),(w(3,'three'),'tick8'),(w(4,'nineteen'),'pop'),(w(4,'thirty'),'ding'),(w(5,'two'),'thud'),(w(5,'two')+.18,'thud'),(w(7,'two')+.1,'ding'),(w(7,'two')+.52,'ding')]
if __name__=='__main__': run(F)
