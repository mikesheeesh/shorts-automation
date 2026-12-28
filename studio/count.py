from kit import *
F=Film('count'); w,L=F.w,F.L
NV=(.12,.12,.28); YEL=(1,.83,.10)
F.cap=dict(F.cap,out=NV,hi=YEL); F.zoom=0
T0=w(0,'go')+.35; T1=L(1); PL=T1-T0; NB=11; P=.70; B0=T0+.45
WA,WB=(.35,.72,.78),(.93,.52,.60)
def ybal(t):
    """yellow ball: exactly 11 floor hits, at B0+k*P"""
    k=(t-B0)/P; x=540+300*math.sin((t-T0)*1.05)
    if k<0: q=cl((t-T0+.6)/(B0-T0+.6)); return x,1150-520*(1-q*q)
    if k>=NB-1: q=(t-B0-(NB-1)*P)/P; return x+q*260,1150-(620*q-120*q*q)*1.6
    f=k%1; return x,1150-4*430*f*(1-f)
def obal(t,p,h,x0,a,ph): k=(t-T0)/p+ph; f=k%1; return x0+a*math.sin(t*.9+ph*5),1150-4*h*f*(1-f)
def ball(c,x,y,r,col):
    s=cl(1-(1150-y)/600,.25,1); c.save(); c.translate(x,1168); c.scale(1,.2); c.arc(0,0,r*(.7+.5*s),0,7); c.restore(); c.set_source_rgba(0,0,0,.25*s); c.fill()
    with at(c,x,y-r,1): c.arc(0,0,r,0,7); fs(c,col,11,NV); c.save(); c.arc(0,0,r-5,0,7); c.clip(); c.arc(-r*.35,-r*.4,r*.35,0,7); c.set_source_rgba(1,1,1,.45); c.fill(); c.restore()
def penguin(c,x,y,k,t):
    with at(c,x,y,k,.10*math.sin(t*9)):
        for s in(-1,1): rr(c,s*42-38,-20-max(0,s*math.sin(t*9))*16,76,34,17); fs(c,ORG,9,NV)
        for s in(-1,1):
            with at(c,s*98,-210,1,s*(-.35+.2*math.sin(t*9))): rr(c,-24,0,48,150,24); fs(c,NV,8,NV)
        rr(c,-112,-330,224,325,108); fs(c,NV,9,NV); rr(c,-78,-215,156,195,75); c.set_source_rgb(1,1,1); c.fill()
        for s in(-1,1): c.arc(s*38,-250,42,0,7); c.set_source_rgb(1,1,1); c.fill()
        for s in(-1,1): c.arc(s*34+6,-250,14,0,7); c.set_source_rgb(*NV); c.fill()
        c.move_to(-22,-225); c.line_to(26,-225); c.line_to(6,-190); c.close_path(); fs(c,ORG,7,NV)
def plant(c,x,y,m,t):
    """m 0 leafy plant .. 1 cactus"""
    with at(c,x,y,1):
        if m<1:
            for i in range(7):
                a=-math.pi/2+(i-3)*.33+.03*math.sin(t*2+i); l=(250-abs(i-3)*22)*(1-m)
                with at(c,0,-120,1,a+math.pi/2): c.move_to(0,0); c.curve_to(-55,-l*.4,-40,-l*.8,0,-l); c.curve_to(40,-l*.8,55,-l*.4,0,0); fs(c,GRN,8,NV)
        if m>0:
            h=250*m; 
            for s,b in((-1,.45),(1,.65)): line(c,[(0,-120-h*b*.6),(s*82*m,-120-h*b*.6),(s*82*m,-120-h*b*1.15)],62,NV); line(c,[(0,-120-h*b*.6),(s*82*m,-120-h*b*.6),(s*82*m,-120-h*b*1.15)],46,(.16,.55,.38))
            rr(c,-46,-120-h,92,h+20,46); fs(c,(.16,.55,.38),9,NV)
            for i in range(int(6*m)): line(c,[(-12+24*(i%2),-150-i*34),(-2+24*(i%2),-162-i*34)],6,(.8,1,.85))
        c.move_to(-90,-130); c.line_to(90,-130); c.line_to(66,0); c.line_to(-66,0); c.close_path(); fs(c,(.90,.45,.25),11,NV)
