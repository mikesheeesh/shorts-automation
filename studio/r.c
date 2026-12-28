#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float f; typedef unsigned char u8;
#define W 1080
#define H 1920
#define TW 2048
#define TH 1024
static f er[TH][TW][3],cloud[TH][TW],lights[TH][TW],land[TH][TW],nz[TH][TW],mo[TH][TW]; static f *star; 
#define SW 1400
#define SH 2600
static inline f cl(f x){return x<0?0:x>1?1:x;} static inline f ss(f a,f b,f x){x=cl((x-a)/(b-a));return x*x*(3-2*x);}
static inline f hh(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u*7u+z*1274126177u;n=(n^(n>>13))*1274126177u;return ((n^(n>>16))&0xffffff)/16777215.f;}
static f vn(f x,f y,f z){int a=floorf(x),b=floorf(y),c=floorf(z);f u=x-a,v=y-b,w=z-c;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);
#define L(a,b,t) ((a)+((b)-(a))*(t))
return L(L(L(hh(a,b,c),hh(a+1,b,c),u),L(hh(a,b+1,c),hh(a+1,b+1,c),u),v),L(L(hh(a,b,c+1),hh(a+1,b,c+1),u),L(hh(a,b+1,c+1),hh(a+1,b+1,c+1),u),v),w);}
static f fbm(f x,f y,f z,int o){f s=0,a=.5;for(int i=0;i<o;i++){s+=a*vn(x,y,z);x=x*2.03f+7;y=y*2.03f+3;z=z*2.03f+11;a*=.5f;}return s;}
void init(const u8*mask){
 for(int j=0;j<TH;j++){f la=M_PI*(.5f-(j+.5f)/TH);for(int i=0;i<TW;i++){f lo=2*M_PI*((i+.5f)/TW-.5f);f x=cosf(la)*cosf(lo),y=sinf(la),z=cosf(la)*sinf(lo);
  f m=mask[j*TW+i]/255.f;land[j][i]=m;f n=fbm(x*5+9,y*5,z*5,6),n2=fbm(x*14+3,y*14,z*14,5);nz[j][i]=n;f L_=fabsf(la)*57.3f+(n-.5f)*22;
  f gr[3]={.10,.24,.07},de[3]={.62,.47,.27},bo[3]={.13,.22,.11},tu[3]={.42,.38,.29},c[3];
  f d=ss(12,20,L_)*(1-ss(30,40,L_)),b=ss(42,52,L_),t=ss(60,68,L_);
  for(int k=0;k<3;k++){c[k]=L(L(L(gr[k],de[k],d),bo[k],b),tu[k],t)*(.65f+.7f*n2);f oc=((f[]){.012,.055,.16})[k]*(.75f+.6f*n);er[j][i][k]=L(oc,c[k],m);}
  f wx=x+.35f*(fbm(x*2.2f,y*2.2f,z*2.2f+5,4)-.5f),wy=y+.18f*(fbm(x*3+8,y*3,z*3,4)-.5f);cloud[j][i]=ss(.50f,.74f,fbm(wx*3.2f+20,wy*6.5f,z*3.2f+4,7));
  f q=fbm(x*9+30,y*9,z*9,3);f s=vn(x*170,y*170,z*170)*vn(x*90+5,y*90,z*90);lights[j][i]=m*ss(.42f,.62f,q)*ss(.33f,.72f,s)*(1-ss(50,64,fabsf(la)*57.3f));
  mo[j][i]=.52f+.40f*(fbm(x*7,y*7,z*7,6)-.5f)-.26f*ss(.47f,.62f,fbm(x*1.9f+2,y*1.9f+6,z*1.9f,4));}}
 srand(5);for(int n=0;n<1500;n++){f u=rand()/(f)RAND_MAX,v=2*rand()/(f)RAND_MAX-1;f r=.008f+.10f*powf(rand()/(f)RAND_MAX,7);f lo=2*M_PI*(u-.5f),la=asinf(v);f cx=cosf(la)*cosf(lo),cy=v,cz=cosf(la)*sinf(lo);int ray=r>.045f&&rand()%3==0;f R=r*(ray?6:1.5f);
  int j0=(.5f-(la+R)/M_PI)*TH,j1=(.5f-(la-R)/M_PI)*TH;if(j0<0)j0=0;if(j1>=TH)j1=TH-1;for(int j=j0;j<=j1;j++){f a=M_PI*(.5f-(j+.5f)/TH);f dw=R/fmaxf(cosf(a),.05f);int hw=dw/(2*M_PI)*TW+2;if(hw>TW/2)hw=TW/2;int ic=u*TW;for(int q=-hw;q<=hw;q++){int i=((ic+q)%TW+TW)%TW;f b=2*M_PI*((i+.5f)/TW-.5f);f dd=acosf(fminf(1,cosf(a)*cosf(b)*cx+sinf(a)*cy+cosf(a)*sinf(b)*cz))/r;
   if(dd<1)mo[j][i]*=.80f+.16f*dd*dd;else if(dd<1.35f)mo[j][i]+=.13f*(1-(dd-1)/.35f);if(ray&&dd<6){f an=atan2f(sinf(a)-cy,b-lo);mo[j][i]+=.13f*(1-dd/6)*ss(.45f,.8f,vn(an*7+n,n,0));}}}}
 star=calloc(SW*SH*3,4);for(int y=0;y<SH;y++)for(int x=0;x<SW;x++){f d=((x-700)*.80f+(y-1150)*-.60f)/330.f;f nn=fbm(x*.0042f,y*.0042f,3,6),n3=fbm(x*.011f,y*.011f,9,5);f b=expf(-d*d*1.3f)*ss(.28f,.72f,nn)*1.0f;f du=expf(-d*d*7)*ss(.42f,.62f,n3);b*=1-.75f*du;f*p=star+3*(y*SW+x);b=powf(b,1.7f);p[0]=b*.34f+.002f;p[1]=b*.25f+.003f;p[2]=b*.38f+.009f;}
 for(int n=0;n<9000;n++){f x=rand()/(f)RAND_MAX*SW,y=rand()/(f)RAND_MAX*SH;f d=((x-700)*.80f+(y-1150)*-.60f)/330.f;if(n>2600&&rand()/(f)RAND_MAX>expf(-d*d*1.6f))continue;f m=powf(rand()/(f)RAND_MAX,9);f r=.65f+1.5f*m,a=.28f+1.1f*m;f w=rand()/(f)RAND_MAX;for(int j=-5;j<=5;j++)for(int i=-5;i<=5;i++){int X=x+i,Y=y+j;if(X<0||Y<0||X>=SW||Y>=SH)continue;f g=a*expf(-((X-x)*(X-x)+(Y-y)*(Y-y))/(r*r));f*p=star+3*(Y*SW+X);p[0]+=g*(.8f+.3f*w);p[1]+=g*.92f;p[2]+=g*(1.15f-.35f*w);}}}
