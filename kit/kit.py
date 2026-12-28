from engine import *
import random
TAU=math.tau
def clamp(x,a=0.,b=1.):return a if x<a else b if x>b else x
def ease(x):x=clamp(x);return x*x*(3-2*x)
def eout(x):x=clamp(x);return 1-(1-x)**3
def ein(x):x=clamp(x);return x**3
def back(x):x=clamp(x);return 1+2.70158*(x-1)**3+1.70158*(x-1)**2
def lerp(a,b,t):return a+(b-a)*t
def seg(t,a,b):return clamp((t-a)/(b-a)) if b>a else float(t>=a)
def bounce(x):
    x=clamp(x)
    for d,o,k in((1/2.75,0,0),(2/2.75,1.5/2.75,.75),(2.5/2.75,2.25/2.75,.9375),(9,2.625/2.75,.984375)):
        if x<d:return 7.5625*(x-o)**2+k
def wob(t,s=0):return math.sin(t*1.7+s)*.5+math.sin(t*2.9+s*2.1)*.3+math.sin(t*4.3+s*.7)*.2
# ================= moods =================
MOODS=dict(
 day=dict(sun=(.55,.78,.42),sunc=('#fff1d6',1.55),sky=('#c4dcff',.62),gnd=('#b9c98f',.42),hor='#bfe0f7',zen='#2f7fd6',fog=('#bcdcf2',45,190),flat=1.2,glow=.5,expo=1.0,sat=1.16,vig=.22,rim=.5),
 noon=dict(sun=(.35,.9,.35),sunc=('#fff6e4',1.6),sky=('#cfe4ff',.66),gnd=('#c9d2a0',.45),hor='#c9ebff',zen='#1f74d8',fog=('#cfeaf8',60,240),flat=1.2,glow=.4,expo=1.0,sat=1.2,vig=.2,rim=.5),
 sunset=dict(sun=(-.70,.40,.42),sunc=('#ffb873',1.55),sky=('#d3a8dc',.62),gnd=('#a4705a',.34),hor='#ffb27a',zen='#4a3f8f',fog=('#f0a57f',30,150),flat=1.15,glow=1.0,expo=1.02,sat=1.18,vig=.34,rim=.9),
 dusk=dict(sun=(-.5,.42,.6),sunc=('#ffac88',1.0),sky=('#9a9ee0',.60),gnd=('#5a4a6e',.3),hor='#e58a8f',zen='#27285f',fog=('#8a6a9a',24,120),flat=.8,glow=.5,expo=1.02,sat=1.15,vig=.42,rim=.8),
 night=dict(sun=(.45,.75,.35),sunc=('#9db8ff',.46),sky=('#6f86d6',.27),gnd=('#39406e',.18),hor='#26356e',zen='#0a1030',fog=('#1d2857',22,110),flat=.78,glow=.15,expo=1.08,sat=1.12,vig=.5,rim=.9),
 storm=dict(sun=(.3,.85,.3),sunc=('#a9b6cf',.42),sky=('#8d9cb8',.36),gnd=('#565d68',.25),hor='#5a667c',zen='#232b3b',fog=('#4d586c',14,85),flat=.56,glow=.05,expo=1.03,sat=.92,vig=.5,rim=.7),
 noir=dict(sun=(.3,.8,.5),sunc=('#aebcdc',.22),sky=('#5f6c94',.17),gnd=('#2f3146',.12),hor='#141826',zen='#07080f',fog=('#10131f',10,60),flat=.34,glow=0,expo=1.12,sat=.95,vig=.62,rim=.9),
 alarm=dict(sun=(.3,.8,.5),sunc=('#ff6a5a',.7),sky=('#d85a5a',.3),gnd=('#5a1a1e',.2),hor='#7a1a20',zen='#22060a',fog=('#5a1218',12,80),flat=.6,glow=.1,expo=1.05,sat=1.15,vig=.55,rim=.9),
 indoor=dict(sun=(.35,.86,.42),sunc=('#ffeccb',.95),sky=('#fff2dd',.62),gnd=('#c9ac8c',.42),hor='#d8c8b0',zen='#b8a890',fog=('#d8c8b0',60,200),flat=1.18,glow=0,expo=1.0,sat=1.12,vig=.32,rim=.35),
 office=dict(sun=(.25,.9,.35),sunc=('#f2f6ff',.85),sky=('#e6f0ff',.66),gnd=('#aab4c4',.42),hor='#c4d0dc',zen='#a4b4c8',fog=('#c4d0dc',60,200),flat=1.18,glow=0,expo=1.0,sat=1.06,vig=.3,rim=.35),
 dim=dict(sun=(.3,.85,.45),sunc=('#8fa4d8',.24),sky=('#6b78a8',.2),gnd=('#3a3548',.14),hor='#141624',zen='#0a0b14',fog=('#0e1020',9,48),flat=.38,glow=0,expo=1.12,sat=1.0,vig=.6,rim=.7),
 desert=dict(sun=(.6,.62,.4),sunc=('#ffe2ae',1.75),sky=('#bcd6f5',.58),gnd=('#e2b878',.55),hor='#ffe6bd',zen='#3b8edb',fog=('#fbdcae',50,230),flat=1.2,glow=.8,expo=.98,sat=1.12,vig=.24,rim=.5),
)
class World:
    """a static set. add(mesh) for scenery, sign() for text, then use in shots"""
    def __init__(s,mood='day',seed=1):s.mood=mood;s.items=[];s.tx=[];s.rng=np.random.default_rng(seed);s.built=None;s.lights=[];s.sr=20
    def add(s,m,x=0,y=0,z=0,ry=0,sc=1):
        s.items.append(m.move(x,y,z,ry,sc) if (x or y or z or ry or sc!=1) else m);return s
    def sign(s,tex,w,h,x,y,z,ry=0,mat=MATTE,m=None):s.tx.append((card(w,h,mat),T(x,y,z)@RY(ry) if m is None else m,tex));return s
    def build(s):
        if s.built is None:
            a=join(s.items);s.built=[]
            if len(a.c):
                p=a.v[:,:3].reshape(-1,3,3).mean(1);key=(np.floor(p[:,0]/14).astype(int)*1000+np.floor(p[:,2]/14).astype(int));sz=np.ptp(a.v[:,:3].reshape(-1,3,3),axis=1).max(1);key[sz>14]=10**7
                o=np.argsort(key,kind='stable');k=key[o];v=a.v.reshape(-1,3,8)[o];c=a.c[o];cut=np.flatnonzero(np.diff(k))+1
                for vv,cc in zip(np.split(v,cut),np.split(c,cut)):s.built.append(Mesh(vv.reshape(-1,8),cc))
        return s.built
