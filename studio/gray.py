from kit import *; import cv2
F=Film('gray'); w,L=F.w,F.L
G=112/255; LT=.80; DKT=G; NV=(.10,.10,.16)
F.cap=dict(F.cap,hi=(1,.80,.20),out=NV); F.zoom=.02
TX,TY,OX,OY=150,88,540,330; N=7
def P(i,j): return OX+(i-j)*TX,OY+(i+j)*TY
def quad(c,i,j): c.move_to(*P(i,j)); c.line_to(*P(i+1,j)); c.line_to(*P(i+1,j+1)); c.line_to(*P(i,j+1)); c.close_path()
A,B=(2,3),(4,4)   # A: dark tile in the light, B: light tile inside the shadow
def mk():
    yy,xx=np.mgrid[0:H,0:W].astype('f4'); u=(xx-OX)/TX; v=(yy-OY)/TY; i=(u+v)/2; j=(v-u)/2
    fi,fj=np.floor(i).astype(int),np.floor(j).astype(int); on=(i>=0)&(j>=0)&(i<N)&(j<N)
    img=np.where((fi+fj)%2==0,LT,DKT).astype('f4')
    m=np.zeros((H,W),'u1'); pts=np.array([P(6.6,2.9),P(6.6,5.9),P(2.4,5.9),P(2.7,3.8)]).astype(int); cv2.fillPoly(m,[pts],255); m=cv2.GaussianBlur(m,(0,0),16).astype('f4')/255
    sh=1-(1-G/LT)*m; img=img*sh; 
    for (a,b) in(A,B): img[(fi==a)&(fj==b)&on]=G
    g=np.clip(img*255+.5,0,255).astype('u1'); out=np.zeros((H,W,4),'u1'); out[...,:3]=g[...,None]; out[...,3]=on*255; out[~on]=0; return out,m
IM,MK=mk(); SURF=C.ImageSurface.create_for_data(bytearray(IM.tobytes()),C.FORMAT_ARGB32,W,H)
def mug(c,x,y,k):
    with at(c,x,y,k):
        c.new_path(); c.arc(120,-120,72,-1.4,1.4); c.set_source_rgb(*NV); c.set_line_width(58); c.stroke(); c.arc(120,-120,72,-1.4,1.4); c.set_source_rgb(1,.50,.22); c.set_line_width(34); c.stroke()
        c.move_to(-130,-250); c.line_to(-130,-30); c.curve_to(-130,45,130,45,130,-30); c.line_to(130,-250); c.close_path(); fs(c,(1,.50,.22),13,NV)
        c.save(); c.translate(0,-250); c.scale(1,.36); c.arc(0,0,130,0,7); c.restore(); fs(c,(1,.72,.45),13,NV); c.save(); c.translate(0,-246); c.scale(1,.33); c.arc(0,0,104,0,7); c.restore(); c.set_source_rgb(.33,.18,.12); c.fill()
        for s in(-1,1): c.arc(s*42,-120,15,0,7); c.set_source_rgb(*NV); c.fill()
        c.arc(0,-88,24,0,math.pi); c.set_source_rgb(*NV); c.set_line_width(9); c.stroke()
def back_(c,col=(.36,.62,.88)): full(c,col)
def ctr(ij): return P(ij[0]+.5,ij[1]+.5)
def board(c,t,lab=1,bridge=0,off=0,fade=0):
    c.set_source_surface(SURF); c.paint()
    if fade>0:
        c.set_source_rgba(1,1,1,fade); c.paint()
        for q in(A,B): quad(c,*q); c.set_source_rgb(G,G,G); c.fill()
    if fade<1:
        for a,b,cc,dd in((0,7,7,7),(7,0,7,7)):
            x1,y1=P(a,b); x2,y2=P(cc,dd); c.move_to(x1,y1); c.line_to(x2,y2); c.line_to(x2,y2+46); c.line_to(x1,y1+46); c.close_path(); c.set_source_rgba(*NV,1-fade); c.fill()
    if fade<.5: mug(c,*P(6.35,3.85),.76)
    if bridge>0:
        (x1,y1),(x2,y2)=ctr(A),ctr(B); s=eo(bridge); ox=(1-s)*-1300+off
        c.move_to(x1-52+ox,y1); c.line_to(x1+52+ox,y1); c.line_to(x2+52+ox,y2); c.line_to(x2-52+ox,y2); c.close_path(); c.set_source_rgb(G,G,G); c.fill()
    if lab:
        for q,s in([(A,'A'),(B,'B')] if lab==1 else [(A,'A')]): x,y=ctr(q); text(c,s,x,y+22,64,(1,.80,.20),NV,14)
def zoomto(c,ij,k,z):
    x,y=ctr(ij); c.translate(540+(x-540)*0,800); c.scale(1+(z-1)*k,1+(z-1)*k); c.translate(-(540+(x-540)*k),-(800+(y-800)*k))
def ptr(c,ij,t,k):
    x,y=ctr(ij); a=pop(t,k); 
    if a>0:
        c.save(); c.translate(x,y); c.scale(1.35*a,.8*a); c.arc(0,0,125,0,7); c.restore(); c.set_source_rgb(1,.80,.20); c.set_line_width(13); c.stroke()
