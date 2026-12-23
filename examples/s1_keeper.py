from props import *; from make import Story
S=Story('s1_keeper','He REFUSED to dive... until this','stick',music='sport',speed=1.09,desc='A goalkeeper who never moves on penalties. There is a real reason it works.',tags=['football','goalkeeper','penalty','story','animation'])
K=dict(top='#ff8a1f',num='1',gloves='#3ad17a',pants='#1d2130',hat='beanie',hatc='#2c2f3a',tash='#a9a9b3',fat=.27)
ST=dict(top='#4a6dff',num='9',pants='#ffffff',hat='spiky',hair='#e8b23a');ST2=dict(top='#4a6dff',num='10',pants='#ffffff',hat='spiky',hair='#3a2418')
MG=dict(top='#23283a',tie='#c23b3b',pants='#23283a',hat='bun',hair='#7a4a2a',fat=.30);Y=dict(top='#ff8a1f',num='13',gloves='#ffffff',pants='#1d2130',hat='spiky',hair='#5a3520');SC=dict(top='#f4f6fa',tie='#3a6ea5',specs=1,hat='bun',hair='#c9c9d2',pants='#4a4f5e')
def mk(mood,seed=4):
    w=World(mood,seed);ground(w,'#4a9a3e');w.add(pitch());w.add(goal(),0,0,-20);st,cr=stand(w.rng,34,8);w.add(st,0,0,-26);w.crowd=[(c,0,-26,0) for c in cr]
    for sx in(-1,1):
        st,cr=stand(w.rng,34,6);w.add(st,sx*19,0,-6,ry=-sx*math.pi/2);w.crowd+=[(c,sx*19,-6,-sx*math.pi/2) for c in cr];w.add(floodlight(13),sx*20,0,-27)
    w.add(box(24,.8,.12,'#ffffff').move(0,0,-24.2))
    for i,(a,b) in enumerate((('SAVE IT','#d8463a'),('PIES £2','#2f6bff'),('VOIDZ FC','#23283a'),('DIVE!!','#e08a00'))):w.sign(sign_tex(a,512,128,b,'#ffffff',radius=4),5.6,.78,-8.6+i*5.75,0,-24.1)
    clouds(w);w.add(grass_field(w.rng,42000,-7,7,-23,-3,.085,('#57b84b','#6cc95c','#4aa742')));w.sr=14;return w
D=mk('day');N=mk('night',5)
def crowd(F,amp=.12,sp=7):
    for i,(m,x,z,r) in enumerate(F.world.crowd):F.add(m,T(x,amp*abs(math.sin(F.t*sp+i*1.3)),z)@RY(r))
def fl(F):
    for sx in(-1,1):
        for i in range(4):F.glow(sx*20-.9+i*.6,13.7,-26.7,1.5,'#fff6d8',.55,1.4)
    F.light(0,9,-14,'#eaf2ff',26,3.4);F.light(-6,6,-10,'#cfe0ff',18,1.8);F.light(6,6,-10,'#cfe0ff',18,1.8)
SP=(0,.17,-15.4)
def ball(F,t,to,frm=SP,d=.42,arc=.5):
    if t<0:F.add(BALL,T(*frm));return False
    q=clamp(t/d);p=[lerp(frm[i],to[i],q) for i in range(3)];p[1]+=arc*math.sin(math.pi*q)
    if q>=1:k=t-d;p[1]=max(.17,to[1]-7*k*k);p[2]-=.0
    F.add(BALL,T(*p)@RX(-t*22));return q>=1
def a1(F):
    crowd(F);t=F.at('refuses')-.05;hit=ball(F,t,(1.75,1.35,-20.9));F.who(K,0,-19.6,pose='cross',face='deadpan');q=clamp(t/.15+.8);F.who(ST,-.55,-14.4,pose='kick' if t>-.15 else 'ready',face='angry',q=q)
