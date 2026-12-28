// toy3d: small software renderer for vertical shorts (deferred shading, sun shadows, AO, bloom, FXAA)
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#define W 1080
#define H 1920
#define SM 2048
#define N (W*H)
typedef struct{float x,y,z,nx,ny,nz,u,v;}V;
typedef struct{float m[12];const V*v;const uint32_t*c;int n;uint32_t tint;int tex,flags;float bx,by,bz,br;}Inst; // flags:1 two-sided 2 no shadow 4 use tint
typedef struct{int w,h;const uint8_t*p;}Tex;
typedef struct{float eye[3],r[3],u[3],f[3],tx,ty;float sun[3],sunc[3],sky[3],gnd[3],fogc[3],fog0,fog1,hor[3],zen[3],flat[3];float smc[3],smr;float glow,expo,sat,vig;float tint[3];float rim;int nl;float L[8][8];}Env;
typedef struct{float x,y,z,s,r,g,b,a,ax,ay;int kind;}Spr; // kind 0 soft,1 disc,2 streak(ax,ay px),3 square(rot ax) ; +16 additive ; +32 no depth
static float zb[N] __attribute__((aligned(64)));static uint32_t al[N] __attribute__((aligned(64))),nr[N] __attribute__((aligned(64)));
static float hdr[H][3][W] __attribute__((aligned(64)));
static float sm[SM*SM] __attribute__((aligned(64))),sms[SM*SM] __attribute__((aligned(64)));
static float ao[H/4+2][W/4+2],ao2[H/4+2][W/4+2];
static float sr[3],su[3];
#define CL(x,a,b) ((x)<(a)?(a):(x)>(b)?(b):(x))
static inline float dot(const float*a,const float*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static inline uint32_t packn(float x,float y,float z,uint32_t mat){return ((uint32_t)(int)(x*127)&255)|(((uint32_t)(int)(y*127)&255)<<8)|(((uint32_t)(int)(z*127)&255)<<16)|(mat<<24);}
typedef struct{float sx,sy,zi,nx,ny,nz,u,v;}P;
static void span(const P*a,const P*b,const P*c,uint32_t col,uint32_t mat,const Tex*tx,int sw,int sh,float*zbuf,int depthonly){
  float ar=(b->sx-a->sx)*(c->sy-a->sy)-(c->sx-a->sx)*(b->sy-a->sy);
  if(fabsf(ar)<1e-4f||ar!=ar)return; if(ar<0){const P*t=b;b=c;c=t;ar=-ar;}
  float y0=fminf(a->sy,fminf(b->sy,c->sy)),y1=fmaxf(a->sy,fmaxf(b->sy,c->sy));
  if(y1<0||y0>sh)return; int ys=(int)ceilf(fmaxf(y0,0)-.5f),ye=(int)ceilf(fminf(y1,sh)-.5f); if(ys<0)ys=0; if(ye>sh)ye=sh;
  float ia=1/ar,e1x=b->sx-a->sx,e1y=b->sy-a->sy,e2x=c->sx-a->sx,e2y=c->sy-a->sy;
#define GR(f,dx,dy) float dx=((b->f-a->f)*e2y-(c->f-a->f)*e1y)*ia,dy=((c->f-a->f)*e1x-(b->f-a->f)*e2x)*ia
  GR(zi,zx,zy); const P*p[3]={a,b,c}; int smooth=0; uint32_t nn=0; float nxx=0,nxy=0,nyx=0,nyy=0,nzx=0,nzy=0,ux=0,uy=0,vx=0,vy=0,a0u=0,a0v=0; const uint8_t*tp=0;int tw=0,th=0;
  if(!depthonly){ smooth=(a->nx!=b->nx||a->ny!=b->ny||a->nz!=b->nz||a->nx!=c->nx||a->ny!=c->ny);
    if(smooth){GR(nx,q1,q2);GR(ny,q3,q4);GR(nz,q5,q6);nxx=q1;nxy=q2;nyx=q3;nyy=q4;nzx=q5;nzy=q6;}
    nn=packn(a->nx,a->ny,a->nz,mat);}
  if(tx){float bu=b->u*b->zi,cu=c->u*c->zi,bv=b->v*b->zi,cv=c->v*c->zi;a0u=a->u*a->zi;a0v=a->v*a->zi;
    ux=((bu-a0u)*e2y-(cu-a0u)*e1y)*ia;uy=((cu-a0u)*e1x-(bu-a0u)*e2x)*ia;vx=((bv-a0v)*e2y-(cv-a0v)*e1y)*ia;vy=((cv-a0v)*e1x-(bv-a0v)*e2x)*ia;
    tp=tx->p;tw=tx->w;th=tx->h;
    float ta=fabsf((b->u-a->u)*(c->v-a->v)-(c->u-a->u)*(b->v-a->v))*tw*th; while(ta>ar*2.2f&&tw>4&&th>4){tp+=tw*th*4;tw>>=1;th>>=1;ta*=.25f;}}
  for(int y=ys;y<ye;y++){float yc=y+.5f,xl=1e9f,xr=-1e9f;
    for(int k=0;k<3;k++){const P*q=p[k],*r=p[(k+1)%3];float qa=q->sy,qb=r->sy;if((qa<=yc)!=(qb<=yc)){float x=q->sx+(r->sx-q->sx)*(yc-qa)/(qb-qa);if(x<xl)xl=x;if(x>xr)xr=x;}}
    if(xr<=0||xl>=sw)continue; int xs=(int)ceilf(fmaxf(xl,0)-.5f),xe=(int)ceilf(fminf(xr,sw)-.5f); if(xs<0)xs=0; if(xe>sw)xe=sw; if(xs>=xe)continue;
    float dy=yc-a->sy,bx=.5f-a->sx; float z0=a->zi+zy*dy+zx*bx; float*z=zbuf+y*sw;
    if(depthonly){
      if(!tx){for(int x=xs;x<xe;x++){float q=z0+zx*x;z[x]=q>z[x]?q:z[x];}}
      else for(int x=xs;x<xe;x++){float q=z0+zx*x;if(q<=z[x])continue;float dx=x+bx;float iw=1/(a->zi+zy*dy+zx*dx);(void)iw;float uu=(a->u+((b->u-a->u)*e2y-(c->u-a->u)*e1y)*ia*dx+((c->u-a->u)*e1x-(b->u-a->u)*e2x)*ia*dy),vv=(a->v+((b->v-a->v)*e2y-(c->v-a->v)*e1y)*ia*dx+((c->v-a->v)*e1x-(b->v-a->v)*e2x)*ia*dy);
        int ui=CL((int)(uu*tw),0,tw-1),vi=CL((int)(vv*th),0,th-1);if(tp[(vi*tw+ui)*4+3]>127)z[x]=q;}
      continue;}
    uint32_t*A=al+y*sw,*B=nr+y*sw;
    if(tx){for(int x=xs;x<xe;x++){float q=z0+zx*x;if(q<=z[x])continue;float dx=x+bx,iw=1/q,uu=(a0u+ux*dx+uy*dy)*iw*tw-.5f,vv=(a0v+vx*dx+vy*dy)*iw*th-.5f;
        int ui=(int)floorf(uu),vi=(int)floorf(vv);float fu=uu-ui,fv=vv-vi;int u1=CL(ui+1,0,tw-1),v1=CL(vi+1,0,th-1);ui=CL(ui,0,tw-1);vi=CL(vi,0,th-1);
        const uint8_t*c0=tp+(vi*tw+ui)*4,*c1=tp+(vi*tw+u1)*4,*c2=tp+(v1*tw+ui)*4,*c3=tp+(v1*tw+u1)*4;float w0=(1-fu)*(1-fv),w1=fu*(1-fv),w2=(1-fu)*fv,w3=fu*fv;
        float aa=c0[3]*w0+c1[3]*w1+c2[3]*w2+c3[3]*w3;if(aa<128)continue;uint32_t o=0;for(int k=0;k<3;k++){float s=(c0[k]*w0*c0[3]+c1[k]*w1*c1[3]+c2[k]*w2*c2[3]+c3[k]*w3*c3[3])/aa;o|=(uint32_t)CL(s,0,255)<<(8*k);}
        z[x]=q;A[x]=o|(mat<<24);B[x]=nn;}}
    else if(!smooth){uint32_t cc=(col&0xffffff)|(mat<<24);for(int x=xs;x<xe;x++){float q=z0+zx*x;int m=q>z[x];z[x]=m?q:z[x];A[x]=m?cc:A[x];B[x]=m?nn:B[x];}}
    else{uint32_t cc=(col&0xffffff)|(mat<<24);float n0=a->nx+nxy*dy+nxx*bx,n1=a->ny+nyy*dy+nyx*bx,n2=a->nz+nzy*dy+nzx*bx;
      for(int x=xs;x<xe;x++){float q=z0+zx*x;int m=q>z[x];uint32_t v=packn(n0+nxx*x,n1+nyx*x,n2+nzx*x,mat);z[x]=m?q:z[x];A[x]=m?cc:A[x];B[x]=m?v:B[x];}}
  }}
static uint32_t mulc(uint32_t a,uint32_t b){uint32_t o=a&0xff000000u;for(int k=0;k<24;k+=8)o|=((((a>>k)&255)*((b>>k)&255)+127)/255)<<k;return o;}
static void xf(const float*m,const V*v,float*o){o[0]=m[0]*v->x+m[1]*v->y+m[2]*v->z+m[3];o[1]=m[4]*v->x+m[5]*v->y+m[6]*v->z+m[7];o[2]=m[8]*v->x+m[9]*v->y+m[10]*v->z+m[11];}
static void draw(const Env*e,const Inst*in,const Tex*T){
  const float*m=in->m;float s=sqrtf(fmaxf(m[0]*m[0]+m[4]*m[4]+m[8]*m[8],fmaxf(m[1]*m[1]+m[5]*m[5]+m[9]*m[9],m[2]*m[2]+m[6]*m[6]+m[10]*m[10])));
  V cc={in->bx,in->by,in->bz};float c[3],d[3];xf(m,&cc,c);for(int k=0;k<3;k++)d[k]=c[k]-e->eye[k];float R=in->br*s,cz=dot(d,e->f);
  if(cz<-R+.05f)return; if(fabsf(dot(d,e->r))>(cz>0?cz:0)*e->tx+R*sqrtf(1+e->tx*e->tx)+.01f)return; if(fabsf(dot(d,e->u))>(cz>0?cz:0)*e->ty+R*sqrtf(1+e->ty*e->ty)+.01f)return;
  float i0=1/(m[0]*m[0]+m[4]*m[4]+m[8]*m[8]+1e-12f),i1=1/(m[1]*m[1]+m[5]*m[5]+m[9]*m[9]+1e-12f),i2=1/(m[2]*m[2]+m[6]*m[6]+m[10]*m[10]+1e-12f);
  const Tex*tx=in->tex>=0?T+in->tex:0;
  for(int t=0;t<in->n;t++){const V*v=in->v+t*3;uint32_t col=in->c[t],mat=col>>24;float p[3][3],nn[3][3];
    for(int k=0;k<3;k++){xf(m,v+k,p[k]);float a=v[k].nx*i0,b=v[k].ny*i1,q=v[k].nz*i2;nn[k][0]=m[0]*a+m[1]*b+m[2]*q;nn[k][1]=m[4]*a+m[5]*b+m[6]*q;nn[k][2]=m[8]*a+m[9]*b+m[10]*q;float l=1/sqrtf(dot(nn[k],nn[k])+1e-12f);for(int j=0;j<3;j++)nn[k][j]*=l;}
    float g[3],to[3],fd;for(int j=0;j<3;j++){g[j]=nn[0][j]+nn[1][j]+nn[2][j];to[j]=e->eye[j]-p[0][j];}
    float ea[3]={p[1][0]-p[0][0],p[1][1]-p[0][1],p[1][2]-p[0][2]},eb[3]={p[2][0]-p[0][0],p[2][1]-p[0][1],p[2][2]-p[0][2]};float fn[3]={ea[1]*eb[2]-ea[2]*eb[1],ea[2]*eb[0]-ea[0]*eb[2],ea[0]*eb[1]-ea[1]*eb[0]};if(dot(fn,g)<0)for(int j=0;j<3;j++)fn[j]=-fn[j];
    fd=dot(fn,to); if(fd<=0){if(!(in->flags&1)&&mat!=3)continue;if(mat!=3)for(int k=0;k<3;k++)for(int j=0;j<3;j++)nn[k][j]=-nn[k][j];}
    if(in->flags&4)col=mulc(col,in->tint);
    P q[5];int nq=0;P tmp[3];float z[3];for(int k=0;k<3;k++){float dd[3]={p[k][0]-e->eye[0],p[k][1]-e->eye[1],p[k][2]-e->eye[2]};tmp[k]=(P){dot(dd,e->r)/e->tx,dot(dd,e->u)/e->ty,0,nn[k][0],nn[k][1],nn[k][2],v[k].u,v[k].v};z[k]=dot(dd,e->f);}
    const float nz=.06f; if(z[0]<nz&&z[1]<nz&&z[2]<nz)continue;
    for(int k=0;k<3;k++){int j=(k+1)%3;if(z[k]>=nz){P o=tmp[k];o.zi=z[k];q[nq++]=o;}if((z[k]>=nz)!=(z[j]>=nz)){float f=(nz-z[k])/(z[j]-z[k]);P o;float*A=(float*)&tmp[k],*B=(float*)&tmp[j],*O=(float*)&o;for(int i=0;i<8;i++)O[i]=A[i]+(B[i]-A[i])*f;o.zi=nz;q[nq++]=o;}}
    for(int k=0;k<nq;k++){float iz=1/q[k].zi;q[k].sx=W*.5f*(1+q[k].sx*iz);q[k].sy=H*.5f*(1-q[k].sy*iz);q[k].zi=iz;}
    for(int k=2;k<nq;k++)span(&q[0],&q[k-1],&q[k],col,mat,tx,W,H,zb,0);
  }}
static void sbasis(const Env*e){float a[3]={0,1,0};if(fabsf(e->sun[1])>.97f){a[0]=1;a[1]=0;}sr[0]=a[1]*e->sun[2]-a[2]*e->sun[1];sr[1]=a[2]*e->sun[0]-a[0]*e->sun[2];sr[2]=a[0]*e->sun[1]-a[1]*e->sun[0];float l=1/sqrtf(dot(sr,sr));for(int k=0;k<3;k++)sr[k]*=l;su[0]=e->sun[1]*sr[2]-e->sun[2]*sr[1];su[1]=e->sun[2]*sr[0]-e->sun[0]*sr[2];su[2]=e->sun[0]*sr[1]-e->sun[1]*sr[0];}
static void sdraw(const Env*e,const Inst*in,const Tex*T,float*buf){if(in->flags&2)return;float k=SM*.5f/e->smr;const Tex*tx=in->tex>=0?T+in->tex:0;
  V cc={in->bx,in->by,in->bz};float c[3];xf(in->m,&cc,c);for(int j=0;j<3;j++)c[j]-=e->smc[j];const float*m=in->m;float s=sqrtf(fmaxf(m[0]*m[0]+m[4]*m[4]+m[8]*m[8],fmaxf(m[1]*m[1]+m[5]*m[5]+m[9]*m[9],m[2]*m[2]+m[6]*m[6]+m[10]*m[10])))*in->br;if(fabsf(dot(c,sr))>e->smr+s||fabsf(dot(c,su))>e->smr+s)return;
  for(int t=0;t<in->n;t++){uint32_t mat=in->c[t]>>24;if(mat==2||mat==4)continue;const V*v=in->v+t*3;P q[3];for(int i=0;i<3;i++){float p[3];xf(in->m,v+i,p);for(int j=0;j<3;j++)p[j]-=e->smc[j];q[i]=(P){SM*.5f+dot(p,sr)*k,SM*.5f+dot(p,su)*k,dot(p,e->sun)+500,0,0,0,v[i].u,v[i].v};}
    span(&q[0],&q[1],&q[2],0,0,tx,SM,SM,buf,1);}}
void shadow_static(const Env*e,const Inst*in,int n,const Tex*T){sbasis(e);memset(sms,0,sizeof sms);for(int i=0;i<n;i++)sdraw(e,in+i,T,sms);}
static inline float hsh(int x,int y){uint32_t h=(uint32_t)x*374761393u+(uint32_t)y*668265263u;h=(h^(h>>13))*1274126177u;return (float)((h>>8)&0xffff)*(1/65535.f);}
static inline float vn(float x,float y){float fx=floorf(x),fy=floorf(y);int X=(int)fx,Y=(int)fy;x-=fx;y-=fy;x=x*x*(3-2*x);y=y*y*(3-2*y);float a=hsh(X,Y),b=hsh(X+1,Y),c=hsh(X,Y+1),d=hsh(X+1,Y+1);return a+(b-a)*x+(c-a)*y+(a-b-c+d)*x*y;}
static void doao(const Env*e){int w=W/4,h=H/4;static float q[H/4][W/4];for(int y=0;y<h;y++)for(int x=0;x<w;x++)q[y][x]=zb[(y*4+2)*W+x*4+2];
  static const float D[6][2]={{1,.2f},{.45f,.9f},{-.45f,.9f},{.62f,-.3f},{.1f,.55f},{-.3f,.28f}};float foc=H*.5f/e->ty/4;static const float RT[16]={0,.5f,.125f,.625f,.75f,.25f,.875f,.375f,.1875f,.6875f,.0625f,.5625f,.9375f,.4375f,.8125f,.3125f};float cs[16],sn[16];for(int i=0;i<16;i++){cs[i]=cosf(RT[i]*3.14159f);sn[i]=sinf(RT[i]*3.14159f);}
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){float c=q[y][x],o=0;if(c>0){int ri=(y&3)*4+(x&3);float r=CL(foc*c*.42f,1.5f,24.f)*(.7f+.6f*RT[(ri*7)&15]);for(int k=0;k<6;k++){float ax=D[k][0]*cs[ri]-D[k][1]*sn[ri],ay=D[k][0]*sn[ri]+D[k][1]*cs[ri];int dx=(int)lrintf(ax*r),dy=(int)lrintf(ay*r);int x1=CL(x+dx,0,w-1),y1=CL(y+dy,0,h-1),x2=CL(x-dx,0,w-1),y2=CL(y-dy,0,h-1);
        float a=q[y1][x1]-c,b=q[y2][x2]-c;float zc=1/c;float lim=c*c*1.4f,rg=c*c*1.1f;float wa=CL(1.6f-fabsf(a)/rg,0,1),wb=CL(1.6f-fabsf(b)/rg,0,1);a=CL(a,-lim*3,lim)*wa;b=CL(b,-lim*3,lim)*wb;float d=(a+b)*zc*zc*1.9f;o+=CL(d,0,1);}o/=6;}
      ao[y][x]=1-CL(o*1.55f,0,.66f);}
  for(int y=0;y<h;y++)for(int x=0;x<w;x++){float s=0,wt=0,c=q[y][x];for(int j=-1;j<=2;j++)for(int i=-1;i<=2;i++){int a=CL(x+i,0,w-1),b=CL(y+j,0,h-1);float k=fabsf(q[b][a]-c)<c*.09f?1.f:.02f;s+=ao[b][a]*k;wt+=k;}ao2[y][x]=s/wt;}}
