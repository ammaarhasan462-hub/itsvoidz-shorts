from anime import *
S=Story('a5_sword','Every time I draw this sword, I FORGET something','block',voice='am_eric',speed=1.05,music=[(0,'epic'),(2,'tender'),(9,'epic'),(12,'tender'),(14,'epic'),(16,'none'),(17,'tender'),(20,'epic'),(21,'tender')],desc='It has never lost a fight. But it always takes something. Read what is written on the last page.',tags=['anime','roblox story','cursed sword','animation','storytime'])
REN=dict(top='#2a2733',pants='#38344a',coat='#3f3a5a',trim='#c23b3b',wig='wild',hair='#6a2f2a',hair2='#8f463a',eyes='#e08a2a',skin='#f0c8a0',sleeve='#f0c8a0',mark='scar')
YUK=dict(top='#f4efe4',pants='#5a4a6a',robe='#5aa88a',trim='#fff6e0',obi='#8a5a2a',wig='bob',hair='#3a2a3a',hair2='#5a4058',eyes='#8a5ae0',mark='blush',skin='#f6d4b4',scarf='#e8b03a')
KS=katana(l=1.2,blade='#ff5a4a',grip='#1a1016',guard='#8a1f24',glow=True);KP=katana(l=1.2,blade='#c890ff',grip='#1a1016',guard='#8a1f24',glow=True)
BEA=dict(skin='#3a3550',top='#2a2640',pants='#2a2640',shoes='#1a1828',wig='wild',hair='#1a1828',hair2='#2f2a4a',eyes='#7affc0',horns=2,hsz=1.2,hornc='#c8c0d8')
def wood(mood,seed=12):s=World(mood,seed);ground(s,'#4f7a42' if mood!='night' else '#3a5a44');s.add(bamboo(s.rng,46));hills(s,cols=('#3f6a4a','#355c44','#4a7850'));s.add(grass_field(s.rng,11000,-9,9,-12,6,.3));s.sr=10;return s
WD=wood('day');WN=wood('night');WS=wood('sunset')
HT=dojo('indoor',8,w=6.4,d=5.6,h=3.3);HT.add(table(1.9,.52,.9,'#7a4a30'),0,0,.6)
def hill(mood):
    s=World(mood,15);ground(s,'#4a5a4a');s.add(sphere(26,'#2f3a44',GRASS,30,.5),0,-3,-46);[s.add(jhouse(4.0,3.4,2.2,lit=True),x,0,z,ry=r) for x,z,r in((-6,-6,1.3),(6,-6,-1.3),(-6.4,-13,1.3),(6.4,-13,-1.3))];s.add(grass_field(s.rng,9000,-9,9,-14,6,.24,avoid=lambda a,b:abs(a)<1.6));s.add(plane(3.0,70,'#8a7a62',ROAD,.02),0,0,-28);s.sr=12;return s
HL=hill('night');HR=hill('alarm');HD=hill('sunset')
BOOK=join([box(.62,.07,.46,'#8a2f2a',0,.02),box(.57,.05,.42,'#f4ecd8').move(0,.06),box(.02,.10,.46,'#5a1f1a').move(0,.01)])
def book(F,x,y,z,ry=0,rx=.5):F.add(BOOK,T(x,y,z)@RY(ry)@RX(rx))
def page(lines,w=700,h=840):
    im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),18,fill='#f4ecd6',outline='#b89a68',width=8);[d.line((50,120+i*82,w-50,120+i*82),fill='#d8c8a4',width=3) for i in range(9)];y=54
    for t,c,s in lines:q=text_img(t,s,c,'special-elite',0,pad=2);im.alpha_composite(q,(int(w/2-q.width/2),int(y)));y+=q.height+30
    return Texture(np.array(im))
