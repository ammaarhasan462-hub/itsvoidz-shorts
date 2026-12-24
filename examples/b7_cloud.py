from sets import *; from make import Story
S=Story('b7_cloud','In this town, it only rains on one house','block',music='wonder',speed=1.04,desc='Everyone felt sorry for Mrs Plum. Until the summer with no rain.',tags=['in this town','story','heartwarming','funny','animation'])
S.proper=('mrs',"plum's",'plum','gus','kevin')
GU=dict(top='#4dc3ff',hat='short',hair='#8a4a2a',pants='#8a6a3a',badge='G');PL=dict(top='#8a5fc7',hat='bun',hair='#b8b8c4',pants='#5a4a7a',specs=1,dress='#8a5fc7');N1=dict(top='#ff8a3c',hat='cap',hatc='#3fae6a',pants='#3a4a6a');N2=dict(top='#ff8fb3',hat='long',hair='#3a2a1a',pants='#6a5a8a')
def st(mood='day',seed=3,dry=False):
    w=World(mood,seed);ground(w,'#d8bc72' if dry else '#63b34a');w.add(road(200,5.2,'#8a8f9c',kerb='#d8cfbd',axis='x') if 0 else plane(200,5,'#8a8f9c',ROAD,.02),0,0,2.6)
    for i,x in enumerate((-10.8,-5.4,0,5.4,10.8)):w.add(house(('#ffd166','#7fd6a4','#c8b0e8','#ff8a7a','#5fb4ff')[i],('#b8443a','#3f5fa8','#5a4a7a','#4d6b57','#8a4a2f')[i],w=4.2),x,0,-6.4)
    w.add(picket(17),-7.6,0,-2.6);w.add(picket(17),7.6,0,-2.6);w.add(grass_field(w.rng,12000,-13,13,-12,-.2,.2,**(dict(cols=('#d8b85a','#c8a448','#e8cc7a')) if dry else {})));hills(w,**(dict(cols=('#d8c078','#ccb068','#e0cc88')) if dry else {}));clouds(w) if not dry else None;w.sr=13;return w
D=st();DRY=st('day',5,True)
def bigc(F,x=0,y=5.6,z=-5.0,s=2.6,face='sad',rain=5.2):cloudman(F,x,y,z,s,face,'#8a94a8',rain=0);local_rain(F,x,y-.5,z+.4,s*1.5,1.6,rain,110,a=.8,k=1.0)
S.shot("In this town, it only ever rains on one house.",D,(((0,2.4,8.4),(0,3.0,-6),52),((0,2.4,6.4),(0,3.1,-6),52)),lambda F:bigc(F),sfx=[(0,'rain',.7),('one','thunder',.6)])
def b2(F):
    k=[F.at('sunny'),F.at('sunny',2),F.at('sunny',3),F.at('not')];bigc(F,5.4*0)
    F.glow(-10.8,6.6,-6,1.6,'#ffe27a',.5)
