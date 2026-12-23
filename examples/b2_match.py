from props import *; from make import Story
S=Story('b2_match','In this town, one football match has lasted 100 years','block',music='sport',speed=1.0,desc='Nil nil since 1926. Nobody can leave until somebody scores.',tags=['football','in this town','VAR','funny','story','animation'])
S.proper=('leo','var')
L=dict(top='#e8453c',hat='side',hair='#2a1d14',badge='10',pants='#ffffff',sleeve='#c98f62',skin='#c98f62',shoes='#ffd23f');OLD=dict(top='#e8453c',hat='bald',hair='#e4e4ea',beard='#e4e4ea',badge='14',pants='#ffffff');GD=dict(top='#c23b3b',hat='cap',hatc='#5a4a3a',tash='#e4e4ea',hair='#e4e4ea',pants='#5a5f70',skin='#c98f62');REF=dict(top='#22242e',hat='short',hair='#1a1a1a',pants='#22242e',shoes='#111111',badge='REF');GK=dict(top='#7bdc3a',hat='bald',hair='#c8c8d0',beard='#c8c8d0',pants='#23283a',sleeve='#ffffff')
KID=[dict(top=c,hat=h,hair=q,hatc='#3f7bff') for c,h,q in(('#ffd23f','bun','#4a2a1a'),('#4d8dff','spiky','#e8b23a'),('#5fd38a','cap','#1a1a1a'))]
def mk(mood,seed=4):
    w=World(mood,seed);ground(w,'#4a9a3e');w.add(pitch());w.add(goal(),0,0,-20);st,cr=stand(w.rng,36,9);w.add(st,0,0,-26);w.crowd=[(c,0,-26,0) for c in cr]
    for sx in(-1,1):
        st,cr=stand(w.rng,36,7);w.add(st,sx*19,0,-6,ry=-sx*math.pi/2);w.crowd+=[(c,sx*19,-6,-sx*math.pi/2) for c in cr];w.add(floodlight(14),sx*21,0,-28)
    for i in(0,1,3,4):w.add(house(WALLS[i],ROOFS[i],w=3.2,h=2.2,d=2.6,lit='#ffd98a' if mood!='day' else None),-13+i*6.5,6.6,-37.5)
    w.add(join([box(9.6,4.4,.5,'#20242f',GLOSS,.1)]+[cyl(.3,8,'#8892a4',GLOSS).move(sx*3.6,-7) for sx in(-1,1)]),0,10.6,-41);w.add(box(24,.8,.12,'#ffffff').move(0,0,-24.2));clouds(w);w.add(grass_field(w.rng,36000,-7,7,-23,-3,.085,('#57b84b','#6cc95c','#4aa742')))
    for i,(a,b) in enumerate((('1 PIE LEFT','#d8463a'),('HOPE FC','#2f6bff'),('SINCE 1926','#23283a'),('PLEASE SCORE','#e08a00'))):w.sign(sign_tex(a,512,128,b,'#ffffff',radius=4),5.6,.78,-8.6+i*5.75,0,-24.1)
    w.sr=15;return w
D=mk('day');SU=mk('sunset',5);N=mk('night',6)
SB=[sign_tex([('HOME 0 - 0 AWAY','#ffffff',1.0),(f'MINUTE 52,594,{870+i}','#ffd23f',.8)],900,390,'#101420',radius=4) for i in range(8)];SG=sign_tex([('GOOOAL','#7be07b',1.4),('1 - 0','#ffffff',1)],900,390,'#101420',radius=4);SV=sign_tex([('VAR','#ffffff',1.5),('CHECKING...','#ffd23f',.8)],900,390,'#4a2f8f',radius=4);SO=sign_tex([('NO GOAL','#ffffff',1.3),('offside: 1 toenail','#ffd23f',.7)],900,390,'#c2262e',radius=4)
def board(F,t=None):F.sign(t or SB[int(F.t*2)%8],9.2,4.0,T(0,10.8,-40.7),GLOW)
def crowd(F,amp=.1,sp=7):
    for i,(m,x,z,r) in enumerate(F.world.crowd):F.add(m,T(x,amp*abs(math.sin(F.t*sp+i*1.3)),z)@RY(r))
