"""anime-style places, swords and effects for block people. from anime import * gives sets and props too.
Specs: add eyes='#c0392b' for anime eyes, wig=messy|wild|short2|longa|longb|pony|bob|topknot, hair2=, robe= / coat= / cape=, trim=, obi=, horns=2, ears=1, mark=scar|stripe|blush.
Faces with eyes=: neutral smile happy angry fierce shock scream sad worried cry smug calm deadpan evil glow. Poses: guard raise slash(q=) draw kneel bow."""
from sets import *
import make
class Story(make.Story):
    def __init__(s,*a,**k):super().__init__(*a,**k);s.anime=True
YEL='#ffe23d'
def katana(l=1.15,blade='#e8eef6',grip='#23283a',guard='#d8a848',glow=False):
    """grip at the origin, blade up +y"""
    ms=[box(.055,.30,.07,grip,GLOSS,.015).move(0,-.15)]+[box(.06,.025,.075,shade(guard,.8)).move(0,-.10+i*.07) for i in range(3)]+[cyl(.095,.03,guard,METAL,12).move(0,.15)]
    P=[(0,.17+l*i/8,-.055*(i/8)**2*l) for i in range(9)]
    for i in range(8):
        (_,y0,z0),(_,y1,z1)=P[i],P[i+1];h=math.hypot(y1-y0,z1-z0);w=.072 if i<6 else .058 if i<7 else .036;ms.append(box(.020,h+.02,w,blade,GLOW if glow else METAL,.004).at(T(0,y0-.01,z0)@RX(math.atan2(z1-z0,y1-y0))))
    return join(ms)
KAT=katana();KATR=katana(blade='#ff4a3a',grip='#2a1016',guard='#5a1a1e',glow=True);KATB=katana(blade='#9fdcff',grip='#1c2a4a',guard='#e8eef6',glow=True);KATO=katana(blade='#ffcf6a',grip='#3a2010',guard='#ffd23f',glow=True)
SHEATH=join([box(.075,1.15,.10,'#1a1a24',GLOSS,.02),box(.085,.06,.11,'#d8a848',METAL,.01).move(0,1.08),box(.085,.06,.11,'#d8a848',METAL,.01)])
OAR=join([cyl(.035,1.5,'#9a7248',0,8),box(.20,.55,.05,'#a97c50',0,.02).move(0,1.4)])
def hip_sword(F,x,z,ry=0,y=0,sc=1,k=KAT,sheath=SHEATH):
    m=T(x,y,z)@RY(ry)@S(sc)@T(-.44,.78,.0)@RX(2.0);F.add(sheath,m)
    if k is not None:F.add(join([box(.055,.30,.07,'#23283a',GLOSS,.015),cyl(.095,.03,'#d8a848',METAL,12)]),m@T(0,1.14,0)) if 0 else F.add(HILT,m@T(0,1.15,0))
HILT=join([cyl(.095,.03,'#d8a848',METAL,12),box(.055,.28,.07,'#23283a',GLOSS,.015).move(0,.03)])
def torii(w=3.4,h=3.6,c='#d8402e'):
    d=shade(c,.75);return join([cyl(.17,h,c,GLOSS,12).move(sx*w/2) for sx in(-1,1)]+[cyl(.22,.35,'#2a2430',0,12).move(sx*w/2) for sx in(-1,1)]+[box(w+1.5,.22,.36,c,GLOSS,.03).move(0,h),box(w+1.9,.16,.46,'#2a2430',GLOSS,.03).move(0,h+.22),box(w+.7,.18,.22,c,GLOSS,.02).move(0,h-.75),box(.34,.5,.10,d,GLOSS,.02).move(0,h-.5)]+[box(.35,.14,.44,'#2a2430',GLOSS,.03).at(T(sx*(w/2+.98),h+.30,0)@RZ(sx*.32)) for sx in(-1,1)])
def lantern(c='#ffcf7a',h=.46,r=.17):return join([cyl(r*.7,.05,'#1f1a22',0,12),lathe([(r*.7,.05),(r,.05+h*.3),(r,.05+h*.7),(r*.7,.05+h)],12,c,GLOW),cyl(r*.7,.05,'#1f1a22',0,12).move(0,.05+h),cyl(.012,.18,'#1f1a22',0,5).move(0,.10+h)])
LAN=lantern();LANR=lantern('#ff6a4a')
def stone_lantern():c='#9aa0a8';return join([box(.6,.2,.6,c,0,.03),cyl(.13,.8,shade(c,.9),0,8).move(0,.2),box(.56,.12,.56,c,0,.03).move(0,1.0),box(.36,.34,.36,'#ffcf7a',GLOW).move(0,1.12)]+[box(.08,.34,.08,c).move(sx*.18,1.12,sz*.18) for sx in(-1,1) for sz in(-1,1)]+[cone(.55,.34,c,0,4).at(T(0,1.46,0)@RY(math.pi/4)),sphere(.09,c,0,8).move(0,1.84)])
def jroof(w,d,h=1.1,c='#39415a',over=.7):
    """tiled roof with lifted corners"""
    ms=[prism(w,h,d,c,0,over)];ms+=[box(.13,.09,d+2*over,shade(c,.75)).at(T(sx*(w/2+over)*k,h*(1-k)+.03,0)) for sx in(-1,1) for k in(.25,.5,.75,.98)];ms.append(box(.26,.22,d+2*over+.2,shade(c,.6),0,.04).move(0,h-.06));return join(ms)
def jhouse(w=4.4,d=3.6,h=2.4,wall='#efe4cc',wood='#5a3d2a',roof='#39415a',lit=True,door=True):
    g=GLOW if lit else 0;p='#ffdf9a' if lit else '#f4ecd8';ms=[box(w,h,d,wall),box(w+.3,.28,d+.8,wood).move(0,0,.2),jroof(w,d,1.25,roof).move(0,h)]+[box(.14,h,.14,wood).move(sx*w/2,0,sz*d/2) for sx in(-1,1) for sz in(-1,1)]+[box(w,.12,.12,wood).move(0,y,d/2) for y in(h-.3,)]
    for i in range(4):
        x=(i-1.5)*w/4.4;ms+=[box(w/4.9,h-.75,.05,p,g).move(x,.34,d/2+.02)]+[box(.035,h-.75,.03,wood).move(x+q*w/16,.34,d/2+.06) for q in(-1.65,0,1.65)]+[box(w/4.9,.035,.03,wood).move(x,.34+k*(h-.75)/3,d/2+.06) for k in(1,2)]
    return join(ms)