# ================= frame =================
class Frame:
    def __init__(s,world,t,u,dur,env,cam,words,style):
        s.world,s.t,s.u,s.dur,s.env,s.words,s.style=world,t,u,dur,env,words,style;s.inst=[];s.tex=[];s.spr=[];s.lights=list(world.lights);s.keep=[];s.eye,s.tgt,s.fov,s.roll=cam;s.shake=0;s.over=[];s.flash=0;s.cap_y=None;s.fade=0
    def at(s,w,n=1):
        """seconds since the n-th time word w was spoken in this shot (negative before)"""
        w=w.lower();k=0
        for a,b,x in s.words:
            if ''.join(ch for ch in x.lower() if ch.isalnum() or ch=="'")==w:
                k+=1
                if k==n:return s.t-a
        raise KeyError(f'word {w!r} not in shot: {[x for _,_,x in s.words]}')
    def add(s,mesh,m=None,tint=None,tex=None,flags=0,x=0,y=0,z=0,ry=0,sc=1):
        if m is None:m=T(x,y,z)@RY(ry)@(S(sc) if not isinstance(sc,tuple) else S(*sc))
        s.inst.append((mesh,m,tint,tex,flags))
    def spr_(s,x,y,z,size,c,a=1,kind=0,add=False,ax=0,ay=0,k=1,nodepth=False):r,g,b=lin(c,k);s.spr.append((x,y,z,size,r,g,b,a,ax,ay,kind|(16 if add else 0)|(32 if nodepth else 0)))
    def glow(s,x,y,z,size,c,a=.6,k=1.2):s.spr_(x,y,z,size,c,a,0,True,k=k)
    def light(s,x,y,z,c,r=8,k=2.):s.lights.append((x,y,z,*lin(c,k),r))
    def sign(s,tex,w,h,m,mat=FLAT):s.add(CARD(w,h,mat),m,tex=tex)
    def burst(s,x,y,z,t,n=26,cols=('#ffd23f','#ff5d5d','#4dc3ff','#7be07b','#ffffff'),speed=5,life=1.6,size=.09,seed=3,grav=7):
        if t<0 or t>life:return
        r=random.Random(seed)
        for i in range(n):
            a=r.random()*TAU;e=r.uniform(.2,1.4);v=speed*r.uniform(.4,1);s.spr_(x+math.cos(a)*math.cos(e)*v*t,y+math.sin(e)*v*t-grav*t*t*.5,z+math.sin(a)*math.cos(e)*v*t*.6,size*r.uniform(.6,1.3),r.choice(cols),clamp((life-t)/.35),3,ax=r.random()*6+t*r.uniform(-9,9),ay=r.uniform(1,2.2))
    def puff(s,x,y,z,t,c='#e8e0d0',n=10,size=.6,life=.9,seed=5,spread=1.2):
        if t<0 or t>life:return
        r=random.Random(seed);k=t/life
        for i in range(n):a=r.random()*TAU;d=spread*eout(k)*r.uniform(.3,1);s.spr_(x+math.cos(a)*d,y+r.random()*.5*spread*k+.1,z+math.sin(a)*d*.6,size*(.4+k)*r.uniform(.6,1.2),c,.55*(1-k),0)
    def rain(s,n=240,c='#b8c8e8',a=.35,wind=.12,seed=1,box=9):
        r=random.Random(seed);ex,ey,ez=s.eye;d=np.array(s.tgt)-np.array(s.eye);d/=np.linalg.norm(d)
        for i in range(n):
            q=r.uniform(2.5,box*1.6);x=ex+d[0]*q+r.uniform(-box,box)*.6;z=ez+d[2]*q+r.uniform(-box,box)*.6;y=(r.random()*11-s.t*(13+r.random()*4))%11+ey+d[1]*q-5;L_=900/q*.25;s.spr_(x,y,z,.009,c,a*r.uniform(.5,1),2,ax=L_*wind,ay=L_)
    def snow(s,n=160,c='#ffffff',a=.8,seed=1,box=9,fall=1.1,size=.03):
        r=random.Random(seed);ex,ey,ez=s.eye;d=np.array(s.tgt)-np.array(s.eye);d/=np.linalg.norm(d)
        for i in range(n):q=r.uniform(2,box*1.5);x=ex+d[0]*q+r.uniform(-box,box)*.6+math.sin(s.t*r.uniform(.5,1.4)+i)*.3;z=ez+d[2]*q+r.uniform(-box,box)*.6;y=(r.random()*9-s.t*fall*r.uniform(.6,1.3))%9+ey+d[1]*q-4;s.spr_(x,y,z,size*r.uniform(.5,1.4),c,a*r.uniform(.4,1),0)
    def stars(s,n=170,seed=2,a=.9):
        r=random.Random(seed)
        for i in range(n):
            az=r.random()*TAU;el=r.uniform(.06,1.3);R=400;x,y,z=s.eye[0]+R*math.cos(az)*math.cos(el),s.eye[1]+R*math.sin(el),s.eye[2]+R*math.sin(az)*math.cos(el);s.spr_(x,y,z,r.choice((.5,.6,.8,1.2)),'#ffffff',a*(.55+.45*math.sin(s.t*r.uniform(1,4)+i))*r.uniform(.4,1),1,k=1.3)
    # ---- people: same call for both styles ----
    def who(s,spec,x=0,z=0,y=0,face='smile',pose='idle',ry=0,sc=1,flip=False,rot=0,ph=0,talk=False,look=0,style=None,**kw):
        st=style or spec.get('style') or s.style
        (s._stick if st=='stick' else s._block)(spec,x,y,z,face,pose,ry,sc,flip,rot,ph,talk,look,kw)
    def speaking(s):return any(a<=s.t<=b for a,b,_ in s.words)
    # ---- stickman (flat drawing standing in the 3D world, always faces camera) ----
    def _stick(s,sp,x,y,z,face,pose,ry,sc,flip,rot,ph,talk,look,kw):
        d=math.dist((x,y+1,z),s.eye);px=clamp(1920/(2*math.tan(math.radians(s.fov)/2)*max(d,.5))*3.4*sc,200,1500);res=int(math.ceil(px/128)*128)
        im=draw_stick(sp,pose,face,s.t+ph,res,talk and s.speaking(),look,kw);al=im[:,:,3]>0;rw=np.flatnonzero(al.any(1));cl_=np.flatnonzero(al.any(0));y0,y1,x0,x1=rw[0],rw[-1]+1,cl_[0],cl_[-1]+1;tx=Texture(np.ascontiguousarray(im[y0:y1,x0:x1]));pu=3.4/res
        a=math.atan2(s.eye[0]-x,s.eye[2]-z) if kw.get('yaw') is None else kw['yaw'];m=T(x,y,z)@RY(a)@S(-sc if flip else sc,sc,sc)
        if rot:m=m@T(0,kw.get('py',.9),0)@RZ(rot)@T(0,-kw.get('py',.9),0)
        s.add(CARD(1,1,FLAT),m@T(((x0+x1)/2-res/2)*pu,(res-y1)*pu-.5,0)@S((x1-x0)*pu,(y1-y0)*pu,1),tex=tx,flags=1)
    # ---- toy block person ----
    def _block(s,sp,x,y,z,face,pose,ry,sc,flip,rot,ph,talk,look,kw):
        P=block_pose(pose,s.t+ph,kw);B=block_parts(sp);m=T(x,y+P['y'],z)@RY(ry)@S(sc)
        if kw.get('pre') is not None:m=kw['pre']@m
        if rot:m=m@T(0,.9,0)@RZ(rot)@T(0,-.9,0)
        m=m@RX(P['pitch'])@RZ(P['roll']);hip=.56
        for k,sx in(('l',-1),('r',1)):s.add(B['leg'],m@T(sx*.17,hip,0)@RX(-P['leg'+k])@T(0,-hip,0))
        t=m@T(0,hip,0)@RX(P['lean'])@T(0,-hip,0);s.add(B['torso'],t)
        if B['badge'] is not None:s.add(CARD(.36,.36,MATTE),t@T(0,.7,.215),tex=B['badge'])
        for k,sx in(('l',-1),('r',1)):
            f,o=P['arm'+k];s.add(B['arm'],t@T(sx*.40,1.13,0)@RZ(sx*o)@RX(-f))
            if kw.get('hold') and k=='r':s.add(kw['hold'],t@T(sx*.40,1.13,0)@RZ(sx*o)@RX(-f)@T(sx*.02,-.6,.05)@RX(kw.get('hrx',0)))
        h=t@T(0,1.18,0)@RY(look+P['hy'])@RX(P['hx'])@RZ(P['hz']);s.add(B['head'],h);bl=((s.t+ph*1.7)%3.1)<.11
        f=face if kw.get('noblink') or not(bl and face in('smile','happy','smug','worried','neutral')) else 'blink'
        if talk and s.speaking() and int(s.t*9)%2:f=f+'+' if f!='blink' else f
        s.add(CARD(.70,.70,MATTE),h@T(0,.02,.383),tex=face_tex(f))
