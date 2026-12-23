from props import *; from make import Story
S=Story('s5_lighthouse','Why is there a lighthouse in the DESERT?','stick',music='wonder',speed=1.1,desc='He lights it every night. Nobody knows why. Then he misses one.',tags=['mystery','story','animation','plot twist','creepy'])
O=dict(top='#f0b429',hat='captain',beard='#eef0f4',pants='#2c3a5a',buttons='#7a4a1a',fat=.27);GR=dict(top='#38a3d8',hat='hairlong',hair='#c4502a',pants='#5a3f86')
T1=dict(top='#ff6fa0',hat='cap',hatc='#ffffff',fat=.31);T2=dict(top='#7ad06a',hat='spiky',hair='#2a2a33',specs=1)
def dune(r,s,h,c):m=sphere(s,c,GRASS,26,h/s,14);m.v[:,0]*=1.5;return m
def lh():
    ms=[];y=0;R0=1.9
    for i in range(6):r0=lerp(1.9,1.15,i/6);r1=lerp(1.9,1.15,(i+1)/6);ms.append(cyl(r0,1.9,'#f4efe6' if i%2 else '#d8463a',0,26,r1).move(0,y));y+=1.9
    ms+=[cyl(1.7,.2,'#3a4152',GLOSS,26).move(0,y),cyl(.95,1.3,'#ffe9a8',METAL,18).move(0,y+.2),cone(1.35,1.0,'#d8463a',GLOSS,22).move(0,y+1.5),sphere(.14,'#ffd23f',METAL,8).move(0,y+2.55),box(.9,1.8,.2,'#6a4a30',GLOSS,.03).move(0,0,1.80),box(1.15,2.0,.12,'#fff8e8').move(0,0,1.76)]+[tube((1.55*math.cos(a),y+.2,1.55*math.sin(a)),(1.55*math.cos(a),y+.8,1.55*math.sin(a)),.03,'#3a4152') for a in np.arange(14)*TAU/14]+[lathe([(1.52,y+.78),(1.58,y+.78),(1.58,y+.84),(1.52,y+.84)],26,'#3a4152')]+[window(.4,.6,'#5a87b8').at(T(0,yy,rr)) for yy,rr in((4.3,1.62),(7.6,1.42))];return join(ms)
LH=lh();LY=12.25
def mk(mood,seed=2):
    w=World(mood,seed);ground(w,'#e8c07a');r=w.rng;w.add(LH)
    for i in range(14):a=r.uniform(0,TAU);d=r.uniform(26,85);w.add(dune(r,r.uniform(9,18),r.uniform(1.5,5),('#e8c07a','#dfb36a','#f0cb88')[i%3]),math.cos(a)*d,-.6,math.sin(a)*d)
    for i in range(16):a=r.uniform(0,TAU);d=r.uniform(6.5,26);w.add(cactus(r.uniform(1.4,2.8)),math.cos(a)*d,0,math.sin(a)*d,ry=r.uniform(0,3))
    for i in range(22):a=r.uniform(0,TAU);d=r.uniform(4,20);w.add(sphere(r.uniform(.12,.4),'#b98f5c',0,8,.7),math.cos(a)*d,0,math.sin(a)*d)
    if mood=='desert':clouds(w,4)
    w.sr=17;return w
DY=mk('desert');SU=mk('sunset');NI=mk('night')
def beam(F,on=1,a=None,k=1):
    a=F.t*.9 if a is None else a;F.glow(0,LY,0,2.6,'#fff0b0',.9*on,1.6);F.glow(0,LY,0,6,'#ffd98a',.22*on)
    for s in(0,math.pi):
        for i in range(26):d=1.4+i*1.25;F.glow(math.sin(a+s)*d,LY-.012*d*d*k*.4,math.cos(a+s)*d,.55+i*.13,'#fff0bf',.17*on*(1-i/28))
    F.light(0,LY+1,0,'#ffe9b0',20,2.2*on)
