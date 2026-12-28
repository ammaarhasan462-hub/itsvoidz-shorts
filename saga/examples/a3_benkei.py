from anime import *
S=Story('a3_benkei','I took 999 swords. Then I met a boy with a flute.','block',voice='am_eric',speed=1.05,music=[(0,'koto'),(4,'epic'),(6,'koto'),(9,'epic'),(13,'tender'),(17,'epic'),(22,'tender')],desc='A real Japanese legend, more than 800 years old. The monk Benkei, the boy Yoshitsune, and one bridge.',tags=['anime','samurai','japanese legend','roblox story','storytime'])
BEN=dict(top='#23222c',pants='#4a3a30',robe='#2c2b38',trim='#e8e4da',obi='#b8903a',hood='#f0ece2',beads='#c23b2a',eyes='#c07a2a',skin='#d9a273',sleeve='#d9a273',hat='bald',hair='#1a1a20')
USH=dict(top='#e8f0fa',pants='#e8e4f0',robe='#7fb4e0',trim='#ffffff',obi='#e8b83a',wig='pony',hair='#1c1c28',hair2='#33334a',eyes='#3a6fd0',tie2='#e8b83a')
YOS=dict(top='#2a3a6a',pants='#2a2a3a',coat='#c23b3b',trim='#e8b83a',belt='#e8b83a',wig='pony',hair='#1c1c28',hair2='#33334a',eyes='#3a6fd0',tie2='#e8b83a',cape='#2a3a6a')
def S1(c,h='#4a4f5e'):return dict(top=c,pants='#2a2a34',shoes='#3a3a44',hat='hard',hatc=h,belt='#1a1a20',eyes='#4a3a2a')
SO=S1('#5a6a4a');SO2=S1('#7a4a3a');LORD=dict(top='#6a3a7a',pants='#3a2a4a',robe='#7a4a9a',trim='#ffd23f',obi='#ffd23f',wig='topknot',hair='#2a2a30',eyes='#6a4a2a');CH=dict(top='#8a2a2a',pants='#3a2a2a',coat='#a83a2a',trim='#ffffff',wig='wild',hair='#8a5a2a',eyes='#5a7a3a')
FL=World('night',5);ground(FL,'#4a5a44');FL.add(swordfield(FL.rng));hills(FL,cols=('#2c3f4a','#263844'),h=(14,30));FL.sr=9
B=bridge('night');BS=bridge('sunset');BD=bridge('storm')
Y=lambda z:arch(z)
def ben(F,x,z,sc=1.32,**k):F.who(BEN,x,z,y=k.pop('y',Y(z)),sc=sc,**k)
def nag(F,x,z,sc=1.32,pose='guard',**k):ben(F,x,z,sc,pose=pose,hold=NAG,hrx=k.pop('hrx',HRX.get(pose,1.5)),**k)
def nl(F,k=1.):blue(F,k);moon(F,-6,18,-64,6)
def a1(F):blue(F,1.1);moon(F,5,20,-70,7);F.who(BEN,0,-1.4,sc=1.32,face='neutral',pose='idle',hold=NAG,hrx=.12)
S.shot('I took [999|nine hundred and ninety nine] swords, from [999|nine hundred and ninety nine] men.',FL,cam((-1.6,.9,4.6),(0,1.7,-1.4),44,(1.0,1.6,3.6),(0,1.8,-1.4)),a1,sfx=[(0,'wind'),(.3,'clang',.7),('men','taiko')],hold=.3)
S.shot('I only needed one more.',FL,push(0,2.1,-1.4,3.4,2.7,42,.2),lambda F:(blue(F,1.1),F.who(BEN,0,-1.4,sc=1.32,face='smug')),sfx=[('one','unsheathe'),('more','taiko')],hold=.4)
def a3(F):nl(F);petals(F,40);nag(F,0,0,pose='idle',hrx=.12,face='neutral');F.who(SO,-1.15,.5,y=Y(.5),sc=.9,face='shock',ry=.8,look=-.3);
S.shot('My name is Benkei. People said I was two metres tall, and part demon.',B,cam((-.2,2.1,6.2),(-.1,2.2,0),44,(0,1.9,5.2),(0,2.3,0)),a3,sfx=[('demon','roar',.4),('tall','boom',.5)],hold=.25)
def a4(F):nl(F);nag(F,0,-2,pose='idle',hrx=.12,face='angry');F.fog=0
S.shot("Every night, I stood on this bridge. You want to cross? Give me your sword.",B,cam((0,2.5,8.4),(0,2.0,-2),46,(0,2.4,5.4),(0,2.3,-2),44),a4,sfx=[('cross','taiko'),('sword','unsheathe')],hold=.3)
def a5(F):
    nl(F);n=[F.at('soldiers'),F.at('lords'),F.at('champions')];i=0 if n[1]<-.2 else 1 if n[2]<-.2 else 2;k=n[i];nag(F,-.55,-.4,pose='slash' if k>.0 else 'raise',q=seg(k,.0,.25),face='fierce',ry=.9);v=(SO,LORD,CH)[i];q=seg(k,.16,.75)
    F.who(v,.95+3.4*q,-.2,y=Y(0)+1.4*math.sin(math.pi*.75*q),rot=-3*q,face='shock',pose='scared' if k>.1 else 'guard',ry=-.8);slash(F,.25,2.0,.5,k*3.2,1.5,2.4,-.6,c='#ffe0a0')
