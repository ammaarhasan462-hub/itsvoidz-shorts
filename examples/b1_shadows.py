from props import *; from make import Story
S=Story('b1_shadows','In this town, your shadow goes to work for you','block',music='wonder',speed=1.0,desc='Nobody here has worked in a hundred years. There is only one rule.',tags=['in this town','story','creepy','plot twist','animation'])
S.proper=('milo',)
M=dict(top='#ff5a4d',hat='spiky',hair='#4a2f20',badge='M',pants='#2c4a86',shoes='#ffffff');SH=dict(skin='#0b0b12',top='#0b0b12',pants='#0b0b12',shoes='#0b0b12',hair='#0b0b12',sleeve='#0b0b12',hat='spiky');MUM=dict(top='#5fb48a',hat='long',hair='#7a3a22',pants='#3a4a6a',shoes='#e8c25a')
LAZY=dict(top='#ffd23f',hat='bald',hair='#8a6a4a',pants='#ff7a3c',tash='#8a6a4a',shoes='#f2c9a0');SHB=dict(SH,hat='top',hatc='#0b0b12')
def case(c='#7a4a2b'):return join([box(.42,.30,.14,c,GLOSS,.03),box(.16,.06,.05,shade(c,.6)).move(0,.30),box(.10,.06,.16,'#ffd23f',METAL).move(0,.17)])
CS_=case();CD=case('#15151d')
def flat(F,sp,x,z,ang=0,sc=1,**k):F.who(sp,0,0,face=k.pop('face','blank'),pre=T(x,.045,z)@RY(ang)@Sc(1,.02,1)@RX(-math.pi/2),sc=sc,noblink=1,**k)
def mk(mood='day',seed=2,lit=None):
    w=World(mood,seed);ground(w);w.add(road(200,6.6,'#8a8f9c' if mood=='day' else '#50545e',kerb='#d8cfbd'),0,0,-70);town(w,n=8,z0=-3,lit=lit);hills(w);clouds(w);w.add(grass_field(w.rng,16000,-13,13,-26,8,.24,avoid=lambda x,z:abs(x)<5.3));[w.add(lamp(lit=bool(lit),side=-sx),sx*4.6,0,-3-i*9) for i in range(4) for sx in(-1,1)];w.sr=15;return w
D=mk();SU=mk('sunset',2);N=mk('night',2,'#ffd98a')
def f1(F):
    k=F.at('shadow')
    for i,(x,z) in enumerate(((-1.5,-1),(1.4,-3.4),(-1.2,-6.6),(1.6,-9.8),(-.6,-13))):F.who(SHB if i%2 else SH,x,z+F.t*1.1,pose='walk',face='shadow',hold=CD,noblink=1,ph=i*.3)
S.shot("In this town, your shadow goes to work for you.",D,(((0,4.4,9.5),(0,1.2,-4),48),((0,2.0,7.2),(0,1.25,-2.5),46)),f1,sfx=[(0,'whoosh'),('shadow','boom',.7),(.4,'step'),(.8,'step'),(1.2,'step'),(1.6,'step')],hold=.25)
def f2(F):
    k=F.at('peels');F.who(M,-.7,0,pose='cheer' if F.at('leaves')>0 else 'idle',face='happy');q=ease(seg(k,-.1,.9))
    if q<1:F.who(SH,0,0,face='shadow' if q>.4 else 'blank',pre=T(-.7+1.5*q,.05,0)@RY(.9*(1-q))@RX(-math.pi/2*(1-q))@Sc(1,1,lerp(.03,1,q)),noblink=1)
    else:w=max(0,F.at('leaves'));F.who(SH,.8,.0+w*1.5,pose='walk' if w>0 else 'hold',face='shadowhappy',hold=CS_ if F.at('briefcase')>-.3 else None,noblink=1)
S.shot("Every morning at eight, it peels off your feet, picks up a tiny briefcase, and leaves.",D,(((.2,1.9,6.2),(0,1.15,0),46),((0,1.8,5.4),(0,1.15,0),46)),f2,sfx=[('eight','bell',.6),('peels','slideup',.7),('briefcase','pop'),('leaves','whoosh',.6)],hold=.2)
DC=join([box(1.0,.08,1.7,'#4dc3ff',0,.03).at(T(0,.42,0)@RX(-.0)),box(1.0,.08,1.0,'#ffffff',0,.03).at(T(0,.45,-.75)@RX(-.9))]+[tube((sx*.5,0,-.7),(sx*.5,.5,.7),.04,'#b98650') for sx in(-1,1)]+[tube((sx*.5,.5,-.7),(sx*.5,0,.7),.04,'#b98650') for sx in(-1,1)])
def f3(F):
    F.add(DC,T(0,0,.2));F.who(LAZY,0,-.25,y=.36,pose='sit',face='sleep' if F.at('march')<.2 else 'smug',hx=-.25,pitch=-.25,noblink=1);web=F.at('moved');F.add(box(.5,.32,.4,'#8a5a3a',0,.05),T(1.1,0,.6));F.add(cyl(.07,.34,'#ff9a3c',GLOSS,10),T(1.1,.32,.6))
    for i in range(3):p=(F.t*.45+i/3)%1;F.spr_(.45+p*.7,2.1+p*1.3,0,.10+.05*p,'#ffffff',(1-p)*.8,0)