def fl(F):F.light(0,9,-14,'#eaf2ff',26,3.0);F.light(-6,6,-9,'#cfe0ff',18,1.6);F.light(6,6,-9,'#cfe0ff',18,1.6)
PL=[(OLD,-2.2,-13),(dict(OLD,top='#3f7bff',badge='6',hat='long',hair='#d8d8e0',beard=None,skin='#e8b98a'),2.0,-14.5),(dict(OLD,top='#3f7bff',badge='9'),.3,-16)]
def players(F,ps='walk',f='sleep'):[F.who(p,x+math.sin(F.t*.5+i)*.4,z,pose=ps,face=f,sp=3,ph=i*.6,ry=.5*(-1)**i,noblink=1) for i,(p,x,z) in enumerate(PL)]
def g1(F):crowd(F,.03,2);board(F);players(F);F.who(GK,0,-19.6,pose='sleep',face='sleep',noblink=1);F.add(BALL,T(.6,.17,-12))
S.shot("In this town, one football match has been going for a hundred years.",D,(((0,8.5,5),(0,4.6,-24),50),((0,2.3,-3.5),(0,3.2,-24),50)),g1,sfx=[(0,'whistle',.8),('hundred','boom',.8)],hold=.2)
def g2(F):crowd(F,.03,2);board(F)
S.shot("It's still nil nil.",D,(((0,8,-20),(0,11.6,-41),44),((0,9,-24),(0,12.0,-41),42)),g2,sfx=[(0,'whoosh'),('nil','error',.7)],hold=.4)
RL=sign_tex([('NOBODY LEAVES','#ffffff',1),('UNTIL SOMEBODY','#ffffff',.8),('SCORES','#ffd23f',1.3)],560,400,'#b8302a',border='#ffffff')
def g3(F):q=F.t;F.who(KID[1],-.9,.2,pose='shrug',face='sad');F.who(KID[0],.95,.1,pose='sad',face='sad')
GT=World('day',7);ground(GT,'#8fae7a');GT.add(box(16,7,.6,'#a8583f').move(0,0,-1.6));GT.add(box(4.2,4.4,.2,'#3a4152').move(0,0,-1.25));GT.add(join([box(.10,4.2,.12,'#8892a4',METAL).move(-1.9+i*.38,0,-1.1) for i in range(11)]));GT.sign(RL,3.0,2.14,0,2.2,-.95);GT.add(box(1.3,.12,.16,'#ffcf33',METAL).move(0,1.7,-.95));GT.sr=6
S.shot("Nobody can leave until somebody scores. That's the rule.",GT,(((.5,1.8,6.6),(0,1.9,-1),44),((0,1.8,5.8),(0,1.85,-1),44)),g3,sfx=[('scores','thud'),('rule','boom',.7)])
def g4(F):crowd(F,.03,2);k=.5+.5*math.sin(F.t*4);F.who(OLD,0,-9,pose='float',face='worried' if F.at('still')<0 else 'deadpan',talk=False,dy=.05*k)
S.shot("See that guy? He came on as a sub in [1982|nineteen eighty two]. He's still warming up.",D,(((.5,1.5,-3.6),(0,1.25,-9),44),((0,1.5,-4.6),(0,1.3,-9),42)),g4,sfx=[(0,'swish'),('1982','bell',.5),('still','boing',.6)])
ST_=World('day',8);st,cr=stand(ST_.rng,16,6);ST_.add(st,0,0,0);ST_.crowd=[];ST_.add(box(40,.1,12,'#5a6a8a').move(0,-.05,5));clouds(ST_);ST_.sr=8
for m in cr:ST_.add(m.move(0,.35,-1.6))
RF=sign_tex([('ROW F','#ffffff',1),('home sweet home','#ffd23f',.55)],380,190,'#23283a',radius=8);ST_.sign(RF,1.15,.575,.78,.80,.58);
def g5(F):F.who(L,-.62,.95,pose='wave' if F.at('born')<0 else 'point',face='smile',talk=True)
S.shot("My name's Leo. I was born in row F.",ST_,(((-.1,1.6,6.0),(.1,1.35,0),44),((0,1.6,5.2),(.15,1.35,0),44)),g5,sfx=[('leo','pop'),('f','ding',.6)])
def g6(F):F.who(GD,.0,-13.9,pose='kick',q=eout(seg(F.at('corner'),-.3,.1)),face='happy');crowd(F,.2,8);F.add(BALL,T(.2+max(0,F.at('corner'))*3,.17+max(0,F.at('corner'))*4,-13.3))
S.shot("My grandad took a corner once. People still talk about it.",D,(((-.8,1.5,-8.4),(0,1.25,-14),44),((.2,1.5,-9.2),(0,1.25,-14),44)),g6,env=dict(sat=.2,tint=(1.1,1.0,.8),vig=.6),sfx=[('corner','kick'),('people','cheer',.6)],flash=.5)
PI=join([cyl(.42,.2,'#d89a4a',GLOSS,18,.5),cyl(.5,.06,'#e8b05c',GLOSS,18).move(0,.2),sphere(.44,'#e8b05c',GLOSS,16,.3).move(0,.24)])
SC_=World('indoor',3);SC_.add(room(7,3.6,6,'#cfe0f0','#8a7a6a'));SC_.add(table(1.5,.9,.8),0,0,-.4);SC_.add(cyl(.62,.5,'#e8edf4',METAL,20).move(0,.9,-.4).tone('#dfe6ee'));SC_.sign(sign_tex([('LAST PIE','#ffffff',1),('do not touch','#ffd23f',.6)],420,220,'#d8463a',radius=10),1.9,1.0,0,2.2,-2.9);SC_.sr=6
def g7(F):
    F.add(PI,T(0,1.42,-.4)@RY(F.t)@Sc(1.05));F.glow(0,1.65,-.1,1.1,'#ffe9a8',.35)
    for i in range(3):F.who(KID[i],(-1.25,1.25,1.95)[i],(.1,.0,-.8)[i],pose='hold',face='shock' if i!=1 else 'cry',ry=(.8,-.8,-.9)[i])