def pagoda(n=4,w=4.6,c='#b8402e',roof='#2f3a52'):
    ms=[];y=.3;ms.append(box(w+1.6,.3,w+1.6,'#8a8f98'))
    for i in range(n):q=w*(1-.15*i);h=1.7-.12*i;ms+=[box(q,h,q,'#efe4cc').move(0,y)]+[box(.16,h,.16,c).move(sx*q/2,y,sz*q/2) for sx in(-1,0,1) for sz in(-1,1)]+[box(q*.3,h*.7,.05,'#ffdf9a',GLOW).move(0,y+.1,q/2+.02)]+[lathe([(q*1.02,0),(q*.46,.62)],4,roof,0,False).at(T(0,y+h,0)@RY(math.pi/4))];y+=h+.52
    return join(ms+[cyl(.06,1.8,'#d8a848',METAL,8).move(0,y)]+[cyl(.17-.02*i,.05,'#d8a848',METAL,10).move(0,y+.4+i*.24) for i in range(5)])
def cherry(rng,h=4.6):return tree(rng,h,cols=('#c05a86','#e080a8','#f4a8c4','#ffd3e2'),trunk='#4a3028')
def bamboo(rng,n=40,x0=-9,x1=9,z0=-14,z1=-4,cols=('#4f8a3f','#6aa850','#3f7a3a')):
    ms=[]
    for i in range(n):
        x,z,h=rng.uniform(x0,x1),rng.uniform(z0,z1),rng.uniform(6,10);c=cols[i%3];ms.append(cyl(.09,h,c,GLOSS,7,.06).at(T(x,0,z)@RZ(rng.uniform(-.05,.05))));ms+=[cyl(.105,.05,shade(c,.7),0,7).move(x,k*1.1+.5,z) for k in range(int(h/1.1))]
        ms+=[box(.05,.7,.02,shade(c,1.15),LEAF).at(T(x,h*rng.uniform(.5,1),z)@RY(rng.uniform(0,6))@RZ(rng.uniform(1.2,2.3))) for _ in range(9)]
    return join(ms)