S.shot('Soldiers. Lords. Champions. Nobody ever beat me.',B,cam((0,2.1,6.4),(.1,1.9,0),45,(0,2.0,5.8),(.1,1.9,0)),a5,sfx=[('soldiers','slash'),('soldiers+0.1','thud'),('lords','slash'),('lords+0.1','thud'),('champions','slash'),('champions+0.1','thud'),('beat','taiko')],speed=.95,hold=.25)
def ush(F,x,z,y=None,sc=1.,fl=False,**k):
    F.who(USH,x,z,y=Y(z) if y is None else y,sc=sc,**k)
    if fl:F.add(FLUTE,T(x+math.cos(k.get('ry',0))*(-.10)*sc,(Y(z) if y is None else y)+1.36*sc,z+.46*sc)@RY(k.get('ry',0))@RZ(-math.pi/2+.12)@Sc(sc)) 
S.shot('Then one night, I heard a flute.',B,push(0,2.35,-.5,3.6,3.0,42,.2),lambda F:(nl(F),petals(F,50),ben(F,0,-.5,face='neutral' if F.at('heard')<0 else 'worried',look=.5*ease(seg(F.at('flute'),-.3,.3)))),sfx=[('heard','flute',.9)],hold=.9)
def a7(F):nl(F);petals(F,70);z=lerp(-7,-3.6,F.u);ush(F,0,z,fl=True,pose='scared' if 0 else 'hold',face='calm',ry=0,hx=.05);F.add(HILT,T(-.46,Y(z)+.75,z)@RX(2.0)@T(0,1.0,0)) if 0 else None;F.glow(0,Y(z)+1.2,z-.5,1.6,'#fff4d8',.25,1.)
S.shot('A boy, half my size, with a golden sword. He walked straight at me, and he never stopped playing.',B,cam((0,2.0,2.8),(0,2.0,-5),40,(0,2.1,.6),(0,2.05,-4.2),40),a7,sfx=[(0,'flute',.7),('playing-0.6','flute',.6)],hold=.35)
def a8(F):nl(F);petals(F,40);nag(F,-.62,-.6,pose='idle',hrx=.12,face='angry',ry=.7,hx=.18);ush(F,.85,.2,fl=False,pose='idle',face='smug' if F.at('take')<9 else 'smile',ry=-.8,sc=.92,talk=True)
S.shot('My sword? Come and take it.',B,cam((.3,1.9,6.0),(.05,1.95,0),44,(.35,1.8,4.8),(.15,1.95,0)),a8,voice='am_puck',speed=1.08,capc=YEL,sfx=[('take','sparkle',.5)],hold=.35)
RY_=lambda z:Y(z)+.94
def a9(F):
    nl(F);k=F.at('swung');q=ease(seg(k,.0,.4));nag(F,-.4,-.2,pose='slash' if k>-.02 else 'raise',q=seg(k,0,.24),face='fierce' if k<.7 else 'shock',ry=.8 if k<.7 else 1.2);slash(F,.2,1.9,.6,k*2.8,1.5,2.4,-.6,c='#ffe0a0');ush(F,lerp(.8,1.72,q),lerp(.2,-.9,q),y=lerp(Y(.2),RY_(-.9),q)+1.2*math.sin(math.pi*q),pose='float' if .02<k<.45 else 'hips' if k>.45 else 'idle',face='smile',ry=-.8,sc=.85)