def cm2(t,u):x=lerp(-10.8,0,ease(clamp(u*1.12)));return ((x,2.3,5.4),(x,2.9,-6),50)
S.shot("Sunny. Sunny. Sunny. Not sunny.",D,cm2,b2,sfx=[('sunny','ding',.5),('sunny','pop',.4),('not','thunder',.8),('not','rain',.6)],hold=.3)
def b3(F):bigc(F,0,4.75,-3.4,1.6,'sad',4.4);F.who(PL,0,-2.4,pose='wave',face='smile');local_rain(F,0,3.6,-2.2,2.6,.8,3.6,40)
S.shot("That's Mrs Plum's. The cloud turned up eleven years ago, and never left.",D,(((-.8,1.8,4.6),(0,2.0,-3),50),((.3,1.8,3.8),(0,2.1,-3),50)),b3,sfx=[(0,'rain',.5),('plum\'s','pop'),('eleven','tick'),('never','heart')])
HATM=join([box(.98,.40,.92,'#ff5d8f',GLOSS,.15).move(0,0),box(1.02,.14,.96,'#ffd23f',GLOSS,.05).move(0,-.05),sphere(.18,'#ffffff',0,10).move(0,.50)])
def b4(F):k=F.at('knitted');q=pop(k,-.1,.2);F.who(N1,-.95,-.5,pose='sad',face='sad',ry=.3);F.who(N2,.95,-.5,pose='hold' if k>0 else 'sad',face='worried',ry=-.3,ph=.4);F.who(PL,0,-1.1,pose='idle',face='happy',noblink=0);F.add(HATM,T(0,2.42-.55*(1-q),-1.1)@Sc(max(q,.01)*.95)) if q>.01 else None;local_rain(F,0,3.6,-.9,2.4,.8,3.6,50)
S.shot("Everyone felt sorry for her. We knitted her a hat.",D,(((0,1.8,6.0),(0,1.5,-.8),45),((0,1.75,5.3),(0,1.55,-.8),45)),b4,sfx=[('sorry','heart',.5),('knitted','pop'),('hat','boing',.4)])
DUCK=join([sphere(.24,'#ffd23f',0,12,.8).move(0,.24),sphere(.16,'#ffd23f',0,12).move(.18,.52),box(.14,.05,.12,'#ff8a3c',0,.02).move(.36,.48),sphere(.028,'#15161a',GLOSS,6).move(.28,.58,.11),sphere(.028,'#15161a',GLOSS,6).move(.28,.58,-.11),cone(.10,.2,'#ffd23f',0,8).at(T(-.20,.26,0)@RZ(.9))]);CASE=join([box(.26,.20,.10,'#8a5a3a',GLOSS,.03),box(.10,.05,.03,'#5a3a26').move(0,.20)])
def duck(F,x,z,ry=0,ph=0,k=1,case=False,y=0):
    b=abs(math.sin(F.t*8+ph));m=T(x,y+.07*b,z)@RY(ry)@Sc(k)@RX(.10*math.sin(F.t*8+ph));F.add(DUCK,m)
    if case:F.add(CASE,m@T(.10,.02,.30))
def b5(F):
    k=F.at('ducks');F.glow(-2.6,7.4,-12,2.6,'#fff0b0',.8)
    if k>-.4:[duck(F,-1.6+(k+.4)*1.25-i*.62,-.5,0,i,.95,True) for i in range(4)]
    F.who(N1,1.0,-1.6,pose='sad',face='worried')