S.shot("There's a lighthouse in the middle of the desert.",DY,(((-9,2.2,21),(0,6.6,0),52),((-6,3.0,18),(0,6.6,0),50)),None,sfx=[(0,'wind'),('lighthouse','bell',.6)],hold=.25)
POS=sign_tex([('SEA','#ffffff',1.2),('600 MILES','#ffe27a',1)],340,200,'#2f6bb0',radius=8)
PS=mk('desert',5);post_sign(PS,POS,1.5,.88,0,8,1.5)
S.shot("The sea is six hundred miles away.",PS,(((.7,1.7,12.4),(0,2.0,8),42),((.3,1.7,11.6),(0,1.95,8),42)),lambda F:F.who(T2,-1.0,7.4,pose='think',face='worried'),sfx=[('six','thud',.7)])
def e3(F):beam(F,ease(seg(F.at('lights'),-.2,.5)));F.stars(90);F.who(O,1.0,3.4,pose='pointup',face='smile')
S.shot("But every single night, this old man climbs up, and lights it.",SU,(((3.6,1.2,14),(0,6.4,0),58),((3.0,1.3,11.8),(.1,6.0,0),58)),e3,mood='dusk',sfx=[('climbs','step'),('climbs+0.3','step'),('up','step'),('lights','thud'),('lights+0.05','sparkle',.7)],hold=.3)
DUCK=join([sphere(.26,'#ffd23f',GLOSS,14,.8).move(0,.2),sphere(.17,'#ffd23f',GLOSS,12).move(0,.5,.1),cone(.07,.16,'#ff8a2a',GLOSS,6).at(T(0,.48,.24)@RX(1.57))]+[sphere(.03,'#111111',GLOSS,6).move(sx*.08,.55,.24) for sx in(-1,1)])
def e4(F):
    F.who(T1,-1.25,6,pose='laugh',face='happy');F.who(GR,-.45,5.5,pose='laugh',face='happy',ph=.4);F.who(O,1.05,6,pose='hold',face='neutral' if F.at('duck')<0 else 'smile');q=back(seg(F.at('rubber'),0,.3));F.add(DUCK,T(1.05,1.02,6.25)@Sc(max(.001,q)*1.2))
S.shot("The tourists think it's hilarious. They buy him a little rubber duck.",DY,(((.0,1.6,13.4),(0,1.6,5.6),44),((-.1,1.6,12.6),(-.1,1.55,5.6),43)),e4,sfx=[('hilarious','boing',.7),('duck','pop')])
def e5(F):F.who(O,-.9,2.9,pose='idle',face='deadpan',sc=.95);[F.who(dict(O,top=c,hat=h,hatc='#4a3a2a'),.05+i*.85,3.0-i*.2,pose='cross',face='deadpan',ph=i,sc=.95) for i,(c,h) in enumerate((('#a8a49a','captain'),('#8f8b82','top')))]
S.shot("His grandad did it. And his grandad's grandad. Not one of them ever saw a ship.",DY,(((0,1.7,9.2),(.05,1.5,2.8),44),((0,1.7,8.4),(.05,1.5,2.8),43)),e5,env=dict(sat=.18,tint=(1.10,1.0,.80),vig=.6),sfx=[(0,'whoosh',.6),('grandad\'s','pop'),('ship','error',.5)],flash=.5)
PL=World('dusk',4);PL.add(box(6,7,.3,'#e9e2d4').move(0,-1,-.3));PL.add(box(2.9,1.5,.12,'#6a4a30',0,.04).move(0,1.2,0));PL.sign(sign_tex('NEVER MISS\nA NIGHT',620,310,'#7a5638','#ffe9b8',border='#4a3220',font_='special-elite',radius=6),2.7,1.35,0,1.28,.07);PL.sr=5
S.shot("There's one rule, carved over the door. Never miss a night.",PL,(((.3,1.9,8.2),(0,1.95,0),42),((0,1.9,7.2),(0,1.95,0),42)),lambda F:F.light(1.2,3.0,1.8,'#ffb86a',5,2.4+.4*math.sin(F.t*13)),sfx=[('never','boom')],hold=.3)
IN=World('indoor',5);IN.add(room(5,5,5,'#cfc4b0','#8a7a66',skirt='#a89a84'));IN.add(stairs(10,1.6,.24,.34,'#a8906e','#6a7a8a'),0,0,-.0);IN.sr=6
def e7(F):
    k=F.at('falls');q=seg(k,-.2,.35);F.who(O,lerp(.0,.55,q),lerp(-.4,1.2,q),y=lerp(.72,0,bounce(q)),pose='sit' if q>=1 else 'dive' if q>0 else 'walk',face='cry' if q>=1 else 'shock' if q>0 else 'neutral',rot=-6.28*eout(q) if 0<q<1 else 0,sp=5);F.puff(.55,.1,1.3,k-.3,n=8);F.shake=.5*max(0,1-abs(k-.35)*4)