#define UN8(v,s) ((float)(int8_t)(((v)>>(s))&255)*(1/127.f))
static void shade(const Env*e){doao(e);float ks=SM*.5f/e->smr;const float nb=.03f+2.2f/ks;
 for(int y=0;y<H;y++){float sy=(1-(y+.5f)*2/H)*e->ty;const float*z=zb+y*W;const uint32_t*A=al+y*W,*B=nr+y*W;float*R=hdr[y][0],*G=hdr[y][1],*Bl=hdr[y][2];
  static float px[W],py[W],pz[W],nx[W],ny[W],nz[W],ar[W],ag[W],ab[W],sh[W],lr[W],lg[W],lb[W],dy[W],dl[W];static int mt[W];
  int any=0;for(int x=0;x<W;x++)any|=z[x]>0;
  float fx=e->f[0]+e->u[0]*sy,fy=e->f[1]+e->u[1]*sy,fz=e->f[2]+e->u[2]*sy;
  for(int x=0;x<W;x++){float sx=((x+.5f)*2/W-1)*e->tx,dx=fx+e->r[0]*sx,ddy=fy+e->r[1]*sx,dz=fz+e->r[2]*sx;float l=sqrtf(dx*dx+ddy*ddy+dz*dz);dl[x]=l;dy[x]=ddy/l;float t=z[x]>0?1/z[x]:0;px[x]=e->eye[0]+dx*t;py[x]=e->eye[1]+ddy*t;pz[x]=e->eye[2]+dz*t;
    float g=CL(dy[x],0,1);g=g*2.2f/(g*1.2f+1);g=CL(g,0,1);float sg=(dx*e->sun[0]+ddy*e->sun[1]+dz*e->sun[2])/l;sg=CL(sg,0,1);sg*=sg;sg*=sg;float s8=sg*sg;s8*=s8;float s64=s8*s8;s64*=s64;s64*=s64;float gg=e->glow*(sg*.12f+s8*.22f+s64*1.4f);
    R[x]=e->hor[0]+(e->zen[0]-e->hor[0])*g+gg*e->sunc[0];G[x]=e->hor[1]+(e->zen[1]-e->hor[1])*g+gg*e->sunc[1];Bl[x]=e->hor[2]+(e->zen[2]-e->hor[2])*g+gg*e->sunc[2];}
  if(!any)continue;
  for(int x=0;x<W;x++){uint32_t a=A[x],b=B[x];float r=(a&255)*(1/255.f),g=((a>>8)&255)*(1/255.f),bb=((a>>16)&255)*(1/255.f);ar[x]=r*r;ag[x]=g*g;ab[x]=bb*bb;mt[x]=b>>24;float X=UN8(b,0),Y=UN8(b,8),Z=UN8(b,16);float l=1/sqrtf(X*X+Y*Y+Z*Z+1e-6f);nx[x]=X*l;ny[x]=Y*l;nz[x]=Z*l;}
  for(int x=0;x<W;x++){float g=mt[x]==6?1.f:0,rd=mt[x]==7?1.f:0;if(g+rd>0){float a=vn(px[x]*.55f,pz[x]*.55f),b=vn(px[x]*3.1f+7,pz[x]*3.1f),c=vn(px[x]*17.f,pz[x]*17.f);float m=g*(.74f+.30f*a+.14f*b+.10f*c)+rd*(.80f+.12f*a+.10f*b+.20f*c);ar[x]*=m*(1+g*.10f*(a-.5f));ag[x]*=m;ab[x]*=m;}}
  static const float O[5][2]={{0,0},{1.3f,.5f},{-.5f,1.3f},{-1.3f,-.5f},{.5f,-1.3f}};
  for(int x=0;x<W;x++){float X=px[x]-e->smc[0]+nx[x]*nb,Y=py[x]-e->smc[1]+ny[x]*nb,Z=pz[x]-e->smc[2]+nz[x]*nb;float U=SM*.5f+(X*sr[0]+Y*sr[1]+Z*sr[2])*ks,Vv=SM*.5f+(X*su[0]+Y*su[1]+Z*su[2])*ks,D=X*e->sun[0]+Y*e->sun[1]+Z*e->sun[2]+500+.03f+1.6f/ks;float s=0;
    for(int k=0;k<5;k++){int iu=(int)CL(U+O[k][0],1,SM-2),iv=(int)CL(Vv+O[k][1],1,SM-2);s+=sm[iv*SM+iu]>D?0.f:.2f;}sh[x]=s;}
  float fyv=(y-1.5f)*.25f;int y0=CL((int)floorf(fyv),0,H/4-2);float ty=CL(fyv-y0,0,1);
  for(int x=0;x<W;x++){float fxv=(x-1.5f)*.25f;fxv=CL(fxv,0,W/4-1.001f);int x0=(int)fxv;float tx=fxv-x0;float a=(ao2[y0][x0]*(1-tx)+ao2[y0][x0+1]*tx)*(1-ty)+(ao2[y0+1][x0]*(1-tx)+ao2[y0+1][x0+1]*tx)*ty;
    int m=mt[x];float nl=nx[x]*e->sun[0]+ny[x]*e->sun[1]+nz[x]*e->sun[2];float fol=m==3?1.f:0,cld=m==4?1.f:0,flt=m==5?1.f:0;float d=CL(nl,0,1);d+=fol*(CL(nl*.5f+.55f,0,1)-d)+cld*(CL(nl*.5f+.5f,0,1)-d);float s=sh[x];s+=cld*(1-s);
    float h=ny[x]*.5f+.5f;float ds=d*s;a=a+cld*(1-a);
    lr[x]=(e->sky[0]*h+e->gnd[0]*(1-h))*a+e->sunc[0]*ds;lg[x]=(e->sky[1]*h+e->gnd[1]*(1-h))*a+e->sunc[1]*ds;lb[x]=(e->sky[2]*h+e->gnd[2]*(1-h))*a+e->sunc[2]*ds;
    float ff=(.86f+.14f*s);lr[x]+=flt*(e->flat[0]*ff-lr[x]);lg[x]+=flt*(e->flat[1]*ff-lg[x]);lb[x]+=flt*(e->flat[2]*ff-lb[x]);}
  for(int k=0;k<e->nl;k++){const float*L=e->L[k];float r2=L[6]*L[6];for(int x=0;x<W;x++){float X=L[0]-px[x],Y=L[1]-py[x],Z=L[2]-pz[x];float d2=X*X+Y*Y+Z*Z;float il=1/sqrtf(d2+1e-4f);float nd=(X*nx[x]+Y*ny[x]+Z*nz[x])*il;nd=mt[x]==5?.8f:CL(nd*.85f+.15f,0,1);float f=CL(1-d2/r2,0,1);f=f*f/(1+d2*.12f)*nd;lr[x]+=L[3]*f;lg[x]+=L[4]*f;lb[x]+=L[5]*f;}}
  for(int x=0;x<W;x++){float t=z[x]>0?1/z[x]:0;float vx=(e->eye[0]-px[x]),vy=(e->eye[1]-py[x]),vz=(e->eye[2]-pz[x]);float il=1/sqrtf(vx*vx+vy*vy+vz*vz+1e-6f);vx*=il;vy*=il;vz*=il;
    float hx=vx+e->sun[0],hy=vy+e->sun[1],hz=vz+e->sun[2];float hl=1/sqrtf(hx*hx+hy*hy+hz*hz+1e-6f);float nh=CL((nx[x]*hx+ny[x]*hy+nz[x]*hz)*hl,0,1);nh*=nh;nh*=nh;nh*=nh;nh*=nh;float n32=nh*nh;n32*=n32;float nv=CL(nx[x]*vx+ny[x]*vy+nz[x]*vz,0,1);float fr=1-nv;fr=fr*fr*fr;
    int m=mt[x];float gl=m==1?1.f:m==8?2.2f:0;float sp=gl*(n32*.55f+nh*.05f)*sh[x];float rm=gl*fr*e->rim*(.3f+.7f*CL(ny[x]*.5f+.6f,0,1));float em=m==2?1.f:0;
    float cr=ar[x]*(lr[x]*(1-em)+em*1.7f)+sp*e->sunc[0]+rm*e->sky[0],cg=ag[x]*(lg[x]*(1-em)+em*1.7f)+sp*e->sunc[1]+rm*e->sky[1],cb=ab[x]*(lb[x]*(1-em)+em*1.7f)+sp*e->sunc[2]+rm*e->sky[2];
    float dd=t*dl[x];float fo=CL((dd-e->fog0)/(e->fog1-e->fog0),0,1);fo=fo*fo*(3-2*fo);fo*=m==4?.25f:em>0?.45f:1.f;
    cr+=(e->fogc[0]-cr)*fo;cg+=(e->fogc[1]-cg)*fo;cb+=(e->fogc[2]-cb)*fo;int q=z[x]>0;R[x]=q?cr:R[x];G[x]=q?cg:G[x];Bl[x]=q?cb:Bl[x];}
 }}