def moon(F,x,y,z,r=6,c='#fff4d8',k=1.):F.spr_(x,y,z,r*1.02,c,1,1,k=1.35*k);F.glow(x,y,z+.1,r*2.6,c,.22*k,1);[F.spr_(x+a*r,y+b*r,z+.2,q*r,'#d8c8a8',.35,1) for a,b,q in((-.3,.25,.2),(.25,-.1,.28),(-.1,-.45,.14),(.45,.4,.1))]
def village(mood='night',seed=3,lit=True,snow=False,cherrys=2,w=5.4,n=5,grass=9000,gate=True,x=6.2,gz=-31):
    """old Japanese street running to -z with a red gate at the end"""
    s=World(mood,seed);ground(s,'#dfe6f2' if snow else '#4f7a42',mat=0 if snow else GRASS);s.add(plane(w,120,'#cfd6e4' if snow else '#a8957a',ROAD,.02),0,0,-50);r=s.rng;rf=('#39415a','#4a3a4a','#2f4a52')
    for i in range(n):
        for sx in(-1,1):s.add(jhouse(r.uniform(4.0,4.8),3.6,2.4,lit=lit,roof='#e8eef8' if snow else rf[(i+(sx>0))%3]),sx*(x+r.uniform(0,.5)),0,-2.5-i*6.2,ry=-sx*math.pi/2)
    for i in range(cherrys*2):sx=(-1,1)[i%2];s.add(cherry(r,r.uniform(3.6,4.6)) if not snow else pine(r,4.6,snow=True),sx*(x-1.9),0,-5.8-(i//2)*6.2-sx)
    for i in range(4):
        for sx in(-1,1):s.add(stone_lantern(),sx*(w/2+.25),0,-3.6-i*6.2)
    if gate:s.add(torii(4.6,4.6),0,0,gz)
    hills(s,cols=('#e4eaf6','#d2dbec','#f0f4fc') if snow else ('#3f6a4a','#355c44','#4a7850'),h=(14,30))
    if grass and not snow:s.add(grass_field(r,grass,-9,9,-26,6,.22,avoid=lambda a,b:abs(a)<w/2+.3))
    s.sr=13;return s
def mountain(mood='night',seed=5,snow=True,gate=True,trees=16,steps=True):
    s=World(mood,seed);r=s.rng;c='#e6ecf8' if snow else '#5a7a4a';ground(s,c,mat=0 if snow else GRASS)
    for i in range(trees):
        a=lerp(-2.9,-.24,(i+.5)/trees)+r.uniform(-.06,.06);d=r.uniform(8,20);s.add(pine(r,r.uniform(4.5,8),snow=snow),math.cos(a)*d,0,math.sin(a)*d)
    if gate:s.add(torii(3.8,4.0),0,0,-7)
    if steps:s.add(stairs(12,3.2,.2,.42,'#a8aeb8','#8a909c'),0,0,-7.6)
    if gate:[s.add(stone_lantern(),sx*2.7,0,-5.4) for sx in(-1,1)]
    hills(s,cols=('#c8d4ea','#b4c2dc','#dce4f4') if snow else ('#3f6a4a','#355c44'),h=(22,46));s.sr=12;return s
def dojo(mood='indoor',seed=4,w=7.4,d=7,h=3.7,open_=False):
    s=World(mood,seed);wd='#6b4630';s.add(room(w,h,d,'#efe2c4','#b8854f',skirt=wd))
    for i in range(6):
        x=(i-2.5)*w/6;s.add(box(w/6-.14,2.35,.04,'#fff3d6',GLOW if mood!='dim' else 0),x,.35,-d/2+.03);[s.add(box(.035,2.35,.04,wd),x+q*.28,.35,-d/2+.07) for q in(-1,0,1)];[s.add(box(w/6-.14,.035,.04,wd),x,.35+k*.58,-d/2+.07) for k in range(5)]
    for i in range(7):s.add(box(.14,h,.14,wd),(i-3)*w/6,0,-d/2+.08)
    s.add(box(w,.2,.2,wd),0,2.8,-d/2+.1);s.add(box(w,.22,.22,wd),0,h-.2,-d/2+.1)
    for sx in(-1,1):
        for i in range(3):s.add(box(.12,.12,1.6,wd),sx*(w/2-.1),1.0+i*.4,-1.4);s.add(KAT.at(T(sx*(w/2-.22),1.13+i*.4,-.9)@RX(-math.pi/2)))
    s.sr=6;return s
def bridge(mood='night',seed=6,w=3.6,l=22):
    """red arched bridge over a river, seen along its length (z)"""
    s=World(mood,seed);r=s.rng;s.add(plane(400,400,'#2a4668' if mood=='night' else '#4a86b0',METAL,-1.7));c='#c23a2a';n=26
    for i in range(n):
        z=-l/2+l*(i+.5)/n;y=arch(z,l);s.add(box(w,.14,l/n+.02,('#8a5c3a','#7a5034')[i%2]),0,y-.14,z)
        if i%3==0:
            for sx in(-1,1):s.add(box(.17,1.15,.17,c,GLOSS,.02),sx*w/2,y-.1,z);s.add(sphere(.13,'#d8a848',METAL,8),sx*w/2,y+1.1,z);s.add(cyl(.16,3,shade(c,.6),0,8),sx*w/2*.8,y-3.1,z)
        for sx in(-1,1):s.add(box(.12,.12,l/n+.05,c,GLOSS),sx*w/2,y+.82,z);s.add(box(.08,.08,l/n+.05,c,GLOSS),sx*w/2,y+.45,z)
    for sx in(-1,1):
        s.add(box(60,1.6,30,'#48693f' if mood!='night' else '#33503a',0,.1),0,-1.72,sx*(l/2+15));
    for i in range(12):a=(i-5.5)*2.1;s.add(cherry(r,r.uniform(4,5.4)),a+r.uniform(-.4,.4)+(1.6 if abs(a)<2 else 0)*(1 if a>0 else -1),-.12,-l/2-2.5-r.uniform(0,3.5))
    for i in range(5):s.add(jhouse(lit=True),(i-2)*7.4,-.12,-l/2-11)
    s.add(pagoda(),7.5,-.12,-l/2-20,sc=1.4);hills(s,cols=('#2c4a40','#25403a','#335648') if mood=='night' else ('#5a8a5a','#4f7f56'),h=(12,24));s.sr=11;return s
def arch(z,l=22):return .9*(1-(2*z/l)**2) if abs(z)<l/2 else 0
def shore(mood='day',seed=7):
    s=World(mood,seed);r=s.rng;dk=mood in('night','dusk');s.add(plane(400,400,'#2f8fb8' if not dk else '#2a4a7a',METAL,-.12),0,0,0);s.add(sphere(60,'#f0dcae',ROAD,40,.02),0,-.95,46)
    s.add(plane(60,16,'#f0dcae',ROAD,.0),0,0,6.4)
    for i in range(7):s.add(sphere(r.uniform(.3,.9),'#8a8f98',0,9,.7),r.choice((-1,1))*r.uniform(4,9),-.1,r.uniform(-4,1))
    for sx in(-1,1):
        t=tree(r,4.6,cols=('#2c5a3a','#3a7048','#4a8a56','#5fa468'),trunk='#5a4030');s.add(t.at(RZ(-sx*.25)),sx*4.6,0,1.5)
    hills(s,cols=('#6f9a86','#5f8a7a','#84ab94'),h=(10,22));clouds(s);s.sr=13;return s
def sea_floor(seed=8,palace=True):
    s=World('night',seed);r=s.rng;ground(s,'#c8b98a',mat=ROAD)
    if palace:
        s.add(pagoda(3,5.4,'#e0507a','#2fb8a8'),0,0,-13);[s.add(pagoda(2,3.4,'#e0507a','#2fb8a8'),sx*6.4,0,-13) for sx in(-1,1)];s.add(torii(4.2,4.2,'#ff6f91'),0,0,-6)
    for i in range(46):
        a=r.uniform(-9,9);z=r.uniform(-12,1.5)
        if abs(a)<2.2:continue
        k=r.integers(3);c=('#ff7a8a','#ffb14a','#b77aff','#4fd0b0')[r.integers(4)]
        if k==0:s.add(join([tube((0,0,0),(math.sin(q)*.4,r.uniform(.5,1.1),math.cos(q)*.4),.07,c,0,6,.03) for q in np.arange(6)*1.05]),a,0,z)
        elif k==1:s.add(sphere(r.uniform(.2,.5),c,0,10,.7),a,0,z)
        else:s.add(join([box(.12,r.uniform(1.0,2.6),.03,('#2f9a6a','#3fb57a')[q%2],LEAF).at(T(q*.14,0,0)@RZ(r.uniform(-.16,.16))) for q in range(4)]),a,0,z)
    hills(s,cols=('#2a5a8a','#265080','#2f6696'),h=(10,20));s.sr=13;return s
UW=dict(fog=('#1c6a9a',7,46),hor='#2a8ab8',zen='#0d3a6a',sunc=('#9fe8ff',1.0),sky=('#7ac8f0',.55),expo=1.08)
def bubbles(F,n=40,seed=2):
    r=random.Random(seed)
    for i in range(n):x,z=r.uniform(-4,4),r.uniform(-7,2.5);y=(r.random()*7+F.t*r.uniform(.5,1.2))%7;F.spr_(x+.1*math.sin(F.t*2+i),y,z,r.uniform(.02,.06),'#d8f6ff',.6,1)
    for i in range(6):F.glow(-3+i*1.3+.3*math.sin(F.t*.5+i),6,-3-i%3,1.6,'#9fe8ff',.10,1)
def fish(F,n=14,seed=4,cols=('#ff9a4a','#ffd23f','#ff6f91','#7ae0ff')):
    r=random.Random(seed)
    for i in range(n):
        v=r.uniform(.5,1.2)*r.choice((-1,1));x=((r.uniform(-6,6)+F.t*v+7)%14)-7;y=r.uniform(1.0,4.8);z=r.uniform(-6,-1.5);k=(cols[i%4],)
        if k not in _FI:_FI[k]=join([sphere(.16,cols[i%4],GLOSS,10,.7).at(S(1.5,1,.6)),cone(.13,.2,shade(cols[i%4],.8),GLOSS,4).at(T(-.36,0,0)@RZ(-math.pi/2)@S(1,1,.35))])
        F.add(_FI[k],T(x,y+.08*math.sin(F.t*3+i),z)@RY((0 if v>0 else math.pi)+.15*math.sin(F.t*9+i)))
_FI={}
def petals(F,n=60,c=('#ffc4d8','#ff9fc0','#ffe0ea'),wind=.7,seed=3,size=.05,box_=7,fall=.7):
    r=random.Random(seed);d=np.array(F.tgt)-np.array(F.eye);d/=np.linalg.norm(d)
    for i in range(n):q=r.uniform(1.8,box_*1.5);w=(r.uniform(-box_,box_)*.6+F.t*wind*r.uniform(.6,1.4)+box_*.6)%(box_*1.2)-box_*.6;x=F.eye[0]+d[0]*q+w;z=F.eye[2]+d[2]*q+r.uniform(-1,1);y=(r.random()*7-F.t*fall*r.uniform(.6,1.3))%7+F.eye[1]+d[1]*q-3.2;F.spr_(x,y,z,size*r.uniform(.6,1.2),r.choice(c),.95,3,ax=r.random()*6+F.t*r.uniform(-3,3),ay=r.uniform(1.2,2))
def embers(F,n=46,c=('#ffb347','#ff7a2a','#ffd97a'),seed=4,box_=6,up=1.2):
    r=random.Random(seed);d=np.array(F.tgt)-np.array(F.eye);d/=np.linalg.norm(d)
    for i in range(n):q=r.uniform(2,box_*1.5);x=F.eye[0]+d[0]*q+r.uniform(-box_,box_)*.5+.3*math.sin(F.t*r.uniform(.6,1.8)+i);z=F.eye[2]+d[2]*q+r.uniform(-1,1);y=(r.random()*6+F.t*up*r.uniform(.6,1.5))%6+F.eye[1]+d[1]*q-3;F.glow(x,y,z,r.uniform(.03,.07),r.choice(c),.9,1.8)
def slash(F,x,y,z,q,r=1.5,a0=2.6,a1=-.7,c='#9fdcff',tilt=0,w=.34,ry=0,core='#ffffff'):
    """a glowing sword arc. q 0..1 draws it, q 1..1.6 fades it"""
    if q<=0 or q>=1.7:return
    h=ease(min(1,q*1.15));tl=ease(clamp((q-.45)/1.1));n=26;V=[];M=T(x,y,z)@RY(ry)@RX(tilt);k=1-clamp((q-.9)/.8)
    P=lambda u,rr:(math.cos(lerp(a0,a1,u))*rr,math.sin(lerp(a0,a1,u))*rr,0)
    for lay,(cc,wd,zz) in enumerate(((c,w*k,0),(core,w*.5*k,.012))):
        for i in range(n):
            u0,u1=lerp(tl,h,i/n),lerp(tl,h,(i+1)/n);f=lambda i_:math.sin(math.pi*(i_/n)**.62)*wd
            if h-tl<.02:break
            p=[P(u0,r-f(i)*.7),P(u0,r+f(i)*.3),P(u1,r+f(i+1)*.3),P(u1,r-f(i+1)*.7)];V.append(Mesh([(*(p[j][:2]),zz,0,0,1,0,0) for j in(0,1,2,0,2,3)],[col(cc,GLOW)]*2))
    if V:F.add(join(V),M,flags=3)
    for i in range(9):
        u=lerp(tl,h,i/8);p=M@np.array([*P(u,r),1.]);F.glow(p[0],p[1],p[2],(.42*k*math.sin(math.pi*(i+.5)/9)+.05)*min(1,w*3),c,.30*k*clamp((h-tl)*1.6),1.3)
    e=M@np.array([*P(h,r),1.]);F.light(e[0],e[1],e[2]+.6,c,5,1.1*k)
def aura(F,x,z,c='#ff4a3a',k=1.,y=0,h=2.3,n=26,w=.62):
    if k<=.01:return
    for i in range(n):p=(F.t*(1.1+.5*(i%3)/3)+i*.381)%1;a=i*2.4;F.glow(x+math.cos(a)*w*(1-.45*p),y+p*h,z+math.sin(a)*w*.5*(1-.45*p)-.1,(.30*(1-p)+.07)*k,c,.42*(1-p)*k,1.5)
    F.light(x,y+1.0,z+1.0,c,6,1.6*k)
def eyeglow(F,x,y,z,c='#ff3a2a',k=1.,sp=.17,r=.12):
    for sx in(-1,1):F.glow(x+sx*sp,y,z,r*k,c,.9*k,1.8);F.glow(x+sx*sp,y,z,r*2.4*k,c,.35*k,1.2)
def impact(F,t,k=1.):
    """white flash, speed lines and a shake at t=0"""
    if 0<=t<.5:F.flash=max(F.flash,.85*k*(1-t/.16) if t<.16 else 0);F.over=[1-t/.5];F.shake=max(F.shake,.8*k*(1-t/.5))
def key(F,x=1.6,y=2.6,z=3.4,c='#ffe8d0',k=1.5,r=8):F.light(x,y,z,c,r,k)
def blue(F,k=1.):F.light(-1.8,2.8,3.0,'#a8c4ff',8,1.5*k);F.light(1.8,2.6,-1.4,'#7fa4ff',6,1.3*k)
def at0(F,w,n=1,d=-9):
    try:return F.at(w,n)
    except KeyError:return d
ONI=dict(skin='#c8402e',top='#8a2418',pants='#d8a030',shoes='#a83020',wig='wild',hair='#1f1418',hair2='#38222a',eyes='#ffd23f',horns=2,belt='#2a1a14')
CLUB=join([cyl(.05,.45,'#5a3d2a',0,8),lathe([(.09,.4),(.19,1.2),(.17,1.35)],9,'#3a3f4c',METAL)]+[cone(.045,.10,'#c9ced8',METAL,6).at(T(0,.55+.2*j,0)@RY(a+.5*j)@T(.13+.02*j,0,0)@RZ(-math.pi/2)) for j in range(4) for a in np.arange(5)*TAU/5])

# ---- short cuts for story files ----
HRX=dict(guard=1.55,raise_=2.3,slash=2.2,idle=2.5,walk=2.5,point=1.6,run=2.4,cheer=2.9,draw=2.6,kneel=2.3,hold=1.4)
def sw(F,sp,x,z,pose='guard',k=KAT,**kw):F.who(sp,x,z,pose=pose,hold=k,hrx=kw.pop('hrx',HRX.get(pose if pose!='raise' else 'raise_',2.4)),**kw)
def cam(e,t,f=44,e2=None,t2=None,f2=None):return ((e,t,f),(e2 or e,t2 or t,f2 or f))
def push(x=0,y=1.5,z=0,d0=3.4,d1=2.8,f=42,dx=0,dy=.12,dx2=None):return (((x+dx,y+dy,z+d0),(x,y,z),f),((x+(dx if dx2 is None else dx2),y+dy,z+d1),(x,y,z),f))
def txt(t,size=120,c='#ffe23d',s=12,font='lilita-one'):return Texture(np.array(text_img(t,size,c,font,s,'#14141c',pad=16)))
def label(F,tex,x,y,z,h=.4,q=1,r=0):q=max(q,.001);F.sign(tex,h*tex.w/tex.h*q,h*q,T(x,y-h*q/2,z)@RZ(r))
BELLM=join([sphere(.13,'#ffcf3a',METAL,14),cyl(.137,.03,'#c8902a',METAL,14).move(0,-.02),box(.03,.10,.03,'#2a1a10').move(0,-.12,.115),box(.16,.03,.03,'#2a1a10').move(0,-.07,.11),tube((0,.12,0),(0,.20,0),.03,'#c23b3b',0,6)]);RINGT=txt('ring!',110)
def bell(F,x,y,z,k=1,sc=1.,words=True,ph=0):
    F.add(BELLM,T(x,y+.13*sc,z)@RZ(.38*k*math.sin(F.t*31+ph))@T(0,-.13*sc,0)@S(sc))
    if k>0:
        F.glow(x,y,z+.1,.34*sc,'#ffd23f',.35*k*(.6+.4*math.sin(F.t*31)),1.3)
        if words:
            for i in(0,1):p=(F.t*1.7+i*.5+ph)%1;label(F,RINGT,x+(.34+.2*p)*(1 if i else -1)*sc**.5,y+(.16+.42*p)*sc**.5,z+.12,.17*sc**.5,min(1,p*5)*(1-max(0,p-.8)*5),(-.2 if i else .2))
def poof(F,x,y,z,t,c='#6a3a8a'):F.puff(x,y,z,t,c,14,.5,.8,3,1.);[F.glow(x+math.cos(i*2.4)*t*1.6,y+.6+math.sin(i*1.7)*t*1.2+t,z,.10*(1-t),('#ff7a2a','#ffd97a')[i%2],.9*(1-t),1.6) for i in range(12)] if 0<=t<1 else None
def bigflash(F,w,k=1,n=1):impact(F,at0(F,w,n),k)
KING=dict(ONI,skin='#5a2f7a',top='#1d1626',pants='#2a1f38',shoes='#120e18',cape='#7a1424',eyes='#ff3a3a',hair='#d8d0e0',hair2='#f4f0fa',belt='#d8a848',hornc='#1d1626',hsz=1.5)

def castle(c='#c8ccd8',roof='#3f5fa8',lit=False,k=1.):
    d=shade(c,.86);g='#ffdf9a' if lit else '#3a4a6a';m=GLOW if lit else METAL;ms=[box(7,5,4,c),box(2,.0+2.6,.2,'#4a3428').move(0,0,2.02)]
    ms+=[box(.7,.6,.7,d).move(-3.2+i*1.07,5,1.7) for i in range(7)]
    for x,z,r,h in((-3.6,1.6,1.1,7.4),(3.6,1.6,1.1,7.4),(-1.7,-1,1.2,10),(1.9,-1,1.2,9),(0,-1.4,1.5,13)):ms+=[cyl(r,h,c,0,14).move(x,0,z),cyl(r*1.18,.5,d,0,14).move(x,h-.5,z),cone(r*1.35,r*2.3,roof,0,14).move(x,h,z),cyl(.04,1.1,'#d8a848',METAL,6).move(x,h+r*2.2,z),box(.7,.42,.03,roof if roof!='#1d1626' else '#c23b3b',FLAT).move(x+.38,h+r*2.2+.65,z)]+[box(.34,.75,.1,g,m).move(x,h*q,z+r*.98) for q in(.45,.72)]
    return join(ms).at(Sc(k))
def _wing():
    k=col('#7a1f1a');V=[];P=[(0,0,0),(1.2,1.25,-.1),(3.2,1.0,-.2),(2.9,-.35,-.25),(2.0,-.05,-.2),(1.6,-.75,-.2),(.9,-.25,-.15),(.35,-.85,-.1)]
    for i in range(1,7):
        for q in(P[0],P[i],P[i+1]):V.append((*q,0,.2,1,0,0))
    w=Mesh(V,[k]*6);b=[tube(P[0],P[1],.10,'#3a1216',0,7,.07),tube(P[1],P[2],.07,'#3a1216',0,7,.03),tube(P[1],P[3],.05,'#3a1216',0,6,.02),tube(P[1],P[5],.05,'#3a1216',0,6,.02)];return w,join(b)
WINGM,WINGB=_wing()
DHEAD=join([box(.95,.62,1.0,'#a8302a',GLOSS,.14).move(0,0,0),box(.66,.34,.95,'#b83a30',GLOSS,.10).move(0,.06,.80),box(.14,.10,.10,'#2a0c0c').move(-.18,.34,1.22),box(.14,.10,.10,'#2a0c0c').move(.18,.34,1.22)]+[cone(.13,.85,'#e8d8b0',GLOSS,8).at(T(sx*.30,.52,-.30)@RX(-1.0)@RZ(-sx*.25)) for sx in(-1,1)]+[cone(.06,.16,'#fff8e8',GLOSS,5).at(T(sx*.27,.10,.55+.22*j)@RX(math.pi)) for sx in(-1,1) for j in range(4)]+[box(.24,.14,.06,'#ffd23f',GLOW).at(T(sx*.30,.38,.50)@RZ(sx*.35)) for sx in(-1,1)]+[box(.30,.10,.24,'#8a2420',GLOSS,.03).at(T(sx*.30,.52,.42)@RZ(sx*.35)) for sx in(-1,1)])
DJAW=box(.58,.16,1.25,'#8a2420',GLOSS,.05).move(0,-.16,.60)
DBODY=join([sphere(1.0,'#a8302a',GLOSS,16,.85).at(Sc(1,1,1.5)),sphere(.85,'#e0a060',GLOSS,14,.8).at(T(0,-.18,.25)@Sc(.9,1,1.35))]+[cone(.14,.45,'#5a1616',0,5).move(0,.72-.05*abs(i-2),-1.1+i*.5) for i in range(5)]+[join([cyl(.28,.9,'#8a2420',GLOSS,9,.36).move(sx*.75,-1.35,z)]+[cone(.08,.22,'#fff8e8',GLOSS,5).at(T(sx*.75+q*.16,-1.3,z+.25)@RX(math.pi/2)) for q in(-1,0,1)]) for sx in(-1,1) for z in(.6,-.8)])
DSEG=[sphere(r,'#a8302a',GLOSS,11) for r in(.50,.46,.42,.40,.36,.30,.24,.18,.12,.08)]
def dragon(F,x,y,z,sc=1.,ry=0,flap=1.,fire=0,open_=0,hy=0,hx=0,neck=1.6,sp=5.):
    """red dragon facing +z; fire 0..1"""
    f=math.sin(F.t*sp)*flap;m=T(x,y-.12*f*sc,z)@RY(ry)@Sc(sc);F.add(DBODY,m)
    for sx in(-1,1):w=m@T(sx*.7,.45,-.1)@RZ(sx*(.18+.55*f))@Sc(sx,1,1);F.add(WINGM,w,flags=1);F.add(WINGB,w,flags=1)
    for i in range(5):q=i/4;F.add(DSEG[i],m@T(math.sin(F.t*1.5+q)*.12*q+hy*.5*q,.25+neck*q,1.05+.55*q))
    for i in range(7):q=i/6;F.add(DSEG[3+i],m@T(math.sin(F.t*2+q*3)*.6*q,.0-.3*q,-1.4-2.4*q))
    h=m@T(math.sin(F.t*1.5+1)*.12+hy*.5,.05+neck,1.75)@RY(hy)@RX(hx);F.add(DHEAD,h);F.add(DJAW,h@RX(.12+.55*max(open_,fire)))
    if fire>.02:
        for i in range(46):
            p=(F.t*2.1+i/46)%1;q=h@np.array([math.sin(i*2.4)*.75*p,-.02+math.cos(i*1.7)*.5*p,1.2+5.2*p,1.]);F.glow(q[0],q[1],q[2],(.16+.75*p)*sc*fire,('#ffd97a','#ff9a3a','#ff5a1a')[i%3],.5*(1-p)*fire,1.7)
        q=h@np.array([0,0,3.2,1.]);F.light(q[0],q[1],q[2],'#ff8a3a',12*sc,3.2*fire)
def clock_tex(roman=True,bg='#fff6e0',gold='#d8a848'):
    im=Image.new('RGBA',(512,512),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((4,4,508,508),fill=gold);d.ellipse((34,34,478,478),fill=bg);R=('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')
    for i in range(12):a=i*TAU/12;t=text_img(R[i] if roman else str(i or 12),54,'#2a2430','lilita-one',0,pad=2);im.alpha_composite(t,(int(256+math.sin(a)*172-t.width/2),int(256-math.cos(a)*172-t.height/2)))
    return Texture(np.array(im))
CLOCK=clock_tex()
def clockface(F,x,y,z,r,hrs,m=None):
    """hrs = time in hours, e.g. 11.98"""
    M=T(x,y,z) if m is None else m@T(x,y,z);F.sign(CLOCK,2*r,2*r,M@T(0,-r,0),MATTE);F.add(box(.09*r,.52*r,.02,'#2a2430',0),M@T(0,0,.03)@RZ(-hrs*TAU/12));F.add(box(.06*r,.74*r,.02,'#c23b3b',0),M@T(0,0,.05)@RZ(-(hrs%1)*TAU));F.add(cyl(.08*r,.04,'#2a2430',0,10),M@T(0,0,.03)@RX(math.pi/2))
def clocktower(h=9,c='#a88a6a',roof='#3f5fa8'):return join([box(2.6,h,2.6,c),box(3.0,.4,3.0,shade(c,.8)).move(0,h),box(2.7,3.0,2.7,shade(c,1.08)).move(0,h+.4),box(3.1,.3,3.1,shade(c,.8)).move(0,h+3.4),lathe([(2.3,0),(0,3.4)],4,roof,0,False).at(T(0,h+3.7,0)@RY(math.pi/4))])
BUN=join([sphere(.17,'#e0a050',GLOSS,14,.68),box(.16,.015,.03,'#fff0d0').at(T(0,.105,0)@RY(.6)),box(.16,.015,.03,'#fff0d0').at(T(0,.108,0)@RY(-.8))])
def stall(txt_='BUNS',c1='#e0483c',c2='#fff6e8',w=2.6):
    ms=[box(w,.9,.7,'#a8703f',0,.03),box(w+.16,.09,.86,'#c98f56',0,.02).move(0,.9)]+[box(.10,2.5,.10,'#7a4a2b').move(sx*(w/2-.05),0,z) for sx in(-1,1) for z in(-.3,)]
    n=9
    for i in range(n):ms.append(box(w/n+.05,.05,1.35,c1 if i%2 else c2,0).at(T(-w/2+w*(i+.5)/n,2.44,.12)@RX(.34)))
    for i in range(10):ms.append(BUN.move(-w/2+.28+(i%5)*.52,1.08,-.12+.30*(i//5)))
    return join(ms)
def stall_at(w_,x,z,name='BUNS',ry=0):w_.add(stall(name),x,0,z,ry=ry);return w_
TURTLE=join([sphere(.62,'#3f8a5a',GLOSS,18,.62).move(0,.30),cyl(.66,.10,'#d8c890',0,18).move(0,.18)]+[cyl(.17,.035,'#2c6a44',0,6).at(T(math.cos(a)*.34,.56,math.sin(a)*.34)@RX(.5*math.sin(a))@RZ(-.5*math.cos(a))) for a in np.arange(6)*TAU/6]+[cyl(.19,.03,'#2c6a44',0,6).move(0,.67)])
TFLIP=box(.50,.07,.24,'#7ac07a',GLOSS,.03).move(.25,0,0);THEAD=join([sphere(.24,'#7ac07a',GLOSS,14).move(0,0,0)])
def turtle(F,x,y,z,ry=0,sc=1.,face='smile',swim=0,talk=False,eyes='#3a2a1a',upside=False):
    m=T(x,y,z)@RY(ry)@Sc(sc)
    if upside:m=m@T(0,.75,0)@RZ(math.pi)
    F.add(TURTLE,m);f=math.sin(F.t*(5 if swim else 1.2))*(.5 if swim else .06)
    for sx in(-1,1):F.add(TFLIP,m@T(sx*.5,.18,.32)@RY(0 if sx>0 else math.pi)@RZ((-.25+f)*1)@RY(-.4*sx));F.add(TFLIP,m@T(sx*.42,.16,-.40)@RY(0 if sx>0 else math.pi)@RZ(-.25-f*.6)@Sc(.7))
    h=m@T(0,.42,.80);F.add(THEAD,h);fc=face+('+' if talk and F.speaking() and int(F.t*9)%2 else '');F.add(CARD(.40,.40,MATTE),h@T(0,-.20,.225),tex=face_tex(fc,eyes))
def tbox(F,x,y,z,open_=0,ry=0,sc=1.):
    m=T(x,y,z)@RY(ry)@Sc(sc);F.add(TB,m);F.add(TBL,m@T(0,.26,-.19)@RX(-1.5*open_)@T(0,0,.19))
TB=join([box(.52,.26,.38,'#1c1620',GLOSS,.03),box(.53,.04,.39,'#d8a848',METAL,.01).move(0,.10),box(.08,.27,.40,'#c23b3b',GLOSS,.01)]);TBL=join([box(.55,.10,.41,'#241c2a',GLOSS,.03),box(.08,.115,.42,'#c23b3b',GLOSS,.01),sphere(.07,'#e0483c',GLOSS,8).move(-.06,.13),sphere(.07,'#e0483c',GLOSS,8).move(.06,.13)])
def smoke(F,x,y,z,k=1.,n=34,c='#f4f6fa'):
    for i in range(n):p=(F.t*.55+i*.618)%1;a=i*2.4;F.spr_(x+math.cos(a)*(.15+1.1*p)*k,y+p*2.6*k,z+.3+math.sin(a)*.4*p,(.20+.62*p)*k,c,.55*(1-p)*min(1,p*8),0)
_CN={}
def candle(F,x,y,z,h=.6,r=.09,lit=1.,c='#f6ead0',ph=0,big=False):
    k=(round(h,2),r,c)
    if k not in _CN:_CN[k]=join([cyl(r,h,c,GLOSS,10),cyl(r*1.12,.03,c,GLOSS,10).move(0,h-.03),tube((r*.8,h,0),(r*.95,h*.45,0),r*.22,c,GLOSS,5),cyl(.010,.07,'#2a1a10',0,4).move(0,h)])
    F.add(_CN[k],T(x,y,z));w=.02*math.sin(F.t*9+ph)
    if lit>.02:s=r*1.35*lit*(1+.10*math.sin(F.t*13+ph*3));F.glow(x+w,y+h+.13,z,s*1.05,'#ffd27a',.95,2.);F.glow(x+w*1.3,y+h+.20*lit+.05,z,s*.65,'#fff0b0',.95,2.);F.glow(x,y+h+.14,z,s*4,'#ff9a3a',.20*lit,1.)
POT=lathe([(.14,0),(.26,.16),(.28,.30),(.20,.48),(.15,.54),(.19,.62)],16,'#c07a4a',GLOSS)
def pot(c='#c07a4a',c2='#f0e0c0'):return POT.tone(c)+cyl(.285,.05,c2,GLOSS,16).move(0,.25)
def shards(F,x,y,z,t,c='#c07a4a',n=16,k=1.):
    if t<0 or t>1.3:return
    r=random.Random(int(abs(x*77)+5))
    for i in range(n):a=r.random()*TAU;v=r.uniform(.8,2.2)*k;yy=max(.03,y+.3+r.uniform(1,3)*t-4.9*t*t);F.add(SHARD,T(x+math.cos(a)*v*t,yy,z+math.sin(a)*v*t*.7)@RY(a+t*6)@RX(t*8*r.uniform(-1,1) if yy>.04 else 0)@Sc(r.uniform(.6,1.4)),tint=c)
SHARD=box(.15,.03,.12,'#ffffff',GLOSS,.005)
def _circle():
    im=Image.new('RGBA',(768,768),(0,0,0,0));d=ImageDraw.Draw(im);c=(255,240,190,255)
    for r,w in((372,12),(330,5),(210,8),(120,5)):d.ellipse((384-r,384-r,384+r,384+r),outline=c,width=w)
    for k in(0,1):p=[(384+math.cos(a+k*TAU/6)*330,384+math.sin(a+k*TAU/6)*330) for a in np.arange(3)*TAU/3];d.line(p+[p[0],p[1]],fill=c,width=8)
    for i in range(24):a=i*TAU/24;x,y=384+math.cos(a)*351,384+math.sin(a)*351;d.ellipse((x-7,y-7,x+7,y+7),fill=c)
    return Texture(np.array(im))
CIRC=_circle()
def circle(F,x,z,r=1.3,q=1.,c='#8ad0ff',y=.05):
    if q<=.01:return
    F.add(CARD(1,1,GLOW),T(x,y,z)@RX(-math.pi/2)@RZ(F.t*.8)@Sc(2*r*q)@T(0,-.5,0),tex=CIRC,tint=c,flags=5);F.light(x,.8,z+.4,c,6,1.8*q)
    for i in range(22):p=(F.t*.9+i*.618)%1;a=i*2.4;F.glow(x+math.cos(a)*r*.9*q,y+p*2.6,z+math.sin(a)*r*.9*q,.10*(1-p)+.02,c,.8*(1-p)*q,1.8)
def beam(F,x,z,k=1.,c='#bfe6ff',r=.8,h=9):
    for i in range(26):F.glow(x,i*h/26,z,r*1.2,c,.28*k,1.5)
    F.light(x,2,z+1.4,c,9,2.6*k)
CATB=join([sphere(.24,'#17161f',GLOSS,14,.95).at(Sc(1,1,1.35)).move(0,.36),sphere(.21,'#17161f',GLOSS,14,.95).move(0,.62,.30)]+[cone(.085,.18,'#17161f',GLOSS,4).move(sx*.12,.76,.28) for sx in(-1,1)]+[cyl(.055,.26,'#17161f',GLOSS,8).move(sx*.12,0,z) for sx in(-1,1) for z in(-.16,.18)])
def cat(F,x,y,z,ry=0,sc=1.,eyes='#ffd23f',blink=0):
    m=T(x,y,z)@RY(ry)@Sc(sc);F.add(CATB,m);w=math.sin(F.t*2.2)
    for i in range(15):q=i/14;p=m@np.array([.10*w*q*2,.42+.55*q,-.34-.12*math.sin(q*3),1.]);F.add(sphere(.055,'#17161f',GLOSS,7) if 0 else CTAIL,T(*p[:3])@Sc(sc))
    if not blink:
        for sx in(-1,1):p=m@np.array([sx*.085,.645,.485,1.]);F.add(CEYE,m@T(sx*.085,.60,.485),tint=eyes);F.glow(*p[:3],.11*sc,eyes,.55,1.5)
CTAIL=sphere(.055,'#17161f',GLOSS,7);CEYE=box(.055,.085,.03,'#ffffff',GLOW,.01)
def plaza(mood='day',seed=2,lit=None,cas=True,ccol='#c8ccd8',croof='#3f5fa8',clk=True):
    """fantasy town square: cobbles, houses, castle far behind, clock tower on the right"""
    lit='#ffd98a' if lit else None;s=square(mood,seed,lit=lit,r=13)
    if cas:s.add(castle(ccol,croof,lit=bool(lit),k=1.7),-9,0,-34)
    if clk:s.add(clocktower(8),5.6,0,-14)
    return s

HILTS=None
def swordfield(rng,n=70,x0=-6,x1=6,z0=-14,z1=-1,avoid=1.2):
    g=('#23283a','#7a1f2a','#2a4a3a','#4a3a6a','#8a6a3a');ks=[katana(l=1.0,grip=c) for c in g];ms=[]
    for i in range(n):
        x,z=rng.uniform(x0,x1),rng.uniform(z0,z1)
        if abs(x)<avoid and z>-3.4:continue
        ms.append(ks[i%5].at(T(x,.98,z)@RY(rng.uniform(0,6))@RZ(rng.uniform(-.28,.28))@RX(math.pi)))
    return join(ms)
NAG=join([cyl(.035,2.3,'#5a2a1e',GLOSS,8).move(0,-1.0),cyl(.055,.08,'#d8a848',METAL,8).move(0,1.28),box(.02,.42,.11,'#e8eef6',METAL,.004).move(0,1.34),box(.02,.30,.09,'#e8eef6',METAL,.004).at(T(0,1.72,0)@RX(-.22))])
FLUTE=join([cyl(.026,.62,'#6a3a20',GLOSS,8)]+[cyl(.029,.02,'#d8a848',METAL,8).move(0,y) for y in(.05,.3,.56)])
FAN=join([box(.02,.42,.055,('#e0483c','#ffd23f')[i%2],0).at(RZ(-.75+i*.166)) for i in range(10)]+[box(.03,.44,.02,'#2a1a14').at(RZ(a)) for a in(-.8,.8)])
ARW=join([tube((0,0,0),(0,.8,0),.012,'#c8a878',0,5)]+[box(.10,.16,.01,'#f4f4f4').move(0,.62),box(.01,.16,.10,'#f4f4f4').move(0,.62)])
def cave(seed=9,n=230,shelf=True):
    """dark cave with ledges of burning candles"""
    s=World('dim',seed);r=s.rng;ground(s,'#3a3440',mat=ROAD)
    for i in range(26):a=lerp(-3.05,-.09,i/25);d=r.uniform(7.5,9.5);s.add(cone(r.uniform(1.2,2.2),r.uniform(4,9),('#3a3446','#443c50','#332d3e')[i%3],0,7),math.cos(a)*d,-.2,math.sin(a)*d);s.add(cone(r.uniform(.4,.9),r.uniform(2,4),'#332d3e',0,6).at(T(math.cos(a)*d*.8,7.6,math.sin(a)*d*.8)@RX(math.pi)))
    for j in range(5):s.add(box(13-j,.55*(j+1),1.0,('#4a4256','#423a4e')[j%2],0,.08),0,0,-3.4-j*.95)
    fl=lathe([(.0,0),(.045,.05),(.03,.11),(0,.19)],7,'#ffc45a',GLOW)
    for i in range(n):
        j=int(r.integers(0,5));x=r.uniform(-5.4,5.4);h=r.uniform(.14,.62);c=('#f6ead0','#f0dcc0','#fff4e0','#e8c8b0')[i%4];z=-3.4-j*.95+r.uniform(-.34,.34);s.add(join([cyl(r.uniform(.05,.085),h,c,GLOSS,8),fl.move(0,h+.02)]),x,.55*(j+1),z)
    s.sr=9;return s
def cavelight(F,k=1.):
    f=1+.06*math.sin(F.t*7)+.05*math.sin(F.t*11.3);[F.light(x,2.2,-2.6,'#ffb45a',9,1.5*k*f) for x in(-3,0,3)];F.light(.6,2.4,3.0,'#ffc88a',8,1.3*k*f)
    r=random.Random(3);[F.glow(r.uniform(-5,5),r.uniform(.9,3.6),-3.0-r.uniform(0,4),.5,'#ff9a3a',.10*k,1.) for _ in range(26)]
def lines(F,k=.5):F.over=[k]
def flashy(F,t,c=.8):F.flash=max(F.flash,c*(1-t/.25)) if 0<=t<.25 else F.flash