S.shot("This goalkeeper refuses to dive.",D,(((0,1.7,-9.6),(0,1.25,-20),40),((0,1.5,-11.2),(0,1.15,-20),38)),a1,sfx=[(0,'whistle',.7),('refuses','kick'),('dive','groan',.8)],hold=.25)
def a2(F):crowd(F,.05);F.who(K,0,-19.6,pose='cross',face='deadpan',ht=.0);F.add(BALL,T(1.2,.17,-20.6))
S.shot("Every single penalty, he just stands there. Arms folded.",D,(((1.6,1.5,-15.6),(0,1.25,-19.6),44),((.5,1.6,-16.8),(0,1.35,-19.6),42)),a2)
def a3(F):
    crowd(F);t1,t2=F.at('goal'),F.at('goal',2);F.who(K,0,-19.6,pose='cross',face='deadpan' if F.at('blink')<0 else 'blink')
    if t2<-.35:ball(F,t1+.35,(-1.8,1.4,-20.8))
    else:ball(F,t2+.35,(1.8,.5,-20.8))
S.shot("Left corner? Goal. Right corner? Goal. He doesn't even blink.",D,(((0,1.3,-13.6),(0,1.15,-20),42),((0,1.4,-15.2),(0,1.25,-20),40)),a3,sfx=[('goal-0.3','kick'),('goal','groan',.6),('right','kick',.0),('blink','ding',.5)])
F1=dict(top='#d8463a',hat='cap',hatc='#ffffff',fat=.32);F2=dict(top='#ffd23f',hat='spiky',hair='#222222');F3_=dict(top='#5fd38a',hat='beanie',hatc='#7a3fd0')
def a4(F):
    crowd(F,.25,11)
    for i,(sp,x,z,f) in enumerate(((F1,7.05,-23.0,'angry+'),(F2,8.05,-22.6,'scream'),(F3_,9.0,-23.1,'cry'))):F.who(sp,x,z,pose='cheer' if i!=2 else 'scared',face=f,ph=i*.4)
S.shot("The fans go absolutely mad.",D,(((8,1.9,-16.6),(8,1.55,-23),44),((8,1.8,-17.6),(8,1.6,-23),42)),a4,sfx=[(0,'cheer',.9)])
def a5(F):crowd(F,.05);F.who(MG,-.55,-9,pose='pointup' if int(F.t*3)%2 else 'cheer',face='scream',ph=.3);F.who(K,.85,-9.4,pose='cross',face='deadpan',look=-.6)
S.shot("His manager screams at him to pick a side. Any side.",D,(((.5,1.7,-3.4),(.1,1.3,-9),43),((.1,1.6,-4.4),(.1,1.35,-9),41)),a5,sfx=[(0,'whoosh',.6)])
def a6(F):F.who(K,0,-9,pose='cross',face='deadpan',talk=True)
S.shot("And he says one word. No.",D,(((0,1.7,-6.1),(0,1.55,-9),42),((0,1.75,-7.2),(0,1.7,-9),40)),a6,sfx=[('no','boom',.8)],hold=.3)
BW=World('day',6);ground(BW,'#4a9a3e');BW.add(bench('#5a6a8a'),0,0,0);BW.add(box(5,2.6,.15,'#cfd8e6').move(0,0,-1.2));BW.add(box(5.2,.12,2.4,'#8fa3bd').move(0,2.6,-.2));BW.sign(sign_tex('SUBS',300,120,'#23283a','#ffffff'),1.3,.5,0,1.75,-1.1);clouds(BW);BW.sr=6
def a7(F):F.who(K,0,.12,y=.12,pose='sit',face='deadpan');F.puff(0,2.1,.2,F.t-.3,'#ffffff',5,.25)
S.shot("So they drop him.",BW,(((0,1.5,5.4),(0,1.15,0),42),((0,1.4,4.6),(0,1.15,0),42)),a7,sfx=[('drop','thud')])
def a8(F):
    crowd(F,.1);fl(F);k=F.at('hurt');F.who(Y,.0,-18.6,pose='sleep' if k>-.3 else 'save',face='cry' if k>-.3 else 'worried',rot=lerp(0,1.45,eout(seg(k,-.35,0))),py=.3);F.who(MG,-1.35,-18.2,pose='scared' if k>-.3 else 'cross',face='shock')