static void sprites(const Env*e,const Spr*S,int n){for(int i=0;i<n;i++){const Spr*s=S+i;int kind=s->kind&15;float d[3]={s->x-e->eye[0],s->y-e->eye[1],s->z-e->eye[2]};float z=dot(d,e->f);if(z<.1f)continue;float iz=1/z,X=W*.5f*(1+dot(d,e->r)/e->tx*iz),Y=H*.5f*(1-dot(d,e->u)/e->ty*iz),r=s->s*H*.5f/e->ty*iz;if(r<.6f)r=.6f;float ex=r+1,ey=r+1;if(kind==2){ex=fabsf(s->ax)*.5f+r+1;ey=fabsf(s->ay)*.5f+r+1;}if(kind==3){ex=ey=r*1.45f+1;}
   int x0=(int)fmaxf(X-ex,0),x1=(int)fminf(X+ex+1,W),y0=(int)fmaxf(Y-ey,0),y1=(int)fminf(Y+ey+1,H);if(x0>=x1||y0>=y1)continue;int add=s->kind&16,nd=s->kind&32;float ca=cosf(s->ax),sa=sinf(s->ax);float L2=s->ax*s->ax+s->ay*s->ay+1e-6f;
   for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){float a,dx=x+.5f-X,dy=y+.5f-Y;if(kind==0){float q=1-(dx*dx+dy*dy)/(r*r);if(q<=0)continue;a=q*q;}else if(kind==1){a=CL(r-sqrtf(dx*dx+dy*dy)+.5f,0,1);}else if(kind==2){float t=CL((dx*s->ax+dy*s->ay)/L2,-.5f,.5f);float qx=dx-t*s->ax,qy=dy-t*s->ay;a=CL(r-sqrtf(qx*qx+qy*qy)+.5f,0,1);}else{float qx=fabsf(dx*ca+dy*sa),qy=fabsf(-dx*sa+dy*ca)*s->ay;a=CL(r-fmaxf(qx,qy)+.5f,0,1);}
     a*=s->a;if(a<=0)continue;if(!nd){float zq=zb[y*W+x];if(zq>iz){continue;}if(kind==0&&zq>0){float gap=1/zq-z;a*=CL(gap*2.5f/(s->s+.01f),0,1);}}
     float*R=&hdr[y][0][x],*G=&hdr[y][1][x],*B=&hdr[y][2][x];float k=add?1:1-a;*R=*R*k+s->r*a;*G=*G*k+s->g*a;*B=*B*k+s->b*a;}}}