static inline void st(f x,f y,f*o){int i=x,j=y;if(i<0)i=0;if(j<0)j=0;if(i>SW-2)i=SW-2;if(j>SH-2)j=SH-2;f u=x-i,v=y-j;if(u<0)u=0;if(v<0)v=0;f*a=star+3*(j*SW+i),*b=a+3,*c=a+3*SW,*d=c+3;for(int k=0;k<3;k++)o[k]=L(L(a[k],b[k],u),L(c[k],d[k],u),v);}
static inline f sm(f t[TH][TW],f lo,f la){f x=(lo/(2*M_PI)+.5f)*TW-.5f,y=(.5f-la/M_PI)*TH-.5f;int i=floorf(x),j=floorf(y);f u=x-i,v=y-j;int i2=(i+1)&(TW-1);i&=TW-1;int j2=j+1;if(j<0)j=0;if(j2>TH-1)j2=TH-1;if(j>TH-1)j=TH-1;return L(L(t[j][i],t[j][i2],u),L(t[j2][i],t[j2][i2],u),v);}
static void sm3(f lo,f la,f*o){f x=(lo/(2*M_PI)+.5f)*TW-.5f,y=(.5f-la/M_PI)*TH-.5f;int i=floorf(x),j=floorf(y);f u=x-i,v=y-j;int i2=(i+1)&(TW-1);i&=TW-1;int j2=j+1;if(j<0)j=0;if(j2>TH-1)j2=TH-1;for(int k=0;k<3;k++)o[k]=L(L(er[j][i][k],er[j][i2][k],u),L(er[j2][i][k],er[j2][i2][k],u),v);}
static inline u8 tone(f x){x=(x-.0035f)*1.28f;x=x/(1+x*.28f);x=x<0?0:x;x=powf(x,.4545f);return x>1?255:(u8)(255*x+.5f);}
static void moonpx(f nx,f ny,f nz_,f sx,f sy,f sz,f spin,f*c){f la=asinf(ny<-1?-1:ny>1?1:ny),lo=atan2f(nx,nz_)+spin;f a=sm(mo,lo,la);f e=.012f;f gx=(sm(mo,lo+e,la)-a)*5.5f,gy=(sm(mo,lo,la+e)-a)*5.5f;f d=(nx-gx*.5f)*sx+(ny-gy*.5f)*sy+nz_*sz;d=cl(d*1.15f);c[0]=a*d*1.25f;c[1]=a*d*1.2f;c[2]=a*d*1.12f;}
/* p: 0 t,1 stars,2 starx,3 stary | earth 4 cx,5 cy,6 R,7 tilt,8 spin,9 sunx,10 suny,11 sunz,12 poleice lat,13 eqice halfwidth,14 bake,15 bulge,16 bulgeangle | moon 17 cx,18 cy,19 r,20 alpha,21 toward */
void space(const f*p,u8*o){f t=p[0];f sl=sqrtf(p[9]*p[9]+p[10]*p[10]+p[11]*p[11]);f sx=p[9]/sl,sy=p[10]/sl,sz=p[11]/sl;f ct=cosf(p[7]),sn=sinf(p[7]);f R=p[6];f cb=cosf(p[16]),sb=sinf(p[16]);
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f c[3];st(x+p[2],y+p[3],c);for(int k=0;k<3;k++)c[k]*=p[1];
  f mx=(x-p[17])/p[19],my=(y-p[18])/p[19],md=mx*mx+my*my;if(p[20]>0&&md<1.02f){f a=cl((1-sqrtf(md))*p[19]+.5f);f nzv=sqrtf(fmaxf(0,1-md)),q[3];moonpx(mx,-my,nzv,sx,sy,sz,0,q);f al=a*cl((p[20]*1.5f-vn(mx*6+9,my*6+9,2)*.5f)*3);for(int k=0;k<3;k++)c[k]=L(c[k],q[k],al);}
  f ex=(x-p[4])/R,ey=-(y-p[5])/R,ed=sqrtf(ex*ex+ey*ey);
  if(ed<2.2f){f lit=cl((ex*sx+ey*sy)/fmaxf(ed,.01f)*.8f+.35f+.5f*sz);
   if(ed>.985f){f h=expf(-(ed-1)*17)*(.2f+.9f*lit);if(ed<1)h*=1;f w=ed>1?1:0;c[0]+=w*h*.10f;c[1]+=w*h*.30f;c[2]+=w*h*.85f;}
   if(ed<1.004f){f a=cl((1-ed)*R+.5f);f z=sqrtf(fmaxf(0,1-ed*ed));f d=ex*sx+ey*sy+z*sz;
    /* undo tilt then spin */ f X=ct*ex+sn*ey,Y0=-sn*ex+ct*ey,cp=cosf(p[21]),sp_=sinf(p[21]);f Y=cp*Y0+sp_*z,Z=-sp_*Y0+cp*z;f la=asinf(Y<-1?-1:Y>1?1:Y),lo=atan2f(X,Z)+p[8];lo=fmodf(lo+5*M_PI,2*M_PI)-M_PI;
    f q[3];sm3(lo,la,q);f m=sm(land,lo,la),n=sm(nz,lo,la),deg=la*57.3f,ad=fabsf(deg);
    f bk=p[14]*ss(48,66,ad+(n-.5f)*30);f bc[3]={.50,.24,.10};for(int k=0;k<3;k++)q[k]=L(q[k],bc[k]*(.6f+.9f*n)*(m>.5f?1.f:.55f),bk*(m>.5f?1:.35f));
    f ic=ss(p[12]-3,p[12]+3,ad+(n-.5f)*26);if(p[13]>0)ic=fmaxf(ic,1-ss(p[13]-3,p[13]+3,ad+(n-.5f)*24));for(int k=0;k<3;k++)q[k]=L(q[k],((f[]){.74,.82,.90})[k]*(.85f+.3f*n),ic);
    f cv=sm(cloud,lo+t*.012f+.0f,la),cs=sm(cloud,lo+t*.012f+.012f*sx,la+.010f*sy);f day=ss(-.10f,.32f,d)*(.35f+.75f*cl(d));f tw_=expf(-(d-.02f)*(d-.02f)*150)*.16f;
    f hx=sx,hy=sy,hz=sz+1,hl=sqrtf(hx*hx+hy*hy+hz*hz);f sp=powf(cl((ex*hx+ey*hy+z*hz)/hl),70)*(1-m)*(1-ic)*.55f;f lg=sm(lights,lo,la)*(1-ss(-.22f,.05f,d))*(1-.7f*cv);
    f fr=powf(1-z,2.6f);for(int k=0;k<3;k++){f v=q[k]*(1-.45f*cs)*day*1.55f+sp*day;v=L(v,.95f*day*1.15f,cv*.88f);v+=((f[]){.9,.35,.12})[k]*tw_*.35f;v+=((f[]){1.5,.95,.42})[k]*lg*1.3f;v+=((f[]){.10,.34,.95})[k]*fr*(day*.95f+.05f);v+=((f[]){.003,.006,.014})[k];q[k]=v;}
    for(int k=0;k<3;k++)c[k]=L(c[k],q[k],a);}
   if(p[15]>0){f u=cb*ex+sb*ey,v=-sb*ex+cb*ey;f ra=1.05f+p[15],rb=1.05f;f e=sqrtf(u*u/(ra*ra)+v*v/(rb*rb));f px=R*rb;f in=cl((1-e)*px+.5f);if(in>0){f rim=expf(-(1-e)*13);f o_=ed>1?.50f:.20f;f al=in*(o_*cl(p[15]*6)+.75f*rim*cl(p[15]*9));f wv=.85f+.15f*sinf(u*26+t*3);c[0]=L(c[0],.12f*wv,al);c[1]=L(c[1],.55f*wv,al);c[2]=L(c[2],1.05f*wv,al);}}
  }
  f vg=1-.35f*ss(700,1300,hypotf(x-540,(y-820)*.9f));u8*q=o+4*(y*W+x);q[2]=tone(c[0]*vg);q[1]=tone(c[1]*vg);q[0]=tone(c[2]*vg);q[3]=255;}}
