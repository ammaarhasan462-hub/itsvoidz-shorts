from anime import *; from make import Story
S=Story('b69_ninja','Can you find the NINJA? Level 5 is IMPOSSIBLE','block',music='sneaky',speed=1.08,desc='Five levels. A few seconds each. Nobody has ever got the last one.',tags=['puzzle','ninja','find it','funny','animation'])
NJ=dict(top='#2a2d3a',hat='short',beard='#2a2d3a',hatc='#2a2d3a',hair='#2a2d3a',pants='#2a2d3a',sleeve='#2a2d3a',shoes='#22252f',belt='#d8262e',scarf='#d8262e');OLD=dict(top='#8a5a3a',hat='bald',hair='#e8e8ee',beard='#e8e8ee',tash='#e8e8ee',pants='#5a4a3a',trim='#ffd23f',coat='#a87040',belt='#3a2a20')
MASK=box(.83,.36,.06,'#2a2d3a',GLOSS,.03).move(0,-.02,.37)
def nin(F,x,z,y=0,face='neutral',pose='idle',ry=0,sc=1.,mask=True,**k):F.who(NJ,x,z,y=y,face=face,pose=pose,ry=ry,sc=sc,**k)
LVT={}
def level(F,n,q=None):
    if n not in LVT:LVT[n]=sign_tex(f'LEVEL {n}',520,150,('#2a8a4a','#3f7bff','#e08a00','#8a5fc7','#d8262e')[n-1],'#ffffff',radius=40)
    return LVT[n]
NUM={n:sign_tex(str(n),240,240,'#22252f','#ffd23f',radius=120) for n in(1,2,3)}
def hud(F,n,x,y,z,s=1.):
    """level badge, and a 3-2-1 countdown that ends with the shot"""
    panel(F,level(F,n),1.9*s,.55*s,x,y,z,pop(F.t,0,.2));r=F.dur-F.t;k=int(r/.72)+1
    if r<2.16:panel(F,NUM[min(3,k)],.66*s,.66*s,x,y-.68*s,z,1-.25*((-r/.72)%1))
def ringm(F,x,y,z,r,t):
    if t<0:return
    q=eout(t/.25);R=r*(2-q)
    for i in range(44):a=i*TAU/44;F.add(DOT,T(x+math.cos(a)*R,y+math.sin(a)*R,z)@Sc(r/.9))
DOT=sphere(.062,'#ff2a3a',GLOW,8)
V=village('day',3,lanterns=True,trees=G3);V2=village('sunset',5,trees=G3)
PT=[(((.0,2.0,6.8),(0,1.6,-.5),46),((0,1.95,6.1),(0,1.6,-.5),46))]
S.shot("There's a ninja in every shot of this video. Can you find him?",V,PT[0],lambda F:(F.light(.5,3,3,'#fff2dd',9,.6),F.who(OLD,0,-.5,pose='wave' if F.t<1.1 else 'pointup',face='happy' if F.t<1.2 else 'smug',talk=True)),sfx=[(0,'whoosh'),('ninja','sting',.6),('find','pop')],hold=.25)
# level 1: bushes
BU=[bush(np.random.default_rng(i+3),.62) for i in range(5)];LF=join([cone(.10,.32,'#4aa742',LEAF,5).at(T(s*.12,0,0)@RZ(-s*.5)) for s in(-1,1)])
def l1(F,rev=False):
    F.light(.5,3,2.5,'#fff2dd',9,.5)
    for i in range(5):F.add(BU[i],T((i-2)*.92,0,-.4-.25*(i%2))@Sc(1.02))
    x,z=.92,-.95;y=-.42 if not rev else lerp(-.42,.35,back(seg(F.t,.0,.25)));nin(F,x,z,y=y,face='neutral' if not rev else 'shock',pose='idle' if not rev else 'cheer',noblink=0);F.add(LF,T(x,y+2.02,z))
    if rev:ringm(F,x,1.72,-.1,.72,F.t-.1)