S.shot("See that guy? He hasn't moved since March.",D,(((1.6,1.7,5.4),(.1,1.05,0),44),((.7,1.6,4.3),(.1,1.05,0),42)),f3,sfx=[(0,'swish'),('march','boing',.5)])
FRM=join([box(1.1,1.4,.08,'#d8a848',METAL,.03),box(.92,1.22,.09,'#fff8e8').move(0,.09)]);FT_=sign_tex([('EMPLOYEE','#d8463a',.8),('OF THE','#22252f',.6),('MONTH','#d8463a',.9)],300,190,'#fff8e8',radius=2)
def f4(F):
    F.who(M,-.75,0,pose='point',face='happy',talk=True,ry=.2);q=back(seg(F.at('employee'),-.3,.05));m=T(.62,.70,-.3)@Sc(max(q,.001))
    F.add(FRM,m@Sc(1.0));F.sign(FT_,.84,.53,m@T(0,.14,.06),MATTE);F.who(SH,0,0,pre=m@T(0,.60,.10)@Sc(.34,.34,.05),face='shadowhappy',noblink=1)
S.shot("My name's Milo. My shadow is employee of the month.",D,(((-.3,1.7,5.4),(0,1.2,0),44),((0,1.7,4.8),(0,1.25,0),44)),f4,sfx=[('milo','pop'),('employee','ding'),('month','sparkle',.6)])
def f5(F):
    for i,(sp,x,z,ps) in enumerate(((MUM,-1.2,-.6,'float'),(LAZY,1.2,-1.4,'float'),(M,0,.8,'float'))):F.who(sp,x,z,y=.35,pose='sleep',face='sleep',pre=T(x,.36,z)@RX(-math.pi/2+.12)@T(-x,-.36,-z),noblink=1);F.add(box(.95,.12,2.1,('#ff8fb3','#7fd6a4','#ffd166')[i],0,.04),T(x,.0,z-1.0))
S.shot("Nobody here has worked in a hundred years. We just lie in the sun.",D,(((1.8,3.6,5.6),(0,.4,-.6),46),((.6,3.3,5.0),(0,.4,-.8),44)),f5,sfx=[('hundred','bell',.5),('sun','sparkle',.4)])
RU=sign_tex([('RULE 1','#d8463a',.8),('BE HOME WHEN','#22252f',.7),('IT GETS BACK','#22252f',.7)],480,330,'#fff3cf',border='#d8463a')
RW=mk('sunset',5);post_sign(RW,RU,1.9,1.3,0,1.2,1.15)
S.shot("There's only one rule. Be home when it gets back.",RW,(((.6,1.9,7.2),(0,1.75,1),42),((0,1.85,5.6),(0,1.75,1),42)),None,sfx=[('one','thud'),('rule','boom',.7)],hold=.3)
def f7(F):
    F.who(M,0,.6,pose='kick',q=.5+.5*math.sin(F.t*7),face='happy');F.add(BALL,T(.25,.5+abs(math.sin(F.t*3.5))*1.1,1.2)@RX(F.t*8)@Sc(1.2));F.stars(60,a=.5)