CARDS={}
def CARD(w,h,mat):
    k=(w,h,mat)
    if k not in CARDS:CARDS[k]=card(w,h,mat)
    return CARDS[k]
# ================= faces =================
def _eye(c,x,y,rx,ry,px=0,py=0,white=True,pr=.55,ink=(.09,.08,.1)):
    c.save();c.translate(x,y);c.scale(rx,ry);c.arc(0,0,1,0,TAU);c.restore()
    if white:
        c.set_source_rgb(1,1,1);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(rx*.24);c.stroke();c.arc(x+px*rx*.4,y+py*ry*.4,rx*pr,0,TAU);c.fill();c.set_source_rgb(1,1,1);c.arc(x+px*rx*.4-rx*.16,y+py*ry*.4-rx*.2,rx*.16,0,TAU);c.fill()
    else:c.set_source_rgb(*ink);c.fill()
def paint_face(c,f,u,ink=(.09,.08,.1),dots=False,look=0,t=0):
    """draw face features centred on 0,0; u = half width of face; y down"""
    op=f.endswith('+');f=f.rstrip('+');c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);lw=u*.09;ex,ey=u*.42,-u*.08;I=lambda:c.set_source_rgb(*ink)
    def line(*p,w=1):
        I();c.set_line_width(lw*w);c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.stroke()
    def arc(x,y,r,a,b,w=1):I();c.set_line_width(lw*w);c.arc(x,y,r,a,b);c.stroke()
    def mouth(w,h,y=.44,tongue=True):
        c.save();c.translate(0,u*y);c.scale(w*u,h*u);c.arc(0,0,1,0,TAU);c.restore();c.set_source_rgb(.36,.07,.12);c.fill_preserve();I();c.set_line_width(lw*.8);c.stroke()
        if tongue:c.save();c.translate(0,u*(y+h*.45));c.scale(w*u*.6,h*u*.42);c.arc(0,0,1,0,TAU);c.restore();c.set_source_rgb(.93,.42,.45);c.fill()
    def grin(w,y=.30,h=.34):
        c.move_to(-w*u,u*y);c.curve_to(-w*u*.8,u*(y+h*1.35),w*u*.8,u*(y+h*1.35),w*u,u*y);c.close_path();c.set_source_rgb(.36,.07,.12);c.fill_preserve();I();c.set_line_width(lw*.85);c.stroke()
    def eyes(rx=.2,ry=.24,px=0,py=0,pr=.55):
        for sx in(-1,1):
            if dots:_eye(c,sx*ex+look*u*.12,ey,u*rx*.48,u*ry*.6,white=False,ink=ink)
            else:_eye(c,sx*ex,ey,u*rx,u*ry,px+look,py,pr=pr,ink=ink)
    if f in('smile','neutral','talk'):
        eyes()
        if f=='talk':mouth(.16,.13,.42)
        elif op and f=='smile':grin(.27,.30,.24)
        elif op:mouth(.15,.12,.42)
        elif f=='smile':arc(0,u*.24,u*.3,.18*math.pi,.82*math.pi)
        else:line((-u*.18,u*.44),(u*.18,u*.44))
    elif f=='happy':
        for sx in(-1,1):arc(sx*ex,ey+u*.08,u*.17,1.12*math.pi,1.88*math.pi,1.25)
        grin(.36)
    elif f=='shock':
        for sx in(-1,1):_eye(c,sx*ex,ey-u*.04,u*.25,u*.3,pr=.26,ink=ink);line((sx*(ex-u*.14),ey-u*.46),(sx*(ex+u*.16),ey-u*.42),w=.9)
        mouth(.2,.27,.52,False)
    elif f=='scream':
        for sx in(-1,1):_eye(c,sx*ex,ey-u*.08,u*.27,u*.33,pr=.2,ink=ink)
        mouth(.32,.36,.52)
    elif f=='angry':
        eyes(.18,.18)
        for sx in(-1,1):line((sx*(ex+u*.24),ey-u*.4),(sx*(ex-u*.2),ey-u*.2),w=1.5)
        if op:mouth(.2,.12,.46)
        else:arc(0,u*.62,u*.24,1.2*math.pi,1.8*math.pi)
    elif f=='sad':
        eyes(.19,.21,py=.4)
        for sx in(-1,1):line((sx*(ex+u*.22),ey-u*.24),(sx*(ex-u*.16),ey-u*.42),w=1.1)
        mouth(.13,.1,.5) if op else arc(0,u*.66,u*.24,1.2*math.pi,1.8*math.pi)
    elif f=='cry':
        for sx in(-1,1):
            arc(sx*ex,ey-u*.06,u*.17,.15*math.pi,.85*math.pi,1.2);c.set_source_rgb(.35,.7,1);c.save();c.translate(sx*ex,ey+u*(.25+.1*math.sin(t*8+sx)));c.scale(u*.07,u*.22);c.arc(0,0,1,0,TAU);c.restore();c.fill()
        mouth(.24,.17,.52)
    elif f=='deadpan':
        for sx in(-1,1):_eye(c,sx*ex,ey,u*.19,u*.2,look,.1,ink=ink) if not dots else _eye(c,sx*ex,ey,u*.1,u*.12,white=False,ink=ink);line((sx*(ex-u*.22),ey-u*.1),(sx*(ex+u*.22),ey-u*.1),w=1.3)
        mouth(.14,.08,.44) if op else line((-u*.2,u*.44),(u*.2,u*.44))
    elif f=='smug':
        eyes(.18,.19,px=.4)
        for sx in(-1,1):line((sx*ex-u*.2,ey-u*.12),(sx*ex+u*.2,ey-u*.12),w=1.4)
        line((-ex-u*.2,ey-u*.42),(-ex+u*.2,ey-u*.36));line((ex-u*.2,ey-u*.46),(ex+u*.2,ey-u*.52))
        I();c.set_line_width(lw);c.move_to(-u*.16,u*.44);c.curve_to(0,u*.5,u*.2,u*.46,u*.3,u*.3);c.stroke()
    elif f=='worried':
        eyes(.2,.24,py=-.2)
        for sx in(-1,1):line((sx*(ex+u*.2),ey-u*.32),(sx*(ex-u*.14),ey-u*.46))
        if op:mouth(.12,.1,.46)
        else:I();c.set_line_width(lw);c.move_to(-u*.24,u*.46);c.curve_to(-u*.12,u*.34,-u*.04,u*.56,u*.06,u*.45);c.curve_to(u*.12,u*.36,u*.2,u*.52,u*.26,u*.44);c.stroke()
    elif f in('blink','sleep'):
        for sx in(-1,1):arc(sx*ex,ey-u*.06,u*.16,.15*math.pi,.85*math.pi,1.1)
        mouth(.09,.08,.44,False) if f=='sleep' else arc(0,u*.28,u*.24,.2*math.pi,.8*math.pi)
    elif f=='creepy':
        for sx in(-1,1):_eye(c,sx*ex,ey,u*.26,u*.3,pr=.18,ink=ink)
        c.move_to(-u*.56,u*.2);c.curve_to(-u*.4,u*.82,u*.4,u*.82,u*.56,u*.2);c.curve_to(u*.3,u*.44,-u*.3,u*.44,-u*.56,u*.2);c.close_path();c.set_source_rgb(1,1,1);c.fill_preserve();I();c.set_line_width(lw*.9);c.stroke()
        for i in range(-3,4):line((i*u*.13,u*.36-abs(i)*u*.02),(i*u*.13,u*.62-abs(i)*u*.05),w=.6)
    elif f in('shadow','shadowhappy','shadowangry'):
        c.set_source_rgb(1,1,1)
        for sx in(-1,1):
            c.save();c.translate(sx*ex,ey);c.scale(u*.17,u*(.24 if f!='shadowhappy' else .13));c.arc(0,0,1,0,TAU);c.restore();c.fill()
        if f=='shadowhappy':c.set_line_width(lw*1.1);c.arc(0,u*.2,u*.32,.15*math.pi,.85*math.pi);c.stroke()
        if op:c.save();c.translate(0,u*.46);c.scale(u*.15,u*.12);c.arc(0,0,1,0,TAU);c.restore();c.fill()
    elif f=='cold':
        for sx in(-1,1):
            c.save();c.rectangle(sx*ex-u*.3,ey-u*.06,u*.6,u*.5);c.clip();_eye(c,sx*ex,ey,u*.20,u*.25,look*.5,0,pr=.62,ink=ink);c.restore();line((sx*(ex+u*.24),ey-u*.10),(sx*(ex-u*.21),ey-u*.04),w=1.5)
        mouth(.13,.08,.46) if op else line((-u*.13,u*.46),(u*.13,u*.46),w=.9)
    elif f=='demon':
        for sx in(-1,1):
            c.move_to(sx*(ex+u*.26),ey-u*.24);c.line_to(sx*(ex-u*.24),ey+u*.02);c.curve_to(sx*(ex-u*.1),ey+u*.24,sx*(ex+u*.2),ey+u*.2,sx*(ex+u*.26),ey-u*.24);c.close_path();c.set_source_rgb(1,.82,.12);c.fill_preserve();I();c.set_line_width(lw*.8);c.stroke();c.save();c.translate(sx*ex,ey+u*.04);c.scale(u*.04,u*.12);c.arc(0,0,1,0,TAU);c.restore();c.set_source_rgb(.6,0,.05);c.fill()
        if op:mouth(.34,.20,.46,False)
        else:grin(.40,.28,.22)
        c.set_source_rgb(1,1,1)
        for sx in(-1,1):c.move_to(sx*u*.27,u*.31);c.line_to(sx*u*.15,u*.33);c.line_to(sx*u*.20,u*.52);c.close_path();c.fill()
    elif f=='blank':pass
