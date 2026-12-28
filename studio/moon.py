from kit import *; import ctypes, cv2
F=Film('moon'); w,L=F.w,F.L; ICE=(.56,.86,1); BKC=(.01,.03,.09)
F.cap=dict(y=1440,size=92,hi=ICE,lo=(1,1,1),out=BKC,ow=20,plate=None)
lib=ctypes.CDLL('./r.so'); m=np.zeros((1024,2048),'u1')
gj=json.load(open('geo/land.json')); gs=gj['features'] if 'features' in gj else [gj]
for ft in gs:
    g=ft['geometry']; 
    for poly in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        rings=[]
        for ring in poly:
            q=np.array([p[:2] for p in ring],float); q[:,0]=np.degrees(np.unwrap(np.radians(q[:,0])))
            if abs(q[-1,0]-q[0,0])>300: q=np.vstack([q,[q[-1,0],-90],[q[0,0],-90]])   # Antarctica wraps the pole
            rings.append(np.stack([(q[:,0]+180)/360*2048,(90-q[:,1])/180*1024],1))
        for o in(-2048,0,2048): cv2.fillPoly(m,[((g_+[o,0])*16).astype('i4') for g_ in rings],255,cv2.LINE_AA,4)
m[:,:4]=m[:,4:5]; m[:,-4:]=m[:,-5:-4]; m=np.ascontiguousarray(m); lib.init(m.ctypes.data_as(ctypes.c_void_p)); BUF=np.zeros((H,W,4),'u1')
def call(fn,p): a=(ctypes.c_float*len(p))(*p); getattr(lib,fn)(a,BUF.ctypes.data_as(ctypes.c_void_p))
def sea(t,yh=930,mx=540,mh=420,r=125,M=1,dis=0,st=.35,amp=1): call('sea',[t,yh,mx,mh,r,M,dis,st,100+t*3,amp])
def space(t,e=(540,700,330),tilt=23.4,spin=0,sun=(-.75,.25,.55),pole=70,eq=0,bake=0,bulge=0,ba=0,moon=(0,0,1,0),stars=.75,sx=120,sy=500,pitch=0):
    call('space',[t,stars,sx,sy,*e,-math.radians(tilt),spin,*sun,pole,eq,bake,bulge,ba,*moon,math.radians(pitch)])
def axis(c,x,y,R,tilt,k=1,col=ICE):
    a=math.radians(tilt); dx,dy=math.sin(a),-math.cos(a)
    for s,l in((1,1.42),(-1,1.32)):
        line(c,[(x+s*dx*R*1.0,y+s*dy*R*1.0),(x+s*dx*R*l,y+s*dy*R*l)],10,col)
    for i in range(24): 
        q=i/23*.94
        for s in (1,-1): c.arc(x+s*dx*R*q,y+s*dy*R*q,3,0,7); c.set_source_rgba(*col,.55); c.fill()
def lab(c,s,x,y,z,col=(1,1,1),al=.5,k=1):
    if k<=0: return
    with at(c,x,y,.9+.1*k): text(c,s,0,0,z,col,BKC,z*.16,al=al)
V0=w(0,'disappears')+.12
def s_van(t,u,d):
    q=cl((t-V0)/.75); sea(t,930,540,430-10*u,128,1-ease(q),q*1.25,.30+.25*q)
def s_dark(t,u,d):
    a=w(1,'then')-.1; k=ease((t-a)/1.6); sea(t,930+720*k,540,430,128,0,2,.45+1.05*k)
R0=300
def tide(t): return .16+.035*math.sin(t*2.6)
def s_tide(t,u,d): 
    k=1+.06*u/d; ang=.25*math.sin(t*.5); mx,my=885+20*math.sin(t*.5),395; space(t,(440,800,R0*k),23.4,t*.22,moon=(mx,my,92*k,1),bulge=tide(t)*ease(u/.8),ba=math.atan2(800-my,mx-440))
def s_small(t,u,d):
    q=cl((t-w(2,'without'))/.6); f=1-.67*ease((t-w(2,'shrink')+.5)/1.1); space(t,(440,800,R0*1.06),23.4,t*.22,moon=(885,395,97,1-q),bulge=tide(t)*f,ba=math.atan2(405,445))
def o_small(c,t):
    f=1-.67*ease((t-w(2,'shrink')+.5)/1.1); k=pop(t,w(2,'without'),.35)
    if k>0:
        rr(c,150,1215,780,34,17); c.set_source_rgba(1,1,1,.16); c.fill(); rr(c,150,1215,780*f,34,17); c.set_source_rgb(*ICE); c.fill(); lab(c,'TIDES',150,1195,56,al=0,k=k); lab(c,'100%' if f>.99 else f'~{round(100*f)}%',930,1195,56,ICE,al=1,k=k)