S.shot("We've got a school in here. We've got a hospital. We've got one pie left.",SC_,(((.3,2.0,6.0),(0,1.5,-.6),45),((0,1.9,4.6),(0,1.5,-.6),44)),g7,sfx=[('school','bell',.5),('hospital','siren',.2),('pie','sparkle',.7)])
def g8(F):crowd(F,.02,2);k=F.at('rolled');q=eout(seg(k,-.2,1.0));F.add(BALL,T(lerp(-2.2,.35,q),.17,lerp(-14.6,-13.4,q))@RZ(-q*14));F.who(L,0,-14.2,pose='idle' if q<.8 else 'scared',face='worried' if q<.8 else 'shock',ry=math.pi*0)
S.shot("Then last night, the ball rolled to me. Open goal.",SU,(((.5,1.6,-8.2),(-.1,1.1,-14),45),((.1,1.6,-9.0),(0,1.15,-14),43)),g8,sfx=[('ball','tick'),('open','heart'),('goal','heart')],hold=.3)
def g9(F):fl(F)
def g9(F):[F.add(m,T(x,0,z)@RY(r)) for m,x,z,r in F.world.crowd];F.who(L,0,-13.9,ry=math.pi,pose='idle',face='blank');F.add(BALL,T(0,.17,-14.6));F.who(GK,.9,-19.6,pose='sleep',face='sleep',noblink=1)
S.shot("The whole stadium stopped breathing.",SU,(((0,2.0,-9.2),(0,1.7,-20),48),((0,1.7,-10.6),(0,1.6,-20),46)),g9,sfx=[(0,'gasp'),('stopped','heart'),('breathing','heart')],hold=.6)
def g10(F):
    k=F.at('hit');q=seg(k,0,.6);crowd(F,.05+.35*(k>.6),12);p=(lerp(0,1.75,q),lerp(.17,1.45,q)+.4*math.sin(math.pi*q),lerp(-14.6,-20.9,q));F.add(BALL,T(*p)@RX(-F.t*20));F.who(L,-.25,-13.9,ry=math.pi,pose='kick',q=eout(seg(k,-.18,.05)),face='blank');F.who(GK,.9,-19.6,pose='sleep',face='sleep',noblink=1)
    if k>.6:F.shake=max(0,.6-(k-.6)*1.5)
