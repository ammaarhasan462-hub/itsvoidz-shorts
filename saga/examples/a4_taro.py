from anime import *
S=Story('a4_taro','I was gone for 3 DAYS. 300 years had passed.','block',voice='am_eric',speed=1.06,music=[(0,'tender'),(3,'koto'),(13,'none'),(14,'tender'),(20,'koto')],desc='The real Japanese legend of Urashima Taro. People were writing it down about 1,300 years ago, and isekai anime goes all the way back to it.',tags=['anime','isekai','japanese legend','roblox story','storytime'])
TARO=dict(top='#e8e0cc',pants='#3a5a8a',robe='#4a7ab0',trim='#f4efe4',obi='#c23b3b',wig='short2',hair='#2a2320',hair2='#443a34',eyes='#5a8ac0',shoes='#c8a878')
OLD=dict(TARO,wig='topknot',hair='#e8e8f0',hair2='#ffffff',beard2='#f4f4fa')
OTO=dict(top='#ffffff',pants='#ffffff',robe='#e85a8a',trim='#ffe0a0',obi='#2fb8a8',wig='longb',hair='#2a1f3a',hair2='#4a3a66',eyes='#2fb8a8',mark='blush',hat='crown')
K1=dict(top='#ffb14a',pants='#5a4a7a',robe='#e8963a',obi='#8a3a2a',wig='bob',hair='#3a2418',eyes='#7a4a2a');K2=dict(K1,robe='#6ab06a',top='#6ab06a',obi='#2a4a3a',wig='short2',hair='#2a2a34',eyes='#3f7a5a')
MAN=dict(top='#6a5a4a',pants='#4a4a5a',robe='#7a6a8a',trim='#d8d0c0',obi='#3a3040',wig='topknot',hair='#b8b8c4',eyes='#6a5a4a',beard2='#d8d8e0');MUM=dict(top='#c89a6a',pants='#6a4a3a',robe='#b86a5a',trim='#f0e0c8',obi='#5a3a4a',hat='bun',hair='#4a3a34',eyes='#5a8ac0')
def beach(mood,home=False,new=False,lan=False):
    s=shore(mood,7)
    if home:s.add(jhouse(4.0,3.0,2.2,roof='#6a5a3a',lit=mood!='day'),-2.6,0,9.6,ry=math.pi)
    return s
B=beach('day');BL=beach('sunset');BN=beach('night');SEA=sea_floor()
HM=World('day',11);ground(HM,'#8ab06a');HM.add(jhouse(4.2,3.0,2.3,roof='#7a6a44',lit=False),-.6,0,-3.6);HM.add(tree(HM.rng,4.4),3.0,0,-4.4);hills(HM,cols=('#6f9a86','#5f8a7a','#84ab94'));clouds(HM);HM.add(grass_field(HM.rng,7000,-8,8,-8,5,.2));HM.sr=9
EM=village('day',21,lit=False,cherrys=2,n=5);
def sun(F,k=.8):key(F,k=k)
BASK=join([cyl(.26,.34,'#b8935a',0,12,.32),cyl(.33,.04,'#8a6a3a',0,12).move(0,.33)])
def a1(F):sun(F);F.who(TARO,0,0,face='worried' if F.at('three')<0 else 'shock',look=.6*math.sin(F.t*2.2),pose='idle',noblink=1)
S.shot('I was only gone for three days.',EM,push(0,1.45,0,5.0,3.6,43,.2),a1,sfx=[(0,'wind',.7),('three','heart'),('days','boom',.6)],hold=.4)
ROD=tube((0,0,0),(0,2.4,.0),.022,'#7a5a34',0,6,.008)
def a2(F):sun(F);F.who(TARO,-.2,0,face='smile',pose='guard',hold=ROD,hrx=1.9,talk=0);F.add(BASK,T(.75,0,.4));[F.add(_FI_(c),T(.70+.1*i,.42+.05*math.sin(F.t*9+i),.4)@RZ(1.3+.2*i)@Sc(.8)) for i,c in enumerate(('#ff9a4a','#7ac0e0'))]
def _FI_(c):
    k=(c,)
    if k not in _FI:_FI[k]=join([sphere(.16,c,GLOSS,10,.7).at(Sc(1.5,1,.6)),cone(.13,.2,shade(c,.8),GLOSS,4).at(T(-.36,0,0)@RZ(-math.pi/2)@Sc(1,1,.35))])
    return _FI[k]