def room(c,t,wall,m,pen=None):
    full(c,wall); 
    for i in range(7): c.rectangle(i*180-30,-200,60,1200); c.set_source_rgba(1,1,1,.10); c.fill()
    c.rectangle(-200,960,1500,1200); c.set_source_rgb(.80,.60,.42); c.fill()
    for i in range(6): line(c,[(-200,1010+i*i*28+i*30),(1300,1010+i*i*28+i*30)],5,(.70,.50,.34))
    c.rectangle(-200,945,1500,30); fs(c,(1,.97,.90),7,NV)
    rr(c,640,330,300,330,14); fs(c,(1,.97,.90),12,NV); rr(c,672,362,236,266,6); fs(c,(.98,.80,.40),7,NV); c.arc(790,500,62,0,7); c.set_source_rgb(.90,.35,.30); c.fill()
    plant(c,160,1010,m,t)
    if pen is not None: penguin(c,pen,1050,.80,t)
def prog(t): return ease((t-T0-.8)/(PL-2.0))
def play(c,t):
    p=prog(t); px=-160+1420*cl((t-T0-1.9)/(PL-3.6)); room(c,t,mix(WA,WB,p),p,px if 0<(t-T0-1.9)<PL-3.6 else None)
    x,y=obal(t,.86,360,280,120,.3); ball(c,x,y,58,RED); x,y=obal(t,.61,250,820,110,.7); ball(c,x,y,52,BLUE); x,y=ybal(t); ball(c,x,y,66,YEL)
def s_rule(c,t,u,d):
    room(c,t,WA,0); ball(c,*obal(t,.86,360,280,120,.3),58,RED); ball(c,*obal(t,.61,250,820,110,.7),52,BLUE); x,y=ybal(t); ball(c,x,y,66*(1+.12*math.sin(t*9)*(t>w(0,'only'))),YEL)
    if t>w(0,'only')-.05:
        c.arc(x,y-66,105,0,7); c.set_source_rgb(1,1,1); c.set_line_width(14); c.stroke()
def s_play(c,t,u,d):
    play(c,t); rr(c,190,150,700,96,48); c.set_source_rgba(*NV,.85); c.fill(); text(c,'COUNT THE YELLOW BALL',540,216,48,YEL,maxw=620)
    rr(c,190,262,700*(1-u/d),16,8); c.set_source_rgb(*YEL); c.fill()
def s_eleven(c,t,u,d):
    full(c,YEL); rays(c,540,720,t,(1,1,1),.3); k=pop(t,w(1,'eleven')-.05)
    if k>0:
        with at(c,540,900,k): text(c,'11',0,0,560,(1,1,1),NV,60)
    else: text(c,'?',540,900,480,NV)
def s_peng(c,t,u,d):
    full(c,(.32,.42,.92)); rays(c,540,800,t,(1,1,1),.12); k=back(cl(u/.35)); penguin(c,540,1230+700*(1-k),2.5,t*.8)
def rep(tt,cx=None,cy=0,r=0):
    def f(c,t,u,d):
        play(c,tt+u*.8); rr(c,60,130,300,86,20); fs(c,RED,8,(1,1,1)); text(c,'REPLAY',210,192,58,(1,1,1))
        if cx: 
            k=eo(u/.3); px=-160+1420*cl((tt+u*.8-T0-1.9)/(PL-3.6)); c.arc(px if cx<0 else cx,cy,r,-1.5,-1.5+6.3*k); c.set_source_rgb(1,1,1); c.set_line_width(18); c.stroke()
    return f
def s_wall(c,t,u,d):
    room(c,t,WA,0); k=ease((u-.25)/.5); c.save(); c.rectangle(1080-560*k-200*0,-200,1400,2400); c.clip(); room(c,t,WB,1); c.restore(); line(c,[(1080-560*k,-200),(1080-560*k,2100)],16,(1,1,1),False); text(c,'START',250,250,84,(1,1,1),NV,18); text(c,'END',850,250,84,(1,1,1),NV,18)
def s_cact(c,t,u,d):
    full(c,(.98,.80,.52)); rays(c,540,760,t,(1,1,1),.22)
    with at(c,540,1230,2.5): plant(c,0,0,ease((t-w(3,'became')+.15)/.45),t)
def s_back(c,t,u,d):
    play(c,T0+PL*(1-u/d*.92)); c.set_source_rgba(*NV,.25); c.paint()
    for i in range(2): c.move_to(560+i*170,480); c.line_to(390+i*170,610); c.line_to(560+i*170,740); c.close_path(); fs(c,(1,1,1),16,NV)
