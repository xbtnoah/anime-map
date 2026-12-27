#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float f;static inline f fr(f x){return x-floorf(x);}
static inline f H(int x,int y,int z){unsigned n=x*374761393u+y*668265263u+z*2147483647u*3u+z*1274126177u;n=(n^(n>>13))*1274126177u;n^=n>>16;return (n&0xffffff)/16777215.f;}
#define L(a,b,t) ((a)+((b)-(a))*(t))
static inline f G(int i,int j,int k,f x,f y,f z){f a=H(i,j,k)*6.2832f,c=H(i+57,j+13,k+91)*2-1;f q=sqrtf(1-c*c);return cosf(a)*q*x+sinf(a)*q*y+c*z;}
static f N(f x,f y,f z){int i=floorf(x),j=floorf(y),k=floorf(z);x-=i;y-=j;z-=k;f u=x*x*x*(x*(x*6-15)+10),v=y*y*y*(y*(y*6-15)+10),w=z*z*z*(z*(z*6-15)+10);
return L(L(L(G(i,j,k,x,y,z),G(i+1,j,k,x-1,y,z),u),L(G(i,j+1,k,x,y-1,z),G(i+1,j+1,k,x-1,y-1,z),u),v),L(L(G(i,j,k+1,x,y,z-1),G(i+1,j,k+1,x-1,y,z-1),u),L(G(i,j+1,k+1,x,y-1,z-1),G(i+1,j+1,k+1,x-1,y-1,z-1),u),v),w);}
static f bil(f x,f y,f z,int o){f a=.5,s=0;for(int i=0;i<o;i++){f n=fabsf(N(x,y,z));s+=a*n*2.3f;f t=x;x=(t*.8f+z*.6f)*2.07f+3.1f;f y0=y;y=(y0*.86f+(z*.8f-t*.6f)*.5f)*2.07f+7.7f;z=((z*.8f-t*.6f)*.86f-y0*.5f)*2.07f+1.3f;a*=.5;}return s;}
int NS;f S[80][4];f base;f sd;
static f dens(f x,f y,f z,int o){if(y<base-.05f)return 0;f d=1e9;for(int i=0;i<NS;i++){f a=x-S[i][0],b=(y-S[i][1])*1.05f,c=z-S[i][2];f q=sqrtf(a*a+b*b+c*c)-S[i][3];f k=.09f,h=fmaxf(k-fabsf(d-q),0)/k;d=fminf(d,q)-h*h*k*.25f;}
if(d>.2f)return 0;f n=bil(x*3.1f+sd,y*3.1f,z*3.1f,o);f v=-d+(n-.30f)*.34f;v*=fminf(1,fmaxf(0,(y-base+.05f)*9));return v<=0?0:fminf(v*26,1);}
int main(int c,char**v){int W=atoi(v[1]),HH=atoi(v[2]);int seed=atoi(v[3]);int type=atoi(v[4]);srand(seed);sd=seed*13.7f;
#define R (rand()/(f)RAND_MAX)
f asp=(f)W/HH;base=-.62f;NS=0;f hw=asp*.80f;
if(type==0){int tw=3;for(int t=0;t<tw;t++){f cx=(R*1.5f-.75f)*hw*.55f,top=.15f+.55f*R;int n=9;for(int i=0;i<n;i++){f u=i/(f)(n-1);S[NS][3]=.13f+.17f*(1-u)*(.7f+.6f*R)+(i>n-3?.05f:0);S[NS][0]=cx+(R-.5f)*.35f*(1.2f-u);S[NS][1]=base+.12f+(top-base-.2f)*u;S[NS][2]=(R-.5f)*.4f;NS++;}}for(int i=0;i<13;i++){S[NS][3]=.12f+.13f*R;S[NS][0]=(R*2-1)*hw*.78f;S[NS][1]=base+.06f+R*.12f;S[NS][2]=(R-.5f)*.5f;NS++;}}
else{base=-.45f;for(int i=0;i<17;i++){f q=(R+R-1);S[NS][0]=q*hw*.82f;S[NS][3]=.15f+.2f*(1-fabsf(q))*(.6f+.6f*R);S[NS][1]=base+.12f+R*.42f*(1-fabsf(q));S[NS][2]=(R-.5f)*.45f;NS++;}}
unsigned char*o=calloc(W*HH,4);f sx=-.80f,sy=.46f,sz=.22f;f l=sqrtf(sx*sx+sy*sy+sz*sz);sx/=l;sy/=l;sz/=l;
#pragma omp parallel for schedule(dynamic,4)
for(int j=0;j<HH;j++)for(int i=0;i<W;i++){f X=((i+.5f)/W*2-1)*asp,Y=1-(j+.5f)/HH*2;f T=1,cr=0,cg=0,cb=0;f st=.022f;f z=.95f-H(i,j,5)*st;
 for(;z>-.95f&&T>.012f;z-=st){f d=dens(X,Y,z,5);if(d<=0){continue;}f a=1-expf(-d*st*34);f s=0,q=.035f;f px=X,py=Y,pz=z;for(int k=0;k<6;k++){px+=sx*q;py+=sy*q;pz+=sz*q;s+=dens(px,py,pz,3)*q;q*=1.45f;}
  f li=expf(-s*15)*.62f+expf(-s*3.6f)*.20f;f hgt=fminf(1,fmaxf(0,(Y-base)/1.2f));f ao=.55f+.45f*hgt;
  f r=.98f*li+(.40f+.10f*hgt)*ao,g=.70f*li+(.33f+.14f*hgt)*ao,b=.40f*li+(.60f+.10f*hgt)*ao;cr+=T*a*r;cg+=T*a*g;cb+=T*a*b;T*=1-a;}
 f A=1-T;f fade=fminf(1,fmaxf(0,(Y-base+.02f)/.22f));if(A>.004f){cr/=A;cg/=A;cb/=A;}A*=fade*fade*(3-2*fade);
 unsigned char*p=o+(j*W+i)*4;f k[3]={cr,cg,cb};for(int q=0;q<3;q++){f e=k[q];e=e/(1+e*.12f)*1.1f;p[q]=fminf(255,fmaxf(0,e*255));}p[3]=fminf(255,A*255);}
fwrite(o,4,W*HH,stdout);}
