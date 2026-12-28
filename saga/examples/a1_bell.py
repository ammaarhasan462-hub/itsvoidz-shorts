from anime import *
S=Story('a1_bell','My demon bell has NEVER stopped ringing','block',voice='am_eric',speed=1.06,music=[(0,'koto'),(13,'epic'),(20,'tender'),(25,'epic'),(27,'koto')],desc="Every demon hunter's bell rings when a demon is near. Everyone said mine was broken.",tags=['anime','roblox story','demon hunter','animation','storytime'])
KAI=dict(top='#23283a',pants='#2b3050',coat='#e9ecf4',trim='#3a4fa0',wig='messy',hair='#20263c',hair2='#3b4a78',eyes='#9a5fe0',band2='#c23b3b',skin='#f4cfa8',sleeve='#f4cfa8')
KN={k:v for k,v in KAI.items() if k!='band2'};KH=dict(KN,horns=2,hsz=.62,hornc='#f0b8a0')
MAS=dict(top='#5a4a3a',pants='#3a3a4a',robe='#54657a',trim='#e8e0d0',obi='#2a2430',wig='topknot',hair='#a8a8b4',eyes='#7a6a4a',beard2='#d8d8e0')
H1=dict(top='#23283a',pants='#2a2e3e',coat='#a8463a',trim='#f0d8a0',wig='short2',hair='#4a2f20',eyes='#6a4a2a');H2=dict(top='#23283a',pants='#2a2e3e',coat='#3f7a6a',trim='#e8e0d0',wig='pony',hair='#8a3a2a',eyes='#3f9a5a',tie2='#ffd23f');H3=dict(top='#23283a',pants='#2a2e3e',coat='#4a5a8a',trim='#ffffff',wig='bob',hair='#d8a848',eyes='#3f7bff',skin='#d9a273',sleeve='#d9a273')
V=village('night',3);VK=village('night',9,gz=-11,cherrys=1,n=3);VR=village('alarm',9,gz=-11,cherrys=1,n=3);DJ=dojo();VD=village('sunset',3,lit=False);MT=mountain('night',5);BR=dojo('dim',6)
VM=village('day',3,lit=False)
HS=(H1,H2,H3)
def b(F,x,z,k=1,sc=1,**kw):bell(F,x+.20*sc,.60*sc,z+.40*sc,k,sc*.95,**kw)
def a1(F):
    blue(F,1.1);moon(F,-4,17,-60,5);k=at0(F,'near')
    for i,(h,x) in enumerate(zip(HS,(-.86,0,.86))):sw(F,h,x,-.6*abs(x)+.1,'guard' if k>-.2 else 'idle',KAT,face='angry' if k>-.2 else 'neutral',ph=i);bell(F,x+.1,.62,-.6*abs(x)+.55,1 if F.at('rings')>-.1 else 0,.95,ph=i*.3,words=i!=1)
    q=seg(k,-.3,.1);[eyeglow(F,sx*2.6,2.9+.4*(sx>0),-5,'#ff3a2a',q,.2,.16) for sx in(-1,1)]
S.shot('Every demon hunter gets a bell. It rings when a demon is near.',V,cam((0,1.7,6.6),(0,1.45,0),44,(0,1.55,5.6),(0,1.45,0)),a1,sfx=[(0,'taiko',.8),('rings','jingle'),('near','riser',.6)],hold=.3)
def a2(F):
    blue(F,1.1);F.who(KAI,0,0,face='deadpan' if F.at('ringing')>-.1 else 'neutral',pose='idle');b(F,0,0,1,1.15);[F.who(h,x,-1.7,face='deadpan',look=-x*.3) for h,x in zip(HS,(-1.1,1.05))]
S.shot('Mine has never stopped ringing.',V,push(0,1.32,0,4.6,3.7),a2,sfx=[(0,'jingle'),(.7,'jingle'),(1.4,'jingle')],hold=.45)
def a3(F):
    k=F.at('touched');q=ease(seg(k,-.5,0));p=flyto((-.28,1.12,.55),(.30,.98,.55),q,.15);F.who(MAS,-.78,0,face='shock' if k>.35 else 'calm',ry=.75,pose='hold' if k<.3 else 'scared');F.who(KN,.72,.1,sc=.74,face='happy' if k<.35 else 'shock',ry=-.75,pose='hold');bell(F,*p,1 if k>0 else 0,1.1);key(F,k=.5)