#define BW (W/8)
#define BH (H/8)
static void post(const Env*e,uint8_t*out){static float b[3][BH][BW],t[3][BH][BW];memset(b,0,sizeof b);
 for(int y=0;y<BH*8;y+=2){const float*s0=hdr[y][0],*s1=hdr[y][1],*s2=hdr[y][2];for(int x=0;x<BW*8;x+=2){float l=s0[x]*.34f+s1[x]*.46f+s2[x]*.20f;float k=l-1.12f;if(k<=0)continue;if(k>2.5f)k=2.5f;k/=l;int i=x/8,j=y/8;b[0][j][i]+=s0[x]*k*(1/16.f);b[1][j][i]+=s1[x]*k*(1/16.f);b[2][j][i]+=s2[x]*k*(1/16.f);}}
 for(int it=0;it<3;it++){int R=it==0?2:it==1?4:7;for(int c=0;c<3;c++){for(int y=0;y<BH;y++)for(int x=0;x<BW;x++){float s=0;for(int k=-R;k<=R;k++)s+=b[c][y][CL(x+k,0,BW-1)];t[c][y][x]=s/(2*R+1);}for(int y=0;y<BH;y++)for(int x=0;x<BW;x++){float s=0;for(int k=-R;k<=R;k++)s+=t[c][CL(y+k,0,BH-1)][x];b[c][y][x]=s/(2*R+1);}}}
 for(int y=0;y<H;y++){float fy=(y-3.5f)/8;fy=CL(fy,0,BH-1.001f);int y0=(int)fy;float ty=fy-y0;float vy=(y-H*.5f)/(H*.5f);uint8_t*o=out+y*W*3;static float q[3][W];static int xi[W];static float xt[W];if(y==0)for(int x=0;x<W;x++){float fx=(x-3.5f)/8;fx=CL(fx,0,BW-1.001f);xi[x]=(int)fx;xt[x]=fx-xi[x];}for(int c=0;c<3;c++){static float rl[BW];const float*p0=b[c][y0],*p1=b[c][y0+1],*hh=hdr[y][c];float mxv=0;for(int i=0;i<BW;i++){rl[i]=1.1f*(p0[i]*(1-ty)+p1[i]*ty);mxv+=rl[i];}if(mxv<.01f)memcpy(q[c],hh,sizeof q[c]);else for(int x=0;x<W;x++){int i=xi[x];q[c][x]=hh[x]+rl[i]*(1-xt[x])+rl[i+1]*xt[x];}}
  for(int x=0;x<W;x++){float vx=(x-W*.5f)/(W*.5f);float vg=(1-e->vig*(vx*vx*.35f+vy*vy*.65f)*(vx*vx*.35f+vy*vy*.65f))*e->expo;float r=q[0][x]*vg*e->tint[0],g=q[1][x]*vg*e->tint[1],B=q[2][x]*vg*e->tint[2];
   r=r*(1+r*.16f)/(1+r*.62f)*1.28f;g=g*(1+g*.16f)/(1+g*.62f)*1.28f;B=B*(1+B*.16f)/(1+B*.62f)*1.28f;float l=r*.3f+g*.59f+B*.11f;r=l+(r-l)*e->sat;g=l+(g-l)*e->sat;B=l+(B-l)*e->sat;r=sqrtf(CL(r,0,1));g=sqrtf(CL(g,0,1));B=sqrtf(CL(B,0,1));o[x*3]=(uint8_t)(r*255+.5f);o[x*3+1]=(uint8_t)(g*255+.5f);o[x*3+2]=(uint8_t)(B*255+.5f);}}}
