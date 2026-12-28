from anime import *
S=Story('a2_loop','The dragon burns my city EVERY night. This is night 412.','block',voice='am_eric',speed=1.06,music=[(0,'epic'),(1,'koto'),(12,'tender'),(17,'koto'),(19,'none'),(21,'tender')],desc='Every morning I wake up and it is the same day again. Nobody remembers. Except one person.',tags=['anime','roblox story','time loop','animation','storytime'])
REN=dict(top='#2f3a4a',pants='#3a3040',coat='#a83a4a',trim='#e8c878',wig='messy',hair='#5a3424',hair2='#7a4a32',eyes='#3f9a6a',skin='#f4cfa8',sleeve='#f4cfa8')
MIRA=dict(top='#f4efe4',pants='#5a6a9a',robe='#6a9ac8',trim='#ffffff',obi='#ffffff',wig='longa',hair='#c8743a',hair2='#e09a5a',eyes='#3f7bff',mark='blush',skin='#f8d8b8',band2='#ffffff')
MIW=dict(MIRA,hair2='#ffffff')
GU=dict(top='#8a94a8',pants='#4a4f5e',shoes='#3a3f4c',hat='hard',hatc='#a8b2c4',belt='#5a3d2a',eyes='#4a3a2a');KG=dict(top='#8a2f4a',pants='#4a2a3a',robe='#a83a5a',trim='#ffffff',obi='#ffd23f',hat='crown',hair='#c8c8d0',beard2='#e8e8f0',eyes='#4a5a8a')
P1=dict(top='#7ac07a',pants='#5a4a3a',wig='short2',hair='#3a2a20',eyes='#5a4a2a');P2=dict(top='#e0a03a',pants='#4a3a5a',wig='bob',hair='#8a3a5a',eyes='#8a5a3a')
def mk(mood,lit=None,seed=2):s=plaza(mood,seed,lit=lit);s.add(stall(),1.0,0,-2.2);s.sign(sign_tex('BUNS',512,190,'#fff6e8','#c23b3b',border='#c23b3b'),1.3,.46,1.0,2.62,-1.55);return s
D=mk('day');N=mk('night',lit=True);R=mk('alarm',lit=True);SN=mk('sunset');DW=mk('sunset',seed=5)
def hands(F,h,W_=None):clockface(F,5.6,10.0,-12.6,1.05,h)
def day(F,k=.7):key(F,k=k);hands(F,8.0)
def burn(F,k=1.):
    embers(F,60);F.env.update(expo=1.1)
    for i,(x,z) in enumerate(((-6,-9),(6.5,-8),(-3.2,-13),(3.0,-14),(-9,-12))):
        for j in range(12):p=(F.t*1.2+j/12+i*.3)%1;F.glow(x+math.sin(j*2.4+F.t*2)*.9*(1-p),1.6+p*4.4,z,(1.3*(1-p)+.3)*k,('#ffb347','#ff6a2a','#ffd97a')[j%3],.6*(1-p)*k,1.6)
    F.light(0,4,-6,'#ff7a3a',18,2.2*k)
def a1(F):burn(F);k=F.at('burns');dragon(F,-2.0+.8*F.u,6.0-.9*F.u,-9,1.15,ry=.75,fire=seg(k,-.3,.2),hx=.45,sp=6);hands(F,12.0);F.shake=.25*seg(k,-.2,.2)
S.shot('Every night at midnight, a dragon burns my city down.',R,cam((0,1.4,7.0),(0,4.4,-6),50,(0,1.2,5.6),(0,4.6,-6),50),a1,sfx=[(0,'roar'),('burns-0.2','firewhoosh'),('burns+0.8','firewhoosh',.7),('midnight','gong',.7)],hold=.35)
BD=inside('indoor','#d8c4a0','#8a6242',w=5.6,d=5,h=3.4);BD.add(window(1.5,1.5,'#fff0c0',mat=GLOW),1.0,1.3,-2.42)
def a2(F):
    F.light(1.0,2.4,-.6,'#fff0c8',6,1.4);k=F.at('wake');F.add(bed('#a83a4a'),T(-.35,0,-.6));q=ease(seg(k,-.1,.25));F.who(REN,-.35,lerp(-.3,-1.0,q),y=lerp(.62,.42,q),face='calm' if k<0 else 'shock',pose='sleep',pitch=lerp(-1.45,0,q),noblink=1);F.add(box(1.5,.24,1.6,'#a83a4a',0,.08),T(-.35,.80,.0));clockface(F,.88,1.40,.4,.34,8.0);F.add(box(.5,.95,.5,'#7a4a2b',0,.03),T(.88,.08,.1))