S.shot("I swung. He wasn't there. He was standing on the rail.",B,cam((-.2,2.2,6.8),(.35,2.1,0),46,(.2,2.3,5.8),(.5,2.2,0)),a9,sfx=[('swung','slash'),('there','swish'),('rail','ding',.5)],hold=.3)
def a10(F):
    nl(F);k=F.at('blade');nag(F,-.35,-.5,pose='guard',hrx=2.85,face='shock' if k>-.3 else 'fierce',ry=.5);q=ease(seg(k,-.7,-.15));ush(F,lerp(1.72,.42,q),lerp(-.9,1.2,q),y=lerp(RY_(-.9),2.55,q)+1.1*math.sin(math.pi*q),pose='float' if 0<q<1 else 'hips',face='happy',ry=lerp(-.8,-.5,q),sc=.72)
S.shot('I swung again. He was standing on my blade.',B,cam((-.2,2.6,6.8),(.15,2.35,0),46,(-.1,2.6,5.9),(.1,2.45,0)),a10,sfx=[('swung','slash'),('blade','boing',.6)],hold=.45)
def a11(F):
    nl(F);t=F.t;i=int(t/.42);p=t/.42-i;P_=[(1.72,-.9,RY_(-.9)),(-1.72,.6,RY_(.6)),(1.2,1.0,Y(1)),(-1.0,-1.8,Y(-1.8)),(1.72,.2,RY_(.2)),(-1.72,-.9,RY_(-.9)),(.9,.9,Y(.9)),(1.72,-.9,RY_(-.9)),(-1.2,.8,Y(.8))];a,b=P_[i%9],P_[(i+1)%9];q=ease(min(1,p*1.6));x,z,y=[lerp(a[j],b[j],q) for j in range(3)];ush(F,x,z,y=y+1.3*math.sin(math.pi*q),pose='float' if q<1 else 'hips',face='happy',ry=-x*.5,sc=.82);nag(F,0,-.4,pose='slash' if p<.6 else 'raise',q=seg(p,0,.5),face='fierce' if F.u<.6 else 'worried',ry=.9 if b[0]>0 else -.9);slash(F,0,2.0,.6,p*1.5,1.5,*((2.4,-.6) if b[0]>0 else (.7,3.8)),c='#ffe0a0')
    F.over=[.3]
S.shot('I swung all night. I never touched him once.',B,cam((0,2.4,7.2),(0,2.2,0),46,(0,2.3,6.6),(0,2.2,0)),a11,sfx=[(.05,'slash',.7),(.47,'slash',.7),(.9,'slash',.7),(1.3,'slash',.7),(1.75,'slash',.7),('once','groan',.6)],hold=.35)
def a12(F):
    nl(F);k=F.at('fan');q=seg(k,-.1,.2);nag(F,-.45,-.4,pose='idle',hrx=2.6,face='worried' if k<.2 else 'shock',ry=.5,hx=-.25*max(0,1-abs(k-.3)*3));ush(F,1.1,.3,pose='point',face='smile',ry=-1.0,sc=.88);p=flyto((.75,2.2,.5),(-.25,3.28,.0),q,.3)
    if k<.2:F.add(FAN,T(*p)@RZ(8*q))
    else:r=seg(k,.2,.7);F.add(FAN,T(-.25+.5*r,3.28-2.2*ein(r)+.2*math.sin(math.pi*r),.0+1.0*r)@RZ(8+5*r)@Sc(1));F.burst(-.25,3.28,.4,k-.2,10,('#ffd23f','#ffffff'),2,.5,.05)
