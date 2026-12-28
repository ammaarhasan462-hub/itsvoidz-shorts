from anime import *
S=Story('a7_npc',"I'm the FIRST villager every hero meets",'block',voice='am_eric',speed=1.1,music=[(0,'koto'),(12,'epic'),(14,'none'),(17,'epic'),(18,'koto')],desc='I give them a wooden sword. They smash my pots. Every single time. Then the Demon King came.',tags=['anime','isekai','roblox story','funny','storytime'])
KEN=dict(top='#c8a878',pants='#5a4a3a',shoes='#6a4a30',wig='short2',hair='#7a5a34',hair2='#94703f',eyes='#5a8a4a',apron='#7a8a5a',sleeve='#f2c9a0',belt='#5a3d2a')
KA=dict(KING,apron='#e8a0b8',cape=None);KA.pop('cape')
H1=dict(top='#2a2e44',pants='#2a2e44',tie='#c23b3b',wig='messy',hair='#1c1c26',eyes='#3f7bff',sleeve='#2a2e44');H2=dict(top='#ffffff',pants='#3a3f4c',tie='#3a6ab0',wig='short2',hair='#3a2a20',eyes='#6a4a2a',specs=0,sleeve='#ffffff',shoes='#1a1a20');H3=dict(top='#f2c9a0',pants='#ffffff',hat='beanie',hatc='#ffd86a',eyes='#5a7a9a',shoes='#f2c9a0',dress=None);H3.pop('dress');H4=dict(top='#e85a7a',pants='#4a3a6a',wig='pony',hair='#e8b83a',hair2='#ffd86a',eyes='#c04a8a',tie2='#e85a7a',sleeve='#e85a7a')
PC=('#c07a4a','#5a8ab0','#b04a4a','#6a9a5a','#c8a040','#8a6ab0');PM=[pot(c) for c in PC]
def mk(mood,seed=3,lit=None,dark=True):
    s=square(mood,seed,lit='#ffd98a' if lit else None,r=13);s.add(castle('#2a2434','#1d1626',lit=True,k=1.5),-7.5,5.5,-40);s.add(cone(17,9.5,'#3a3446',0,9),-7.5,-3,-40)
    s.add(torii(4.4,3.9,'#a8703f') if 0 else join([box(.4,3.6,.4,'#8a5a3a',0,.04).move(sx*2.4) for sx in(-1,1)]+[box(5.6,.35,.45,'#7a4a2b',0,.04).move(0,3.5)]),0,0,-8);s.sign(sign_tex('START VILLAGE',640,150,'#f4e4c0','#7a4a2b',border='#7a4a2b'),3.4,.8,0,3.95,-7.75);return s
D=mk('day');DS=mk('sunset');R=mk('alarm');DAWN=mk('sunset',5)
def shelfp(F,x=1.15,z=-1.3,skip=(),n=6):
    F.add(PSH,T(x,0,z))
    for i in range(n):
        if i not in skip:F.add(PM[i%6],T(x-.62+.62*(i%3),.50 if i<3 else 1.22,z)@Sc(.86))