S.shot("And every morning I wake up, and it's the same day again.",BD,cam((.5,2.2,4.6),(.15,1.1,-.6),44,(.4,1.9,3.9),(.1,1.2,-.7)),a2,sfx=[(.0,'whoosh',.6),('wake','gasp'),('same','tick'),('day','tick'),('again','tick')],hold=.25,flash=.9)
def a3(F):
    day(F);F.who(GU,-1.0,-.4,face='neutral',ry=.3);F.who(KG,.15,-1.0,face='smug',pose='hips');F.who(P2,1.05,-.3,face='smile',pose='wave',ry=-.3)
S.shot('Nobody else remembers. Not the guards. Not the king. Nobody.',D,cam((-.9,2.0,6.8),(0,1.45,-.4),44,(.7,1.9,6.4),(0,1.45,-.4)),a3,sfx=[('guards','step'),('king','step'),('nobody',"boing",.4)],hold=.2)
def give(F,sp=MIRA,k=9,face='smile',rf='worried',talk=False,sad=0,x0=.55,hold=True):F.who(sp,x0+.28,-.5,face=face,pose='hold' if hold else 'idle',ry=-.55,talk=talk);F.who(REN,-.62,.0,face=rf,ry=.65,pose='idle' if k<.2 else 'hold');F.add(BUN,T(lerp(x0-.1,-.18,ease(clamp(k*2))),1.0,lerp(.10,.42,ease(clamp(k*2)))))
S.shot('And every morning at the bakery, Mira hands me a bun, and says the same thing.',D,cam((.0,1.7,5.6),(.05,1.35,-.5),44,(.05,1.6,4.7),(.08,1.35,-.4)),lambda F:(day(F),give(F,k=F.at('hands'))),sfx=[('hands','pop')],hold=.1)
S.shot('You look tired.',D,push(.85,1.5,-.5,2.9,2.5,42,-.35),lambda F:(day(F),F.who(MIRA,.85,-.5,face='smile',talk=True,ry=-.2)),voice='af_nova',speed=.98,capc=YEL,sfx=[('tired','sparkle',.4)],hold=.4)
def a6(F):
    day(F);k=F.at('laughed');[F.who(s,x,z,face='worried' if k<-.2 else 'happy',pose='idle' if k<-.2 else 'cheer' if i==1 else 'hips',ry=-x*.2,ph=i) for i,(s,x,z) in enumerate(((P1,.0,-1.0),(P2,1.0,-1.1),(GU,.62,.0)))];F.who(REN,-.72,.35,face='scream' if k<-.2 else 'worried',ry=.9,pose='cheer' if k<-.2 else 'idle')