import anime;_FI=anime._FI
S.shot("My name's Taro. I catch fish.",B,cam((0,1.6,5.4),(.05,1.25,0),44,(0,1.5,4.6),(.05,1.25,0)),a2,sfx=[('taro','pop'),('fish','splash',.4)],hold=.2)
def a3(F):
    sun(F);k=F.at('stop');turtle(F,0,0,.4,ry=.1,sc=.95,face='sad');[F.who(s,x,.3,sc=.68,face='smug' if k<0 else 'shock',pose='point' if k<0 else 'scared',ry=-x*1.1,hold=ROD if 0 else None) for s,x in((K1,-1.02),(K2,1.02))];F.who(TARO,0,-1.4,face='angry' if k>-.3 else 'neutral',pose='hips' if k>-.3 else 'walk')
S.shot('One morning, some kids were being mean to a turtle. So I made them stop.',B,cam((0,1.9,5.8),(0,1.05,0),44,(0,1.6,4.8),(0,1.05,0)),a3,sfx=[('mean','boing',.4),('stop','thud',.7)],hold=.15)
def a4(F):sun(F);k=F.at('back');turtle(F,.35,0,1.0-3.4*ease(seg(F.t,0,F.dur)),ry=math.pi+.35*(1-F.u),sc=.95,swim=1);F.who(TARO,-.72,.5,face='smile',pose='wave',ry=math.pi-.6)
S.shot('And I put it back in the sea.',B,cam((.3,1.9,5.6),(0,1.0,-.6),44,(.2,1.7,5.0),(0,.95,-.8)),a4,sfx=[('sea','splash',.6)],hold=.25)
def a5(F):sun(F);turtle(F,.35,0,.2,ry=-.35,sc=1.0,face='happy' if F.at('talked')>-.1 and int(F.t*8)%2 else 'smile');F.who(TARO,-.85,-.2,face='neutral' if F.at('talked')<0 else 'shock',ry=.6,pose='idle' if F.at('talked')<0 else 'scared')
S.shot('The next day, it came back. And it talked.',B,cam((0,1.6,5.2),(-.1,1.1,0),43,(0,1.5,4.3),(-.1,1.1,0)),a5,sfx=[('back','splash',.4),('talked','boing',.6)],hold=.3)
S.shot('Get on. She wants to meet you.',B,push(.35,.30,.9,3.3,2.8,42,.05,.45),lambda F:(sun(F),turtle(F,.35,0,.2,ry=-.05,face='smile',talk=True)),voice='bm_fable',speed=1.0,capc=YEL,sfx=[(0,'pop')],hold=.25)
def under(F,k=1.):bubbles(F);F.light(0,4,3,'#a8ecff',10,1.3*k)
def ride(F,x,y,z,ry,face='happy',sp=TARO,roll=0):
    turtle(F,x,y,z,ry=ry,sc=1.35,face='happy',swim=1);F.who(sp,x-.05*math.sin(ry),z,y=y+.62,pose='sit',ry=ry,face=face,sc=.86)