S.shot('And then he hit me on the head. With a fan.',B,cam((.2,2.2,5.8),(.1,2.15,0),44,(.0,2.2,4.8),(0,2.25,0)),a12,sfx=[('head','swish'),('fan','crack'),('fan+0.1','boing',.6)],hold=.7)
def a13(F):nl(F,.9);petals(F,40);k=F.at('sat');q=ease(seg(k,-.15,.2));ben(F,0,-.4,y=Y(-.4)-.28*q,pose='sit' if k>0 else 'idle',face='sad',hx=.2*q);F.add(NAG,T(1.05,Y(0)+.05,.3)@RZ(math.pi/2-.1)@RX(0)@Sc(1.2));F.shake=.4*max(0,1-abs(k-.15)*6)
S.shot('For the first time in my life, I sat down. I had lost.',B,cam((0,2.3,6.0),(0,1.8,-.3),44,(0,2.0,4.8),(0,1.7,-.3)),a13,sfx=[('sat','boom'),('lost','heart')],hold=.45)
def a14(F):nl(F);petals(F,60);k=F.at('hand');ben(F,-.6,-.6,y=Y(-.6)-.28,pose='sit',face='sad' if k<0 else 'shock',ry=.6,sc=1.25);ush(F,.85,.2,pose='idle' if k<-.2 else 'point',face='smile',ry=-1.15,sc=.95);F.glow(.2,1.9,.2,.5*seg(k,0,.5),'#fff4d8',.4,1.3)
S.shot('I waited for him to take my swords. He held out his hand instead.',B,cam((.1,2.2,6.0),(.05,1.75,-.2),44,(.1,2.0,4.8),(.1,1.75,-.2)),a14,sfx=[('hand','sparkle',.6)],hold=.45)
def a15(F):F.light(0,3.2,3.6,'#ffe0b0',9,1.4);petals(F,40);sw(F,YOS,-.5,.3,'raise',KATO,y=Y(.3),face='fierce',sc=1.0);nag(F,.62,-.7,pose='idle',hrx=.12,face='angry');[F.who(SO,x,z,y=Y(z),pose='cheer',face='happy',ph=i) for i,(x,z) in enumerate(((-1.2,-2.4),(1.3,-2.8),(0,-3.4),(-.7,-4.6),(.8,-4.9)))]
S.shot("That boy was Yoshitsune. He became one of the greatest generals in Japan. And I followed him for the rest of my life.",BS,cam((0,1.6,6.4),(0,2.0,0),45,(0,1.9,5.2),(.05,2.05,0)),a15,sfx=[('yoshitsune','gong',.8),('generals','cheer',.7),('life','taiko')],hold=.3)
def army(F,n=16,z0=-6.5,walk=False,face='angry',seed=2):
    r=random.Random(seed)
    for i in range(n):x=-1.3+(i%4)*.87+r.uniform(-.1,.1);z=z0-(i//4)*1.15;F.who((SO,SO2)[i%2],x,z,y=Y(z),pose='walk' if walk else 'guard' if i%3 else 'idle',face=face,ph=i*.3,hold=NAG if i%2 else None,hrx=1.4)
def a16(F):F.light(0,3.4,1.5,'#b8c4e0',10,2.);F.rain(200);army(F,16,-2.2+F.t*.5,True)
S.shot('Then his own brother sent an army to kill him.',BD,cam((0,2.8,6.6),(0,1.9,-3),46,(0,2.5,5.6),(0,1.9,-3),46),a16,sfx=[('brother','boom',.7),(.4,'taiko'),(1.0,'taiko'),(1.6,'taiko'),(0,'rain')],hold=.3)
def dl(F):F.light(0,3.2,3.6,'#ffd8a0',9,1.5)
def a17(F):dl(F);nag(F,0,.0,pose='idle',hrx=.12,face='angry');F.who(YOS,.2,-6.5,y=Y(-6.5),face='sad',sc=1.0);F.who(YOS,.95,-1.6,y=Y(-1.6),face='sad',look=-.4,sc=.95) if 0 else None
S.shot('In [1189|eleven eighty nine], there was only a handful of us left. One bridge. And him, behind me.',BS,cam((.9,2.0,6.8),(0,2.0,-.5),44,(-.4,1.9,5.2),(.05,2.1,-.5)),a17,sfx=[('left','wind',.8),('bridge','taiko'),('behind','heart')],hold=.4)
S.shot("So I did what I'm good at. I stood on a bridge.",BS,cam((0,1.5,4.6),(0,2.2,0),44,(0,1.35,3.7),(0,2.35,0)),lambda F:(dl(F),nag(F,0,0,pose='idle' if F.at('stood')<0 else 'guard',hrx=.12 if F.at('stood')<0 else 1.7,face='smug' if F.at('stood')<.2 else 'fierce',cape=0),embers(F,30)),sfx=[('stood','boom'),('stood','clang',.6)],hold=.4)
S.shot('You want to cross?',BS,push(0,2.45,0,3.1,2.5,42,0,-.15),lambda F:(dl(F),embers(F,30),ben(F,0,0,face='fierce',noblink=1)),speed=.92,sfx=[('cross','taiko'),('cross+0.25','taiko')],hold=.5)
def a20(F):
    dl(F);t=F.t;i=int(t/.5);p=t/.5-i;sd=1 if i%2 else -1;nag(F,0,-.2,pose='slash' if p<.6 else 'raise',q=seg(p,0,.45),face='fierce',ry=.8*sd);slash(F,0,2.0,.6,p*1.5,1.6,*((2.4,-.6) if sd>0 else (.7,3.8)),c='#ffcf6a')
    for j in range(3):q=seg(p,.12+.1*j,1);F.who((SO,SO2)[j%2],sd*(.95+3.2*q),-.4-j*.7,y=Y(0)+1.8*math.sin(math.pi*.7*q),rot=-sd*4*q,face='shock',pose='scared',sc=.95)
    F.over=[.35];F.shake=.25*(1-p)
S.shot('Hundreds came. Nobody got past.',BS,cam((0,2.3,7.0),(0,2.1,0),46,(0,2.2,6.2),(0,2.1,0)),a20,sfx=[(.05,'slash'),(.12,'thud'),(.55,'slash'),(.62,'thud'),(1.05,'slash'),(1.12,'thud'),(1.55,'slash'),('past','taiko')],hold=.4)
AR=[(x,z,a,b) for r in(random.Random(4),) for x,z,a,b in[(r.uniform(-1.6,1.6),r.uniform(-3,2.4),r.uniform(-.5,.5),r.uniform(-.2,.6)) for _ in range(34)]]
def arrows(F,k=1.):
    for i,(x,z,a,b) in enumerate(AR):
        if abs(x)<.55 and abs(z)<.6:continue
        q=seg(k,i/40,i/40+.12)
        if q>0:F.add(ARW,T(x-3*(1-q),Y(z)+6*(1-q),z+2*(1-q))@RX(b)@RZ(a))
def a21(F):dl(F);nag(F,0,0,pose='idle',hrx=.12,face='angry',noblink=1);arrows(F,seg(F.at('arrows'),-.6,1.2))
S.shot("So they stopped coming. They stood far away, and they used arrows.",BS,cam((0,2.6,7.4),(0,2.0,0),45,(0,2.3,6.2),(0,2.0,0)),a21,sfx=[('stopped','wind',.7),('arrows-0.3','swish'),('arrows','swish'),('arrows+0.2','thud',.6),('arrows+0.4','thud',.6),('arrows+0.6','swish'),('arrows+0.8','thud',.6)],hold=.9)
def a22(F):F.light(0,3.4,-3.5,'#ffd8a0',8,1.2);army(F,8,-5.4,False,'worried',5);ben(F,-.62,1.0,ry=math.pi,hold=NAG,hrx=.12,pose='idle',hz=0);arrows(F,1)
S.shot("I didn't move. And for a long, long time, nobody dared to come close.",BS,cam((.6,2.5,7.6),(0,2.0,-1),45,(.3,2.4,6.6),(0,2.0,-1)),a22,sfx=[('move','heart'),('long','heart'),('long+0.7','heart'),('dared','wind',.8)],hold=.4)
def a23(F):F.light(-2,3.2,3.0,'#ffcf98',9,1.2);petals(F,70,wind=.4);ben(F,0,0,face='calm',noblink=1,hold=NAG,hrx=.12,ph=0);arrows(F,1);F.glow(0,3.0,-3,5,'#ffd8a0',.28*F.u,1.2)
S.shot("Then one of them understood. I had already gone. I was still standing.",BS,cam((0,2.2,5.4),(0,2.2,0),43,(0,2.35,3.6),(0,2.35,0)),a23,sfx=[('understood','heart'),('gone','gong',.8),('standing','bell',.6)],hold=1.1)
def a24(F):nl(F);petals(F,60);ben(F,-.55,-.4,y=Y(-.4)-.28,pose='sit',face='happy',ry=.35,sc=1.25);ush(F,.75,-.2,y=Y(-.2)-.2,pose='sit',face='calm',ry=-.3,sc=.95);F.add(FLUTE,T(.62,1.98,.25)@RY(-.3)@RZ(-math.pi/2+.12))
S.shot('In eight hundred years of stories, only one person ever made me sit down. A boy, with a flute.',B,cam((0,2.3,6.2),(.05,1.75,-.3),44,(0,2.0,4.9),(.05,1.75,-.3)),a24,sfx=[('sit','thud',.6),('flute','flute')],hold=1.9)