FT={}
def face_tex(f):
    if f not in FT:
        s_,c=surf(256,256);c.translate(128,128);paint_face(c,f,118);FT[f]=Texture(to_rgba(s_))
    return FT[f]
# ================= stickman =================
def stick_pose(n,t,k):
    s=math.sin;P=dict(aL=.42,eL=.12,aR=.42,eR=.12,lL=.13,kL=0,lR=.13,kR=0,y=0,lean=0,ht=0);br=s(t*2.2)*.03;P['aL']+=br;P['aR']+=br;P['ht']=s(t*1.3)*.03
    if n=='walk':w=t*k.get('sp',9);P.update(lL=.48*s(w),lR=-.48*s(w)*-1*-1,kL=.35*max(0,-s(w+1)),kR=.35*max(0,s(w+1)),aL=.5*s(w)*-1+.1,aR=.5*s(w)+.1,eL=.25,eR=.25,y=abs(s(w))*.07);P['lR']=.48*s(w);P['side']=1
    elif n=='run':w=t*k.get('sp',15);P.update(lL=.85*s(w),lR=.85*s(w),kL=.9*max(0,-s(w+1)),kR=.9*max(0,s(w+1)),aL=-.9*s(w)+.2,aR=.9*s(w)+.2,eL=1.2,eR=1.2,y=abs(s(w))*.14,lean=-.22);P['side']=1
    elif n=='wave':P.update(aR=1.9+s(t*11)*.26,eR=.55+s(t*11)*.2)
    elif n=='point':P.update(aR=1.5+s(t*5)*.04,eR=.03)
    elif n=='pointup':P.update(aR=2.05+s(t*5)*.05,eR=.55)
    elif n=='hips':P.update(aL=.95,eL=-1.9,aR=.95,eR=-1.9)
    elif n=='shrug':q=.5+.5*s(t*3);P.update(aL=.8+.25*q,eL=.9,aR=.8+.25*q,eR=.9,ht=.1*s(t*2))
    elif n=='cheer':P.update(aL=2.05+s(t*12)*.2,aR=2.05-s(t*12)*.2,eL=.45,eR=.45,y=abs(s(t*9))*.22)
    elif n=='scared':P.update(aL=1.0,eL=1.95+s(t*30)*.06,aR=1.0,eR=1.95-s(t*30)*.06,lean=s(t*34)*.015)
    elif n=='think':P.update(aR=.75,eR=2.25,aL=.8,eL=-1.7,ht=.1)
    elif n=='cross':P.update(aL=.6,eL=-2.0,aR=.6,eR=-2.0)
    elif n=='hold':P.update(aL=.5,eL=-1.15,aR=.5,eR=-1.15)
    elif n=='sit':P.update(lL=1.1,kL=-1.1,lR=1.1,kR=-1.1,y=-.42,aL=.5,aR=.5,eL=-.7,eR=-.7)
    elif n=='drive':P.update(aL=.9,eL=-1.1+s(t*3)*.08,aR=.9,eR=-1.1-s(t*3)*.08,y=s(t*13)*.012)
    elif n=='dive':P.update(aL=2.75,aR=2.95,eL=.05,eR=.05,lL=.35,lR=.1,kL=.4)
    elif n=='save':P.update(aL=1.9,aR=1.9,eL=.4,eR=.4,lL=.5,lR=.5,kL=-.3,kR=-.3,y=-.08)
    elif n=='kick':q=k.get('q',.5);P.update(lR=-.8+2.3*q,kR=.3*(1-q),aL=1.2,aR=.9,lean=.15-.3*q,lL=.05)
    elif n=='ready':P.update(aL=1.05+s(t*6)*.06,aR=1.05-s(t*6)*.06,eL=.35,eR=.35,lL=.38,lR=.38,kL=-.3,kR=-.3,y=-.1+abs(s(t*5))*.04)
    elif n=='sleep':P.update(aL=.2,aR=.2,lL=.05,lR=.05)
    elif n=='type':P.update(aL=.7,eL=-1.2+s(t*22)*.1,aR=.7,eR=-1.2-s(t*19)*.1)
    elif n=='press':P.update(aR=k.get('pa',1.45)+.12*s(t*k.get('sp',14)),eR=0)
    elif n=='laugh':P.update(aL=.7,eL=-1.7,aR=.7,eR=-1.7,y=abs(s(t*14))*.05,lean=.06*s(t*14))
    for a in('aL','aR','eL','eR','lL','lR','kL','kR','lean','ht'):
        if a in k:P[a]=k[a]
    P['y']+=k.get('dy',0);return P