def s_wide(c,t,u,d): back_(c); board(c,t); ptr(c,A,t,.35); ptr(c,B,t,.75)
def s_za(c,t,u,d): back_(c); zoomto(c,A,ease(u/.5),2.1); board(c,t,2)
def s_zb(c,t,u,d): back_(c); zoomto(c,B,.6+.4*ease(u/.5),2.1); board(c,t)
def s_con(c,t,u,d): back_(c); board(c,t,0 if t>w(2,'connect') else 1,(t-w(2,'connect')+.1)/.55)
def s_same(c,t,u,d):
    back_(c); z=1+.45*ease(u/.6); c.translate(540,900); c.scale(z,z); c.translate(-540,-900); a=t-w(3,'take'); board(c,t,0 if a<.35 else 1,1,1500*ease(a/.5) if a>0 else 0)
    if a<0: 
        x,y=[(p+q)/2 for p,q in zip(ctr(A),ctr(B))]; text(c,'SAME',x,y+8,34,(1,.80,.20),NV,8)
def eye(c,x,y,k,t):
    with at(c,x,y,k): 
        c.arc(0,0,190,0,7); fs(c,(1,1,1),16,NV); dx=24*math.sin(t*2.2); c.arc(dx,0,104,0,7); fs(c,(.25,.62,.55),12,NV); c.arc(dx,0,50,0,7); c.set_source_rgb(*NV); c.fill(); c.arc(dx-30,-34,20,0,7); c.set_source_rgb(1,1,1); c.fill()
def s_eye(c,t,u,d):
    back_(c,(.98,.76,.36)); eye(c,540,500,1.15,t); 
    for i,x in enumerate((290,790)):
        k=pop(u,.25+.2*i)
        with at(c,x,1010,k): rr(c,-190,-140,380,280,36); fs(c,(G,G,G),14,NV); text(c,'AB'[i],0,-20,110,(1,.80,.20),NV,18); text(c,'112',0,95,96,(1,1,1))
def brain(c,x,y,k,t):
    B_=((-150,-20,120),(-70,-120,125),(70,-125,125),(160,-20,118),(70,60,115),(-70,65,115))
    with at(c,x,y,k):
        for a,b,r in B_: c.new_sub_path(); c.arc(a,b,r,0,7)
        c.set_source_rgb(*NV); c.set_line_width(28); c.stroke()
        for a,b,r in B_: c.arc(a,b,r,0,7); c.set_source_rgb(1,.60,.66); c.fill()
        for q in([(-190,-40),(-130,-80),(-110,-10),(-50,-50)],[(-60,-190),(-20,-140),(-60,-90)],[(60,-190),(110,-140),(70,-90),(140,-60)],[(0,-200),(0,150)],[(-120,70),(-60,40),(-40,110)],[(50,20),(110,60),(60,110)]): line(c,q,13,(.86,.36,.46))
def s_fix(c,t,u,d):
    back_(c,(.42,.32,.72)); brain(c,540,500,1.25,t); a=ease((u-.35)/.8); 
    rr(c,300,860,480,330,40); g=G+(.80-G)*a; fs(c,(g,g,g),16,NV); text(c,'B',540,1075,170,(1,.80,.20),NV,24)
    x=330+420*((u*1.6)%1); 
    if .3<u<1.4:
        with at(c,x,900+120*math.sin(u*9),1,.5): rr(c,-22,-260,44,200,18); fs(c,(.90,.55,.25),10,NV); rr(c,-52,-80,104,90,14); fs(c,(.95,.95,.95),10,NV)
def s_shadow(c,t,u,d):
    back_(c); board(c,t); q=cl(math.sin(u*7)*.5+.5); pts=[P(6.6,2.9),P(6.6,5.9),P(2.4,5.9),P(2.7,3.8)]; c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_source_rgba(.35,.45,1,.18+.22*q); c.fill_preserve(); c.set_source_rgb(1,.80,.20); c.set_line_width(12); c.set_dash([34,22]); c.stroke(); c.set_dash([])
def s_light(c,t,u,d):
    back_(c); zoomto(c,B,ease(u/.5),1.8); board(c,t); x,y=ctr(B); 
    for i in range(3): k=(u*1.3+i/3)%1; c.move_to(x-26+ -150,y+40-90*k); c.line_to(x-150,y+10-90*k); c.line_to(x-124,y+40-90*k); c.set_source_rgba(1,.80,.20,1-k); c.set_line_width(12); c.stroke()
def s_strip(c,t,u,d): back_(c); f=ease((u-.1)/.45); board(c,t,1,0,0,f)
def s_still(c,t,u,d): back_(c); board(c,t,1,0,0,1-ease((u-.1)/.6))
def s_end(c,t,u,d): back_(c); board(c,t)
F.S=[(0,s_wide),(L(1),s_za),(w(1,'watch')-.05,s_zb),(L(2),s_con),(L(3),s_same),(L(4),s_eye),(w(4,'then')-.05,s_fix),(L(5),s_shadow),(w(5,'that')-.05,s_light),(L(6),s_strip),(w(6,'and')-.05,s_still),(L(7),s_end)]
MUS=dict(bpm=100,prog=[(38,[57,62,65,69]),(46,[58,62,65,70]),(43,[58,62,67,70]),(45,[57,61,64,69])],pat=[0,None,None,2,None,1,None,None],inst='bell')
SFX=[(.35,'pop'),(.75,'pop'),(w(2,'connect')+.2,'thud'),(w(3,'take'),'whoosh'),(L(6)+.15,'whoosh'),(w(4,'then')+.4,'whoosh'),(w(6,'still'),'ding')]
if __name__=='__main__': run(F)