S.shot("Then, the cup final. It goes to penalties. And their new keeper gets hurt.",N,(((0,3.4,-8),(0,1.8,-20),46),((0,1.6,-13.4),(0,.95,-18.6),42)),a8,sfx=[(0,'cheer',.6),('hurt','thud'),('hurt+0.2','gasp')],flash=.6)
def a9(F):crowd(F,.06);fl(F);F.who(K,0,-12+F.t*1.6,pose='walk',face='deadpan',sp=7);[F.glow(0,1.4,-16,3.2,'#ffe9b0',.28)]
S.shot("Guess who walks back on.",N,(((0,.7,-5.0),(0,1.35,-11),44),((0,.9,-5.4),(0,1.4,-10),42)),a9,sfx=[(0,'riser',.7),('walks','step'),('back','step'),('on','step')],hold=.25)
def a10(F):
    crowd(F,.1);fl(F);t=F.at('ball')-.1;h=F.at('hits');hit=t>.0;F.who(K,0,-19.5,pose='cross' if h<0 else 'shrug',face='deadpan' if h<0 else 'shock' if h<.6 else 'deadpan',ht=0 if h<0 else .5*math.exp(-h*4)*math.cos(h*18))
    if h<0:q=seg(h,-.45,0);F.add(BALL,T(0,lerp(.17,1.7,q),lerp(-15.4,-19.1,q)) if h>-.45 else T(*SP))
    else:F.add(BALL,T(.2+h*2.2,max(.17,1.7+2.4*h-7*h*h),-19.1+h*3.5)@RX(h*9));F.burst(0,1.8,-19,h,10,('#ffffff','#ffd23f'),2.4,.5,.07)
    F.shake=max(0,.8-h*3) if h>0 else 0
S.shot("First penalty. He stands still. The ball goes straight down the middle, and hits him in the face. Saved.",N,(((0,1.4,-11.4),(0,1.2,-19.6),42),((0,1.5,-15.0),(0,1.35,-19.6),42)),a10,sfx=[(0,'whistle',.6),('hits-0.42','kick'),('hits','thud'),('saved','cheer')],hold=.25)
def a11(F):
    crowd(F,.25,10);fl(F);h=F.at('saved')+.15;F.who(K,0,-19.5,pose='hold' if h>0 else 'cross',face='deadpan');q=seg(h,-.4,0);F.add(BALL,T(0,lerp(.17,1.0,q),lerp(-15.4,-19.2,q)))
S.shot("Second one. Middle again. Saved.",N,(((1.4,1.2,-15.0),(0,1.1,-19.6),44),((.6,1.3,-16.4),(0,1.2,-19.6),42)),a11,sfx=[('middle','kick'),('saved','cheer')],lines=.8)
CL=World('office',8);CL.add(room(6,3.6,5,'#dfe7ee','#a8b0bc'));CL.sr=7
CH=sign_tex([('286 PENALTIES','#ffffff',1),('keepers dive: 94%','#ffd23f',1),('shot down the middle: 29%','#7be07b',1)],720,470,'#22403a',border='#b98650',radius=8);CL.sign(CH,2.7,1.76,0,1.35,-2.4)
def a12(F):
    F.who(SC,-.95,-.9,sc=.72,pose='point',face='smile',talk=True,flip=False);F.who(K,.95,-.8,sc=.72,pose='cross',face='smug')