def a6(F):under(F);fish(F,18);u=F.u;ride(F,lerp(-1.3,.5,u),lerp(3.0,1.5,u),lerp(1.0,-1.5,u),.75,'shock' if F.t<.9 else 'happy')
S.shot("Don't ask me how I was breathing. I don't know.",SEA,cam((.4,2.4,6.4),(-.4,2.6,0),46,(.4,2.2,5.6),(.2,2.2,-1),46),a6,env=UW,sfx=[(0,'splash'),('breathing','pop'),('know','pop')],hold=.15)
def a7(F):under(F);fish(F,16);ride(F,.0,.9+.15*math.sin(F.t*2),lerp(2.8,.4,F.u),math.pi,'happy')
S.shot('And at the bottom of the sea, there was a palace.',SEA,cam((0,2.6,7.0),(0,3.0,-6),50,(0,2.4,5.0),(0,3.4,-8),50),a7,env=UW,sfx=[('palace','sparkle'),('bottom','bell',.5)],hold=.45)
def a8(F):under(F);fish(F,10);F.who(OTO,0,-.4,y=.12+.06*math.sin(F.t*2),face='smile' if F.at('long')<0 else 'happy',pose='float',talk=True);F.light(0,2.4,2.2,'#ffd8e8',6,1.2)
S.shot('You saved my friend. Stay as long as you like.',SEA,push(0,1.6,-.4,4.4,3.1,43,.1),a8,env=UW,voice='af_bella',speed=.98,capc=YEL,sfx=[(0,'sparkle',.7)],hold=.25)
def a9(F):
    under(F);n=[F.at('one'),F.at('two'),F.at('three')];i=0 if n[1]<-.15 else 1 if n[2]<-.35 else 2;fish(F,26 if i==0 else 14)
    if i==0:F.who(TARO,-.65,0,face='happy',pose='cheer');F.who(OTO,.65,0,face='happy',pose='cheer',ph=.4)
    elif i==1:F.who(TARO,-.65,0,face='happy',pose='float',ry=.4,roll=.12*math.sin(F.t*12));F.who(OTO,.65,0,face='happy',pose='idle',ry=-.4);turtle(F,0,1.9+.1*math.sin(F.t*4),-1.6,upside=True,face='happy')
    else:F.who(TARO,-.3,.4,face='sad',hx=-.15,noblink=1);F.who(OTO,.85,-1.0,face='worried',ry=-.3)
