import cairocffi as C, json, math, random, sys, subprocess, os, numpy as np
W,H,FPS=1080,1920,30
INK=(.09,.06,.17); CREAM=(1,.95,.84); BUT=(1,.80,.27); RED=(.86,.17,.25); TEAL=(.07,.62,.60); VIO=(.20,.12,.40); ORG=(1,.52,.20); GRN=(.22,.75,.42); PINK=(1,.55,.62); BLUE=(.20,.42,.92)
cl=lambda x,a=0.,b=1.:max(a,min(b,x))
def eo(x): x=cl(x); return 1-(1-x)**3
def back(x):
    x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def pop(t,t0,d=.28): return max(0,back((t-t0)/d)) if t>t0 else 0
def rr(c,x,y,a,b,r):
    c.new_sub_path(); c.arc(x+a-r,y+r,r,-math.pi/2,0); c.arc(x+a-r,y+b-r,r,0,math.pi/2); c.arc(x+r,y+b-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def fs(c,f,lw=9,s=INK):
    c.set_source_rgb(*f); c.fill_preserve(); c.set_source_rgb(*s); c.set_line_width(lw); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke()
def font(c,s): c.select_font_face('Archivo Black'); c.set_font_size(s)
def tw(c,s,z): font(c,z); return c.text_extents(s)[4]
def text(c,s,x,y,z,col=CREAM,out=None,ow=0,al=.5,maxw=None):
    a=tw(c,s,z)
    if maxw and a>maxw: z*=maxw/a; a=tw(c,s,z)
    c.move_to(x-a*al,y); c.text_path(s)
    if out: c.set_source_rgb(*out); c.set_line_width(ow); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke_preserve()
    c.set_source_rgb(*col); c.fill()
class at:
    def __init__(s,c,x,y,k=1,r=0,ky=None): s.c=c; s.v=(x,y,max(k,1e-3),r,max(ky if ky is not None else k,1e-3))
    def __enter__(s): c=s.c; x,y,k,r,ky=s.v; c.save(); c.translate(x,y); c.rotate(r); c.scale(k,ky)
    def __exit__(s,*a): s.c.restore()
def bg(c,a,b,cy=760):
    g=C.RadialGradient(W/2,cy,60,W/2,cy,1250); g.add_color_stop_rgb(0,*a); g.add_color_stop_rgb(1,*b); c.set_source(g); c.paint()
def rays(c,x,y,t,col,al,n=14):
    c.save(); c.translate(x,y); c.rotate(t*.25)
    for i in range(n):
        a=i*2*math.pi/n; c.move_to(0,0); c.line_to(2000*math.cos(a),2000*math.sin(a)); c.line_to(2000*math.cos(a+math.pi/n),2000*math.sin(a+math.pi/n)); c.close_path()
    c.set_source_rgba(*col,al); c.fill(); c.restore()
def tag(c,x,y,s,k=1,r=0,col=BUT,z=92):
    if k<=0: return
    with at(c,x,y,k,r):
        a=tw(c,s,z)+70; rr(c,-a/2+8,-z*.72+12,a,z*1.44,26); c.set_source_rgba(0,0,0,.25); c.fill()
        rr(c,-a/2,-z*.72,a,z*1.44,26); fs(c,col,9); text(c,s,0,z*.36,z,INK)
def person(c,x,y,k,t,i=0,mood=1,look=0):
    sk=[(.98,.76,.58),(.62,.40,.27),(.85,.60,.42),(.45,.28,.19)][i%4]; hr=[(.25,.13,.10),(.08,.06,.09),(.80,.45,.15),(.10,.08,.12)][i%4]; sh=[BLUE,ORG,GRN,PINK][(i*7+i//4)%4]
    with at(c,x,y,k):
        rr(c,-150,150,300,420,110); fs(c,sh,14)
        rr(c,-40,90,80,110,30); fs(c,sk,12)
        c.arc(0,-10,142,math.pi*.95,math.pi*2.05); c.close_path(); fs(c,hr,14)
        rr(c,-120,-110,240,250,105); fs(c,sk,13)
        c.move_to(-122,-30); c.curve_to(-110,-170,110,-170,122,-30); c.curve_to(60,-90,-20,-60,-122,-30); fs(c,hr,10)
        for s in(-1,1): c.arc(s*48+look*8,12,15 if (t+i*.37)%3>.12 else 3,0,7); c.set_source_rgb(*INK); c.fill()
        c.set_line_width(11); c.set_line_cap(C.LINE_CAP_ROUND)
        if mood: c.arc(0,50,42,0,math.pi); c.close_path(); fs(c,(1,1,1),9)
        else: c.move_to(-28,72); c.line_to(28,72); c.stroke()

def full(c,col): c.set_source_rgb(*col); c.paint()
def ease(x): x=cl(x); return x*x*(3-2*x)
def mix(a,b,k): return tuple(p+(q-p)*k for p,q in zip(a,b))
def line(c,pts,lw,col,cap=True):
    c.new_path()
    for p in pts: c.line_to(*p)
    c.set_line_width(lw); c.set_line_cap(C.LINE_CAP_ROUND if cap else C.LINE_CAP_BUTT); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgb(*col); c.stroke()
class Film:
    cap=dict(y=1420,size=104,hi=BUT,lo=(1,1,1),out=INK,ow=30,plate=None); zoom=.03; punch=.10; crf=18; quiet=()
    def __init__(s,name): s.name=name; j=json.load(open(f'{name}/t.json')); s.LN=j['lines']; s.DUR=j['dur']; s.S=[]; s.groups()
    def w(s,l,p,n=0): return [x for x in s.LN[l]['words'] if x[0].lower().startswith(p)][n][1]
    def L(s,i): return s.LN[i]['start']-.05
    def groups(s):
        s.G=[]
        for l in s.LN:
            cur=[]
            for x in l['words']:
                if cur and sum(len(y[0])+1 for y in cur)+len(x[0])>16: s.G.append(cur); cur=[]
                cur.append(x)
                if len(cur)==3 or x[0][-1] in '.,:?': s.G.append(cur); cur=[]
            if cur: s.G.append(cur)
    def caption(s,c,t):
        k=s.cap
        for i,g in enumerate(s.G):
            e=min(s.G[i+1][0][1] if i+1<len(s.G) else 99,g[-1][2]+.35)
            if g[0][1]-.03<=t<e-.03:
                ws=[x[0].strip('.,:').upper() for x in g]; z=k['size']; sp=z*.29; tot=sum(tw(c,q,z) for q in ws)+sp*(len(ws)-1)
                if tot>920: z*=920/tot; sp*=920/tot; tot=920
                with at(c,540,k['y'],.86+.14*back(cl((t-g[0][1]+.03)/.12))):
                    if k['plate']: rr(c,-tot/2-34,-z*.93,tot+68,z*1.28,20); c.set_source_rgb(*k['plate']); c.fill()
                    x=-tot/2
                    for q,o in zip(ws,g):
                        a=tw(c,q,z); on=o[1]-.03<=t<max(o[2],o[1]+.12); text(c,q,x,0,z,k['hi'] if on else k['lo'],k['out'],k['ow'],al=0); x+=a+sp
                return
    def ends(s): return [a for a,_ in s.S[1:]]+[s.DUR]
    def frame(s,t):
        sf=C.ImageSurface(C.FORMAT_RGB24,W,H); c=C.Context(sf); i=max(j for j,(a,_) in enumerate(s.S) if a<=t+1e-6); a,f=s.S[i]; u=t-a; d=s.ends()[i]-a
        c.save(); z=1+s.zoom*u/d+(s.punch*(1-eo(u/.2)) if i else 0); c.translate(540,800); c.scale(z,z); c.translate(-540,-800); f(c,t,u,d); c.restore(); s.over(c,t); s.caption(c,t); return sf
    def over(s,c,t): pass
    def raw(s,t): return bytes(s.frame(t).get_data())
    def part(s,n,m):
        N=round(s.DUR*FPS); o=f'{s.name}/part{n}.mp4'; tmp=f'{s.name}/tmp_part{n}.mp4'
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf',str(s.crf),'-preset','veryfast','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',tmp],stdin=subprocess.PIPE)
        for i in range(N*n//m,N*(n+1)//m): p.stdin.write(s.raw(i/FPS))
        p.stdin.close(); assert p.wait()==0; os.rename(tmp,o)
    def sheet(s,ts=None):
        import cv2; im=[]
        E=s.ends()
        for t in ts or [a+(E[i]-a)*.75 for i,(a,_) in enumerate(s.S)]: im.append(cv2.resize(np.frombuffer(s.raw(t),np.uint8).reshape(H,W,4)[:,:,:3],(270,480),interpolation=cv2.INTER_AREA))
        while len(im)%7: im.append(im[0]*0)
        cv2.imwrite(f'{s.name}/sheet.jpg',np.vstack([np.hstack(im[i:i+7]) for i in range(0,len(im),7)]))
def run(F):
    if sys.argv[1]=='sheet': F.sheet([float(x) for x in sys.argv[2:]] or None)
    elif sys.argv[1]=='part': F.part(int(sys.argv[2]),int(sys.argv[3]))
    elif sys.argv[1]=='shots': print([(round(a,1),f.__name__) for a,f in F.S],F.DUR)