static void fxaa(uint8_t*o){static uint8_t L[N];static uint8_t src[N*3];memcpy(src,o,N*3);for(int i=0;i<N;i++)L[i]=(uint8_t)((src[i*3]*77+src[i*3+1]*150+src[i*3+2]*29)>>8);
 for(int y=1;y<H-1;y++){const uint8_t*l=L+y*W;for(int x=1;x<W-1;x++){int m=l[x],n=l[x-W],s=l[x+W],e=l[x+1],w=l[x-1];int mx=m>n?m:n;mx=mx>s?mx:s;mx=mx>e?mx:e;mx=mx>w?mx:w;int mn=m<n?m:n;mn=mn<s?mn:s;mn=mn<e?mn:e;mn=mn<w?mn:w;int rg=mx-mn;if(rg<10||rg*9<mx)continue;
   int nw=l[x-W-1],ne=l[x-W+1],sw=l[x+W-1],se=l[x+W+1];int eh=abs(nw+sw-2*w)+2*abs(n+s-2*m)+abs(ne+se-2*e),ev=abs(nw+ne-2*n)+2*abs(w+e-2*m)+abs(sw+se-2*s);int hz=eh>=ev;int l1=hz?n:w,l2=hz?s:e;int g1=abs(l1-m),g2=abs(l2-m);int st=hz?W:1,al_=hz?1:W;int side=g1>=g2?-st:st;float la=(g1>=g2?l1+m:l2+m)*.5f,gs=(g1>g2?g1:g2)*.25f;int i=y*W+x;int d1=0,d2=0;float e1=0,e2=0;int lim=hz?W:H,pos=hz?x:y;
   for(d1=1;d1<=10;d1++){if(pos-d1<1)break;int j=i-al_*d1;e1=(L[j]+L[j+side])*.5f-la;if(fabsf(e1)>=gs)break;}for(d2=1;d2<=10;d2++){if(pos+d2>=lim-1)break;int j=i+al_*d2;e2=(L[j]+L[j+side])*.5f-la;if(fabsf(e2)>=gs)break;}
   float off=0;int near1=d1<d2;float ee=near1?e1:e2;if((m-la<0)!=(ee<0))off=.5f-(float)(near1?d1:d2)/(d1+d2);float av=(2*(n+s+e+w)+nw+ne+sw+se)/12.f;float sb=CL(fabsf(av-m)/rg,0,1);sb=sb*sb*(3-2*sb);sb=sb*sb*.65f;if(sb>off)off=sb;int j=i+side;for(int k=0;k<3;k++)o[i*3+k]=(uint8_t)(src[i*3+k]*(1-off)+src[j*3+k]*off+.5f);}}}