def draw_stick(sp,pose,face,t,res,talk,look,kw):
    sf,c=surf(res,res);k=res/3.4;c.translate(res/2,res-.5*k);c.scale(k,-k);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND)
    P=stick_pose(pose,t,kw);ink=(.07,.07,.09);RGB=lambda q,m=1:c.set_source_rgb(*[min(1,v/255*m) for v in hexc(q)]);lw=.075;hip=.74+P['y'];sh=1.27+P['y'];ln=P['lean']
    top=sp.get('top','#2f9e8f');pants=sp.get('pants','#30343f');skin=sp.get('skin','#fdfaf2')
    def limb(x,y,sx,a,e,l1,l2,colr,w=lw,cuff=None):
        x1,y1=x+sx*math.sin(a)*l1,y-math.cos(a)*l1;x2,y2=x1+sx*math.sin(a+e)*l2,y1-math.cos(a+e)*l2
        c.set_source_rgb(*ink);c.set_line_width(w);c.move_to(x,y);c.curve_to(x1,y1,x1,y1,x2,y2);c.stroke()
        if colr:RGB(colr);c.set_line_width(w*1.75);c.move_to(x,y);c.line_to(x+(x1-x)*.72,y+(y1-y)*.72);c.set_source_rgb(*ink);c.set_line_width(w*2.35);c.stroke_preserve();RGB(colr);c.set_line_width(w*1.55);c.stroke()
        return x2,y2
    side=P.get('side',0);lx=.13
    for sx,a,e in((-1,P['lL'],P['kL']),(1,P['lR'],P['kR'])):
        if side:a=a if sx>0 else a;fx,fy=limb(sx*.05+ln*0,hip,1 if sx>0 else -1,a,e if sx<0 else -e*1,.36,.36,None)
        else:fx,fy=limb(sx*lx,hip,sx,a,e,.36,.36,None)
        c.save();c.translate(fx+(.07 if side else sx*.06),max(fy,.03)+.02);c.scale(.14,.065);c.arc(0,0,1,0,TAU);c.restore();RGB(sp.get('shoes','#1b1b22'));c.fill()
    c.save();c.translate(0,hip);c.rotate(-ln);c.translate(0,-hip)
    # back arm / cape
    if sp.get('cape'):RGB(sp['cape']);c.move_to(-.2,sh);c.curve_to(-.5,sh-.4,-.55+.06*math.sin(t*5),.7,-.42,.35);c.line_to(.42,.35);c.curve_to(.55,.7,.5,sh-.4,.2,sh);c.close_path();c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.035);c.stroke()
    # torso
    bw=sp.get('fat',.25);c.move_to(-bw*.72,sh+.02);c.curve_to(-bw*1.15,sh-.1,-bw*1.12,hip+.1,-bw*.95,hip-.06);c.line_to(bw*.95,hip-.06);c.curve_to(bw*1.12,hip+.1,bw*1.15,sh-.1,bw*.72,sh+.02);c.close_path();RGB(top);c.fill_preserve();c.save();c.clip()
    RGB(pants);c.rectangle(-1,hip-.2,2,.27);c.fill()
    if sp.get('stripe'):RGB(sp['stripe']);[c.rectangle(-bw*1.2+i*bw*.5,hip+.07,bw*.22,1) for i in range(6)];c.fill()
    if sp.get('vest'):RGB(sp['vest']);c.rectangle(-1,hip+.24,2,.07);c.fill();c.rectangle(-bw*.75,hip,.07,1);c.fill();c.rectangle(bw*.45,hip,.07,1);c.fill()
    if sp.get('tie'):RGB('#ffffff');c.move_to(-.1,sh+.05);c.line_to(.1,sh+.05);c.line_to(0,sh-.22);c.fill();RGB(sp['tie']);c.move_to(-.035,sh);c.line_to(.035,sh);c.line_to(.05,sh-.32);c.line_to(0,sh-.38);c.line_to(-.05,sh-.32);c.fill()
    if sp.get('buttons'):RGB(sp['buttons']);[(c.arc(0,sh-.12-i*.13,.024,0,TAU),c.fill()) for i in range(3)]
    c.restore();c.set_source_rgb(*ink);c.set_line_width(.04);c.stroke()
    if sp.get('num'):
        im=text_img(str(sp['num']),200,'#ffffff');a=np.array(im);b=np.zeros_like(a);al=a[:,:,3:4]/255.;b[:,:,:3]=(a[:,:,[2,1,0]]*al).astype(np.uint8);b[:,:,3]=a[:,:,3];b=np.ascontiguousarray(b);q=cairo.ImageSurface.create_for_data(b,cairo.FORMAT_ARGB32,b.shape[1],b.shape[0]);z=.27/b.shape[0];c.save();c.translate(-b.shape[1]*z/2,sh-.06);c.scale(z,-z);c.set_source_surface(q,0,0);c.paint();c.restore()
    if sp.get('star'):
        RGB(sp['star']);c.new_path()
        for i in range(10):r_=.075 if i%2==0 else .033;a_=math.pi/2+i*math.pi/5;c.line_to(-bw*.45+r_*math.cos(a_),sh-.17+r_*math.sin(a_))
        c.close_path();c.fill()
    for sx,a,e in((-1,P['aL'],P['eL']),(1,P['aR'],P['eR'])):
        hx,hy=limb(sx*bw*.72,sh-.05,sx if not side else 1,a,e,.33,.33,top,lw*.9);c.arc(hx,hy,.068,0,TAU);RGB(sp.get('gloves',skin));c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.035);c.stroke()
        if kw.get('item') and sx>0:c.save();c.translate(hx,hy);kw['item'](c);c.restore()
    # head
    hr=.40;c.translate(0,sh+hr*.86);c.rotate(P['ht']);hat=sp.get('hat');hc=sp.get('hatc','#d8463a')
    if hat=='hairlong':RGB(sp.get('hair','#5a3520'));c.arc(0,.02,hr*1.17,0,TAU);c.fill();c.rectangle(-hr*1.12,-hr*1.0,hr*2.24,hr*1.0);c.fill()
    c.save();c.scale(1.04,.98);c.arc(0,0,hr,0,TAU);c.restore();RGB(skin);c.fill_preserve();c.set_source_rgb(*ink);c.set_line_width(.05);c.stroke()
    c.save();c.scale(1,-1);c.translate(look*.05,.03);paint_face(c,face+('+' if talk and int(t*9)%2 and not face.endswith('+') else '') if not((t%3.3)<.1 and face in('smile','neutral','worried')) else 'blink',hr*.80,ink,look=look,t=t);c.restore()
    O=lambda w=.042:(c.set_source_rgb(*ink),c.set_line_width(w),c.stroke())
    if sp.get('tash'):RGB(sp['tash']);c.move_to(0,-.1);c.curve_to(-.12,-.05,-.2,-.12,-.24,-.2);c.curve_to(-.14,-.19,-.06,-.19,0,-.15);c.curve_to(.06,-.19,.14,-.19,.24,-.2);c.curve_to(.2,-.12,.12,-.05,0,-.1);c.fill()
    if sp.get('beard'):RGB(sp['beard']);c.move_to(-hr*.98,-.02);c.curve_to(-hr*.95,-hr*1.7,hr*.95,-hr*1.7,hr*.98,-.02);c.curve_to(hr*.6,-hr*.5,-hr*.6,-hr*.5,-hr*.98,-.02);c.fill_preserve();O(.035)
    if sp.get('specs'):
        c.set_source_rgb(*ink);c.set_line_width(.035)
        for sx in(-1,1):c.arc(sx*hr*.36,.0,hr*.29,0,TAU);c.stroke()
        c.move_to(-hr*.08,0);c.line_to(hr*.08,0);c.stroke()
    def dome(col_,y0=.1,k_=1.07,band=None):
        a=math.asin(y0/hr/k_);c.arc(0,0,hr*k_,a,math.pi-a);c.close_path();RGB(col_);c.fill_preserve();O()
        if band:RGB(band);c.rectangle(-hr*1.0,y0-.02,hr*2,.09);c.fill_preserve();O(.03)
    if hat=='cap':dome(hc);c.move_to(hr*.2,.1);c.curve_to(hr*.9,.22,hr*1.5,.16,hr*1.62,.06);c.curve_to(hr*1.2,.03,hr*.8,.04,hr*.2,.04);c.close_path();RGB(shade(hc,.8));c.fill_preserve();O()
    elif hat=='beanie':dome(hc,band=shade(hc,.75));c.arc(0,hr*1.17,.075,0,TAU);RGB('#ffffff');c.fill_preserve();O(.03)
    elif hat=='hard':dome(hc,.12,1.12);c.rectangle(-hr*1.3,.07,hr*2.6,.07);RGB(hc);c.fill_preserve();O();c.rectangle(-.05,.2,.1,hr*.92);RGB(shade(hc,.85));c.fill()
    elif hat=='police':c.move_to(-hr*1.02,.16);c.line_to(-hr*1.25,.42);c.curve_to(-hr*.5,.6,hr*.5,.6,hr*1.25,.42);c.line_to(hr*1.02,.16);c.close_path();RGB(hc);c.fill_preserve();O();c.rectangle(-hr*1.03,.1,hr*2.06,.09);RGB('#15161c');c.fill();c.arc(0,.33,.06,0,TAU);RGB('#ffd23f');c.fill_preserve();O(.02)
    elif hat=='top':c.rectangle(-hr*.7,.22,hr*1.4,.5);RGB(hc);c.fill_preserve();O();c.rectangle(-hr*1.15,.18,hr*2.3,.08);RGB(hc);c.fill_preserve();O();c.rectangle(-hr*.7,.27,hr*1.4,.08);RGB('#c23b3b');c.fill()
    elif hat=='captain':c.move_to(-hr*1.0,.14);c.line_to(-hr*1.2,.4);c.curve_to(-hr*.4,.62,hr*.4,.62,hr*1.2,.4);c.line_to(hr*1.0,.14);c.close_path();RGB('#ffffff');c.fill_preserve();O();c.rectangle(-hr*1.05,.09,hr*2.1,.1);RGB('#1d2c55');c.fill_preserve();O(.03);c.arc(0,.32,.06,0,TAU);RGB('#ffd23f');c.fill()
    elif hat=='mask':RGB('#1b1c22');c.save();c.rectangle(-hr*1.1,-.06,hr*2.2,.2);c.clip();c.save();c.scale(1.04,.98);c.arc(0,0,hr,0,TAU);c.restore();c.set_line_width(.01);c.fill();c.restore();c.save();c.scale(1,-1);c.translate(0,.03);[ _eye(c,sx*hr*.336,-.026,hr*.17,hr*.19,look,0) for sx in(-1,1)];c.restore();dome('#22232b',.13,1.08)
    elif hat=='spiky':
        RGB(sp.get('hair','#3a2a20'));c.move_to(-hr*1.08,.02)
        for i in range(7):a0=math.pi*(1-(i+.5)/7);a1=math.pi*(1-(i+1)/7);c.line_to(hr*1.42*math.cos(a0),.06+hr*1.36*math.sin(a0));c.line_to(hr*1.0*math.cos(a1),.06+hr*.98*math.sin(a1))
        c.curve_to(hr*.5,.2,-hr*.5,.24,-hr*1.08,.02);c.fill_preserve();O(.035)
    elif hat=='bun':
        RGB(sp.get('hair','#c9c9d2'));c.arc(0,hr*1.18,.13,0,TAU);c.fill_preserve();O(.03);a=.42;c.arc(0,0,hr*1.05,a,math.pi-a);c.curve_to(-hr*.4,hr*.55,hr*.4,hr*.55,hr*1.05*math.cos(a),hr*1.05*math.sin(a));RGB(sp.get('hair','#c9c9d2'));c.fill_preserve();O(.035)
    elif hat=='hairlong':a=.36;c.arc(0,0,hr*1.05,a,math.pi-a);c.curve_to(-hr*.2,hr*.75,hr*.5,hr*.7,hr*1.05*math.cos(a),hr*1.05*math.sin(a));RGB(sp.get('hair','#5a3520'));c.fill()
    elif hat=='comb':
        RGB(sp.get('hair','#8a8a94'))
        for sx in(-1,1):c.save();c.translate(sx*hr*1.0,.03);c.scale(.10,.17);c.arc(0,0,1,0,TAU);c.restore();c.fill_preserve();O(.03);RGB(sp.get('hair','#8a8a94'))
        c.set_line_width(.045)
        for i in range(4):c.move_to(-hr*.62+i*.03,hr*.74+i*.018);c.curve_to(-hr*.2,hr*(1.12+i*.07),hr*.3,hr*(1.10+i*.06),hr*(.66-i*.05),hr*(.70+i*.05));c.stroke()
    elif hat=='headset':c.set_source_rgb(*ink);c.set_line_width(.055);c.arc(0,0,hr*1.12,.1,math.pi-.1);c.stroke();[(c.save(),c.translate(sx*hr*1.08,-.02),c.scale(.08,.13),c.arc(0,0,1,0,TAU),c.restore(),RGB('#3b3f4d'),c.fill_preserve(),O(.03)) for sx in(-1,1)]
    elif hat=='crown':c.move_to(-hr*.75,.27);c.line_to(-hr*.85,.66);c.line_to(-hr*.38,.46);c.line_to(0,.72);c.line_to(hr*.38,.46);c.line_to(hr*.85,.66);c.line_to(hr*.75,.27);c.close_path();RGB('#ffcf33');c.fill_preserve();O()
    c.restore();return to_rgba(sf)