S.shot('I was ten the day I got it. The second it touched my hand, it rang.',DJ,cam((.0,1.6,5.4),(0,1.2,0),44,(0,1.5,4.4),(0,1.15,0)),a3,sfx=[('touched','jingle'),('rang','jingle'),('rang+0.5','jingle')],hold=.5)
def a4(F):
    F.env.update(expo=1.15);blue(F)
    for i,(h,x,z,r) in enumerate(((H1,-.92,.3,-.5),(H2,0,-.7,0),(H3,.92,.3,.5),(H1,-1.9,-2.6,-.9),(H3,1.9,-2.6,.9))):sw(F,h,x,z,'guard' if F.at('grabbed')>0 else 'scared',KAT if F.at('grabbed')>0 else None,face='fierce',ry=r,ph=i)
S.shot('The whole village grabbed their swords.',V,cam((-1.4,1.6,6.8),(0,1.3,0),44,(1.0,1.7,6.4),(0,1.3,0)),a4,sfx=[(0,'gong',.7),('grabbed','unsheathe'),('swords','clang',.5)],hold=.15)
WELL=join([cyl(.75,.75,'#8a8f98',0,14),cyl(.62,.02,'#0a0c14',0,14).move(0,.76)]+[box(.12,2.1,.12,'#5a3d2a').move(sx*.7) for sx in(-1,1)])
def a5(F):
    blue(F);t=F.t;F.add(WELL,T(.55,0,-.6));F.who(H1,.55,-1.5,y=.45,face='worried',pose='bow',ry=0);F.who(H3,-3.4+t*2.1,-3.2,pose='run',ry=1.5,face='fierce');F.who(H2,-1.15,.2,face='worried' if F.at('nothing')<0 else 'deadpan',pose='think' if F.at('nothing')<0 else 'shrug',ry=.4)
    F.who(H2,4.4-.7,-5.3,y=3.1,pose='sneak',ry=-.6,face='fierce')
S.shot('They searched every house. Every roof. Every well. They found nothing.',V,cam((-.6,2.1,7.2),(.2,1.7,-1),46,(.4,2.0,6.4),(-.1,1.6,-1)),a5,sfx=[('house','creak',.5),('roof','step'),('well','splash',.4),('nothing','wind',.6)],hold=.25)
def a6(F):
    key(F,k=.5);[F.who(h,x,-1.1,face='smug' if F.at('broken',2)<-.2 else 'deadpan',pose='shrug',ph=i*.4) for i,(h,x) in enumerate(zip(HS,(-.95,0,.95)))];F.who(KN,0,.5,sc=.74,face='sad' if F.at('kept')<0 else 'smile',pose='hold');bell(F,0,.95,1.12,1,1.)