PG1=page([('Your name is Ren.','#2a2430',62),('You protect people.','#2a2430',62),('You like soup.','#2a2430',62),("Don't lose the book.",'#c23b3b',62)]);PG2=page([('Every time you draw it','#2a2430',54),('you forget HER.','#c23b3b',80),('41 times now.','#2a2430',66),('She stayed','#2a2430',66),('every time.','#2a2430',66)])
def pg(F,tx,d=0,x=0,y=2.0,z=-.3):h=2.05;q=pop(F.t-.1);panel(F,tx,h*tx.w/tx.h,h,x,y,z,q,r=.02*math.sin(F.t))
def shadow(F,x,z,sc=1.4,face='evil',**k):F.who(BEA,x,z,sc=sc,face=face,**k);[F.spr_(x+math.sin(i*2.4+F.t)*.7*sc,.3+((F.t*.6+i/9)%1)*2*sc,z-.3,.4*sc,'#2a1f44',.35*(1-((F.t*.6+i/9)%1)),0) for i in range(9)]
def fight(F,k,X,c='#ff6a5a',sword=KS,sp=REN,z=0):
    q=seg(k,-.05,.32);sw(F,sp,-X*.42,.3+z,'slash' if k>-.15 else 'raise',sword,q=q,ry=X*.9,face='fierce')
    if k<.12:shadow(F,X*.85,-.4+z,1.3,'evil',ry=-X*.8,pose='raise')
    else:poof(F,X*.85,.7,-.3+z,k-.12,'#2a1f44')
    slash(F,X*.35,1.35,.8+z,(k+.08)*3.,1.35,*((2.5,-.6) if X>0 else (.6,3.7)),c=c)
def a1(F):blue(F);embers(F,30,c=('#ff6a5a','#ff9a7a','#c23b3b'));fight(F,F.at('lost'),1);aura(F,-.42,0,'#ff4a3a',.6)
S.shot('This sword has never lost a fight.',WN,cam((0,1.7,5.8),(0,1.4,0),44,(0,1.6,5.0),(0,1.4,0)),a1,sfx=[(0,'unsheathe'),('lost','slash'),('lost+0.1','boom',.7)],hold=.3)
S.shot('But every time I draw it, I forget something.',WN,push(0,1.55,0,3.2,2.4,42,.2),lambda F:(blue(F),F.who(REN,0,0,face='angry' if F.at('forget')<0 else 'worried',noblink=1),F.glow(-.3+.8*seg(F.at('forget'),0,1),2.1+.8*seg(F.at('forget'),0,1),.4,.35*(1-seg(F.at('forget'),0,1)) if F.at('forget')>0 else 0,'#fff4d8',.7,1.4)),sfx=[('forget','sparkle',.6),('something','heart')],hold=.4)
SOUP=join([lathe([(.12,0),(.26,.18)],14,'#2f3a5a',GLOSS),cyl(.235,.02,'#d89a4a',GLOSS,14).move(0,.165)])
def a3(F):key(F,k=.5);F.who(REN,0,-.1,face='neutral' if F.at('breakfast')<0 else 'deadpan',pose='think');F.add(SOUP,T(0,.52,.62));steam(F,0,.8,.62)
S.shot('It started small. What I had for breakfast.',HT,push(0,1.2,0,4.4,3.7),a3,sfx=[('breakfast','pop')],hold=.2)
CAKE=join([cyl(.36,.26,'#fff0e0',GLOSS,20),cyl(.37,.07,'#ff8fb0',GLOSS,20).move(0,.21)]+[cyl(.018,.16,'#7ac0ff',0,6).move(.2*math.cos(a),.27,.2*math.sin(a)) for a in np.arange(5)*TAU/5])
def a4(F):key(F,k=.4);F.who(REN,-.5,-.1,face='shock' if F.at('birthday')>-.2 else 'neutral',ry=.2);F.who(YUK,.62,-.2,face='happy',pose='hold',ry=-.3);F.add(CAKE,T(0,.52,.62));[F.glow(.2*math.cos(a),.98,.62+.2*math.sin(a),.07,'#ffd27a',.9,2.) for a in np.arange(5)*TAU/5]
S.shot('Then my birthday. Then how to swim.',HT,push(0,1.2,0,4.6,4.1),a4,sfx=[('birthday','pop'),('swim','splash',.5)],hold=.25)
S.shot('So I write everything down.',HT,cam((0,1.9,4.2),(0,1.1,0),43,(0,1.8,3.4),(0,1.05,.1)),lambda F:(key(F,k=.5),F.who(REN,0,-.1,face='neutral',pose='type',y=.18,hx=.3),book(F,0,.60,.62,0,.25)),sfx=[(.2,'type'),(.9,'type')],hold=.15)
S.shot('Page one. Your name is Ren. You protect people. You like soup. Don\'t lose the book.',HT,cam((.1,1.95,4.3),(0,1.75,-.3),43,(-.05,1.95,3.8),(0,1.75,-.3)),lambda F:(F.light(0,2.6,2.6,'#ffe8c8',6,1.0),pg(F,PG1)),sfx=[(.1,'swish'),('soup','pop'),('book','heart')],hold=.3)
def a7(F):key(F,k=.5);F.who(YUK,.5,-.3,face='smile',pose='hold',ry=-.25);F.add(SOUP,T(.42,.95,.30));steam(F,.42,1.2,.3);F.who(REN,-.72,-.1,face='worried',ry=.7)
S.shot("And there's a girl who makes the soup. I don't know who she is.",HT,cam((0,1.65,5.2),(0,1.25,0),43,(.05,1.55,4.3),(.05,1.25,0)),a7,sfx=[('girl','ding',.4),('know','heart')],hold=.25)
S.shot("Hi! I'm Yuki. We've met.",HT,push(.5,1.5,-.3,3.0,2.5,42,-.2),lambda F:(key(F,k=.6),F.who(YUK,.5,-.3,face='happy' if F.at("we've")>0 else 'smile',talk=True,pose='wave')),voice='af_sarah',speed=1.02,capc=YEL,sfx=[("met",'sparkle',.5)],hold=.35)
S.shot('She always laughs when she says it. I never know why.',WS,cam((-.2,1.7,5.6),(0,1.35,0),43,(.1,1.6,4.9),(0,1.35,0)),lambda F:(key(F,k=.8),petals(F,16,c=('#8ac070','#c8d870')),F.who(YUK,.6,.1,face='happy',pose='walk',ry=-.1,sp=7),book(F,.62,.86,.52,.1,1.1),F.who(REN,-.6,0,face='deadpan',pose='walk',sp=7,ry=.15,look=.3),hip_sword(F,-.6,0,.15)),sfx=[('laughs','boing',.4),(.2,'step'),(.6,'step'),(1.0,'step'),(1.4,'step')],hold=.3)
def a10(F):n=[F.at('draw'),F.at('win'),F.at('lose')];i=0 if n[1]<-.15 else 1;blue(F);embers(F,20,c=('#ff6a5a','#c23b3b'));fight(F,n[i]-.05,1 if i==0 else -1) if n[2]<-.1 else (sw(F,REN,0,.2,'idle',KS,face='sad',noblink=1),[F.glow(-.6+.24*j+.3*math.sin(j+F.t),1.9+.9*((F.t*.7+j*.17)%1),.4,.13,'#fff4d8',.7*(1-((F.t*.7+j*.17)%1)),1.6) for j in range(6)])
S.shot('Everywhere we go, there are monsters. I draw. I win. I lose a bit more.',WN,cam((0,1.7,5.8),(0,1.4,0),44,(0,1.6,5.2),(0,1.4,0)),a10,sfx=[('monsters','roar',.6),('draw','slash'),('win','slash'),('win+0.1','thud'),('lose','sparkle',.5)],hold=.35)
PIC=sign_tex([('',"#ffffff",1)],64,64,'#ffffff')
def _sea():
    im=Image.new('RGBA',(640,480),(0,0,0,0));d=ImageDraw.Draw(im);d.rectangle((0,0,639,479),fill='#f4ecd6');d.rectangle((28,28,611,451),fill='#a8dcf0');d.rectangle((28,210,611,451),fill='#3f8fc0');[d.arc((30+i*70,225+(i%3)*60,110+i*70,265+(i%3)*60),180,360,fill='#ffffff',width=6) for i in range(8)];d.ellipse((470,60,550,140),fill='#ffd86a');return Texture(np.array(im))