S.shot("Then one evening, he falls. And he can't climb the stairs.",IN,(((.2,1.9,6.6),(.1,1.4,0),46),((.2,1.7,5.6),(.2,1.2,.4),44)),e7,mood='dusk',sfx=[('falls','slide',.5),('falls+0.3','thud'),('climb','groan',.0)],hold=.25)
S.shot("The sun goes down. And for the first time in two hundred years, the light stays off.",SU,(((6,1.6,19),(0,6.6,0),52),((4.5,1.8,17),(0,6.6,0),51)),lambda F:(F.stars(120,a=.9*F.u),F.env.update(expo=lerp(1.0,.62,F.u))),mood='dusk',sfx=[('light','heart'),('stays','heart'),('off','thud')],hold=.45)
SAND=[dune(None,3.4+i*.5,.55+.1*i,'#c9a062') for i in range(4)]
def waves(F,amp=1.,z0=-4):
    for i in range(16):a=i*2.399;x=math.cos(a)*(3+i*1.1);z=z0-math.sin(a)*(3+i*1.0)-3;F.add(SAND[i%4],T(x+math.sin(F.t*.8+i)*.8,-.42+amp*.5*math.sin(F.t*1.9+i*1.7),z))
NN=World('night',6);ground(NN,'#caa468');[NN.add(dune(None,14,4,'#b8935a'),x,-1,z) for x,z in((-24,-44),(18,-50),(34,-34),(-38,-30))];NN.sr=16;NV=dict(expo=1.45,sunc=('#b9ccff',.75))
def e9(F):waves(F,.25+.9*F.u);F.stars(150);F.who(GR,.3,3.0,pose='scared' if F.at('water')>-.4 else 'idle',face='worried' if F.at('water')<-.2 else 'shock')
S.shot("Then the sand starts to move. Not like wind. Like water.",NN,(((-.6,1.6,8.0),(.1,1.35,0),46),((.1,1.5,7.0),(.1,1.3,0),46)),e9,env=NV,sfx=[(0,'wind',.7),('sand','riser',.5),('water','splash',.7)],hold=.3)
def ship():
    ms=[];n=14
    for i in range(n):
        z=lerp(-7,7,(i+.5)/n);w=3.4*(1-max(0,(z-1.5)/6.2)**2.0)**.5 if z>1.5 else 3.4*(1-.12*max(0,(-z-4)/3));y=0+max(0,(z-3)*.24);ms.append(box(max(.35,w),2.6+max(0,z-2)*.16,1.06,('#5a3a2a','#6b4632')[i%2],0,.05).move(0,y,z));ms.append(box(max(.4,w)+.16,.2,1.06,'#d8a848').move(0,y+2.55+max(0,z-2)*.16,z))
    ms+=[box(2.7,1.7,2.6,'#6b4632',0,.05).move(0,2.6,-5.3),box(2.9,.18,2.8,'#d8a848').move(0,4.3,-5.3)]+[window(.6,.7,'#ffd98a','#d8a848',GLOW).move(sx*.7,3.0,-3.98) for sx in(-1,1)]
    for z,h in((2.6,8.2),(-1.6,9.6)):
        ms.append(cyl(.16,h,'#4a3022',0,8).move(0,2.5,z))
        for j in range(3):
            y=4.4+j*2.0;w=4.6-j*.9
            if y<h+1.6:ms+=[tube((-w/2,y+1.65,z),(w/2,y+1.65,z),.07,'#4a3022')]+[box(w/5.02,1.62,.07,'#d8d2c2').at(T((k-2)*w/5,y,z+.32*math.cos((k-2)*.62))@RY((k-2)*.22)) for k in range(5)]
    ms+=[tube((0,3.8,6.8),(0,5.2,9.6),.10,'#4a3022')]+[sphere(.2,'#ffd98a',GLOW,8).move(sx*.5,3.7,7.0) for sx in(-1,1)];return join(ms)