S.shot("It's broken, they said. So I kept the broken one.",DJ,cam((0,1.6,5.8),(0,1.25,0),43,(0,1.4,4.4),(0,1.1,.3)),a6,sfx=[(.2,'jingle',.6),('kept','jingle',.6)],hold=.3)
RICE=join([lathe([(.10,0),(.20,.16)],14,'#c23b3b',GLOSS),sphere(.18,'#ffffff',0,12,.55).move(0,.17)])
def a7(F):key(F,k=.4);F.add(table(1.7,.55,.8,'#7a4a30'),T(0,0,.75));F.who(KN,0,0,sc=.80,face='deadpan',pose='hold');F.add(RICE,T(-.35,.55,.8));bell(F,.38,.70,.85,1,1.)
S.shot('It rang while I ate.',DJ,push(0,1.12,0,3.8,3.4),a7,sfx=[(0,'jingle',.8),(.7,'jingle',.7)],hold=.2)
def a7b(F):F.light(1.2,2.2,2.2,'#a8c4ff',6,2.2);F.add(bed('#7a5a9a'),T(0,0,0));F.who(KN,0,.42,y=.62,sc=.8,face='deadpan',pose='sleep',pitch=-1.45,noblink=1);F.add(box(1.5,.24,1.5,'#7a5a9a',0,.08),T(0,.86,.62));bell(F,.45,1.12,.35,1,1.)
S.shot('It rang while I slept.',BR,cam((.25,4.6,1.5),(0,.9,-.35),42,(.2,4.2,1.3),(0,.9,-.35)),a7b,sfx=[(0,'jingle',.8),(.7,'jingle',.7)],hold=.25)
SH=dojo('indoor',11);[SH.add(shelf(SH.rng,1.7,2.6),x,0,-2.9) for x in(-2.4,-.6,1.2,3.0)]
def a7c(F):key(F,k=.5);F.who(KN,0,.2,sc=.86,face='worried',pose='scared');b(F,0,.2,1,.95);[F.who(h,x,-1.0,face='angry',ry=-x*.4,pose='think') for h,x in((H2,-1.0),(MAS,1.0))]
S.shot('It rang in the library.',SH,push(0,1.32,0,4.9,4.4),a7c,sfx=[(0,'jingle',.8),(.7,'jingle',.7),('library','error',.6)],hold=.35)
def a8(F):
    key(F,k=.5);k=F.at('tied');sp=KAI if k>.35 else KN;F.who(sp,.42,.25,sc=.76,face='neutral' if k<.3 else 'smile',ry=-.35);F.who(MAS,-.62,-.2,face='sad',ry=.55,pose='hold' if -.6<k<.6 else 'idle');b(F,.42,.25,1,.8,words=False)
S.shot('Only my master never called it broken. He just tied a band round my head.',DJ,cam((0,1.6,4.7),(-.05,1.25,0),43,(0,1.5,3.7),(-.02,1.25,0)),a8,sfx=[('tied','swish')],hold=.15)
S.shot('Never take this off.',DJ,push(-.6,1.55,-.2,2.7,2.3,42,.35),lambda F:(key(F,k=.4),F.who(MAS,-.6,-.2,face='sad',talk=True,ry=.2)),voice='bm_george',speed=1.0,capc=YEL,sfx=[('off','heart')],hold=.4)
IMP=dict(ONI,skin='#4a8a5a',top='#2a3a2a',pants='#8a5a30',hsz=.6)
def a9(F):
    blue(F,1.2);embers(F,24);moon(F,4,16,-60,5);k=F.at('good');n=[k-.0,F.at('demons')-.05,F.at('scratched')-.35];i=0 if n[1]<-.3 else 1 if n[2]<-.3 else 2;q=seg(n[i],-.1,.38);X=(1.0,-1.0,1.0)[i];sw(F,KAI,-X*.35,.2,'slash' if n[i]>-.2 else 'guard',KATB,q=q,ry=X*.9,face='fierce')
    if n[i]<.12:F.who(IMP,X*.85,-.35,sc=.95,ry=-X*.9,pose='scared',face='shock')
    else:poof(F,X*.85,.5,-.35,n[i]-.12)
    slash(F,X*.35,1.25,.75,(n[i]+.05)*3.2,1.25,*((2.5,-.6) if X>0 else (.6,3.7)))
    if 0<n[i]-.05<.2:F.shake=.4
S.shot('I grew up. I got good. Forty demons, and not one of them ever scratched me.',MT,cam((0,1.7,5.6),(0,1.35,0),44,(0,1.6,5.0),(0,1.35,0)),a9,sfx=[('good','slash'),('demons','slash'),('scratched-0.3','slash'),('good','taiko',.7),('demons','taiko',.7),('scratched-0.3','taiko',.8)],hold=.25)
S.shot('I thought I was lucky.',MT,push(0,1.5,0,3.2,2.5,42,.2),lambda F:(blue(F),F.who(KAI,0,0,face='smile',look=.1),F.snow(80)),sfx=[('lucky','heart')],hold=.5)
def a11(F):
    blue(F,.9);k=F.at('rang');q=1 if k>-.1 else 0;moon(F,4,17,-60,5,c='#ff8a6a' if q else '#fff4d8')
    for i,(h,x,z) in enumerate(((H1,-1.1,-.6),(H2,1.1,-.6),(H3,-.6,-3.2),(MAS,.9,-3.4))):F.who(h,x,z,face='shock' if q else 'neutral',pose='scared' if q else 'idle',ry=-x*.2);bell(F,x+.2,.62,z+.42,q,1.05,ph=i*.4)
    if q:F.env.update(tint=(1.15,.8,.8));F.shake=.15