S.shot('Day ten, I warned everyone. They laughed.',D,cam((0,1.9,6.6),(0,1.45,-.3),44,(0,1.8,5.8),(0,1.45,-.3)),a6,sfx=[('warned','horn',.4),('laughed','boing',.6)],hold=.2)
DUM=join([cyl(.07,1.5,'#7a4a2b',0,8),cyl(.26,.75,'#d8b468',0,10).move(0,.7),sphere(.23,'#d8b468',0,10).move(0,1.65),tube((-.6,1.2,0),(.6,1.2,0),.05,'#7a4a2b')])
def a7(F):day(F,.5);t=(F.t*1.6)%1;F.add(DUM,T(.75,0,0)@RZ(-.25*math.exp(-6*max(0,t-.35))*(t>.35)));sw(F,REN,-.45,.1,'slash' if t<.75 else 'raise',KAT,q=seg(t,.1,.45),ry=1.1,face='fierce',hrx=2.2);slash(F,.2,1.15,.6,t*2.4,1.0,2.3,-.5,c='#ffffff',w=.22)
S.shot('Day fifty, I learned to use a sword.',SN,cam((0,1.7,5.0),(.1,1.3,0),44,(-.2,1.6,4.6),(.1,1.3,0)),a7,sfx=[(.2,'slash',.7),(.82,'slash',.7),(1.45,'slash',.7)],hold=.2)
def a8(F):burn(F,.6);y=3.4+.15*math.sin(F.t*7);dragon(F,-.9,y,-5.2,1.15,ry=1.25,fire=0,open_=.8,hx=-.2,hy=-.8,sp=7,neck=1.2);sw(F,REN,-1.0,-5.0,'raise',KATO,y=y+.62-.13*math.sin(F.t*7),face='fierce',ry=.6,roll=.1*math.sin(F.t*6),sc=.95);F.light(1,6,0,'#ffc09a',10,2.2);F.over=[.45];F.shake=.2
S.shot("Day two hundred, I got onto the dragon's back.",R,cam((.6,5.0,2.6),(0,4.7,-5),46,(-.2,5.3,1.4),(-.1,4.8,-5),46),a8,sfx=[(0,'wind'),("dragon's",'roar',.9)],hold=.25)
def a9(F):k=F.at('midnight');hands(F,lerp(11.97,12,seg(k,-1,0)));burn(F,seg(k,0,.3));F.flash=seg(F.t,F.dur-.25,F.dur)*.95
S.shot("It didn't matter. Midnight came.",N,cam((2.6,1.4,2),(5.4,9.4,-12.6),40,(3.2,2.0,-2),(5.5,9.8,-12.6),40),a9,sfx=[('matter','tick'),('midnight','gong'),('midnight+0.5','firewhoosh')],hold=.75)
S.shot('You look tired.',D,push(.85,1.5,-.5,2.7,2.4,42,-.35),lambda F:(day(F),F.who(MIRA,.85,-.5,face='smile',talk=True,ry=-.2)),voice='af_nova',speed=.98,capc=YEL,flash=.95,sfx=[(0,'tick')],hold=.35)
def a11(F):day(F,.5);F.add(box(2.0,.32,.8,'#b8a890',ROAD,.03),T(-.3,0,.5));F.who(REN,-.3,.45,y=-.02,face='sad',pose='sit',hx=.25);F.add(BUN,T(.35,.38,.75));petals(F,18,c=('#d8b468','#c8743a'))
S.shot('Night four hundred and twelve, I gave up. I just sat there.',SN,cam((.4,1.6,5.2),(-.1,1.1,.2),43,(.2,1.4,4.0),(-.2,1.1,.3)),a11,sfx=[('gave','thud',.5),(0,'wind',.6)],hold=.4)
def a12(F):F.light(1.0,2.4,1.8,'#ffe0b8',6,1.1);k=F.at('white');F.who(MIRA,.55,-.4,face='sad',ry=-.25,look=-.3);q=seg(F.at('hair'),-.2,.4);[F.add(STR,T(.55+.39+i*.05,1.16-.02*i,-.12+.06*i)@RZ(.04)) for i in range(3)];F.glow(.98,1.35,.05,.5*q,'#ffffff',.30*q,1.2)
STR=box(.09,.86,.15,'#ffffff',GLOSS,.03).move(0,-.06,0)
S.shot("And that's when I saw it. Mira's hair. One side had gone white.",SN,cam((.5,1.7,3.6),(.6,1.45,-.4),42,(1.15,1.6,2.4),(.75,1.45,-.4)),a12,sfx=[('hair','heart'),('white','sting',.5)],hold=.45)
S.shot('Everything resets. Everything. So why was she getting older?',SN,push(-.3,1.35,.45,3.2,2.3,42,.1),lambda F:(F.light(.6,2.2,2.6,'#ffe0b8',6,1.0),F.who(REN,-.3,.45,face='neutral' if F.at('why')<0 else 'shock',noblink=1)),sfx=[('resets','tick'),('everything','tick'),('older','boom',.7)],hold=.4)
S.shot('Four hundred and twelve. I count them too.',SN,push(.55,1.5,-.4,3.0,2.4,42,-.2),lambda F:(F.light(.6,2.2,2.4,'#ffe0b8',6,1.0),F.who(MIRA,.55,-.4,face='sad',talk=True),[F.add(STR,T(.55+.39+i*.05,1.16-.02*i,-.12+.06*i)) for i in range(3)]),voice='af_nova',speed=.92,capc=YEL,sfx=[(0,'heart'),('count','heart')],hold=.55)
WATCH=join([cyl(.34,.08,'#d8a848',METAL,24).at(T(0,0,0)@RX(math.pi/2)),cyl(.05,.12,'#d8a848',METAL,8).move(0,.34,.04),lathe([(.07,0),(.07,.03)],10,'#d8a848',METAL).move(0,.47,.04)])
def watch(F,x,y,z,h,sc=1.,lid=False):
    F.add(WATCH,T(x,y,z)@Sc(sc));clockface(F,0,0,.095,.31,h,m=T(x,y,z)@Sc(sc));F.glow(x,y,z+.2,.6*sc,'#ffd97a',.35,1.2)