S.shot("Then came the summer with no rain. None. The grass went brown. The ducks left.",DRY,(((-.4,1.7,5.6),(0,1.5,-2),47),((.1,1.5,4.6),(0,1.2,-1),46)),b5,sfx=[(0,'wind',.6),('none','boom',.5),('ducks','boing',.4),('left','groan',.4)],flash=.5)
S.shot("My name's Gus. I went to borrow a cup of water.",DRY,(((.3,1.65,4.0),(0,1.3,-.8),44),((0,1.6,3.5),(0,1.35,-.8),44)),lambda F:F.who(GU,0,-.8,pose='hold',face='worried',talk=True,hold=mug('#ff5d5d').at(T(0,-.05,.12)@RX(-1.2)@Sc(1.15))),sfx=[('gus','pop'),('cup','tick')])
WL=box(7,1.55,.4,'#b8706a',0,.03)
WALLW=st('day',6,True);WALLW.add(join([WL]+[box(.62,.22,.42,shade('#b8706a',.86 if (i+j)%2 else 1.08),0,.02).move(-3.2+i*.68+(.34 if j%2 else 0),.10+j*.26,.01) for j in range(5) for i in range(10)]),0,0,-1.0);WALLW.sr=7
def b7(F):q=ease(seg(F.at('looked'),-.2,.3));F.who(GU,0,-1.75,y=-.45+.85*q,pose='idle',face='neutral' if q<.9 else 'shock',noblink=1);F.glow(0,2.0,-.2,1.8,'#9fffb0',.08*q);F.light(0,2.2,-.2,'#a8ffb0',5,1.2*q)
S.shot("And I looked over her wall.",WALLW,(((0,1.7,3.6),(0,1.5,-1.4),44),((0,1.7,2.8),(0,1.6,-1.4),43)),b7,sfx=[('looked','riser',.5),('wall','sparkle')],hold=.15)
r5=np.random.default_rng(5)
def pumpkin(r,seed=1):return join([sphere(r*.52,('#ff8a2a','#f07a1c')[i%2],0,12,1.5).move(math.cos(a)*r*.52,r*.72,math.sin(a)*r*.52) for i,a in enumerate(np.arange(8)*TAU/8)]+[cyl(.12*r,.4*r,'#4f8a3a',0,8).move(0,r*1.38)])
def sunfl(h=4):return join([tube((0,0,0),(0,h,0),.09,'#4f9a3a')]+[sphere(.30,'#ffd23f',0,8,.35).at(RX(math.pi/2)@T(math.cos(a)*.56,0,math.sin(a)*.56)@RY(-a)@Sc(1.2,1,.7)).move(0,h,.06) for a in np.arange(12)*TAU/12]+[sphere(.42,'#6a3f1c',0,14,.4).at(RX(math.pi/2)).move(0,h,.10)]+[sphere(.4,'#5fae3a',LEAF,8,.3).at(T(s*.38,h*q,0)@RZ(s*.5)) for s,q in((-1,.35),(1,.55))])
J=World('day',8);ground(J,'#4fae3f');J.add(house('#c8b0e8','#5a4a7a',w=4.2),0,0,-9.5);[J.add(tree(r5,r5.uniform(4,6)),x,0,z) for x,z in((-6,-9),(6,-10),(-8,-6),(8,-6.5))];J.add(pumpkin(1.05),-1.5,0,-2.6);J.add(pumpkin(.8),1.7,0,-1.9);J.add(pumpkin(1.2),2.4,0,-5.2);[J.add(sunfl(h),x,0,z) for x,z,h in((-2.6,-4.8,4.2),(-.6,-5.6,4.8),(1.1,-6.0,4.3),(3.6,-3.6,3.9),(-3.6,-3.0,3.6))];J.add(grass_field(J.rng,15000,-8,8,-9,3,.45,('#3f9a33','#5fc04a','#79d85f'),avoid=lambda a,b:a*a+(b-.0)**2<1.3));J.add(cyl(1.05,.05,'#5fc4ff',GLOSS,28),0,0,.0);J.add(lathe([(1.02,0),(1.18,.09),(1.3,0)],28,'#d8cbb0',0,cap=False),0,0,0);hills(J);clouds(J);J.sr=11
def rainj(F):local_rain(F,0,5.6,-3,6.5,4,5.4,130,a=.55)
def b8(F):rainj(F);[duck(F,math.cos(F.t*.7+i*2.1)*.62,math.sin(F.t*.7+i*2.1)*.55,-(F.t*.7+i*2.1)-math.pi/2,i,.9,False,.02) for i in range(3)]
S.shot("It was a jungle. Pumpkins the size of cars. Sunflowers like lampposts. The ducks.",J,(((-1.2,2.4,5.2),(-.4,2.4,-4),52),((.3,1.7,4.4),(0,1.0,-1.4),48)),b8,sfx=[(0,'rain',.4),('jungle','sparkle'),('pumpkins','pop'),('sunflowers','pop'),('ducks','boing',.6)],hold=.15)
def b9(F):rainj(F);F.who(PL,-.42,-1.0,pose='pointup',face='happy',talk=True);cloudman(F,.45,2.75,-1.0,.95,'worried' if F.at('shy')<0 else 'shadow' if 0 else 'worried','#a8b2c4',rain=1.6)
S.shot("She said, you have to talk to it. It's shy.",J,(((0,1.9,4.6),(0,1.75,-1),45),((.05,1.9,4.0),(0,1.8,-1),45)),b9,sfx=[('talk','tick'),('shy','boing',.5)],hold=.15)
GT=World('day',5);ground(GT,'#63b34a');GT.add(box(8,4.4,.3,'#c8b0e8').move(0,0,-1.8));GT.add(join([box(8,.10,.55,'#5a4a7a'),box(8,.34,.08,'#5a4a7a').move(0,0,.26)]),0,3.0,-1.4);GT.add(box(8,.5,1.0,'#b8443a').at(RX(.3)),0,3.3,-1.7);GT.sr=6
LD=join([box(.08,4.2,.08,'#c9a26a').move(sx*.28) for sx in(-1,1)]+[box(.56,.07,.07,'#c9a26a').move(0,.3+i*.42) for i in range(9)])
def b10(F):q=ease(seg(F.at('raised'),-.3,.6));s=lerp(.42,1.05,q);cloudman(F,.42,3.62+.10*q,-.95,s,'sleep' if q<.1 else 'happy','#a8b2c4');F.add(LD,T(-.62,0,-.75)@RX(-.10));F.who(PL,-.62,-.55,y=1.72,pose='hold' if q<.1 else 'cheer',face='shock' if q<.1 else 'happy',ry=.35,noblink=1)
S.shot("She'd found it in her gutter, the size of a sock. She raised it.",GT,(((.5,3.2,3.8),(0,3.15,-1.0),44),((.1,3.3,3.5),(0,3.2,-1.0),46)),b10,sfx=[('gutter','pop'),('sock','boing',.4),('raised','sparkle')],flash=.35)
JAR=join([cyl(.24,.50,'#d8f0ff',METAL,18),cyl(.20,.07,'#8a5a3a',GLOSS,16).move(0,.50)])
def jar(F,x,y,z,k=1,face='smile'):
    F.add(JARB,T(x,y,z)@Sc(k));cloudman(F,x,y+.32*k,z+.02,.30*k,face,'#b8c2d4');F.add(JARL,T(x,y,z)@Sc(k));F.spr_(x-.13*k,y+.38*k,z+.27*k,.05*k,'#ffffff',.7)
