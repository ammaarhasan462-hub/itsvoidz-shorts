"""Kevin the cat and two original office creatures"""
from sets import *
def fur(rng,blobs,n,ln,colour,w=.013,down=.55):
    """blobs=[(cx,cy,cz,rx,ry,rz)]: thin hair cards combed down over ellipsoids. colour(p,n)->hex"""
    A=np.array([b[3]*b[4]+b[4]*b[5]+b[3]*b[5] for b in blobs]);ix=rng.choice(len(blobs),n,p=A/A.sum());V=np.zeros((n,3,8),np.float32);C_=np.zeros(n,np.uint32);cache={}
    for i in range(n):
        b=blobs[ix[i]];d=rng.normal(size=3);d/=np.linalg.norm(d);p=np.array(b[:3])+d*np.array(b[3:]);q=d/np.array(b[3:]);q/=np.linalg.norm(q);g=np.array([0,-down,0])+rng.normal(0,.16,3);g=g-q*(g@q);h=q*.42+g;h/=np.linalg.norm(h);s=np.cross(q,h);s/=max(np.linalg.norm(s),1e-6);l=ln*rng.uniform(.6,1.3)
        V[i,0,:3]=p-s*w;V[i,1,:3]=p+s*w;V[i,2,:3]=p+h*l;nn=q+np.array([0,.12,0]);V[i,:,3:6]=nn/np.linalg.norm(nn);c=shade(colour(p,q),rng.uniform(.86,1.12))
        if c not in cache:cache[c]=col(c,MATTE)
        C_[i]=cache[c]
    return Mesh(V.reshape(-1,8),C_)