/* sea: 0 t,1 horizon,2 moonx,3 moon height above horizon,4 r,5 moon amount,6 dissolve,7 star gain,8 starx,9 wave amp */
void sea(const f*p,u8*o){f t=p[0],yh=p[1],F=1150;f mxs=(p[2]-540)/F,mys=p[3]/F,ml=sqrtf(mxs*mxs+mys*mys+1);f Mx=mxs/ml,My=mys/ml,Mz=1/ml;f M=p[5];
 for(int y=0;y<H;y++)for(int x=0;x<W;x++){f c[3];if(y<yh+1){st(x+p[8],y-yh+2300,c);f e=(yh-y);f ex=1-.75f*expf(-e/150);for(int k=0;k<3;k++)c[k]*=p[7]*ex;f hz=expf(-e/230);c[0]+=hz*(.012f+.05f*M);c[1]+=hz*(.025f+.085f*M);c[2]+=hz*(.055f+.15f*M);
   f dx=x-p[2],dy=y-(yh-p[3]),dd=sqrtf(dx*dx+dy*dy);f g=M*(.42f*expf(-dd/95)+.16f*expf(-dd/360));c[0]+=g*.75f;c[1]+=g*.86f;c[2]+=g;
   if(dd<p[4]+1){f a=cl(p[4]-dd+.5f);f nx=dx/p[4],ny=-dy/p[4],q[3];moonpx(nx,ny,sqrtf(fmaxf(0,1-nx*nx-ny*ny)),.18f,.12f,.97f,0,q);f nn=vn(nx*5+9,ny*5+9,1)*.65f+vn(nx*14+9,ny*14+9,4)*.35f;f al=a*ss(p[6]-.06f,p[6]+.06f,nn+.10f);f ed=expf(-(nn+.10f-p[6])*(nn+.10f-p[6])*260)*(p[6]>.02f?1:0)*a;for(int k=0;k<3;k++)c[k]=L(c[k],q[k]*1.75f,al)+ed*((f[]){.5,.9,1.6})[k];}
  }else{f s=y-yh;f z=150/s;f X=(x-540)/F*z*8,Z=z*8;f fade=1/(1+z*z*1.1f);f nx=0,nz=0;static const f D[7][4]={{.9,.43,1.7,1.1},{-.7,.71,2.9,1.5},{.3,.95,4.3,1.9},{-.95,.3,6.7,2.5},{.6,-.8,9.7,3.1},{.05,1,14.3,3.9},{-.5,.86,21,4.7}};
   f wx=vn(X*.9f,Z*.9f,t*.25f)*2.2f;for(int k=0;k<7;k++){f a=.17f/(1+k*.42f)*(k>3?fade:sqrtf(fade));f ph=cosf((D[k][0]*X+D[k][1]*Z)*D[k][2]+t*D[k][3]+wx*(1+k*.3f));nx+=a*D[k][0]*ph;nz+=a*D[k][1]*ph;}nx*=p[9];nz*=p[9];
   f vx=(x-540)/F,vy=-s/F,vz=1,vl=1/sqrtf(vx*vx+vy*vy+1);vx*=vl;vy*=vl;vz*=vl;f nl=1/sqrtf(1+nx*nx+nz*nz);f Nx=nx*nl,Ny=nl,Nz=nz*nl;f dn=vx*Nx+vy*Ny+vz*Nz;f rx=vx-2*dn*Nx,ry=fabsf(vy-2*dn*Ny),rz=vz-2*dn*Nz;f fr=.03f+.97f*powf(1-cl(-dn),5);
   f sk=expf(-ry*6);f col[3]={.010f+sk*(.012f+.05f*M),.020f+sk*(.025f+.085f*M),.045f+sk*(.05f+.15f*M)};f md=cl(rx*Mx+ry*My+rz*Mz);f gl=powf(md,900)*26+powf(md,90)*1.1f;f sv[3];st(540+rx*900+p[8]*.5f,1500-ry*900,sv);
   for(int k=0;k<3;k++)c[k]=((f[]){.003,.011,.022})[k]*(1+1.5f*M)+fr*(col[k]*1.6f+sv[k]*p[7]*.35f+M*gl*((f[]){.8,.9,1})[k]);}
  f vg=1-.4f*ss(750,1350,hypotf(x-540,(y-900)*.85f));u8*q=o+4*(y*W+x);q[2]=tone(c[0]*vg);q[1]=tone(c[1]*vg);q[0]=tone(c[2]*vg);q[3]=255;}}