S.shot("I hit it. Top corner.",SU,(((1.1,1.8,-10.4),(.3,1.5,-20),46),((1.3,1.6,-13.0),(.9,1.4,-20),46)),g10,sfx=[(0,'heart'),('hit','kick'),('corner','cheer',1.2)],hold=.35,lines=.6)
def g11(F):crowd(F,.45,13);board(F,SG);F.burst(-2,11,-32,F.t%2.2,40,speed=8,life=2.2,size=.25,seed=1,grav=4);F.burst(2.5,11,-32,(F.t+.8)%2.2,40,speed=8,life=2.2,size=.25,seed=9,grav=4);F.who(L,-.7,-13,pose='cheer',face='happy');F.who(GD,.75,-13,pose='cheer',face='cry')
S.shot("Goal! A hundred years. Grown men were crying. Grandad was crying.",SU,(((0,1.2,-7.2),(0,4.4,-20),54),((0,1.2,-8.2),(0,3.6,-20),54)),g11,sfx=[(0,'cheer',1.3),('years','cheer'),('grandad','bell',.6)],flash=.8)
OD=World('day',5);ground(OD,'#6fbf4f');OD.add(box(16,8,.6,'#a8583f').move(-9.6,0,-1.6));OD.add(box(16,8,.6,'#a8583f').move(9.6,0,-1.6));OD.add(box(4,3,.6,'#a8583f').move(0,5,-1.6));[OD.add(tree(OD.rng,5.5,True),x,0,z) for x,z in((-1.6,-9),(2.2,-12))];hills(OD);clouds(OD);OD.add(grass_field(OD.rng,9000,-4,4,-16,-2,.3));OD.sr=12
def g12(F):
    q=ease(seg(F.u,.0,.7))
    for sx in(-1,1):F.add(GD_,T(sx*(1.05+1.75*q),0,-1.2))
    F.who(L,0,1.5,ry=math.pi,pose='walk',face='blank',sp=5);F.glow(0,3.0,-3,5*q+.1,'#fff6d8',.35)
GD_=join([box(2.0,4.9,.16,'#3a4152')]+[box(.1,4.7,.2,'#8892a4',METAL).move(-.85+i*.34,.1) for i in range(6)])
S.shot("The gates started to open. I could see trees. Actual trees.",OD,(((0,1.7,7.8),(0,2.3,-2),46),((0,1.7,6.0),(0,2.3,-2),46)),g12,sfx=[('gates','creak'),('trees','sparkle',.8)],hold=.25)
def g13(F):crowd(F,.0,1);F.who(REF,0,-13,pose='think',face='worried' if F.at('finger')>-.2 else 'neutral')
S.shot("And then the referee put his finger to his ear.",SU,(((0,1.6,-7.4),(0,1.4,-13),42),((0,1.65,-9.7),(0,1.55,-13),40)),g13,mood='dusk',sfx=[(0,'thud'),('finger','heart'),('ear','heart')],hold=.4)
def g14(F):crowd(F,0,1);board(F,SV);F.who(L,0,-13,pose='scared',face='scream')
S.shot("No. No, no, no. Please.",SU,(((0,1.3,-7.6),(0,4.2,-20),54),((0,1.3,-8.4),(0,3.4,-20),54)),g14,mood='dusk',sfx=[(0,'error'),('please','heart')],hold=.3)
def g15(F):crowd(F,0,1);board(F,SO);F.who(L,-.7,-13,pose='sad',face='cry',noblink=1);F.who(GD,.75,-13,pose='sleep',face='sleep',rot=1.45*bounce(seg(F.at('toenail'),0,.5)),noblink=1)
S.shot("Offside. By a toenail.",SU,(((0,1.4,-6.9),(0,3.5,-20),54),((0,1.4,-7.5),(0,3.4,-20),54)),g15,mood='dusk',sfx=[(0,'boom',1.1),(.1,'groan',1.2),('toenail+0.35','thud')],hold=.6)
def g16(F):F.who(L,-.62,.95,pose='shrug',face='deadpan',talk=True)
S.shot("Anyway. Row F, if you need me. We kick off again in five.",ST_,(((0,1.6,6.8),(.14,1.35,0),45),((.05,1.6,6.1),(.14,1.35,0),45)),g16,mood='sunset',sfx=[('row','pop'),('five','whistle',.8)],hold=.7)