L1C=((.0,2.2,6.9),(0,1.55,-.5),46)
def cam(a,k=.3):e,t,f=a;return (a,((e[0],e[1],e[2]-k),t,f))
S.shot("Level one. This is the easy one.",V,cam(L1C),lambda F:(l1(F),hud(F,1,0,3.75,-.5)),sfx=[('level','pop'),('easy+0.9','tick'),('easy+1.6','tick')],hold=1.5)
S.shot("There. Bushes don't wear scarves.",V,cam(((.5,2.1,5.4),(.45,1.4,-.5),45)),lambda F:l1(F,1),sfx=[(0,'ding'),('bushes','boing',.5)],hold=.2)
# level 2: stone statues
GYs=lambda c='#9aa0aa':dict(top=c,hat='bald',hair=c,pants=c,sleeve=c,skin=shade(c,1.08),shoes=c,beard=shade(c,.9));STN=GYs();PED=join([box(.86,.42,.8,'#8a9099',0,.04),box(.96,.10,.9,'#7a8089',0,.02).move(0,.40)])
def l2(F,rev=False):
    F.light(.5,3,2.5,'#fff2dd',9,.5);zz=F.t
    for i in range(4):
        x=(i-1.5)*.9;F.add(PED,T(x,0,-.7)@Sc(.9,1,.9));real=i==2
        if real and rev and F.t>.1:nin(F,x,-.7,y=.5,face='worried',pose='scared' if F.t>.5 else 'idle',sc=.82);F.puff(x,1.3,-.3,F.t-.1,'#b0b6c0',14,.6,.7,spread=.8);continue
        h=0 if not real else .10*math.sin(F.t*2.2);F.who(STN,x,-.7,y=.5,sc=.82,pose='sleep',face='deadpan' if not(real and (1.3<F.t%2.1<1.5)) else 'blink',noblink=1,look=.22*math.sin(F.t*1.5) if real else 0,hz=0,ph=-F.t)
    if rev:ringm(F,.46,1.62,-.1,.62,F.t-.1)
S.shot("Level two. Four very old statues. One of them's breathing.",V,cam(((.0,2.2,7.2),(0,1.6,-.6),46)),lambda F:(l2(F),hud(F,2,0,3.9,-.5)),sfx=[('level','pop'),('breathing+0.9','tick'),('breathing+1.6','tick')],hold=2.1)
S.shot("Third one. Statues don't blink.",V,cam(((.3,2.1,5.6),(.3,1.6,-.6),45)),lambda F:l2(F,1),sfx=[(0,'ding'),('third','pop'),('blink','tick')],hold=.2)
# level 3: on top of the gate
GV=World('day',7);ground(GV,'#5d8a52');GV.add(plane(3.4,60,'#b9a98c',ROAD,.02),0,0,-20);hills(GV,cols=('#6f9a7a','#5f8a6a','#82aa8a'));clouds(GV);GV.add(torii(h=4.0,w=3.3),0,0,-3.2)
for i in range(4):
    for sx in(-1,1):GV.add(tree(GV.rng,GV.rng.uniform(3.2,4.4),cols=G3),sx*(3.6+.5*i),0,-5.5-i*3.5)
GV.add(grass_field(GV.rng,9000,-9,9,-15,4,.24,avoid=lambda a,b:abs(a)<1.9));GV.add(crate(.9),-1.5,0,-2.0);GV.add(crate(.7),-1.45,.9,-2.0,ry=.4);GV.sr=10
BARR=join([lathe([(.36,0),(.46,.45),(.36,.9)],16,'#a06c3e',GLOSS)]+[lathe([(r,y),(r,y+.07)],16,'#3a3f4c',METAL,True,False) for r,y in((.43,.18),(.43,.64))]);GV.add(BARR,1.45,0,-2.1)
CHK=join([sphere(.24,'#ffffff',GLOSS,12,.9).move(0,.30),sphere(.14,'#ffffff',GLOSS,10).move(0,.58,.14),cone(.05,.12,'#ff9a2a',GLOSS,5).at(T(0,.57,.27)@RX(1.57)),box(.04,.10,.12,'#d8262e').move(0,.68,.12)]+[tube((s*.08,0,.02),(s*.08,.16,0),.02,'#ff9a2a') for s in(-1,1)]+[sphere(.022,'#111111',GLOSS,6).move(s*.07,.61,.25) for s in(-1,1)])
def l3(F,rev=False):
    for i in range(3):F.add(CHK,T(-.5+.55*i+.1*math.sin(F.t*1.3+i*2),.05*abs(math.sin(F.t*5+i)),-1.2+.25*(i%2))@RY(math.sin(F.t*1.1+i*2)))
    nin(F,.72,-3.45,y=4.18,sc=.62,pose='sit' if not rev else 'wave',face='neutral' if not rev else 'happy')
    if rev:ringm(F,.72,4.93,-2.6,.62,F.t-.1)