void render(const Env*e,const Inst*st,int ns,const Inst*dy,int nd,const Tex*T,const Spr*S,int nS,uint8_t*out){
  memset(zb,0,sizeof zb);memset(al,0,sizeof al);memset(nr,0,sizeof nr);sbasis(e);memcpy(sm,sms,sizeof sm);for(int i=0;i<nd;i++)sdraw(e,dy+i,T,sm);
  for(int i=0;i<nd;i++)draw(e,dy+i,T);for(int i=0;i<ns;i++)draw(e,st+i,T);shade(e);sprites(e,S,nS);post(e,out);fxaa(out);}
void blend(uint8_t*o,const uint8_t*s,int sw,int sh,int x0,int y0,float a){for(int y=0;y<sh;y++){int Y=y+y0;if(Y<0||Y>=H)continue;for(int x=0;x<sw;x++){int X=x+x0;if(X<0||X>=W)continue;const uint8_t*p=s+(y*sw+x)*4;float k=p[3]*a*(1/255.f);if(k<=0)continue;uint8_t*q=o+(Y*W+X)*3;for(int c=0;c<3;c++)q[c]=(uint8_t)(q[c]*(1-k)+p[c]*k+.5f);}}}
int sizes(int k){return k==0?sizeof(Env):k==1?sizeof(Inst):sizeof(Spr);}