JARB=join([cyl(.27,.04,'#bfe0f0',METAL,20),box(.60,.62,.02,'#dff2ff',FLAT,.05).move(0,0,-.24)]);JARL=join([cyl(.24,.08,'#d8463a',GLOSS,20).move(0,.60)]+[tube((sx*.29,.02,0),(sx*.29,.60,0),.016,'#ffffff',GLOSS,6) for sx in(-1,1)]+[lathe([(.285,.0),(.30,.02),(.285,.04),(.27,.02),(.285,0)],20,'#ffffff',GLOSS,cap=False),lathe([(.285,.56),(.30,.58),(.285,.60),(.27,.58),(.285,.56)],20,'#ffffff',GLOSS,cap=False)])
def b11(F):rainj(F);k=F.at('gave');F.who(GU,-.60,-.8,pose='idle' if k<0 else 'hold',face='worried' if k<0 else 'shock',ry=.4);F.who(PL,.60,-.8,pose='idle' if k<0 else 'hold',face='smile',ry=-.4,look=.5*math.sin(F.t*9)*(F.at('shook')>-.1)*(F.at('shook')<.8),noblink=1);jar(F,.0,1.0,.0,max(pop(k),.001)) if k>-.12 else None
S.shot("I said, can we borrow it? She shook her head. And she gave me a jam jar.",J,(((0,1.75,5.2),(0,1.35,-.8),44),((0,1.65,4.4),(0,1.3,-.6),44)),b11,sfx=[('borrow','heart',.5),('shook','tick'),('jar','ding')])
TB_=inside('indoor','#ffe2b0','#a8703f',6,3.6,5,7);TB_.add(table(2.6,.8,1.4,'#c98a50'),0,0,-.6);TB_.sr=5
S.shot("Inside was something tiny. And grey.",TB_,(((.4,1.6,1.9),(0,1.15,-.5),42),((0,1.35,.95),(0,1.12,-.5),40)),lambda F:jar(F,0,.80,-.5,1.0,'sleep' if F.at('grey')<0 else 'smile'),sfx=[('tiny','sparkle',.6),('grey','boing',.5)],hold=.3)
S.shot("I've called him Kevin.",TB_,(((0,1.55,3.6),(0,1.45,-.8),43),((0,1.55,3.0),(0,1.5,-.8),43)),lambda F:(F.who(GU,-.42,-1.6,pose='idle',face='happy',talk=True),cloudman(F,.44,1.95,-1.1,.52,'happy','#b8c2d4')),sfx=[('kevin','ding'),('kevin','pop')],hold=.15)
TO=join([cyl(.42,.04,'#ffffff',GLOSS,22),box(.46,.09,.42,'#c98a3a',0,.04).move(0,.04),box(.38,.03,.34,'#f2d29a',0,.01).move(0,.12)])
def b14(F):F.add(TO,T(.46,.80,-.35)@Sc(1.0));cloudman(F,.46,1.66,-.45,.55,'happy','#a8b2c4',rain=.62);F.who(GU,-.42,-1.75,pose='cheer' if F.at('proud')>-.4 else 'hold',face='happy',talk=True)
S.shot("He rained on my toast this morning. I've never been so proud.",TB_,(((.3,1.8,3.0),(0,1.3,-.6),45),((0,1.85,3.7),(0,1.5,-.8),45)),b14,sfx=[('rained','rain',.6),('toast','splash',.4),('proud','sparkle'),('proud','cheer',.35)],hold=.9)