S.shot("Level three. Crates. Barrels. Chickens. Where is he?",GV,cam(((.0,2.4,7.6),(0,2.45,-2.6),47)),lambda F:(l3(F),hud(F,3,0,3.05,-2.2,.95)),sfx=[('level','pop'),('chickens','boing',.4),('he+0.8','tick'),('he+1.5','tick')],hold=2.1)
S.shot("Up there. Nobody ever looks up.",GV,(((0,2.4,7.3),(0,2.45,-2.6),47),((.5,3.2,4.2),(.6,4.1,-3),45)),lambda F:l3(F,1),sfx=[(0,'ding'),('up','slideup',.5),('looks','pop')],hold=.25)
# level 4: a cow
FM=field('day',9,'#63b34a',9,11,24,clear=2.8);FM.add(fence(9,1.6),0,0,-5.2)
COW=join([box(1.75,.95,.85,'#f6f2ea',GLOSS,.16).move(0,.80),box(.52,.55,.12,'#2a2428',GLOSS,.05).move(.32,.98,.38),box(.42,.36,.12,'#2a2428',GLOSS,.05).move(-.38,.90,.38),box(.5,.2,.5,'#2a2428',GLOSS,.05).move(-.1,1.60,-.05),box(.34,.14,.26,'#ffb0b8',GLOSS,.04).move(.38,.70,.0)]);HEAD=join([box(.62,.66,.58,'#f6f2ea',GLOSS,.12),box(.50,.28,.20,'#ffb0b8',GLOSS,.07).move(0,.02,.30),box(.24,.28,.06,'#2a2428',GLOSS,.03).move(.17,.34,.28)]+[sphere(.026,'#8a4a52',GLOSS,6).move(s*.11,.17,.41) for s in(-1,1)]+[box(.26,.14,.08,'#2a2428',GLOSS,.03).move(s*.42,.46) for s in(-1,1)]+[cone(.07,.20,'#e8dcc0',GLOSS,6).move(s*.2,.64) for s in(-1,1)])
EYE=join([sphere(.075,'#ffffff',GLOSS,12)]);PU=sphere(.042,'#15161a',GLOSS,8);HOOF=join([box(.22,.60,.22,'#f6f2ea',GLOSS,.04).move(0,.20),box(.24,.22,.26,'#3a3034',GLOSS,.04)]);NLEG=join([box(.24,.62,.25,'#2a2d3a',GLOSS,.04).move(0,.18),box(.25,.14,.40,'#f4efe4',GLOSS,.04).move(0,.02,.06),box(.27,.04,.44,'#c9a25a',0).move(0,0,.06),box(.26,.05,.06,'#d8262e').move(0,.12,.16)])
def cow(F,rev=False,x=0,z=-.9):
    b=.03*math.sin(F.t*2);m=T(x,0,z)
    for i,(lx,lz) in enumerate(((-.62,.22),(-.30,-.22),(.32,.22),(.66,-.22))):F.add(NLEG if i in(0,1) else HOOF,m@T(lx,0,lz)@RX(0 if i>1 or not rev else .5*math.sin(F.t*14+i*3)))
    F.add(COW,m@T(0,b,0));h=m@T(-1.02,1.12+b,.15)@RY(-.15)@RZ(.06*math.sin(F.t*1.7));F.add(HEAD,h)
    for s in(-1,1):e=h@T(s*.17,.46,.31);F.add(EYE,e);F.add(PU,e@T(.02*math.sin(F.t),0,.05))