def a15(F):F.light(.4,2.2,2.2,'#ffe0b8',6,1.);F.who(MIRA,.55,-.4,face='sad',pose='hold',ry=-.1);b=F.at('back');watch(F,.55,.98,.42,12-6*ease(seg(b,-.2,.8)) if b>-.2 else 12,.82);[F.glow(.55+math.cos(i*.8+F.t*-3)*.5,.98+math.sin(i*.8+F.t*-3)*.5,.5,.06,'#ffd97a',.8*seg(b,-.2,.2),1.8) for i in range(8)]
S.shot('It was her. She had this old watch. Every time the city burned, she turned it back.',SN,cam((.3,1.6,4.2),(.45,1.25,0),42,(.5,1.45,2.9),(.52,1.2,0)),a15,sfx=[('watch','sparkle'),('burned','firewhoosh',.4),('back-0.1','tick'),('back+0.1','tick'),('back+0.3','tick'),('back+0.5','tick')],hold=.35)
S.shot('And every time, it took a little bit of her.',SN,push(.55,1.5,-.4,2.6,2.2,42,.1),lambda F:(F.light(.6,2.2,2.4,'#ffe0b8',6,1.0),F.who(MIRA if F.u<.45 else MIW,.55,-.4,face='calm' if F.u<.45 else 'sad'),F.glow(.55,1.7,.2,1.0*(1-abs(F.u-.45)*3) if abs(F.u-.45)<.33 else 0,'#ffffff',.30,1.)),sfx=[('took','sparkle',.6),('bit','heart')],hold=.5)
S.shot('You kept trying. So I kept turning.',SN,cam((-.1,1.6,4.8),(.05,1.4,-.1),42,(0,1.55,3.8),(.08,1.45,-.1)),lambda F:(F.light(.0,2.3,2.8,'#ffe0b8',7,1.1),F.who(MIW,.62,-.3,face='smile',talk=True,ry=-.7),F.who(REN,-.62,.0,face='cry',ry=.7)),voice='af_nova',speed=.9,capc=YEL,sfx=[('turning','heart')],hold=.6)
def a18(F):
    k=F.at('bakery');blue(F,.8);hands(F,11.9);dragon(F,-.8+.4*F.u,5.6,-8,1.0,ry=.25,open_=.2,hy=-1.0+1.35*seg(k,-1.2,-.4),hx=.5,sp=4.5);F.who(REN,-.75,1.3,ry=math.pi+.2,sc=.95);F.who(MIW,.35,1.3,ry=math.pi-.1,sc=.95);embers(F,18)