S.shot('Day one, the fish danced. Day two, I laughed until I cried. Day three, I thought about my mum.',SEA,cam((0,1.7,5.6),(0,1.4,0),44,(0,1.6,4.6),(0,1.4,0)),a9,env=UW,sfx=[('danced','cheer',.4),('laughed','boing',.5),('mum','heart')],hold=.4)
def a10(F):under(F);k=F.at('box');F.who(OTO,.62,-.1,face='sad',ry=-.65,pose='hold');F.who(TARO,-.68,.0,face='worried',ry=.65,pose='idle' if k<0 else 'hold');tbox(F,lerp(.22,-.18,ease(seg(k,-.1,.6))),.92,.42,0,sc=1.05);F.glow(0,1.1,.5,.7,'#ffd97a',.22,1.2);F.light(0,2.4,2.4,'#ffd8e8',6,.9)
S.shot('I told her I had to go home. She went very quiet. And she gave me a box.',SEA,cam((0,1.7,5.6),(0,1.35,0),44,(0,1.5,3.9),(0,1.25,0)),a10,env=UW,sfx=[('quiet','heart'),('box','sparkle')],hold=.2)
S.shot('Whatever happens. Do not open it.',SEA,push(.62,1.55,-.1,2.9,2.4,42,-.2),lambda F:(under(F),F.light(.4,2.2,2.4,'#ffd8e8',6,1.2),F.who(OTO,.62,-.1,face='sad',talk=True,ry=-.1)),env=UW,voice='af_bella',speed=.92,capc=YEL,sfx=[('not','heart'),('open','heart')],hold=.45)
def a12(F):sun(F);turtle(F,1.0,0,-.9,ry=math.pi-.3,sc=.95,swim=1);F.who(TARO,-.35,.4,face='smile',pose='hold');tbox(F,-.35,.92,.95)
S.shot('The turtle took me home. Same beach. Same mountains.',B,cam((0,1.7,5.8),(0,1.25,0),44,(0,1.6,5.0),(-.1,1.25,0)),a12,sfx=[(0,'splash',.6),('home','ding',.4)],hold=.2)
def a13(F):sun(F);F.who(TARO,0,-.1,ry=math.pi if F.at('know')<0 else math.pi+2.6*ease(seg(F.at('know'),0,.6)),pose='hold',face='worried');tbox(F,0,.92,.45 if F.at('know')>.3 else -.62);[F.who(s,x,z,ry=r,pose='walk',face='neutral',ph=i) for i,(s,x,z,r) in enumerate(((K1,-1.0,-2.6-F.t*.3,.2),(MAN,1.15,-3.4+F.t*.3,0),(dict(K2),1.9,-6+F.t*.3,0)))]
S.shot("But my house wasn't there. And I didn't know anybody.",EM,cam((0,2.0,6.6),(0,1.5,-1),45,(0,1.8,5.6),(0,1.45,-1)),a13,sfx=[('there','wind'),('anybody','heart')],hold=.35)
S.shot("I asked an old man. Where does Taro live?",EM,cam((0,1.7,5.4),(0,1.4,0),43,(0,1.6,4.6),(0,1.4,0)),lambda F:(sun(F),F.who(TARO,-.65,0,face='worried+' if F.at('where')>0 and int(F.t*9)%2 else 'worried',ry=.65,pose='hold'),tbox(F,-.40,.92,.42,ry=.6),F.who(MAN,.68,-.1,face='neutral',ry=-.6)),sfx=[('man','step')],hold=.2)
S.shot("Taro? The fisherman? That's just an old story. He sailed away three hundred years ago.",EM,push(.68,1.55,-.1,3.0,2.3,42,-.2),lambda F:(sun(F),F.who(MAN,.68,-.1,face='neutral' if F.at('three')<0 else 'calm',talk=True,ry=-.15)),voice='bm_lewis',speed=1.02,capc=YEL,sfx=[('three','boom'),('hundred','heart'),('years','heart')],hold=.4)
def a16(F):F.light(-1.2,1.4,1.4,'#ffb45a',6,2.2);F.who(TARO,.35,-.1,face='cry',ry=-.4,pose='kneel',noblink=1);F.glow(-.65,1.3,.3,.8,'#ffcf7a',.4,1.3);tbox(F,1.0,0,.4,ry=-.3);blue(F,.4)
BN.add(stone_lantern(),-.65,0,.1);BN.add(join([sphere(.12,'#5a8a4a',LEAF,8).move(x,.05+y,z) for x,y,z in((-.2,.9,.1),(.15,.4,.25),(-.1,.15,.3),(.2,1.0,.05))]),-.65,0,.1)
S.shot('My mum had left a lantern on the beach. So I could find my way back.',BN,cam((.2,1.7,5.4),(-.1,1.1,0),43,(.0,1.4,3.9),(-.15,1.05,0)),a16,sfx=[('mum','heart'),('lantern','bell',.5),(0,'wind',.6)],hold=.6)
S.shot('All I had left was the box.',BL,cam((0,2.2,4.3),(0,1.0,.3),42,(0,2.0,3.5),(0,1.05,.3)),lambda F:(sun(F,.6),F.who(TARO,0,-.3,face='sad',pose='hold',hx=.3),tbox(F,0,.92,.3,sc=1.1),F.glow(0,1.1,.5,.6,'#ffd97a',.2,1.2)),sfx=[('box','heart')],hold=.4)
S.shot("I know what she said. You would have opened it too.",BL,push(0,1.45,-.3,3.6,2.8,42,.2),lambda F:(sun(F,.6),F.who(TARO,0,-.3,face='deadpan' if F.at('you')>0 else 'worried',pose='hold',noblink=1),tbox(F,0,.92,.3,open_=.35*seg(F.at('opened'),0,.4))),sfx=[('opened','creak')],hold=.35)
def a19(F):
    k=F.at('old');q=seg(F.t,.0,.5);sun(F,.6);F.who(TARO if k<-.35 else OLD,0,-.3,face='shock' if k<.6 else 'worried',pose='hold',noblink=1);tbox(F,0,.92,.3,open_=1);smoke(F,0,1.0,.25,1.1*q*(1-.75*seg(k,.0,.8)),38)