def l4(F,rev=False):
    cow(F,rev)
    if rev:ringm(F,-.48,.30,-.3,.62,F.t-.1)
S.shot("Level four. Honestly, it's just a cow.",FM,cam(((.1,2.0,7.6),(-.1,1.35,-.9),46)),lambda F:(l4(F),hud(F,4,-.1,3.6,-.9)),sfx=[('level','pop'),('cow','boing',.5),('cow+0.9','tick'),('cow+1.6','tick')],hold=2.3)
S.shot("Look at the feet. Cows don't wear sandals.",FM,cam(((-.1,1.5,5.2),(-.35,.72,-.8),44)),lambda F:l4(F,1),sfx=[(0,'ding'),('feet','pop'),('sandals','boing',.5)],hold=.25)
# level 5
FE=World('sunset',8);ground(FE,'#a8b85a');hills(FE,cols=('#8aa85a','#7a984e','#9ab868'));clouds(FE);FE.add(grass_field(FE.rng,14000,-12,12,-20,6,.22,cols=('#b8c05a','#a0b04a','#c8cc6a')));FE.sr=9
C5=(((.0,1.95,6.8),(0,1.65,-.5),46),((0,1.9,6.0),(0,1.65,-.5),46))
def o5(F,**k):F.light(.6,2.8,3,'#ffe6cc',9,.9);F.who(OLD,0,-.5,**{**dict(pose='hips',face='smug'),**k})
S.shot("Level five. Nobody has ever got this one. It's an empty field. There's only me.",FE,C5,lambda F:(o5(F,pose='hips' if F.at('only')<-.1 else 'shrug',face='smug',talk=True),hud(F,5,0,3.75,-.5)),sfx=[('level','pop'),('nobody','thud',.5),('empty','wind',.7),('me+0.5','tick'),('me+1.2','tick')],hold=1.6)
S.shot("Give up?",FE,(((0,1.8,3.6),(0,1.45,-.5),43),((0,1.75,2.9),(0,1.45,-.5),42)),lambda F:o5(F,pose='idle',face='smug',talk=True,noblink=1),sfx=[('give','heart'),('up','heart')],hold=.4)
CO=join([box(.60,.24,.12,'#e8e8ee',GLOSS,.05),box(.34,.09,.08,'#e8e8ee',GLOSS,.03).move(0,.24,.02)])
def rev5(F):
    F.light(.6,2.8,3,'#ffe6cc',9,.9);k=F.t;q=seg(k,.12,.9)
    nin(F,0,-.5,face='happy' if k>.15 else 'shock',pose='cheer' if k>.15 else 'idle');F.puff(0,.9,-.1,k,'#ffffff',26,1.1,.9,spread=1.6);F.add(CO,T(1.0*q,1.2+1.6*math.sin(math.pi*min(1,q*1.1))-1.0*q,.2)@RZ(-4*q)) if k>.1 and q<1 else None;F.burst(0,3.0,-.5,k-.1,50,speed=6)
S.shot("It was me. I've been talking to you the whole time.",FE,(((0,1.95,5.6),(0,1.6,-.5),45),((0,1.9,4.8),(0,1.6,-.5),45)),lambda F:rev5(F),flash=.9,sfx=[(0,'boom'),(.1,'whoosh'),('me','cheer',.6),('talking','pop'),('whole','ding',.6)],hold=.3)
S.shot("And the real old man?",FE,(((0,1.8,4.0),(0,1.5,-.5),43),((0,1.75,3.6),(0,1.5,-.5),43)),lambda F:(F.light(.6,2.8,3,'#ffe6cc',9,.9),nin(F,0,-.5,face='worried',pose='think',talk=True)),sfx=[('real','tick'),('man','boing',.5)],hold=.2)
def last(F):
    cow(F);F.who(OLD,-.1,-1.0,y=.62,pose='wave',face='deadpan',noblink=1)
S.shot("Still in the cow.",FM,(((.1,1.9,5.9),(-.25,1.45,-.9),46),((0,1.9,5.4),(-.25,1.45,-.9),46)),last,sfx=[('still','pop'),('cow','thud',.6),('cow+0.15','groan',.9)],hold=1.1)
