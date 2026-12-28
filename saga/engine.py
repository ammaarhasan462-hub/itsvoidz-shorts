import ctypes as C, numpy as np, math, os, subprocess, cairo
HERE=os.path.dirname(os.path.abspath(__file__))
def _lib():
    so=os.path.join(HERE,'r.so');src=os.path.join(HERE,'r.c')
    if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(src):
        subprocess.check_call(['gcc','-O3','-march=native','-ffast-math','-shared','-fPIC','-o',so,src,'-lm'])
    return C.CDLL(so)
L=_lib(); W,H=1080,1920
F3=C.c_float*3
class Env(C.Structure):_fields_=[(n,F3) for n in('eye','r','u','f')]+[('tx',C.c_float),('ty',C.c_float)]+[(n,F3) for n in('sun','sunc','sky','gnd','fogc')]+[('fog0',C.c_float),('fog1',C.c_float)]+[(n,F3) for n in('hor','zen','flat','smc')]+[(n,C.c_float) for n in('smr','glow','expo','sat','vig')]+[('tint',F3),('rim',C.c_float),('nl',C.c_int),('L',C.c_float*64)]
class Inst(C.Structure):_fields_=[('m',C.c_float*12),('v',C.c_void_p),('c',C.c_void_p),('n',C.c_int),('tint',C.c_uint32),('tex',C.c_int),('flags',C.c_int),('bx',C.c_float),('by',C.c_float),('bz',C.c_float),('br',C.c_float)]
class Tex(C.Structure):_fields_=[('w',C.c_int),('h',C.c_int),('p',C.c_void_p)]
class Spr(C.Structure):_fields_=[(n,C.c_float) for n in('x','y','z','s','r','g','b','a','ax','ay')]+[('kind',C.c_int)]
assert [L.sizes(i) for i in range(3)]==[C.sizeof(Env),C.sizeof(Inst),C.sizeof(Spr)]
# ---------- matrices ----------
def T(x=0,y=0,z=0):m=np.eye(4);m[:3,3]=(x,y,z);return m
def S(x=1,y=None,z=None):
    y=x if y is None else y;z=x if z is None else z;return np.diag([x,y,z,1.])