S.shot("See, the old man had done his homework. Scientists watched [286|two hundred and eighty six] penalties.",CL,(((0,1.8,5.0),(0,1.6,-1.6),46),((0,1.8,4.5),(0,1.65,-1.8),45)),a12,sfx=[(0,'whoosh',.6),('scientists','blip')],flash=.7)
S.shot("Keepers dived almost every time. But more than a quarter of the shots went straight down the middle.",CL,(((0,1.85,4.6),(0,1.62,-2.4),44),((0,1.85,4.0),(0,1.62,-2.4),43)),None,sfx=[('dived','swish'),('quarter','ding')])
def a13(F):
    crowd(F,.05);fl(F)
    for i,x in enumerate((-1.45,.05,1.5)):k=F.t*1.1-i*.28;q=ease(seg(k%1.5,0,.5));F.who(dict(Y,num=str(12+i),top=('#d8463a','#7a3fd0','#2f9ed8')[i]),x+(q*.35 if i%2 else -q*.35),-18.8+i*.2,pose='dive' if q>.05 else 'ready',face='scream',rot=(-1.2 if i%2 else 1.2)*q,py=.7)
S.shot("They dive because standing still looks lazy.",N,(((0,1.7,-9.6),(0,1.2,-19),44),((0,1.6,-10.4),(0,1.2,-19),43)),a13,sfx=[('dive','swish'),('still','swish'),('lazy','error',.7)])
def a14(F):fl(F);crowd(F,.04);F.who(ST2,0,-14.2,pose='hips',face='smug',talk=False);F.add(BALL,T(.7,.17,-13.8))
S.shot("Last penalty. But this striker has worked it out. So he aims for the corner.",N,(((.9,1.5,-10.6),(0,1.45,-14.2),42),((.3,1.6,-11.6),(0,1.6,-14.2),38)),a14,sfx=[(0,'heart'),('but','heart'),('worked','heart'),('aims','riser',.7)])
def a15(F):
    crowd(F,.03);fl(F);k=F.at('dives');q=eout(seg(k,-.25,.35));F.who(K,q*1.55,-19.5,y=q*.35,pose='dive' if q>.02 else 'ready',face='scream' if q>.02 else 'angry',rot=-1.12*q,py=.8);b=seg(k,-.35,.18)
    p=(lerp(0,2.05,b),lerp(.17,1.35,b),lerp(-15.4,-19.2,b));k2=k-.18
    if k2>0:p=(2.05+k2*1.7,1.35+1.6*k2-5*k2*k2,-19.2+k2*3)
    F.add(BALL,T(*p)@RX(-F.t*14));F.shake=max(0,.6-k2*2) if k2>0 else 0
    if k2>0:F.burst(2.0,1.35,-19,k2,16,('#ffffff','#ffd23f','#3ad17a'),4,.8,.08)
S.shot("And for the first time in his life... the keeper dives.",N,(((0,1.3,-13.2),(0,1.15,-19.6),43),((.5,1.1,-14.6),(.55,1.1,-19.6),43)),a15,sfx=[(0,'heart'),(.8,'heart'),('dives-0.35','kick'),('dives+0.18','thud'),('dives+0.25','cheer',1.2)],hold=.9)
def a16(F):
    crowd(F,.35,12);fl(F);F.who(K,0,-14,pose='cross',face='deadpan' if F.t<.9 else 'smug');F.who(MG,-1.15,-14.5,pose='cheer',face='cry');F.who(Y,1.15,-14.5,pose='cheer',face='happy',ph=.4);F.burst(-1.5,3.4,-15,F.t,40,speed=4,life=2.4,seed=2,grav=3);F.burst(1.5,3.4,-15,F.t-.25,40,speed=4,life=2.4,seed=8,grav=3)
S.shot("Saved. Then he folded his arms again.",N,(((0,1.7,-8.6),(0,1.5,-14),44),((0,1.7,-10.2),(0,1.55,-14),40)),a16,sfx=[(0,'cheer',1.1),('folded','ding',.6)],hold=.7)