S.shot('White smoke. And then my hands got old.',BL,push(0,1.45,-.3,3.9,3.2,43,0),a19,sfx=[(0,'whoosh'),('smoke','wind'),('old','bell',.6)],hold=.8)
def a20(F):F.light(.0,2.4,3.0,'#ffd8a8',8,1.);F.who(OLD,0,.2,face='sad' if F.at('years')<0 else 'smile',pose='sit',y=.0,ry=.1);tbox(F,.85,0,.7,open_=1,ry=-.4);smoke(F,.85,.3,.6,.25,10);[F.glow(.85-.6*p+.1*math.sin(i),.4+2.6*p,.5,.05,'#ffd97a',.8*(1-p),1.6) for i in range(14) for p in((F.t*.35+i/14)%1,)]
S.shot("It wasn't a curse. It was my three hundred years. She had been keeping them safe for me.",BL,cam((.3,1.6,5.0),(.15,1.05,.2),43,(.2,1.4,3.8),(.12,1.05,.2)),a20,sfx=[('curse','heart'),('years','sparkle'),('safe','heart')],hold=.6)
SCR=World('indoor',4);SCR.add(room(7,4,5,'#34466a','#6a4a34'));SCR.sr=6
def _scroll():
    im=Image.new('RGBA',(900,620),(0,0,0,0));d=ImageDraw.Draw(im);d.rectangle((20,40,880,580),fill='#f2e6c8');d.rectangle((20,40,880,64),fill='#b8894a');d.rectangle((20,556,880,580),fill='#b8894a')
    for i in range(6):
        for j in range(9):x=840-i*42;y=100+j*48;d.line((x-9,y,x+9,y+random.Random(i*9+j).randint(-3,6)),fill='#2a2028',width=5);d.line((x,y-9,x+random.Random(i+j*7).randint(-8,8),y+18),fill='#2a2028',width=5)
    d.rectangle((60,390,560,530),fill='#7ab0c8');[d.arc((60+i*60,370+(i%2)*10,140+i*60,420),180,360,fill='#ffffff',width=5) for i in range(8)];d.ellipse((220,330,400,440),fill='#4a8a5a',outline='#2a4a34',width=6);d.ellipse((385,335,440,385),fill='#7ac07a',outline='#2a4a34',width=5);d.rectangle((285,240,335,335),fill='#4a7ab0');d.ellipse((275,185,345,250),fill='#f2c9a0',outline='#2a2028',width=4);d.pieslice((273,180,347,240),180,360,fill='#2a2028');return Texture(np.array(im))
SCT=_scroll()
def a21(F):F.light(0,2.4,2.6,'#ffd8a0',7,1.4);panel(F,SCT,2.35,1.62,0,2.0,-.6,pop(F.t-.15))
S.shot('People in Japan were writing this story down about thirteen hundred years ago.',SCR,cam((.1,1.9,4.9),(0,1.85,-.6),43,(-.1,1.9,4.3),(0,1.85,-.6)),a21,sfx=[(.1,'swish'),('thirteen','gong',.6)],hold=.25)
def a22(F):under(F);fish(F,20);k=F.at('turtle');ride(F,.0,1.0+.12*math.sin(F.t*2),.3,.35,'happy');[eyeglow(F,0,-9,-9,k=0)]
S.shot("A normal guy. Another world. So the next time you watch an isekai, remember. It started with a turtle.",SEA,cam((0,2.3,6.6),(0,1.9,0),46,(.1,1.9,5.0),(.05,1.8,0),44),a22,env=UW,sfx=[('world','sparkle'),('started','ding',.5),('turtle','pop'),('turtle+0.3','splash',.5)],hold=1.2)