def s_half(c,t,u,d):
    full(c,(.16,.15,.34)); n=5 if t>w(5,'half') else 0
    for i in range(10):
        x,y=130+(i%5)*205,560+(i//5)*400; person(c,x,y,.55,t,i,1 if not(n and i%2) else 0)
        if n and i%2: 
            k=pop(t,w(5,'half')+.05*i)
            with at(c,x,y+4,max(k,.001)): rr(c,-88,-26,176,56,14); fs(c,NV,8,(1,1,1))
    text(c,'MISSED IT: ABOUT HALF' if n else '1999 EXPERIMENT',540,330,82,YEL,maxw=900); text(c,'Simons & Chabris',540,400,42,(1,1,1))
def brain(c,x,y,k,t):
    with at(c,x,y,k):
        for a,b,r in((-150,-20,120),(-70,-120,125),(70,-125,125),(160,-20,118),(70,60,115),(-70,65,115)): c.arc(a,b,r,0,7); c.new_sub_path()
        c.set_source_rgb(*NV); c.set_line_width(28); c.stroke()
        for a,b,r in((-150,-20,120),(-70,-120,125),(70,-125,125),(160,-20,118),(70,60,115),(-70,65,115)): c.arc(a,b,r,0,7); c.set_source_rgb(1,.62,.68); c.fill()
        for q in([(-190,-40),(-130,-80),(-110,-10),(-50,-50)],[(-60,-190),(-20,-140),(-60,-90)],[(60,-190),(110,-140),(70,-90),(140,-60)],[(0,-200),(0,150)],[(-120,70),(-60,40),(-40,110)],[(50,20),(110,60),(60,110)]): line(c,q,13,(.86,.38,.48))
        for s in(-1,1): c.arc(s*70,-10,30,0,7); fs(c,(1,1,1),8,NV); c.arc(s*70+8,-4,13,0,7); c.set_source_rgb(*NV); c.fill()
        c.arc(0,45,26,0,math.pi); c.set_source_rgb(*NV); c.set_line_width(11); c.stroke()
def s_brain(c,t,u,d):
    full(c,(.45,.80,.72)); brain(c,430,560,1.25,t); k=t-w(6,'threw')
    rr(c,720,1020,260,230,24); fs(c,(.55,.60,.70),14,NV); rr(c,690,985,320,56,20); fs(c,(.68,.73,.82),14,NV)
    q=cl(k/.7); x=560+290*q; y=640+330*q-4*330*q*(1-q); 
    if q<1: penguin(c,x,y+120,.75*(1-.35*q),t+q*5)
F.S=[(0,s_rule),(T0,s_play),(L(1),s_eleven),(L(2),s_peng),(w(2,'penguin')+.2,rep(T0+PL*.36,-1,940,210)),(L(3),s_wall),(w(3,'plant')-.25,s_cact),(L(4),s_back),(L(5),s_half),(L(6),s_brain)]
def _rays(c,x,y,t,col,al,n=14):
    c.save(); c.translate(x,y); c.rotate(t*.25)
    for i in range(n):
        a=i*2*math.pi/n; c.move_to(0,0); c.line_to(2000*math.cos(a),2000*math.sin(a)); c.line_to(2000*math.cos(a+math.pi/n),2000*math.sin(a+math.pi/n)); c.close_path()
    c.set_source_rgba(*col,al); c.fill(); c.restore()
rays=_rays
MUS=dict(bpm=128,prog=[(45,[57,60,64,69]),(43,[55,59,62,67]),(41,[57,60,65,69]),(40,[56,59,64,68])],pat=[0,None,2,None,1,None,2,None],inst='pluck',drop=(L(1)-.12,w(1,'eleven')))
SFX=[(B0+k*P,'boing') for k in range(NB)]+[(T0+(k+.7)*.86,'bounce') for k in range(9)]+[(T0+(k+.3)*.61,'bounce') for k in range(13) if T0+(k+.3)*.61<T1-.2]+[(w(1,'eleven'),'ding'),(L(2)+.15,'thud'),(w(3,'plant')+.4,'pop'),(w(5,'half'),'tick8'),(w(6,'threw')+.6,'thud')]
if __name__=='__main__': run(F)