S.shot('Then one night, every bell in the village rang at once.',V,cam((0,2.0,6.8),(0,1.5,-1),45,(0,1.8,5.8),(0,1.4,-1)),a11,sfx=[('rang','jingle'),('rang+0.25','jingle'),('rang+0.5','jingle'),('rang','gong')],hold=.3)
def king(F,z,sc=2.1,x=0,**k):aura(F,x,z,'#ff3a2a',1.0,h=4.6,w=1.2);F.who(KING,x,z,sc=sc,**k)
def a12(F):z=lerp(-13.5,-8.5,F.u);king(F,z,pose='walk',face='evil',sp=5);embers(F,60);F.light(0,3,z+4,'#ff6a4a',10,2.2);F.shake=.35*max(0,math.sin(F.t*5))**8
S.shot('The Demon King walked through our gate.',VR,cam((0,.8,1.5),(0,2.4,-9),46,(0,.9,-1.2),(0,2.7,-9),46),a12,sfx=[(0,'taiko'),(.62,'taiko'),(1.24,'taiko'),(1.86,'taiko'),('king','roar',.7)],hold=.4)
def a13(F):
    embers(F,30);t=F.t;[F.who(h,x+.3*x*t,-5+t*4.2+i*.8,pose='run',face='scream') for i,(h,x) in enumerate(((H1,-1.3),(H2,1.35),(H3,-1.9)))];sw(F,KAI,0,-.2,'draw' if F.at("didn't")>-.1 else 'idle',KATB if F.at("didn't")>.05 else None,face='angry',noblink=1);b(F,0,-.2,1,1,words=False);king(F,-9,face='evil');F.light(0,2.2,3,'#ffd0c0',7,1.4)
S.shot("Everybody ran. I didn't.",VR,cam((0,1.4,5.6),(0,1.4,-.5),44,(0,1.35,3.9),(0,1.4,-.5)),a13,sfx=[('ran','gasp'),("didn't",'unsheathe'),("didn't",'taiko')],hold=.5)
def a14(F):
    embers(F,30);k=F.at('laughed');sw(F,KAI,-.62,2.6,'guard',KATB,ry=math.pi-.3,face='angry');bell(F,-.95,.62,2.55,1,.9,words=True);king(F,-1.6,sc=1.95,x=.35,pose='idle' if k<0 else 'cheer' if 0 else 'hips',face='evil+' if k>-.1 and int(F.t*8)%2 else 'evil',hx=.42 if k<0 else -.25,look=-.12);F.light(.5,3.2,2.0,'#ffb0a0',8,2.0)
S.shot('He looked at me. He looked at my bell. And he laughed.',VR,cam((.55,1.75,7.2),(0,2.1,-1),44,(.35,1.6,6.4),(0,2.15,-1)),a14,sfx=[('bell','jingle'),('laughed','roar',.7)],hold=.5)
S.shot("That isn't ringing for me, boy.",VR,push(0,3.0,-1.6,5.0,4.2,40,-.3,-.7),lambda F:(embers(F,30),king(F,-1.6,face='evil',talk=True,pose='idle',hx=.25),F.light(-.5,3.2,2.2,'#ffb0a0',8,2.2)),voice='bm_lewis',speed=.92,capc=YEL,sfx=[('me','boom',.7)],hold=.55)
def a16(F):
    embers(F,16);z=lerp(-3,-19,ease(seg(F.t,.1,F.dur*.8)));king(F,z,face='evil',ry=0);k=F.at('stopped')
    for i,(h,x) in enumerate(((H1,-1.0),(H2,1.0))):F.who(h,x,-.8,face='worried' if k<0 else 'shock',ry=.0,look=-x*.4 if k>.1 else 0,pose='scared' if k<0 else 'idle');bell(F,x+.2,.62,-.38,0 if k>0 else 1,1,ph=i*.4)
    F.who(KAI,0,.3,face='worried',noblink=1);bell(F,.2,.62,.74,1,1.05,words=k>0);F.light(0,2.4,3,'#ffe0d8',7,1.3)