# ================= block people =================
def block_pose(n,t,k):
    s=math.sin;P=dict(y=0,pitch=0,roll=0,lean=0,legl=0,legr=0,arml=(0,.07),armr=(0,.07),hx=0,hy=0,hz=s(t*1.4)*.03);b=s(t*2.3)*.02;P['arml']=(b,.08+b);P['armr']=(-b,.08+b)
    if n=='walk':w=t*k.get('sp',9);q=s(w)*.65;P.update(legl=q,legr=-q,arml=(-q,.08),armr=(q,.08),y=abs(s(w))*.05,hz=s(w)*.05)
    elif n=='run':w=t*k.get('sp',15);q=s(w)*1.05;P.update(legl=q,legr=-q,arml=(-q*1.2+.3,.12),armr=(q*1.2+.3,.12),y=abs(s(w))*.13,lean=.22)
    elif n=='wave':P.update(armr=(0,2.6+s(t*11)*.3))
    elif n=='point':P.update(armr=(1.5+s(t*5)*.05,0))
    elif n=='pointside':P.update(armr=(0,1.5+s(t*5)*.05))
    elif n=='pointup':P.update(armr=(2.8,.05),hx=-.3)
    elif n=='cheer':P.update(arml=(0,2.75+s(t*12)*.2),armr=(0,2.75-s(t*12)*.2),y=abs(s(t*9))*.22,hx=-.15)
    elif n=='hips':P.update(arml=(-.25,.75),armr=(-.25,.75))
    elif n=='shrug':q=.5+.5*s(t*3.2);P.update(arml=(.5,.7+.3*q),armr=(.5,.7+.3*q),hz=.14*s(t*2))
    elif n=='scared':P.update(arml=(2.1+s(t*31)*.06,-.25),armr=(2.1-s(t*29)*.06,-.25),y=0,roll=s(t*37)*.015)
    elif n=='sit':P.update(legl=1.5,legr=1.5,y=-.18,arml=(.6,.05),armr=(.6,.05))
    elif n=='drive':P.update(legl=1.5,legr=1.5,arml=(1.25+s(t*3)*.08,-.12),armr=(1.25-s(t*3)*.08,-.12),y=s(t*13)*.01)
    elif n=='hold':P.update(arml=(1.25,-.1),armr=(1.25,-.1))
    elif n=='think':P.update(armr=(2.1,-.42),hz=.14,arml=(.5,-.15))
    elif n=='sleep':P.update(arml=(0,.05),armr=(0,.05))
    elif n=='kick':q=k.get('q',.5);P.update(legr=-.9+2.5*q,arml=(.5,.6),armr=(-.6,.6),lean=-.05-.18*q)
    elif n=='float':P.update(arml=(.2,1.0+s(t*4)*.2),armr=(.2,1.0-s(t*4)*.2),legl=.25*s(t*3),legr=-.25*s(t*3),y=.08*s(t*2.4))
    elif n=='type':P.update(legl=1.5,legr=1.5,y=-.18,arml=(1.2+s(t*21)*.09,0),armr=(1.2-s(t*18)*.09,0))
    elif n=='sad':P.update(hx=.32,lean=.08)
    elif n=='sneak':w=t*7;P.update(lean=.35,legl=.6*s(w),legr=-.6*s(w),arml=(1.0,.1),armr=(1.0,.1),hx=-.3)
    for a in('pitch','roll','lean','hx','hy','hz'):
        if a in k:P[a]=k[a]
    P['y']+=k.get('dy',0);return P