PSH=join([box(2.0,.08,.6,'#8a5a3a',0,.02).move(0,.42),box(2.0,.08,.6,'#8a5a3a',0,.02).move(0,1.14)]+[box(.1,1.9,.6,'#7a4a2b',0,.02).move(sx*.98) for sx in(-1,1)])
WSW=join([box(.09,.85,.05,'#c8955a',0,.02).move(0,.18),box(.36,.07,.09,'#a8703f',0,.02).move(0,.14),cyl(.035,.26,'#7a4a2b',0,8).move(0,-.13)])
def d(F,k=.7):key(F,k=k)
def a1(F):d(F);shelfp(F);F.who(KEN,-.35,0,face='happy' if F.at('hero')>0 else 'smile+' if F.speaking() and int(F.t*9)%2 else 'smile',pose='wave')
S.shot('Welcome to the village, hero!',D,cam((-.1,1.7,5.8),(.05,1.45,0),44,(-.1,1.6,4.6),(-.05,1.45,0)),a1,capc=YEL,sfx=[('hero','ding'),(0,'pop')],hold=.2)
S.shot("That's my line. I've said it [11,000|eleven thousand] times.",D,push(-.35,1.52,0,3.0,2.5,42,.15),lambda F:(d(F),shelfp(F),F.who(KEN,-.35,0,face='deadpan')),sfx=[('11000','tick')] if 0 else [('times','thud',.5)],hold=.3)
def a3(F):
    d(F,.5);n=[F.at('kid'),F.at('worker'),F.at('bath')];i=0 if n[1]<-.45 else 1 if n[2]<-.75 else 2;t0=(0,F.t-F.at('worker')-.45,F.t-F.at('bath')-.75)[i];t=F.t-t0 if i else F.t;circle(F,.15,-.6,1.2,min(1,t*4),('#8ad0ff','#ffd86a','#ff9ad0')[i]);beam(F,.15,-.6,max(0,1-t*2.4),('#bfe6ff','#fff0c0','#ffd0ea')[i]);F.who((H1,H2,H3)[i],.15,-.6,face=('happy','shock','scream')[i],pose=('cheer','scared','scared')[i],y=.7*max(0,1-t*3.2));F.who(KEN,-1.0,.5,ry=2.4,sc=.95,face='deadpan')
    if i==2:F.add(TOWEL,T(.15,.0,-.6));F.add(DUCK,T(.78,.02,-.2)@RY(-.5))
TOWEL=box(.80,.50,.50,'#ffffff',0,.05).move(0,.28);DUCK=join([sphere(.17,'#ffd23f',GLOSS,12,.8).move(0,.13),sphere(.11,'#ffd23f',GLOSS,10).move(0,.32,.09),cone(.05,.1,'#ff8a3a',GLOSS,5).at(T(0,.31,.18)@RX(math.pi/2))])
S.shot('Every hero in this world meets me first. A school kid. An office worker. One guy who was still in the bath.',D,cam((0,1.8,6.0),(-.1,1.4,-.3),44,(.05,1.7,5.3),(-.05,1.4,-.3)),a3,sfx=[('kid-0.3','sparkle'),('worker-0.45','sparkle'),('bath-0.7','sparkle'),('bath','splash',.6)],hold=.35)
def a4(F):d(F);k=F.at('wooden');q=ease(seg(k,-.2,.3));F.who(KEN,-.72,0,face='smile',ry=.7,pose='hold');F.who(H1,.72,0,face='happy',ry=-.7,pose='hold');F.add(WSW,T(lerp(-.32,.30,q),1.05+.2*math.sin(math.pi*q),.42)@RZ(-1.2));shelfp(F,1.3,-2.0)
S.shot('I say my line. I give them a wooden sword.',D,cam((0,1.7,5.4),(0,1.35,0),43,(0,1.6,4.7),(0,1.35,0)),a4,sfx=[('wooden','pop'),('sword','ding',.5)],hold=.15)
def smash(F,ts,x=.85,z=-.6):
    for i,t in enumerate(ts):
        px=x-.6+.6*i
        if t<0:F.add(PM[i],T(px,.0,z))
        else:shards(F,px,.1,z,t,PC[i],14)