S.shot('He took ten steps back. Then a hundred. And every other bell stopped.',VK,cam((0,1.6,6.2),(0,1.4,-.5),44,(0,1.5,5.0),(0,1.3,-.2)),a16,sfx=[('ten','taiko',.7),('hundred','taiko',.6),(.3,'jingle',.7),(1.5,'jingle',.7),(2.7,'jingle',.5),('stopped','boom',.6)],hold=.35)
S.shot("Mine didn't.",VK,push(.1,.95,.5,2.3,1.6,40,.1),lambda F:(blue(F,1.1),F.who(KAI,0,0,face='shock',noblink=1),bell(F,.15,.80,.52,1,1.5)),sfx=[(0,'jingle'),(.6,'jingle'),(1.2,'jingle',.7)],hold=.7)
S.shot('I found you on the mountain. You were so small. So I told them the bell was broken.',MT,cam((0,1.9,5.2),(0,1.25,0),43,(0,1.6,3.8),(0,1.2,0)),lambda F:(blue(F),F.snow(120),F.who(MAS,0,0,face='sad',pose='hold',talk=F.u<.0),F.add(BABY,T(0,1.02,.62)@RZ(.2)),F.glow(0,1.1,.8,.5,'#ffd9a0',.35,1.2)),voice='bm_george',speed=1.0,capc=YEL,sfx=[(0,'wind',.7),('broken','heart')],hold=.45)
BABY=join([sphere(.26,'#e8d8c0',0,14,.8).at(Sc(1.35,1,1)),sphere(.17,'#f4cfa8',GLOSS,14).move(-.20,.10,.10),sphere(.15,'#20263c',GLOSS,10).move(-.26,.16,.06),cone(.03,.10,'#f0b8a0',GLOSS,6).move(-.13,.26,.14),cone(.03,.10,'#f0b8a0',GLOSS,6).move(-.27,.27,.14)])
def a19(F):
    k=F.at('band');blue(F,1.);q=seg(k,.0,.5);F.who(KN if k<.12 else KH,0,0,face='sad',pose='think' if k<.12 else 'idle',noblink=1)
    if k<.12:F.who(KAI,0,0,face='sad',pose='think',noblink=1)
    else:F.add(box(.9,.11,.05,'#c23b3b',GLOSS,.02),T(.2+.5*q,1.75-1.2*q,.62)@RZ(-.6*q-.2))
    aura(F,0,-.3,'#b06aff',.55*seg(k,.2,.8))
S.shot('So I took off the band.',VK,push(0,1.62,0,3.4,2.3,42,.0,.05),a19,sfx=[('off','swish'),('band','boom'),('band+0.5','heart')],hold=1.1)
S.shot('Come home, son.',VR,push(0,2.7,-1.6,6.0,5.2,42,.4,-.8),lambda F:(embers(F,30),king(F,-1.6,face='evil' if 0 else 'neutral',talk=True,pose='point'),F.light(-.5,3.2,2.2,'#ffb0a0',8,2.2)),voice='bm_lewis',speed=.88,capc=YEL,sfx=[('home','taiko',.7)],hold=.5)
def a21(F):
    blue(F,1.1);F.snow(80);k=F.at('bowing');sw(F,KAI,-.55,2.2,'idle',KATB,ry=math.pi-.2,sc=.95);[F.who(IMP,x,z,sc=.9,pose='idle' if k<-.35 else 'kneel',face='neutral' if k<-.35 else 'calm',hx=0 if k<-.35 else .5) for x,z in((-.75,-.7),(.25,-.4),(1.15,-.9),(-.3,-2.5),(.75,-2.6))]
S.shot('Forty demons. They were never losing to me. They were bowing.',MT,cam((.3,2.9,6.8),(.15,1.0,-.5),44,(.4,2.6,6.0),(.2,1.0,-.5)),a21,sfx=[('demons','heart'),('losing','heart'),('bowing','gong',.8)],hold=.55)
def a22(F):
    k=F.at('turned');q=ease(seg(k,-.1,.5));F.who(KH,0,1.2,face='angry',ry=lerp(math.pi,TAU,q),noblink=1);[F.who(h,x,-2.2+(-.6 if abs(x)<1 else 0),face='worried',pose='scared',sc=s) for h,x,s in((H1,-1.2,1),(MAS,1.2,1),(H3,-.45,.7),(H2,.5,.7))];F.light(0,2.6,3.4,'#ffd8d0',8,1.4);embers(F,16)