_BP={}
def block_parts(sp):
    key=repr(sorted((k,str(v)) for k,v in sp.items()))
    if key in _BP:return _BP[key]
    skin=sp.get('skin','#f2c9a0');top=sp.get('top','#3f7bff');pants=sp.get('pants','#2c3a63');shoes=sp.get('shoes','#f4f4f4');g=GLOSS
    leg=join([box(.31,.42,.36,pants,g,.05).move(0,.13),box(.33,.15,.44,shoes,g,.05).move(0,0,.03)])
    torso=join([box(.72,.66,.42,top,g,.07).move(0,.54)]+([box(.73,.09,.43,sp['belt'],g,.02).move(0,.56)] if sp.get('belt') else[])+([box(.20,.26,.02,'#ffffff',0).move(0,.92,.205),box(.07,.36,.03,sp['tie'],g).move(0,.78,.215)] if sp.get('tie') else[])+([box(.74,.10,.44,sp['band'],g,.02).move(0,.82)] if sp.get('band') else[]))
    if sp.get('dress'):torso=torso+lathe([(.52,.12),(.36,.62)],14,sp['dress'],g)
    arm=join([box(.23,.34,.27,top,g,.05).move(0,-.26),box(.21,.38,.25,sp.get('sleeve',skin),g,.05).move(0,-.62)])
    H_=[box(.80,.74,.74,skin,g,.15)];hair=sp.get('hair','#5b3a26');hat=sp.get('hat','short')
    A=H_.append
    if hat in('short','spiky','bun','long','side'):
        A(box(.87,.24,.80,hair,g,.10).move(0,.58,-.01));A(box(.86,.52,.24,hair,g,.09).move(0,.26,-.30))
    if hat=='spiky':
        for x,z,a in((-.28,.12,.45),(-.02,.2,.1),(.25,.12,-.4),(-.16,-.14,.25),(.16,-.12,-.25)):H_.append(cone(.17,.34,hair,g,6).at(T(x,.74,z)@RZ(a)@RX(.18)))
    if hat in('messy','messylong'):
        A(box(.88,.26,.82,hair,g,.11).move(0,.55,-.01));A(box(.88,.50,.26,hair,g,.09).move(0,.24,-.30));q=random.Random(sp.get('hs',4))
        for x,z,a,b in((-.34,.18,.75,.2),(-.18,.26,.35,.5),(.02,.24,-.05,.55),(.22,.24,-.45,.45),(.36,.12,-.85,.15),(-.38,-.12,.95,-.2),(-.14,-.05,.3,-.1),(.12,-.08,-.25,-.15),(.38,-.16,-.95,-.25),(-.22,-.30,.5,-.8),(.05,-.34,0,-.9),(.26,-.30,-.5,-.8)):H_.append(cone(.17,q.uniform(.34,.50),hair if q.random()<.75 else shade(hair,1.25),g,5).at(T(x,.70,z)@RZ(a)@RX(b)))
        for x,l,a in((-.36,.40,.12),(-.22,.27,-.18),(-.08,.32,.16),(.07,.24,-.14),(.21,.31,.2),(.36,.40,-.12)):H_.append(cone(.115,l,hair if q.random()<.7 else shade(hair,1.2),g,5).at(T(x,.76,.37)@RZ(a)@RX(math.pi-.08)))
        for sx in(-1,1):H_.append(cone(.13,.42,hair,g,5).at(T(sx*.42,.66,.10)@RZ(-sx*.10)@RX(math.pi)))
    if hat=='messylong':
        for sx in(-1,1):H_.append(cone(.17,.95,hair,g,6).at(T(sx*.40,.55,-.05)@RZ(sx*.10)@RX(math.pi)))
        for x in(-.24,0,.24):H_.append(cone(.19,1.15,hair,g,6).at(T(x,.55,-.34)@RX(math.pi+.06)))
        if sp.get('streak'):H_.append(cone(.10,.44,sp['streak'],g,5).at(T(.19,.78,.41)@RZ(.16)@RX(math.pi-.05)))
    if sp.get('horns'):
        for sx in(-1,1):A(tube((sx*.24,.62,.36),(sx*.44,.98,.46),.11,sp['horns'],g,8,.085));A(tube((sx*.44,.98,.46),(sx*.38,1.46,.40),.085,sp['horns'],g,8,.012))
    if hat=='side':A(box(.5,.2,.16,hair,g,.07).at(T(-.12,.56,.36)@RZ(.16)))
    if hat=='bun':A(sphere(.2,hair,g,12).move(0,.96,-.06))
    if hat=='long':[A(box(.16,.66,.5,hair,g,.07).move(sx*.40,-.02,-.10)) for sx in(-1,1)]
    hc=sp.get('hatc','#e0483c')
    if hat=='cap':A(box(.86,.26,.80,hc,g,.11).move(0,.56));A(box(.62,.07,.34,shade(hc,.8),g,.03).move(0,.56,.52));A(box(.84,.3,.2,hair,g,.06).move(0,.3,-.32))
    if hat=='beanie':A(box(.88,.34,.82,hc,g,.14).move(0,.52));A(box(.90,.12,.84,shade(hc,.75),g,.05).move(0,.48));A(sphere(.12,'#ffffff',0,10).move(0,.92))
    if hat=='police':A(box(.86,.12,.80,'#1a1c28',g,.04).move(0,.58));A(box(1.0,.2,.94,hc,g,.08).move(0,.68));A(box(.5,.05,.24,'#111218',g,.02).move(0,.58,.46));A(box(.14,.12,.04,'#ffd23f',METAL,.02).move(0,.70,.47))
    if hat=='top':A(cyl(.56,.06,hc,g,20).move(0,.70));A(cyl(.38,.52,hc,g,20).move(0,.72));A(cyl(.39,.1,'#c23b3b',g,20).move(0,.76))
    if hat=='hard':A(sphere(.47,hc,g,16,.75).move(0,.62));A(cyl(.56,.05,hc,g,18).move(0,.60))
    if hat=='crown':
        A(cyl(.40,.18,'#ffcf33',METAL,12).move(0,.72));[H_.append(cone(.1,.2,'#ffcf33',METAL,4).move(.34*math.cos(a),.88,.34*math.sin(a))) for a in np.arange(6)*TAU/6]
    if hat=='headset':A(box(.90,.07,.12,'#22242e',g,.03).move(0,.75));[A(box(.12,.26,.26,'#22242e',g,.05).move(sx*.43,.28)) for sx in(-1,1)];A(box(.86,.2,.78,hair,g,.09).move(0,.56,-.02))
    if hat=='bald':[A(box(.12,.2,.4,hair,g,.05).move(sx*.40,.26,-.08)) for sx in(-1,1)]
    if sp.get('specs'):[A(box(.27,.03,.03,'#1a1a20',g).move(sx*.17,yy,.385)) for sx in(-1,1) for yy in(.24,.46)];[A(box(.03,.24,.03,'#1a1a20',g).move(x_,.24,.385)) for x_ in(-.31,-.04,.04,.31)]
    if sp.get('beard'):A(box(.60,.22,.10,sp['beard'],g,.05).move(0,-.06,.36))
    if sp.get('tash'):A(box(.34,.07,.06,sp['tash'],g,.03).move(0,.185,.39))
    if sp.get('scarf'):torso=torso+box(.60,.16,.52,sp['scarf'],g,.06).move(0,1.08)+box(.14,.4,.06,sp['scarf'],g,.02).move(.16,.76,.24)
    if sp.get('coat'):
        cc=sp['coat'];torso=torso+join([box(.80,.92,.10,cc,g,.04).move(0,.20,-.25)]+[box(.24,.92,.09,cc,g,.03).move(sx*.29,.20,.23) for sx in(-1,1)]+[box(.09,.92,.52,cc,g,.03).move(sx*.385,.20,-.01) for sx in(-1,1)]+([box(.05,.92,.10,sp['trim'],g,.01).move(sx*.17,.20,.235) for sx in(-1,1)]+[box(.82,.07,.12,sp['trim'],g,.01).move(0,.20,-.25)] if sp.get('trim') else[]))
    b=None
    if sp.get('badge'):
        im=text_img(str(sp['badge']),150,sp.get('badgec','#ffffff'),stroke=0);q=Image.new('RGBA',(200,200),(0,0,0,0));im.thumbnail((196,196));q.paste(im,((200-im.width)//2,(200-im.height)//2),im);b=Texture(np.array(q))
    r=dict(leg=leg,torso=torso,arm=arm,head=join(H_),badge=b);_BP[key]=r;return r