S.shot("But last night, I stayed out late, playing football.",SU,(((-.8,1.5,6.0),(0,1.3,0),45),((.3,1.5,5.4),(0,1.3,0),45)),f7,mood='dusk',sfx=[('late','bell',.5),(.6,'kick',.6),(1.5,'kick',.6),(2.4,'kick',.6)])
K=World('indoor',4);K.add(room(6.4,3.6,6,'#e9c99a','#9a6a44',skirt='#fff3dc'));K.add(table(2.0,.80,1.0),0,0,-.7);K.add(chair('#c9583a').at(Sc(1.15)),0,0,-1.55);K.add(window(1.2,1.2,'#1c2a5a',mat=GLOW),-1.7,1.35,-2.95);K.add(shelf(K.rng),2.2,0,-2.7);K.add(cyl(.3,.04,'#ffffff',GLOSS,18),0,.80,-.5);K.add(sphere(.17,'#a8562a',GLOSS,10,.6),-.05,.86,-.5);K.add(sphere(.08,'#5fae3a',GLOSS,8),.13,.87,-.45);K.add(join([cyl(.025,.75,'#33333d'),cone(.42,.32,'#ffd98a',GLOW,16).move(0,-.30)]),0,2.85,-.7);K.sr=6;K.lights=[(0,2.3,-.2,1.5,1.1,.65,7)]
SHM=dict(SH,shoes='#ffffff')
def f8(F):F.who(SH,0,-1.45,y=.12,pose='sit',face='shadow',noblink=1)
S.shot("And when I got home, my shadow was sitting in my chair.",K,(((0,1.7,5.6),(0,1.2,-1),46),((0,1.6,3.6),(0,1.2,-1),44)),f8,mood='dim',sfx=[(0,'creak',.7),('shadow','heart'),('chair','sting',.8)],hold=.4)
def f9(F):F.who(SHM,0,-1.45,y=.12,pose='type',face='shadowhappy+' if int(F.t*8)%2 else 'shadowhappy',noblink=1)
S.shot("Eating my dinner. Wearing my shoes.",K,(((.7,1.5,2.4),(0,1.15,-1),44),((-.3,1.4,2.1),(0,1.1,-1),42)),f9,mood='dim',sfx=[('dinner','tick'),('dinner+0.2','tick'),('shoes','thud',.6)],hold=.25)
def f10(F):F.who(SHM,-.7,-1.45,y=.12,pose='sit',face='shadowhappy',noblink=1,ry=.5,look=.5);F.who(MUM,1.05,-1.2,pose='wave' if F.at('how')<0 else 'hips',face='happy',talk=True,ry=-.6)
S.shot("Mum looked right at it and said, how was your day, Milo?",K,(((.3,1.8,4.9),(.18,1.25,-1.2),46),((.25,1.75,4.4),(.18,1.25,-1.2),46)),f10,mood='dim',sfx=[('milo','boom')],hold=.35)
def f11(F):
    k=F.at('nobody');F.who(M,0,1.0,pose='cheer' if F.t<.8 else 'scared',face='scream',talk=False);F.shake=.3 if F.t<.8 else 0;F.light(.6,2.2,3.4,'#ffe0b0',7,2.4)
S.shot("I shouted. Nobody heard me.",K,(((0,1.8,5.0),(0,1.3,.8),42),((0,1.8,4.2),(0,1.35,.8),40)),f11,mood='dim',sfx=[(0,'zap',.5),('nobody','heart'),('heard','heart')],hold=.35)
def f12(F):
    q=ease(seg(F.at('flat'),-.6,.1));sp=dict(M) if q<.5 else SH;m=T(0,.03,.8)@RX(-math.pi/2*q)@Sc(1,1,lerp(1,.03,q));F.who(sp,0,0,pre=m,face='shock' if q<.5 else 'shadow',noblink=1);F.light(.4,2.6,3.2,'#ffe0b0',7,1.8)
S.shot("I looked down. My feet were flat. My hands were flat. I was flat.",K,(((0,3.0,4.6),(0,.6,.6),44),((0,3.7,3.2),(0,.2,-.1),44)),f12,mood='dim',sfx=[('flat','thud'),('flat+1.0','thud'),('flat+1.9','boom')],hold=.45)
def f13(F):
    q=ease(seg(F.at('peeled'),-.2,.7));F.who(SH,0,0,pre=T(0,.05,0)@RX(-math.pi/2*(1-q))@Sc(1,1,lerp(.03,1,q)),pose='hold' if q>=1 else 'idle',face='shadow',hold=CS_ if F.at('briefcase')>-.3 else None,noblink=1);F.who(SHM if 0 else dict(M),-1.5,-1.6,pose='wave',face='creepy',noblink=1)
S.shot("So this morning at eight, I peeled off the floor, and picked up a tiny briefcase.",D,(((.1,2.2,6.0),(-.2,1.0,-.2),46),((-.2,1.7,5.0),(-.3,1.15,-.2),44)),f13,sfx=[('eight','bell',.7),('peeled','slideup',.6),('briefcase','pop')],flash=.4)
def f14(F):
    for i in range(16):x=((i*7)%5-2)*.95;F.who((SH,SHB,dict(SH,hat='bun'),dict(SH,hat='cap',hatc='#0b0b12'))[i%4],x,-1.2-i*.85+F.t*.5,pose='walk',face='shadow',hold=CD,noblink=1,ph=i*.21,sp=7)
S.shot("And on the way to work, I met everybody else.",SU,(((0,1.6,5.6),(0,1.35,-3),46),((0,2.3,5.8),(0,1.1,-4),48)),f14,env=dict(expo=.95),sfx=[('work','step'),('met','step'),('everybody','sting'),('else','step')],hold=.5)
def f15(F):F.who(SH,0,0,pose='pointup' if F.at('last')<0 else 'point',face='shadow',noblink=1,talk=True)
S.shot("So, quick question. When did you last check yours?",SU,(((0,1.6,5.0),(0,1.3,0),42),((0,1.62,2.9),(0,1.5,0),40)),f15,env=dict(expo=.9),sfx=[('quick','heart'),('question','heart'),('last','heart'),('yours','boom')],hold=.9)