S.shot('I looked at the village. Then I turned round, and stood in front of them.',VK,cam((0,1.8,6.4),(0,1.4,0),44,(0,1.6,5.2),(0,1.4,0)),a22,sfx=[('turned','whoosh',.7),('stood','taiko')],hold=.25)
S.shot('I am home.',VR,push(0,1.55,0,2.9,2.0,42,0,.0),lambda F:(aura(F,0,-.3,'#8a7aff',1.),F.who(KH,0,0,face='fierce' if F.at('home')>-.1 else 'angry',noblink=1),F.light(0,2,2.2,'#d8d0ff',6,1.6)),sfx=[('home','unsheathe'),('home','boom')],hold=.45,speed=.95)
def a24(F):
    t=F.t;q=ease(seg(t,.1,.55));embers(F,60);sw(F,KH,-.5*(1-q)+.15*q,lerp(3,1.0,q),'raise' if t<.45 else 'slash',KATB,q=seg(t,.45,.75),ry=math.pi-.25,face='fierce',y=1.3*math.sin(math.pi*seg(t,.1,.8)),sc=.95);(king(F,-1.4,sc=2.0*(1-.25*seg(t,.95,1.12)),pose='raise' if t<.7 else 'scared',face='evil' if t<.6 else 'shock') if t<1.12 else None);[poof(F,xx,yy,-1.2,t-1.0-.05*j,'#5a2f7a') for j,(xx,yy) in enumerate(((0,.4),(-.6,1.5),(.6,1.6),(0,2.7)))];slash(F,.1,2.2,.4,(t-.45)*2.2,2.3,2.7,-.5,c='#b08aff',w=.6);impact(F,t-.62,1.1);aura(F,0,.6,'#8a7aff',.8)
S.shot('',VR,cam((.6,1.7,7.2),(0,2.0,-.6),46,(-.3,1.6,6.0),(0,2.1,-.6)),a24,sfx=[(.1,'whoosh'),(.45,'slash'),(.62,'clang'),(.62,'boom'),(.66,'crash',.6)],min=1.9,lines=0)
def a25(F):
    petals(F,40);k=F.at('except');[F.who(h,x,z,face='smile',ry=-x*.15) for h,x,z in((H1,-1.05,-.9),(MAS,1.05,-.9),(H3,-.7,-2.6),(H2,.8,-2.6))];[bell(F,x+.2,.62,z+.42,0,1) for x,z in((-1.05,-.9),(1.05,-.9))];F.who(KH,0,.3,face='calm' if k<0 else 'smile');bell(F,.2,.62,.74,1,1.05,words=k>-.2);key(F,k=1.0)
S.shot('In the morning, every bell in the village was quiet. Except mine.',VD,cam((0,1.7,6.2),(0,1.4,0),44,(0,1.5,5.0),(0,1.3,.1)),a25,sfx=[('except','jingle'),('mine+0.3','jingle')],hold=.4)
K1=dict(top='#ffb14a',pants='#5a4a7a',robe='#ffb14a',obi='#8a3a2a',wig='bob',hair='#3a2418',eyes='#7a4a2a');K2=dict(K1,robe='#7ac0ff',top='#7ac0ff',obi='#2a4a8a',wig='short2',hair='#2a2a34',eyes='#3f7a5a')
def a26(F):petals(F,40);key(F,k=1.);F.who(KH,0,0,face='happy');b(F,0,0,1,1);F.who(K1,-.86,.35,sc=.66,face='happy',pose='cheer',ry=.4);F.who(K2,.86,.35,sc=.66,face='happy',pose='pointup',ry=-.5)
S.shot('Nobody calls it broken any more.',VD,push(0,1.35,0,5.4,4.2),a26,sfx=[(0,'jingle'),(.7,'jingle',.8),('more','jingle')],hold=1.2)