SEAP=_sea()
def a11(F):key(F,k=.7);F.who(YUK,.72,-.2,face='sad' if F.at('blue')>-.3 else 'smile',pose='hold',ry=-.7);F.who(REN,-.72,-.1,face='worried',ry=.65);panel(F,SEAP,.92,.69,.02,1.02,.55,1,r=.04*math.sin(F.t*1.5))
S.shot('Last week I forgot the sea. She showed me a picture. It was just... blue.',WS,cam((0,1.7,5.2),(0,1.35,0),43,(0,1.6,4.0),(0,1.4,0)),a11,sfx=[('sea','wind',.8),('blue','heart')],hold=.55)
def giant(F,k=1.,x=0,z=-19,y=-1.6,face='evil'):
    F.who(BEA,x,z,y=y,sc=6.2,face=face,pose='raise' if 0 else 'idle',hx=.18);[F.glow(x+sx*1.95,y+9.45,z+3.2,1.3,'#7affc0',.55*k,1.5) for sx in(-1,1)];F.light(x,9,z+9,'#8affd0',22,1.8*k)
def a12(F):blue(F,1.5);q=ease(seg(F.at('big'),-.5,1.2));giant(F,q,y=lerp(-11,-1.6,q));F.shake=.35*(1-abs(2*q-1));F.who(REN,-.6,1.0,ry=math.pi,sc=.9);F.who(YUK,.6,1.0,ry=math.pi,sc=.9);hip_sword(F,-.6,1.0,math.pi,sc=.9)
S.shot('Then we came to the last village. And the thing on the hill was as big as the hill.',HL,cam((0,1.4,6.4),(0,2.6,-4),50,(0,1.2,5.6),(0,3.8,-6),52),a12,sfx=[('thing','boom'),('big','roar'),('hill','taiko',.7)],hold=.4)
def a13(F):blue(F,1.7);k=F.at('hand');F.who(REN,-.42,0,face='angry' if k<0 else 'shock',pose='draw',ry=.35);hip_sword(F,-.42,.12,.35);F.who(YUK,.62,.05,face='sad',ry=-.75,pose='hold' if k>-.2 else 'idle')
S.shot('I reached for the sword. And she put her hand on mine.',HL,cam((.1,1.6,4.8),(.05,1.3,0),43,(.1,1.5,3.7),(.05,1.3,0)),a13,sfx=[('sword','unsheathe',.6),('hand','heart')],hold=.35)
S.shot('Ren. Read the last page.',HL,push(.62,1.5,.05,2.8,2.4,42,-.3),lambda F:(blue(F,1.7),F.who(YUK,.62,.05,face='sad',talk=True,ry=-.2)),voice='af_sarah',speed=.92,capc=YEL,sfx=[('last','heart')],hold=.4)
S.shot('It was my own handwriting.',HL,cam((0,1.9,3.9),(0,1.35,0),42,(0,1.8,3.1),(0,1.4,0)),lambda F:(blue(F,1.7),F.who(REN,0,0,face='shock',pose='hold',hx=.2,noblink=1),book(F,0,1.0,.56,0,.6)),sfx=[(.1,'swish'),('own','heart')],hold=.3)
S.shot('Every time you draw it, you forget her. Forty one times now. She stayed every time.',HL,cam((.1,1.95,4.3),(0,1.8,-.3),43,(0,1.95,3.6),(0,1.8,-.3)),lambda F:(F.light(0,2.6,2.6,'#ffe8c8',6,1.6),pg(F,PG2,y=2.05)),sfx=[(.1,'swish'),('her','boom',.7),('times','heart'),('stayed','heart')],speed=.96,hold=.55)
def a17(F):blue(F,1.7);k=F.at('laughed');F.who(YUK,.62,.05,face='smile' if 0 else 'cry' if k>-.2 else 'smile',ry=-.7);F.who(REN,-.62,0,face='cry',ry=.7,noblink=1)
S.shot("That's why she laughed. She had introduced herself forty one times.",HL,cam((0,1.65,5.0),(0,1.4,0),43,(0,1.6,3.9),(0,1.45,0)),a17,sfx=[('laughed','heart'),('herself','heart')],hold=.5)
def a18(F):blue(F,1.7);k=F.at('took');q=ease(seg(k,-.15,.35));go=seg(F.at('go'),-.1,.5);F.who(REN,-.62,.1,face='sad' if k<0 else 'shock',ry=.6,pose='idle');F.who(YUK,.6,.0,face='sad' if k<0 else 'angry',ry=lerp(-.7,-.1,q),pose='hold' if k<0 else 'guard',hold=KS if k>.15 else None,hrx=1.55);aura(F,.6,-.2,'#c890ff',.8*seg(k,.1,.8))
S.shot('So I let go of the sword. And before I could stop her... she took it.',HL,cam((0,1.7,5.2),(0,1.35,0),43,(.2,1.6,4.3),(.2,1.4,0)),a18,sfx=[('go','thud',.5),('took','unsheathe'),('took','boom')],hold=.45)
def a19(F):
    t=F.t;q=ease(seg(t,.15,.75));blue(F,.6);dn=ein(seg(t,1.12,2.2));giant(F,1-seg(t,1.05,1.35),y=-1.6-13*dn,face='evil' if t<.95 else 'shock');[F.puff(xx,yy,-13,t-1.02-.09*j,'#3a2a5e',16,3.4,1.2,3+j,5.) for j,(xx,yy) in enumerate(((0,7.5),(-2.5,5),(2.5,5),(0,2.5),(-1.5,.5),(1.8,.5)))];[F.glow(-3.6+7.2*((i*i*.137+i*.31)%1),.5+9.5*((i*i*.271+i*.17+.35*(t-1.05))%1),-12.5,.12+.16*((i*.7)%1),('#c890ff','#7affc0','#ffffff')[i%3],.9*seg(t,1.05,1.2),1.7) for i in range(40) if t>1.05];z=lerp(1.5,-11,q);y=6.6*math.sin(math.pi*.62*q)*(1-ein(seg(t,1.1,1.9)));sw(F,YUK,lerp(.6,0,q),z,'raise' if t<.8 else 'slash',KP,q=seg(t,.8,1.0),y=y,ry=math.pi,face='fierce',sc=1.0+.9*q);slash(F,0,8.0,-13.0,(t-.78)*1.9,6.4,2.5,-.65,c='#c890ff',w=1.9,core='#ffffff');impact(F,t-.98,1.2);F.over=[.5 if t<.9 else 0] if not F.over else F.over
    [F.glow(lerp(.6,0,q)+math.sin(i)*.2,max(.3,y-.2*i),z+.4*i,.35,'#c890ff',.4,1.5) for i in range(8)]