Sc=S
def RX(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def RY(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def RZ(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
# ---------- colour / materials ----------
MATTE,GLOSS,GLOW,LEAF,CLOUD,FLAT,GRASS,ROAD,METAL=0,1,2,3,4,5,6,7,8
def hexc(c):
    if isinstance(c,str):c=c.lstrip('#');return tuple(int(c[i:i+2],16) for i in(0,2,4))
    return tuple(int(v) for v in c)
def col(c,mat=0):r,g,b=hexc(c);return r|g<<8|b<<16|mat<<24
def shade(c,k):return tuple(max(0,min(255,int(v*k))) for v in hexc(c))
def mix(a,b,t):a,b=hexc(a),hexc(b);return tuple(a[i]+(b[i]-a[i])*t for i in range(3))
def lin(c,k=1.):return tuple((v/255.)**2*k for v in hexc(c))
# ---------- meshes ----------
class Mesh:
    def __init__(s,v=None,c=None):
        s.v=np.zeros((0,8),np.float32) if v is None else np.asarray(v,np.float32).reshape(-1,8);s.c=np.zeros(0,np.uint32) if c is None else np.asarray(c,np.uint32);s._b=None
    def __add__(s,o):return Mesh(np.concatenate([s.v,o.v]),np.concatenate([s.c,o.c]))
    def at(s,m):
        v=s.v.copy();v[:,:3]=s.v[:,:3]@m[:3,:3].T+m[:3,3];n=s.v[:,3:6]@np.linalg.inv(m[:3,:3]);v[:,3:6]=n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);return Mesh(v,s.c)
    def move(s,x=0,y=0,z=0,ry=0,sc=1):return s.at(T(x,y,z)@RY(ry)@S(sc))
    def tone(s,c,mat=None):
        k=col(c);return Mesh(s.v,np.where(True,(k&0xffffff)|((s.c&0xff000000) if mat is None else mat<<24),0).astype(np.uint32)*np.ones(len(s.c),np.uint32))
    def bound(s):
        if s._b is None:
            p=s.v[:,:3];lo,hi=p.min(0),p.max(0);c=(lo+hi)/2;s._b=(*c,float(np.linalg.norm(p-c,axis=1).max()));s.v=np.ascontiguousarray(s.v,np.float32);s.c=np.ascontiguousarray(s.c,np.uint32)
        return s._b
def join(ms):
    ms=[m for m in ms if m is not None and len(m.c)];return Mesh(np.concatenate([m.v for m in ms]),np.concatenate([m.c for m in ms])) if ms else Mesh()
def _q(p,n,uv=((0,1),(1,1),(1,0),(0,0))):
    r=[(*p[i],*n,*uv[i]) for i in(0,1,2,0,2,3)];return r
def box(w,h,d,c,mat=0,b=0):
    """box centred on x/z, sitting on y=0. b = bevel"""
    w2,d2=w/2,d/2;V=[];C_=[];k=col(c,mat);b=min(b,w2*.9,d2*.9,h*.45)
    def quad(a,n):V.extend(_q(a,n));C_.extend([k,k])
    x,y0,y1,z=w2,0,h,d2;e=b
    quad([(-x+e,y0+e,z),(x-e,y0+e,z),(x-e,y1-e,z),(-x+e,y1-e,z)],(0,0,1));quad([(x-e,y0+e,-z),(-x+e,y0+e,-z),(-x+e,y1-e,-z),(x-e,y1-e,-z)],(0,0,-1))
    quad([(x,y0+e,z-e),(x,y0+e,-z+e),(x,y1-e,-z+e),(x,y1-e,z-e)],(1,0,0));quad([(-x,y0+e,-z+e),(-x,y0+e,z-e),(-x,y1-e,z-e),(-x,y1-e,-z+e)],(-1,0,0))
    quad([(-x+e,y1,z-e),(x-e,y1,z-e),(x-e,y1,-z+e),(-x+e,y1,-z+e)],(0,1,0));quad([(-x+e,y0,-z+e),(x-e,y0,-z+e),(x-e,y0,z-e),(-x+e,y0,z-e)],(0,-1,0))
    if e>0:
        r=.7071
        for sx in(-1,1):
            for sz in(-1,1):quad([(sx*(x-e),y0+e,sz*z),(sx*x,y0+e,sz*(z-e)),(sx*x,y1-e,sz*(z-e)),(sx*(x-e),y1-e,sz*z)],(sx*r,0,sz*r))
            for yy,sy,yi in((y1,1,y1-e),(y0,-1,y0+e)):quad([(sx*(x-e),yy,-z+e),(sx*(x-e),yy,z-e),(sx*x,yi,z-e),(sx*x,yi,-z+e)],(sx*r,sy*r,0))
        for sz in(-1,1):
            for yy,sy,yi in((y1,1,y1-e),(y0,-1,y0+e)):quad([(-x+e,yy,sz*(z-e)),(x-e,yy,sz*(z-e)),(x-e,yi,sz*z),(-x+e,yi,sz*z)],(0,sy*r,sz*r))
        q=.57735
        for sx in(-1,1):
            for sz in(-1,1):
                for yy,sy,yi in((y1,1,y1-e),(y0,-1,y0+e)):
                    n=(sx*q,sy*q,sz*q)
                    for p in((sx*(x-e),yy,sz*(z-e)),(sx*x,yi,sz*(z-e)),(sx*(x-e),yi,sz*z)):V.append((*p,*n,0,0))
                    C_.append(k)
    return Mesh(V,C_)
def lathe(prof,seg,c,mat=0,smooth=True,cap=True):
    """prof: list of (radius,y) bottom to top"""
    V=[];k=col(c,mat);C_=[];n=len(prof)
    for i in range(n-1):
        r0,y0=prof[i];r1,y1=prof[i+1];sl=math.atan2(r0-r1,y1-y0)
        for j in range(seg):
            a0,a1=2*math.pi*j/seg,2*math.pi*(j+1)/seg;am=(a0+a1)/2
            nf=lambda a:(math.cos(a)*math.cos(sl),math.sin(sl),math.sin(a)*math.cos(sl))
            n0,n1=(nf(a0),nf(a1)) if smooth else (nf(am),nf(am));p=lambda r,y,a:(r*math.cos(a),y,r*math.sin(a))
            A,B,D,E_=(*p(r0,y0,a0),*n0,j/seg,1),(*p(r0,y0,a1),*n1,(j+1)/seg,1),(*p(r1,y1,a1),*n1,(j+1)/seg,0),(*p(r1,y1,a0),*n0,j/seg,0)
            if r0>1e-6:V+=[A,B,D];C_.append(k)
            if r1>1e-6:V+=[A,D,E_];C_.append(k)
    if cap:
        for (r,y),s in((prof[0],-1),(prof[-1],1)):
            if r>1e-4:
                for j in range(seg):
                    a0,a1=2*math.pi*j/seg,2*math.pi*(j+1)/seg;V+=[(0,y,0,0,s,0,0,0),(r*math.cos(a0),y,r*math.sin(a0),0,s,0,0,0),(r*math.cos(a1),y,r*math.sin(a1),0,s,0,0,0)];C_.append(k)
    return Mesh(V,C_)
def cyl(r,h,c,mat=0,seg=18,r2=None):return lathe([(r,0),(r if r2 is None else r2,h)],seg,c,mat)
def cone(r,h,c,mat=0,seg=16):return lathe([(r,0),(0,h)],seg,c,mat)
def sphere(r,c,mat=0,seg=18,sy=1,rings=None):
    rings=rings or max(6,seg//2);V=[];k=col(c,mat)
    P=[[(math.sin(math.pi*i/rings)*math.cos(2*math.pi*j/seg),math.cos(math.pi*i/rings),math.sin(math.pi*i/rings)*math.sin(2*math.pi*j/seg)) for j in range(seg+1)] for i in range(rings+1)]
    for i in range(rings):
        for j in range(seg):
            a,b,d,e=P[i][j],P[i][j+1],P[i+1][j+1],P[i+1][j]
            for tri in((a,b,d),(a,d,e)):
                if tri[0]!=tri[1] and tri[1]!=tri[2]:V+=[(q[0]*r,q[1]*r*sy,q[2]*r,q[0],q[1]/sy,q[2],0,0) for q in tri]
    v=np.array(V,np.float32);v[:,3:6]/=np.linalg.norm(v[:,3:6],axis=1,keepdims=True);return Mesh(v,np.full(len(V)//3,k,np.uint32))
def plane(w,d,c,mat=0,y=0):return Mesh(_q([(-w/2,y,d/2),(w/2,y,d/2),(w/2,y,-d/2),(-w/2,y,-d/2)],(0,1,0)),[col(c,mat)]*2)
def card(w,h,mat=FLAT,c='#ffffff'):
    """vertical textured quad, bottom at y=0, facing +z"""
    return Mesh(_q([(-w/2,0,0),(w/2,0,0),(w/2,h,0),(-w/2,h,0)],(0,0,1)),[col(c,mat)]*2)
def prism(w,h,d,c,mat=0,over=0):
    w2=w/2+over;d2=d/2+over;k=col(c,mat);V=[];C_=[]
    l=math.hypot(w2,h);n=(h/l,w2/l)
    for s in(-1,1):V+=_q([(s*w2,0,d2),(s*w2,0,-d2),(0,h,-d2),(0,h,d2)],(s*n[0],n[1],0));C_+=[k,k]
    for s in(-1,1):V+=[(-w2,0,s*d2,0,0,s,0,0),(w2,0,s*d2,0,0,s,0,0),(0,h,s*d2,0,0,s,0,0)];C_.append(k)
    V+=_q([(-w2,0,d2),(w2,0,d2),(w2,0,-d2),(-w2,0,-d2)],(0,-1,0));C_+=[k,k];return Mesh(V,C_)
def tube(a,b,r,c,mat=0,seg=8,r2=None):
    a,b=np.array(a,float),np.array(b,float);d=b-a;l=np.linalg.norm(d);d=d/max(l,1e-9);up=np.array([0,0,1.]) if abs(d[1])>.95 else np.array([0,1.,0]);x=np.cross(up,d);x/=np.linalg.norm(x);z=np.cross(x,d)
    m=np.eye(4);m[:3,0]=x;m[:3,1]=d;m[:3,2]=z;m[:3,3]=a;return cyl(r,l,c,mat,seg,r2).at(m)
def grass_field(rng,n,x0,x1,z0,z1,h=.35,cols=('#5fae3a','#74c047','#4f9a33'),avoid=None):
    x=rng.uniform(x0,x1,n);z=rng.uniform(z0,z1,n)
    if avoid is not None:k=~avoid(x,z);x,z=x[k],z[k];n=len(x)
    a=rng.uniform(0,math.pi,n);hh=h*rng.uniform(.5,1.25,n);w=.035+.02*rng.random(n);lx=rng.normal(0,.12,n)*hh*2;lz=rng.normal(0,.12,n)*hh*2
    V=np.zeros((n,3,8),np.float32);dx,dz=np.cos(a)*w,np.sin(a)*w
    V[:,0,0]=x-dx;V[:,0,2]=z-dz;V[:,1,0]=x+dx;V[:,1,2]=z+dz;V[:,2,0]=x+lx;V[:,2,1]=hh;V[:,2,2]=z+lz;V[:,:,4]=1;V[:,:,3]=(rng.normal(0,.25,n))[:,None]
    cc=np.array([col(c,LEAF) for c in cols],np.uint32);return Mesh(V.reshape(-1,8),cc[rng.integers(0,len(cols),n)])
# ---------- textures ----------
class Texture:
    def __init__(s,rgba):s.set(rgba)
    def set(s,a):
        h,w=a.shape[:2];lv=[a.reshape(-1)];q=a.astype(np.uint16);
        while w>4 and h>4:
            h2,w2=h//2,w//2;q=q[:h2*2,:w2*2];q=(q[::2,::2]+q[1::2,::2]+q[::2,1::2]+q[1::2,1::2])//4;w,h=w2,h2;lv.append(q.astype(np.uint8).reshape(-1))
        s.buf=np.concatenate(lv);s.h,s.w=a.shape[:2]
def surf(w,h):s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h);return s,cairo.Context(s)
def to_rgba(s,unpre=True):
    s.flush();a=np.ndarray((s.get_height(),s.get_stride()//4,4),np.uint8,s.get_data())[:,:s.get_width()]
    o=a[:,:,[2,1,0,3]].copy()
    if unpre:
        al=o[:,:,3:4].astype(np.uint16);m=(al[:,:,0]>0)&(al[:,:,0]<255)
        if m.any():o[m,:3]=np.minimum(255,o[m,:3].astype(np.uint32)*255//al[m]).astype(np.uint8)
    return o
_FF={}
def font(name):
    if name not in _FF:
        import cairo as _c
        ft=C.CDLL('libfreetype.so.6');cl=C.CDLL('libcairo.so.2') if False else None
        _FF[name]=os.path.join(HERE,'fonts',name+'.ttf')
    return _FF[name]
from PIL import Image,ImageDraw,ImageFont
_PF={}
def pf(name,size):
    k=(name,int(size))
    if k not in _PF:_PF[k]=ImageFont.truetype(font(name),int(size))
    return _PF[k]
def text_img(txt,size,fill,font_='lilita-one',stroke=0,sfill='#000000',pad=6,align='center',spacing=6):
    f=pf(font_,size);d=ImageDraw.Draw(Image.new('RGBA',(4,4)));b=d.multiline_textbbox((0,0),txt,font=f,stroke_width=stroke,align=align,spacing=spacing);im=Image.new('RGBA',(int(b[2]-b[0]+2*pad),int(b[3]-b[1]+2*pad)),(0,0,0,0));ImageDraw.Draw(im).multiline_text((pad-b[0],pad-b[1]),txt,font=f,fill=fill,stroke_width=stroke,stroke_fill=sfill,align=align,spacing=spacing);return im
def sign_tex(lines,w=512,h=256,bg='#ffffff',fg='#222222',border=None,font_='lilita-one',size=None,radius=26):
    """lines: str or list of (text,colour,scale)"""
    im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),radius,fill=bg)
    if border:d.rounded_rectangle((10,10,w-11,h-11),max(4,radius-8),outline=border,width=10)
    if isinstance(lines,str):lines=[(t,fg,1) for t in lines.split('\n')]
    lines=[(l+(fg,1))[:3] if isinstance(l,tuple) and len(l)<3 else l for l in lines];tot=sum(l[2] for l in lines);ih=h-(56 if border else 30);iw=w-(60 if border else 30);y=(h-ih)/2
    for t,c,k in lines:
        lh=ih*k/tot;s=int(lh*.95)
        while s>8:
            b=d.textbbox((0,0),t,font=pf(font_,s))
            if b[2]-b[0]<=iw and b[3]-b[1]<=lh*.86:break
            s-=2
        d.text((w/2-(b[0]+b[2])/2,y+lh/2-(b[1]+b[3])/2),t,font=pf(font_,s),fill=c);y+=lh
    return Texture(np.array(im))