def a5(F):d(F);k=F.at('smash');ts=[k-.05,k-.35,k-.65];smash(F,ts,.42,.2);p=(k/.3)%1;sw(F,H1,.0 if k<.2 else .25 if k<.55 else .5,-.5,'slash' if k>-.1 and k<1. else 'cheer' if k>1. else 'raise',WSW,q=min(1,p*1.6),face='happy',ry=.3);F.who(KEN,-1.05,-.2,face='neutral' if k<0 else 'scream',ry=.8,pose='idle' if k<0 else 'scared');F.shake=.3*sum(max(0,1-t*6) for t in ts if t>=0)
S.shot('And then they smash my pots.',D,cam((0,1.6,5.6),(-.05,1.15,0),44,(0,1.5,5.0),(-.05,1.1,0)),a5,sfx=[('smash','glass'),('smash+0.3','glass'),('smash+0.6','glass')],hold=.55)
S.shot("Every. Single. One of them.",D,cam((0,1.6,5.4),(0,1.1,0),44,(0,1.5,4.8),(0,1.1,0)),lambda F:(d(F),(lambda n:[(lambda i,t:(sw(F,(H2,H3,H4)[i],.35,-.45,'slash',WSW,q=seg(t,-.15,.12),face='happy',ry=.2),shards(F,.45,.1,.35,t,PC[i],16) if t>0 else F.add(PM[i],T(.45,0,.35)),i==1 and F.add(TOWEL,T(.35,0,-.45))))(i,n[i]) for i in [0 if n[1]<-.16 else 1 if n[2]<-.16 else 2]])([F.at('every'),F.at('single'),F.at('one')]),F.who(KEN,-.85,-.3,face='deadpan',ry=.5)),sfx=[('every','glass'),('single','glass'),('one','glass')],speed=.92,hold=.4)
S.shot("They're looking for coins. There are no coins. I'm a potter.",D,push(-.2,1.5,0,3.3,2.7,42,.1),lambda F:(d(F),F.who(KEN,-.2,0,face='angry' if F.at('potter')<-.1 else 'cry',pose='hold'),F.add(SHARD,T(-.2,.96,.45)@RX(.6)@Sc(1.6),tint=PC[0])),sfx=[('coins','cash',.5),('potter','boing',.5)],hold=.35)
def a8(F):d(F,.5);k=F.at('castle');F.who(H4,.72,.6,ry=math.pi+.3,sc=.95);F.who(KEN,-.62,.5,ry=math.pi-.1,sc=.95,pose='point' if k>-.4 else 'idle');b=(F.t*1.3)%1;F.glow(-7.5,24,-38,8*(b<.12),'#c8b0ff',.8,1.6)
S.shot('They ask me where the Demon King lives. I point at the big black castle. With the lightning.',D,cam((.2,1.7,6.0),(-.8,3.0,-6),46,(.1,1.6,5.4),(-1.4,3.9,-8),42),a8,sfx=[('point','swish'),('castle','boom',.6),('lightning','thunder',.8)],hold=.25)
def a9(F):d(F,.6);F.who(KEN,-.3,-.2,face='sad' if F.at('nobody')>-.2 else 'neutral',pose='idle',ry=.2);F.who(H4,1.1+F.t*.9,-1.5-F.t*2.2,ry=math.pi-.4,pose='run');[F.add(SHARD,T(x,.03,z)@RY(a),tint=PC[i%4]) for i,(x,z,a) in enumerate(((.2,.6,1),(.6,.3,2),(-.7,.7,.3),(.9,.8,.7),(-.1,.9,2.2)))]
S.shot('And off they go. Nobody ever asks my name.',DS,cam((.1,1.7,5.8),(.1,1.3,0),44,(-.1,1.6,4.4),(-.1,1.35,0)),a9,sfx=[(.2,'step'),(.5,'step'),('nobody','wind',.7),('name','heart')],hold=.4)
def a10(F):t=(F.t*2.1)%1;F.light(0,2.6,3,'#ffe0b8',8,1.2);sw(F,KEN,0,0,'slash' if t<.6 else 'raise',WSW,q=seg(t,.05,.4),face='fierce',ry=.5*(1 if int(F.t*2.1)%2 else -1));slash(F,.0,1.3,.7,t*2.3,1.2,*((2.4,-.6) if int(F.t*2.1)%2 else (.7,3.8)),c='#ffe0a0',w=.24);F.add(BARREL,T(1.25,0,-.8));[F.add(WSW,T(1.08+.14*i,.95,-.8)@RZ(-.2+.13*i)) for i in range(4)]
BARREL=join([lathe([(.36,0),(.44,.4),(.36,.8)],14,'#8a5a3a',0),cyl(.42,.05,'#4a4f5e',METAL,14).move(0,.18),cyl(.42,.05,'#4a4f5e',METAL,14).move(0,.58)])
S.shot("But here's the thing. [11,000|Eleven thousand] wooden swords. And somebody has to test them all.",DAWN,cam((0,1.7,5.2),(.15,1.35,0),43,(0,1.6,4.5),(.1,1.35,0)),a10,sfx=[(.05,'slash',.6),(.53,'slash',.6),(1.0,'slash',.6),(1.48,'slash',.6),(1.95,'slash',.6),(2.43,'slash',.6),(2.9,'slash',.6)],hold=.2)
LV=sign_tex([('VILLAGER','#bfe6ff',.8),('LEVEL 9999','#ffe23d',1.3),('likes: pots','#ffffff',.7)],720,430,'#16305a',border='#7ad0ff')
def a11(F):F.light(0,2.6,3,'#ffe0b8',8,1.2);F.who(KEN,-.45,-.3,face='smile',pose='idle');panel(F,LV,1.35,.81,.45,2.35,.2,pop(F.at('level')+.1),r=.02*math.sin(F.t*2));F.glow(.45,2.35,.1,1.0,'#7ad0ff',.25*seg(F.at('level'),-.1,.2),1.2)
S.shot("Funny how nobody ever checks the villager's level.",DAWN,cam((0,1.75,5.2),(.05,1.65,0),43,(.05,1.75,4.2),(.05,1.75,0)),a11,sfx=[('level','sparkle'),('level+0.2','ding')],hold=.6)
def kg(F,z,x=0,sc=1.95,**k):aura(F,x,z,'#ff3a2a',.9,h=4.2,w=1.1);F.who(KING,x,z,sc=sc,**k)
def a12(F):embers(F,50);z=lerp(-10,-4.6,F.u);kg(F,z,pose='walk',face='evil',sp=5);F.light(0,3,z+4,'#ff6a4a',10,2.2);F.shake=.35*max(0,math.sin(F.t*5))**8
S.shot('Then one day, no hero came. The Demon King did.',R,cam((0,1.0,3.6),(0,2.2,-6),46,(0,1.1,2.4),(0,2.3,-6),46),a12,sfx=[(0,'taiko'),(.62,'taiko'),(1.24,'taiko'),(1.86,'taiko'),('king','roar',.8)],hold=.4)
def a13(F):embers(F,30);k=F.at('picked');q=ease(seg(k,-.3,.4));kg(F,-1.2,x=.62,sc=1.85,pose='idle' if k<-.3 else 'guard',face='evil',hx=.3,ry=-.3);F.who(KEN,-.85,.4,face='worried' if k<0 else 'shock',ry=.8);F.add(PM[1],T(.35,lerp(0,1.55,q),lerp(.4,.1,q))@Sc(1.05)) ;F.light(-.3,3,3,'#ffb0a0',8,2.)
S.shot('He walked right up to me. And he picked up a pot.',R,cam((0,1.8,6.8),(-.05,1.7,0),45,(0,1.7,5.6),(-.05,1.65,0)),a13,sfx=[('up','taiko'),('picked','heart'),('pot','heart')],hold=.5)
S.shot('Put. It. Down.',R,push(-.85,1.5,.4,3.0,2.1,42,.1),lambda F:(embers(F,20),F.light(-.6,2.2,3,'#ffd0c0',7,1.6),F.who(KEN,-.85,.4,face='deadpan',noblink=1),aura(F,-.85,.1,'#ffe23d',.7*F.u)),speed=.8,sfx=[('put','taiko'),('it','taiko'),('down','taiko')],hold=.45)
def a15(F):embers(F,30);t=F.t;y=max(0,1.6-4.9*max(0,t-.35)**2);t2=t-.92;(F.add(PM[1],T(.1,y,.5)@RZ(2.5*max(0,t-.35))@Sc(1.05)) if t2<0 else shards(F,.1,.05,.5,t2,PC[1],22,1.2));kg(F,-1.2,x=.62,sc=1.85,pose='hold' if t<.35 else 'hips',face='evil' if t<.9 else 'happy',hx=.25,ry=-.3);F.who(KEN,-.85,.4,face='deadpan',ry=.8,noblink=1);F.light(-.3,3,3,'#ffb0a0',8,2.)
S.shot('He dropped it.',R,cam((0,1.7,6.8),(0,1.6,0),45,(0,1.5,6.0),(0,1.4,0)),a15,pre=.2,sfx=[(.35,'slide',.4),(.92,'glass'),(.92,'crash',.5)],hold=1.2)
def a16(F):
    t=F.t;q=seg(t,.35,.55);embers(F,40);kg(F,-2.2-7*ein(seg(t,.62,1.4)),x=.3,sc=1.85,y=3.2*math.sin(math.pi*.8*seg(t,.62,1.5)),face='evil' if t<.55 else 'scream',pose='idle' if t<.6 else 'float',ry=-.1);sw(F,KEN,-.55,.8,'raise' if t<.35 else 'slash',WSW,q=q,face='fierce',ry=math.pi-.6);slash(F,0,1.9,.4,(t-.33)*1.7,2.7,2.7,-.6,c='#ffe23d',w=.95);impact(F,t-.55,1.3)
    F.over=F.over or [.5]
    for i in range(16):F.glow(-3.5+.45*i,4.8+1.6*math.sin(i*.4)-.0,-14,1.1*seg(t,.55,.8),'#fff0a0',.5*seg(t,.55,.8),1.6)