def s_quiet(t,u,d): space(t,(540,1290-70*u/d,760),12,2.2+t*.035,sun=(.95,.35,-.42),stars=1.0,sx=60+u*6,sy=300)
def tl(t):
    a=w(4,'without'); 
    if t<a: return 23.4+1.0*math.sin(t*1.5)
    q=t-a; return 23.4+min(1,q/1.2)*(24*math.sin(q*1.25))
def s_tilt(t,u,d):
    a=w(4,'without'); an=u*.9-.9; mx,my=540+455*math.sin(an),760-150*math.cos(an)*1; space(t,(540,760,R0),tl(t),t*.6,moon=(mx,my-160,58,1-cl((t-a)/.5)))
def o_tilt(c,t): axis(c,540,760,R0,tl(t)); lab(c,f'{tl(t):.0f}°',540,250,130,ICE)
def t85(t): 
    a=w(5,'up'); b=w(5,'newer'); return 23.4+61.6*ease((t-a)/1.5) if t<b else 85-51.6*ease((t-b)/.8)
def s_85(t,u,d): space(t,(540,760,R0),t85(t),t*.6)
def o_85(c,t):
    v=t85(t); axis(c,540,760,R0,v); c.new_path(); c.arc(540,760,R0*1.5,-math.pi/2,-math.pi/2+math.radians(v)); c.set_source_rgba(1,1,1,.75); c.set_line_width(7); c.set_dash([18,14]); c.stroke(); c.set_dash([])
    nw=t>w(5,'newer'); lab(c,f'{v:.0f}°',540,250,130,(1,.62,.36) if not nw and v>40 else ICE); lab(c,'1993 study: up to 85°' if not nw else '2012 study: about 10° more than today',540,330,40)
def s_bake(t,u,d): k=ease(u/1.6); space(t,(540,760,370+20*u/d),24,1.2+t*.10,sun=(.42,.62,.66),pitch=62,bake=k,pole=70+60*k)
def s_ice(t,u,d): k=ease(u/1.7); space(t,(540,760,390+15*u/d),38,1.0+t*.08,sun=(.45,.40,.80),pitch=14,bake=.9,pole=130,eq=2+24*k)
def lv(t): return ease((t-L(7)-.2)/5.0)
def s_leave(t,u,d): k=lv(t); space(t,(300,960,190),23.4,t*.5,sun=(-.6,.5,.65),moon=(560+300*k,690-290*k,78-26*k,1),stars=1)
def o_leave(c,t):
    k=lv(t); x,y,r=560+300*k,690-290*k,78-26*k; a=math.atan2(y-960,x-300); D=math.hypot(x-300,y-960); c.move_to(300+215*math.cos(a),960+215*math.sin(a)); c.line_to(300+(D-r-22)*math.cos(a),960+(D-r-22)*math.sin(a)); c.set_source_rgba(1,1,1,.7); c.set_line_width(6); c.set_dash([16,16]); c.stroke(); c.set_dash([])
    lab(c,'+3.8 cm / year',560,1240,82,ICE,k=pop(t,w(7,'almost'),.3))
def s_back(t,u,d): k=ease(u/1.1); sea(t,930,540,430,128,k,1.25*(1-k),.55-.25*k)
F.S=[(0,s_van),(L(1),s_dark),(L(2),s_tide),(w(2,'without')-.05,s_small),(L(3),s_quiet),(L(4),s_tilt),(L(5),s_85),(L(6),s_bake),(w(6,'and')-.05,s_ice),(L(7),s_leave),(L(8),s_back)]
OV={s_small:o_small,s_tilt:o_tilt,s_85:o_85,s_leave:o_leave}
def frame(t):
    i=max(j for j,(a,_) in enumerate(F.S) if a<=t+1e-6); a,f=F.S[i]; e=F.ends()[i]; f(t,t-a,e-a); img=BUF
    # soft dips between shots instead of hard cuts
    g=min(1,.15+(t-a)/.22) if i else 1; 
    if g<1: img=cv2.convertScaleAbs(BUF,alpha=g)
    sf=C.ImageSurface.create_for_data(bytearray(img.tobytes()),C.FORMAT_RGB24,W,H); c=C.Context(sf)
    if f in OV: OV[f](c,t)
    F.caption(c,t); return sf
F.frame=frame
MUS=dict(style='ambient'); SFX=[]
if __name__=='__main__': run(F)