S.shot("That night, I finally looked where the dragon was looking. Not at the castle. At the bakery.",N,cam((0,1.6,7.0),(0,3.6,-5),48,(0,1.4,5.8),(0,3.9,-5),48),a18,sfx=[(0,'wind'),('dragon','roar',.6),('bakery','boom',.7)],hold=.35)
LID=sign_tex([('',"#8a2420",1)],64,64,'#d8a848')
def a19(F):F.light(.6,2.6,1.6,'#ffd8b0',7,1.8);watch(F,0,1.12,.6,11.99,1.0);m=T(.05*math.sin(F.t),2.35,-1.6)@RX(.42)@Sc(1.15);F.add(DHEAD,m);F.add(DJAW,m@RX(.10));smoke(F,-.3,2.3,-.3,.25,8);smoke(F,.3,2.3,-.3,.25,8)
S.shot("It didn't want to burn us. It wanted its watch back.",N,cam((.4,1.5,4.6),(0,1.75,0),42,(-.1,1.45,3.8),(0,1.7,0),42),a19,sfx=[('burn','heart'),('watch','sparkle'),('back','tick')],hold=.45)
def a20(F):
    k=F.at('gave');blue(F,1.);hands(F,11.99);dragon(F,.1,1.45,-4.6,1.0,flap=.25,open_=.05,hx=.25+.35*seg(k,0,.8),neck=lerp(1.5,.4,ease(seg(k,-1.6,-.2))),sp=2);F.who(REN,-1.15,.9,ry=math.pi-.5,sc=.9);F.who(MIW,1.15,.6,ry=math.pi+.5,pose='hold',sc=.9);watch(F,lerp(.82,.1,ease(seg(k,0,.7))),1.12,.05 if k<0 else lerp(.05,-1.4,ease(seg(k,0,.7))),11.99,.8)
S.shot('So we walked out into the square. And we gave it back.',N,cam((-.1,2.6,7.0),(0,1.6,-1.8),46,(0,2.3,6.0),(0,1.6,-1.8),46),a20,sfx=[(.2,'step'),(.6,'step'),(1.0,'step'),('gave','sparkle')],hold=.8)
def a21(F):q=ein(seg(F.t,.3,F.dur));blue(F,.9);hands(F,12);dragon(F,-.3+1.2*q,4.6+9*q,-9-22*q,1.1,ry=math.pi-.35,flap=1,sp=5);moon(F,6,24,-70,6);F.who(REN,-.62,.2,ry=math.pi,sc=.9,look=.1);F.who(MIW,.62,.2,ry=math.pi,sc=.9)
S.shot('Midnight. One second past. Two. Three.',N,cam((0,1.4,5.6),(0,3.0,-5),48,(0,1.3,5.2),(.5,3.6,-5),48),a21,sfx=[('midnight','gong'),('one','tick'),('two','tick'),('three','tick')],speed=.8,hold=.6)
def a22(F):F.light(0,2.4,3.0,'#ffe8c0',8,1.3);hands(F,6.4);petals(F,30);F.who(REN,-.5,.4,face='smile',look=.35);F.who(MIW,.5,.4,face='happy',look=-.2);F.glow(-4,3.2,-40,9,'#ffd98a',.55,1.4)
S.shot('And the sun came up on a day I had never seen before.',DW,cam((0,1.8,6.4),(0,1.6,0),44,(0,1.6,4.6),(0,1.5,.2)),a22,sfx=[('sun','sparkle'),('never','bell',.5)],hold=.4)
S.shot('Mira handed me a bun. And I waited for it.',DW,cam((0,1.65,5.0),(.05,1.35,-.3),43,(.0,1.6,4.2),(.05,1.35,-.3)),lambda F:(F.light(0,2.4,3.0,'#ffe8c0',8,1.2),give(F,MIW,F.at('handed'),'smile','smile')),sfx=[('handed','pop')],hold=.45)
S.shot('So... what happens now?',DW,push(.85,1.5,-.5,2.8,2.3,42,-.35),lambda F:(F.light(.5,2.4,2.4,'#ffe8c0',8,1.2),F.who(MIW,.85,-.5,face='happy' if F.at('now')>0 else 'smile',talk=True,ry=-.2)),voice='af_nova',speed=.94,capc=YEL,sfx=[('now','sparkle',.5)],hold=.4)
S.shot('I had no idea. It was the best thing anyone had ever said to me.',DW,push(-.62,1.5,0,2.4,3.6,42,.2),lambda F:(F.light(0,2.4,2.8,'#ffe8c0',8,1.2),F.who(REN,-.62,0,face='shock' if F.at('idea')<0 else 'happy' if F.at('best')>0 else 'smile',ry=.2),petals(F,30)),sfx=[('best','bell',.5)],hold=1.3)