SH=ship()
def e10(F):
    k=F.at('enormous');waves(F,1.);F.stars(120);z=lerp(-38,-24,F.u);q=ease(seg(k,-.6,1.4));F.add(SH,T(3,-1.0+.35*math.sin(F.t*1.2),z)@RY(-.12)@RZ(.04*math.sin(F.t*1.1))@Sc(1.25));F.env['fog']=('#26356e',10,lerp(30,80,q));[F.glow(3+sx*.7,3.7,z+9,1.4,'#ffcf7a',.8*q) for sx in(-1,1)];F.shake=.35*seg(k,0,.3)*max(0,1-k*.5) if k>0 else 0
S.shot("And out in the dark, something enormous blows its horn.",NN,(((-1.5,1.4,7),(2.0,4.2,-22),48),((-1.2,1.5,5.5),(2.6,5.2,-24),48)),e10,env=NV,sfx=[('enormous','riser',.5),('blows','shiphorn',1.3),('horn','boom')],hold=.9)
IN2=World('dusk',5);IN2.add(stairs(24,1.7,.24,.34,'#a8906e','#6a7a8a'));IN2.add(join([box(.2,12,10,'#a99a88').move(sx*1.5,0,-4) for sx in(-1,1)]+[window(.6,.9,'#ffb27a','#e8dcc4',GLOW).at(T(-1.39,2.2+i*1.7,-1.6-i*2.4)@RY(math.pi/2)) for i in range(3)]+[box(3.2,14,.2,'#9a8c7a').move(0,0,-8.6)]));IN2.sr=8
def e11(F):n=(F.t*1.5+.3)/.34;F.who(GR,.12*math.sin(F.t*9),-n*.34,y=.24*math.ceil(n),pose='run',face='scream');F.light(0,3.4+n*.24,1.6-n*.34,'#ffcf8a',7,1.7)
def k11(t,u):n=(t*1.5+.3)/.34;return ((.3,2.0+n*.24,4.6-n*.34),(0,1.15+n*.24,-n*.34),46)
S.shot("A girl who was laughing that morning runs up all three hundred steps.",IN2,k11,e11,sfx=[(.2+i*.22,'step') for i in range(16)],lines=.5)
LT=World('night',8);LT.add(cyl(2.4,.2,'#4a5164',0,30));LT.add(cyl(.5,.9,'#8e99ab',METAL,20).move(0,.2,-.9));LT.add(join([tube((2.3*math.cos(a),.2,2.3*math.sin(a)),(2.3*math.cos(a),3.6,2.3*math.sin(a)),.05,'#2a2f3e') for a in np.arange(12)*TAU/12]));LT.add(join([box(.3,.7,.24,'#3a4152',GLOSS,.03).move(1.05,.2,-.5)]));LT.sr=5
def e12(F):
    k=F.at('switch');on=k>0;F.stars(140);F.who(GR,.35,-.2,y=.2,pose='point' if not on else 'cheer',face='angry' if not on else 'shock');F.add(sphere(.55,'#fff4c8' if on else '#6a7488',GLOW if on else METAL,20),T(0,1.65,-.9));F.add(tube((0,0,0),(0,.42,0),.05,'#e8453c',GLOSS),T(1.05,.85,-.5)@RZ(-.7 if on else .7))
    if on:F.glow(0,1.65,-.7,3.2,'#fff0b8',.7,1.3);F.light(0,2.6,-2.2,'#ffe9b0',10,2.0);F.flash=max(0,.8-k*5)