def ell(b,c,mat=0,seg=22):return sphere(1,c,mat,seg,1).at(T(*b[:3])@S(*b[3:]))
PAL=dict(ginger=('#e8862e','#b9551a','#fff1dc','#f4b400'),grey=('#8d95a3','#5d6573','#f2f4f8','#7fd35a'),black=('#34343e','#1f1f27','#5a5a68','#ffd23f'),cream=('#f0d9b0','#cda56e','#fffaf0','#58b8ff'))
_K={}
def cat_parts(pal):
    if pal in _K:return _K[pal]
    a,b,w,e=PAL[pal];r=np.random.default_rng(5)
    def cb(p,q):
        if q[2]>.35 and abs(p[0])<.2+.05*math.sin(p[1]*20):return w
        return b if math.sin(p[1]*26+abs(p[0])*7)>.45 else a
    def ch(p,q):
        x,y,z=p
        if z>.18 and y<-.02 and abs(x)<.24:return w
        if z>.05 and y>.16 and abs(math.sin(x*27))<.33:return b
        if abs(x)>.33 and math.sin(y*30)>.5:return b
        return a
    B1=[(0,.40,0,.36,.42,.31),(0,.66,.02,.27,.24,.23)];body=join([ell(q,a) for q in B1]+[ell((0,.45,.10,.23,.34,.235),w)]+[fur(r,B1,9000,.085,cb)]+[ell((sx*.17,.06,.25,.105,.075,.14),w) for sx in(-1,1)]+[ell((sx*.3,.16,.02,.17,.19,.24),a) for sx in(-1,1)]+[fur(r,[(sx*.3,.16,.02,.17,.19,.24) for sx in(-1,1)],2200,.07,cb)])
    H1=[(0,0,0,.43,.37,.35)];ch_=[(sx*.105,-.115,.30,.135,.10,.10) for sx in(-1,1)]
    ears=[]
    for sx in(-1,1):
        m=T(sx*.27,.24,-.02)@RZ(-sx*.32);ears+=[cone(.165,.34,a,0,14).at(m@S(1,1,.5)),cone(.11,.25,'#f2a0a8',0,12).at(m@T(0,.015,.05)@S(1,1,.45))]
    wh=[tube((sx*.17,-.10+.02*j,.36),(sx*.62,-.08+.07*(j-1),.30),.005,'#ffffff',FLAT,4,.002) for sx in(-1,1) for j in range(3)]
    head=join([ell(H1[0],a)]+ears+[ell(q,w) for q in ch_]+[fur(r,H1,9500,.075,ch,down=.4),fur(r,ch_,900,.045,lambda p,q:w,w=.008)]+[ell((0,-.045,.405,.042,.028,.03),'#e8788a',GLOSS,12)]+wh)
    ball=ell((0,0,0,.125,.135,.07),e,GLOSS);pup=ell((0,0,.052,.062,.098,.03),'#0b0b10',GLOSS);slit=ell((0,0,.055,.022,.105,.026),'#0b0b10',GLOSS);shine=ell((-.035,.045,.082,.024,.028,.012),'#ffffff',GLOW,10);rim=ell((0,0,-.012,.145,.155,.062),'#201418')
    lid=ell((0,.0,.0,.15,.155,.095),a);mouth=ell((0,0,0,1,1,1),'#5a0f1e',GLOSS,16);tong=ell((0,0,0,1,1,1),'#ff8a98',GLOSS,14)
    arm=join([tube((0,0,0),(0,-.34,.03),.085,a,0,12),ell((0,-.36,.04,.10,.09,.11),w)]+[fur(r,[(0,-.17,.015,.09,.2,.09)],900,.05,lambda p,q:b if math.sin(p[1]*40)>.5 else a)]);tail=join([sphere(.078-.0011*i,b if (i//4)%3==0 else a,0,10).move(.36+.10*math.sin(i*.093),.10+i*.0175,-.18) for i in range(46)])
    _K[pal]=dict(body=body,head=head,ball=ball,pup=pup,slit=slit,shine=shine,rim=rim,lid=lid,mouth=mouth,tong=tong,arm=arm,tail=tail);return _K[pal]
TIE=join([box(.10,.07,.05,'#d8283c',GLOSS,.015).move(0,.72,.345),box(.13,.36,.03,'#d8283c',GLOSS,.01).at(T(0,.34,.405)@RX(-.12))])
def cat(F,x=0,y=0,z=0,ry=0,sc=1,mouth=0,eyes='flat',pal='ginger',tie=False,hx=0,hy=0,hz=0,arm=.15,armf=0,look=0,m=None,sq=0,laser=False):
    """eyes: flat (bored) wide slit"""
    P=cat_parts(pal);m=(T(x,y,z)@RY(ry)@S(sc*(1+sq*.5),sc*(1-sq),sc*(1+sq*.5))) if m is None else m
    F.add(P['body'],m);F.add(P['tail'],m@RZ(.10*math.sin(F.t*7)))
    if tie:F.add(TIE,m)
    for i,sx in enumerate((-1,1)):
        a=arm[i] if isinstance(arm,(tuple,list)) else arm;F.add(P['arm'],m@T(sx*.25,.68,.10)@RZ(sx*a)@RX(-armf))
    h=m@T(0,1.06,.05)@RY(hy)@RX(hx)@RZ(hz);F.add(P['head'],h);sq_=1.18 if eyes=='wide' else 1
    for sx in(-1,1):
        e=h@T(sx*.172,.075,.305)@RY(sx*.30)@RX(-.05)@S(sq_);F.add(P['rim'],e);F.add(P['ball'],e);F.add(P['slit' if eyes=='slit' else 'pup'],e@T(look*.03,0,0)@(S(1.12,1.1,1) if eyes=='wide' else S(1)));F.add(P['shine'],e)
        if eyes=='flat':F.add(P['lid'],e@T(0,.085,-.005)@S(1,.72,1.02))
        if laser:
            p=(e@np.array([0,0,.12,1.]))[:3];F.glow(*p,.27,'#ff1818',.9,1.5);F.glow(*p,.09,'#ffffff',.9,1.6)
    if mouth>.03:
        k=clamp(mouth);F.add(P['mouth'],h@T(0,-.19-.055*k,.335)@S(.075+.035*k,.02+.105*k,.075));F.add(P['tong'],h@T(0,-.205-.115*k,.365)@S(.05+.02*k,.012+.035*k,.05))
# ---------- Staplerino Flamingino: a flamingo with a stapler for a beak, on roller skates ----------
PK='#ff6f9f'
def _fl():
    r=np.random.default_rng(3);bd=[(0,1.12,0,.34,.27,.46)];hd=[(0,0,0,.17,.17,.18)];q=lambda p,n:('#ff6f9f','#ff8fb5','#f0527f')[int(abs(p[2]*37+p[1]*23))%3]
    body=join([ell(bd[0],PK)]+[ell((sx*.30,1.13,-.04,.09,.20,.36),'#f0527f') for sx in(-1,1)]+[fur(r,bd,5200,.12,q,w=.022,down=.2)]+[cone(.14,.4,'#f0527f',0,10).at(T(0,1.2,-.36)@RX(-1.9))])
    ne=[(0,1.24+.07*i,.34+.17*math.sin(i*.42)) for i in range(11)];neck=join([tube(ne[i],ne[i+1],.072,PK,0,10) for i in range(10)]+[sphere(.074,PK,0,10).move(*p) for p in ne]);he=ne[-1]
    head=join([ell(hd[0],PK),fur(r,hd,1200,.05,q)]+[ell((sx*.085,.06,.135,.058,.066,.035),'#ffffff',GLOSS) for sx in(-1,1)]+[ell((sx*.082,.055,.168,.026,.032,.014),'#0b0b10',GLOSS,10) for sx in(-1,1)])
    low=join([box(.13,.05,.52,'#30343f',GLOSS,.015).move(0,-.08,.32),box(.10,.03,.10,'#d5dbe6',METAL,.01).move(0,-.03,.52)]);up=join([box(.13,.10,.50,'#2f6bff',GLOSS,.03).move(0,0,.25),box(.08,.03,.42,'#d5dbe6',METAL,.01).move(0,-.03,.25)])
    leg=join([tube((0,0,0),(0,-.44,.02),.026,'#ff9f7a',0,8),sphere(.045,'#ff9f7a',0,8).move(0,-.44,.02),tube((0,-.44,.02),(0,-.80,0),.026,'#ff9f7a',0,8),box(.15,.12,.30,'#ffffff',GLOSS,.04).move(0,-.86,.05),box(.16,.03,.31,'#ffd23f',GLOSS,.01).move(0,-.88,.05)]+[cyl(.045,.05,'#ff3a5e',GLOSS,10).at(T(sx*.05-.025,-.92,z_)@RZ(-math.pi/2)) for sx in(-1,1) for z_ in(-.05,.14)])
    return body,neck,head,low,up,leg,he
FL_=_fl()
def flamingo(F,x=0,y=0,z=0,ry=0,sc=1,snap=0,rot=0,kick=0):
    b,n,h,lo,up,leg,he=FL_;m=T(x,y,z)@RY(ry)@S(sc)@RZ(rot);F.add(b,m);F.add(n,m);H_=m@T(*he)@RZ(.12*math.sin(F.t*14))@RX(.1);F.add(h,H_);F.add(lo,H_@T(0,0,.08)@RX(.30*snap));F.add(up,H_@T(0,-.03,.10)@RX(-.62*snap))
    F.add(leg,m@T(-.12,.965,0)@RX(kick));F.add(leg,m@T(.12,.965,0)@RX(-kick))
# ---------- Printerello Walrusello: a walrus whose belly is a printer, tusks of rolled paper ----------
def _wa():
    r=np.random.default_rng(8);S1='#8a6f66';bd=[(0,.66,-.12,.62,.62,.52)];hd=[(0,0,0,.40,.36,.36)];q=lambda p,n:(S1,'#7a6058','#9a7f74')[int(abs(p[0]*31+p[1]*17))%3]
    body=join([ell(bd[0],S1),fur(r,bd,3500,.05,q)]+[ell((sx*.62,.42,.12,.13,.30,.18),'#6f564e') for sx in(-1,1)]+[ell((sx*.30,.06,.36,.26,.07,.24),'#6f564e') for sx in(-1,1)]+[box(.92,.52,.42,'#e9edf4',GLOSS,.05).move(0,.36,.26),box(.94,.10,.44,'#3a4152',GLOSS,.03).move(0,.86,.26),box(.70,.07,.05,'#15171d').move(0,.56,.475),box(.16,.06,.03,'#3dff7a',GLOW,.01).move(.30,.74,.48),box(.10,.06,.03,'#ff4a4a',GLOW,.01).move(.14,.74,.48)])
    mz=[(sx*.15,-.09,.31,.18,.13,.12) for sx in(-1,1)];head=join([ell(hd[0],S1),fur(r,hd,2500,.045,q)]+[ell(m_,'#c9aa98') for m_ in mz]+[ell((0,.02,.40,.07,.045,.04),'#2a1d1a',GLOSS,12)]+[ell((sx*.16,.12,.30,.075,.08,.045),'#ffffff',GLOSS) for sx in(-1,1)]+[ell((sx*.155,.115,.34,.032,.036,.016),'#0b0b10',GLOSS,10) for sx in(-1,1)]+[tube((sx*(.08+.05*j),-.08-.03*(j%2),.42),(sx*(.16+.10*j),-.26-.02*j,.45),.008,'#3a2a26',0,4,.003) for sx in(-1,1) for j in range(4)]+[tube((sx*.12,-.16,.36),(sx*.13,-.56,.42),.052,'#ffffff',0,12,.045) for sx in(-1,1)])
    return body,head
WA_=_wa();PAPER=box(.60,.42,.012,'#ffffff')
def walrus(F,x=0,y=0,z=0,ry=0,sc=1,pr=0,hz=0,hx=0):
    m=T(x,y,z)@RY(ry)@S(sc);F.add(WA_[0],m);F.add(WA_[1],m@T(0,1.36,.10)@RZ(hz)@RX(hx))
    if pr>0:
        for i in range(12):
            q=pr*3.4-i*.32
            if 0<q<3.2:r=random.Random(i);F.add(PAPER,m@T(r.uniform(-.9,.9)*q*.5,.56+q*.55-.42*q*q*.5+.2,.5+q*.75)@RX(-1.2+q*r.uniform(1,3))@RZ(q*r.uniform(-2,2))@S(.75))