S.shot('',R,cam((0,1.6,6.6),(0,1.9,-1),48,(0,1.5,6.0),(0,2.2,-1),48),a16,sfx=[(.1,'unsheathe'),(.36,'slash'),(.55,'boom'),(.55,'crash'),(.6,'thunder')],min=1.9)
CRT=join([lathe([(1.7,.02),(1.35,.42),(1.05,.05)],16,'#6a5a4a',ROAD,False),cyl(1.1,.06,'#2a2420',0,16)])
def a17(F):F.light(0,2.8,3,'#ffd8b8',8,1.5);F.add(CRT,T(.35,0,-1.2));F.who(KING,.35,-1.3,y=-.35,sc=1.35,pose='sit',face='shock' if F.at('what')<.0 else 'shock',hz=.12,cape=0);smoke(F,.35,.6,-1.2,.6,14,'#8a7a70');[F.glow(.35+.75*math.cos(F.t*3+i*1.26),2.75+.05*math.sin(F.t*5+i),-1.1+.35*math.sin(F.t*3+i*1.26),.09,'#ffe23d',.9,2.) for i in range(5)];F.who(KEN,-1.0,.7,ry=math.pi-.7,hold=WSW,hrx=2.5,sc=.95)
S.shot('What... ARE you?',DS,cam((0,1.8,5.6),(.05,1.35,-.5),44,(.1,1.7,4.8),(.1,1.35,-.5)),a17,voice='bm_lewis',speed=.92,capc=YEL,sfx=[(0,'creak',.5),('are','heart')],hold=.35)
S.shot("I'm the tutorial.",DS,push(0,1.5,.3,3.0,2.1,42,.1),lambda F:(F.light(0,2.4,2.6,'#ffe0b8',7,1.4),F.who(KEN,0,.3,face='deadpan' if F.at('tutorial')<.1 else 'smug',noblink=1),aura(F,0,0,'#ffe23d',.8)),speed=.98,sfx=[('tutorial','boom'),('tutorial','gong',.7)],hold=.8)
def a19(F):F.light(0,2.8,3,'#ffd8b8',8,1.3);k=F.at('sorry');F.who(KING,.58,-.6,sc=1.45,face='sad',pose='sad' if -.2<k<.8 else 'hold',ry=-.45);F.add(SHARD,T(.28,1.32,.30)@RX(.6)@Sc(2.2),tint=PC[1]) if not -.2<k<.8 else None;F.who(KEN,-.85,.2,face='neutral' if k<.8 else 'worried',ry=.6)
S.shot('He looked at all the broken pots. He said sorry. Then he asked me something.',DS,cam((0,1.8,5.8),(0,1.5,0),44,(0,1.7,5.0),(0,1.45,0)),a19,sfx=[('broken','glass',.3),('sorry','heart')],hold=.15)
S.shot("What's your name?",DS,push(.58,2.05,-.6,4.0,3.4,42,-.25,-.1),lambda F:(F.light(.2,2.8,2.6,'#ffd8b8',8,1.6),F.who(KING,.58,-.6,sc=1.45,face='smile',talk=True,ry=-.15)),voice='bm_lewis',speed=.96,capc=YEL,sfx=[('name','sparkle',.5)],hold=.35)
S.shot("[11,000|Eleven thousand] heroes. And nobody had ever asked. It's Ken.",DS,push(-.85,1.5,.2,3.0,2.2,42,.1),lambda F:(F.light(-.6,2.4,2.6,'#ffe0b8',7,1.3),F.who(KEN,-.85,.2,face='shock' if F.at('nobody')<0 else 'cry' if F.at('ken')<-.1 else 'smile',ry=.1,noblink=1)),sfx=[('nobody','heart'),('ken','bell',.6)],hold=.5)
def a22(F):d(F);circle(F,-.1,1.9,1.0,.8*min(1,F.t*4));F.who(KEN,-1.0,-.3,face='happy',pose='wave',ry=.25);F.who(KA,.85,-.6,sc=1.3,face='happy',pose='wave',ry=-.15,ph=.3);F.who(H1,-.1,1.9,ry=math.pi,sc=.85,pose='idle')
S.shot('So now there are two of us. Welcome to the village, hero!',D,cam((0,3.2,7.4),(0,1.45,-.3),45,(0,3.0,6.6),(0,1.5,-.3)),a22,sfx=[('two','pop'),('hero','ding'),('hero','cheer',.4)],hold=.25)
def a23(F):d(F);k=F.at('pot');q=seg(k,-.6,-.1);F.who(H1,0,.4,face='happy',pose='hold',ry=0);F.add(PM[0],T(0,lerp(.3,.72,ease(q)),.85));[F.who(sp,x,-.7,sc=s,face='happy' if k<.0 else 'deadpan',ry=-x*.35,noblink=1) for sp,x,s in((KEN,-.92,1),(KA,.95,1.3))]
S.shot('And he picked up a pot.',D,cam((0,1.7,5.6),(0,1.4,0),44,(0,1.6,4.7),(0,1.4,0)),a23,sfx=[('pot','heart'),('pot+0.5','heart')],hold=1.0)
S.shot('Run.',D,cam((.05,1.7,5.4),(.05,1.7,-.7),43,(.05,1.65,4.4),(.05,1.75,-.7)),lambda F:(d(F,.4),F.env.update(expo=.85),[F.who(sp,x,-.7,sc=s,face='fierce' if 0 else 'smug',ry=-x*.2,noblink=1) for sp,x,s in((KEN,-.68,1),(KA,.60,1.3))],aura(F,-.68,-1,'#ffe23d',.9),aura(F,.6,-1,'#ff3a2a',.9)),speed=.8,sfx=[('run','boom'),('run','gong')],hold=1.3)