S.shot("And throws the switch.",LT,(((.2,1.7,4.6),(.2,1.55,-.6),46),((.3,1.7,4.0),(.2,1.6,-.6),45)),e12,sfx=[('switch','thud'),('switch+0.05','boom'),('switch+0.1','sparkle')],hold=.45)
VI=World('night',9);ground(VI,'#caa468');[VI.add(house(WALLS[i%7],ROOFS[i%5],lit='#ffd98a'),x,0,z,ry=r_) for i,(x,z,r_) in enumerate(((-5.2,-2,.5),(5.4,-1,-.5),(-6.4,-8,.7),(6.6,-7.5,-.6)))];VI.sr=18
def e13(F):
    waves(F,1.1,-8);F.stars(100);z=lerp(-30,-17,F.u);k=F.at('ship');F.add(SH,T(0,-.9+.3*math.sin(F.t*1.3),z)@RZ(.05*math.sin(F.t*1.2))@Sc(1.2));q=1 if k>-.3 else seg(k,-.8,-.3)
    for i in range(20):u=i/19;F.glow(lerp(-9,0,u),lerp(15,5,u),lerp(8,z+4,u),lerp(.8,3.0,u),'#fff0bf',.20*q)
    F.light(0,8,z+13,'#fff0c8',24,5*q);F.light(0,4,z+12,'#fff0c8',16,3*q)
S.shot("And the light lands on a ship. Sailing through the sand. Heading straight for the town.",VI,(((0,1.3,13),(0,4.0,-14),52),((0,1.2,11.5),(0,4.6,-14),52)),e13,env=NV,sfx=[('lands','boom'),('sailing','splash'),('straight','shiphorn',.8)],hold=.3,flash=.4)
def e14(F):
    waves(F,1.0,-8);F.stars(100);q=ease(F.u);F.add(SH,T(lerp(0,7.5,q),-.9+.3*math.sin(F.t*1.3),lerp(-15,-13,q))@RY(lerp(.2,1.45,q))@RZ(lerp(0,-.16,math.sin(math.pi*q)))@Sc(1.2));F.light(4,8,-2,'#fff0c8',26,4);F.shake=.3*(1-q);F.puff(lerp(0,6,q),.3,-9,F.t%.9,'#e8c890',8,1.4,spread=3)
S.shot("It turns. Just in time.",VI,(((0,1.3,11.5),(.5,4.4,-13),52),((-.6,1.3,11.5),(6.2,4.2,-13),54)),e14,env=NV,sfx=[(0,'creak'),('turns','splash'),('time','bell',.7)],hold=.5)
def e15(F):F.who(GR,-.85,4.6,pose='idle',face='shock');F.who(O,.85,4.6,pose='cross',face='deadpan',talk=False);F.add(DUCK,T(.0,0,5.4)@Sc(1.1))
S.shot("It was never there to bring ships home. It was there to keep them away.",DY,(((0,1.65,10.8),(0,1.6,4.4),44),((0,1.65,9.8),(0,1.55,4.4),43)),e15,sfx=[('never','thud',.6),('away','boom')],hold=.35)
NT=World('desert',4);NT.add(box(6,5,.3,'#6a4a30').move(0,-1,-.3));NT.add(join([box(.05,5,.02,'#4a3220').move(-2+i*.8,-1,-.14) for i in range(6)]));NT.sr=4
def e16(F):F.sign(NTX,2.1,1.5,T(0,1.15,0)@RZ(.03*math.sin(F.t*2)),MATTE);F.add(sphere(.07,'#d8463a',GLOSS,10),T(0,2.58,.05))
NTX=sign_tex([('thank you.','#2a2420',1),('see you tomorrow.','#2a2420',1)],560,400,'#fff6dc',font_='special-elite',radius=4)
S.shot("In the morning, there was a note on the door. Thank you. See you tomorrow.",NT,(((.2,1.95,7.0),(0,1.95,0),42),((0,1.95,5.6),(0,1.95,0),42)),e16,sfx=[(0,'whoosh',.5),('tomorrow','sting',.8)],hold=1.0)