S.shot('',HR,cam((0,1.8,8.0),(0,4.6,-6),52,(0,1.6,7.0),(0,5.6,-6),52),a19,sfx=[(.12,'whoosh'),(.78,'slash'),(.98,'boom'),(.98,'clang'),(1.05,'crash')],min=2.1)
def a20(F):key(F,k=.9);embers(F,30,c=('#c890ff','#e8d0ff','#ffd97a'));k=F.at('looked');F.who(YUK,0,-1.2,face='neutral',ry=math.pi*(1-ease(seg(k,-.4,.3))),noblink=1,hold=KS,hrx=2.6)
S.shot('When it was over, she turned round. And she looked at me like I was anybody.',HD,cam((0,1.8,5.2),(0,1.4,-1.2),43,(0,1.6,2.2),(0,1.5,-1.2)),a20,sfx=[(0,'wind',.8),('looked','heart'),('anybody','heart')],hold=.45)
S.shot('Sorry... do I know you?',HD,push(0,1.55,-1.2,2.8,2.4,42,.1),lambda F:(key(F,k=.9),F.who(YUK,0,-1.2,face='worried',talk=True)),voice='af_sarah',speed=.88,capc=YEL,sfx=[('know','heart')],hold=.6)
GRV=World('sunset',18);ground(GRV,'#5f8a4a');GRV.add(cherry(GRV.rng,5.2),-2.4,0,-3.2);GRV.add(grass_field(GRV.rng,12000,-9,9,-10,5,.26));hills(GRV,cols=('#7a6a5a','#6a5c50'));GRV.add(sphere(.62,'#7a5a3c',ROAD,14,.35),.35,0,-.3);GRV.sr=8
def a22(F):key(F,k=.8);petals(F,50);F.who(REN,-.65,.1,face='calm',ry=.5,pose='kneel');F.add(KS,T(.35,.75,-.3)@RX(math.pi)) if F.at('buried')<.2 else F.add(HILT,T(.35,.25,-.3)@RZ(.1));
S.shot('I buried that sword. Nobody is ever drawing it again.',GRV,cam((.1,1.8,5.0),(-.05,.95,0),43,(.1,1.6,4.2),(-.05,.95,0)),a22,sfx=[('buried','thud'),('again','bell',.5)],hold=.35)
S.shot('And the next morning, I made the soup.',HT,cam((0,1.65,5.0),(0,1.2,0),43,(0,1.6,4.2),(0,1.2,0)),lambda F:(key(F,k=.6),F.who(REN,-.5,-.3,face='smile',pose='hold',ry=.3),F.add(SOUP,T(-.36,.95,.28)),steam(F,-.36,1.2,.28),F.who(YUK,.75,-.2,face='worried',ry=-.6)),sfx=[('soup','pop')],hold=.25)
S.shot("Hi. I'm Ren. We've met.",HT,push(-.5,1.55,-.3,3.0,2.4,42,.2),lambda F:(key(F,k=.6),F.who(REN,-.5,-.3,face='happy' if F.at('met')>-.1 else 'smile+' if F.speaking() and int(F.t*9)%2 else 'smile',ry=.1,pose='wave')),speed=.92,sfx=[('met','sparkle',.5)],hold=.45)
S.shot("And she laughed. She didn't know why.",HT,push(.75,1.5,-.2,3.0,2.2,42,-.2),lambda F:(key(F,k=.7),F.who(YUK,.75,-.2,face='worried' if F.at('laughed')<-.1 else 'happy',ry=-.15)),sfx=[('laughed','sparkle'),('why','bell',.5)],hold=1.5)
