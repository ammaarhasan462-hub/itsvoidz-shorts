from sets import *; from make import Story
S=Story('b9_goalposts','In this town, the goalposts move','block',music='sport',speed=1.05,desc='Nobody has scored here since 1991. Then Edie sat down with the goal.',tags=['football','in this town','funny','story','animation'])
S.proper=('edie',)
ED=dict(top='#ff8a3c',hat='bun',hair='#5a2a1a',pants='#ffffff',badge='7',shoes='#22252f');A1=dict(top='#3f7bff',hat='spiky',hair='#2a1a12',pants='#ffffff',badge='4',shoes='#22252f');A2=dict(top='#3f7bff',hat='short',hair='#e0b03a',pants='#ffffff',badge='9',shoes='#22252f');B1=dict(top='#ff8a3c',hat='side',hair='#3a2a1a',pants='#ffffff',badge='2',shoes='#22252f');KP=dict(top='#7be07b',hat='cap',hatc='#22252f',pants='#22252f',badge='1',shoes='#22252f');RF=dict(top='#22252f',hat='bald',hair='#5a4a3a',pants='#22252f',tash='#5a4a3a',shoes='#ffffff')
GW,GH=3.0,1.75;GM=goal(GW,GH,1.1)
LEG=join([box(.20,.40,.22,'#ffffff',GLOSS,.05).move(0,-.40),box(.22,.10,.24,'#3f7bff',GLOSS,.03).move(0,-.44),box(.26,.16,.42,'#22252f',GLOSS,.05).move(0,-.56,.07)])
EYW=join([sphere(.20,'#ffffff',GLOSS,16),cyl(.21,.03,'#ffffff',GLOSS,14).move(0,-.2)]);PUP=sphere(.095,'#15161a',GLOSS,12);LID=sphere(.212,'#c9ced8',GLOSS,16)
def gl(F,x,z,ry=0,run=0,y=0,mood='ok',look=(0,0),sit=False,sc=1.,tilt=0,blink=True):
    """a goal with eyes on the crossbar and football boots"""
    a=math.sin(F.t*run)*.8 if run else 0;b=abs(math.sin(F.t*run))*.12 if run else .02*math.sin(F.t*2);h=.0 if sit else .60;m=T(x,y+b,z)@RY(ry)@Sc(sc)@RZ(tilt+(.05*math.sin(F.t*run) if run else 0));F.add(GM,m@T(0,h,0))
    for s in(-1,1):
        F.add(LEG,m@T(s*GW/2,h+.02,0)@RX((-math.pi/2+.15*math.sin(F.t*2+s)) if sit else s*a))
        e=m@T(s*.30,h+GH+.17,.05);F.add(EYW,e);F.add(PUP,e@T(look[0]*.09,look[1]*.09,.135))
        bl=blink and (F.t%2.7)<.12;d=1.0 if bl else {'ok':0,'sad':.45,'smug':.5,'shock':0,'angry':.4}[mood]
        if d>0:F.add(LIDS[mood if not bl else 'blink',s],e)
def half(k,r=0):
    v=lathe([(.216,-.0),(.214,.04),(.19,.105),(.12,.18),(0,.216)],16,'#aeb6c4',GLOSS);return v.at(RZ(r)@T(0,k,0))
LIDS={}
for s in(-1,1):LIDS['sad',s]=half(.02,-s*.45);LIDS['smug',s]=half(.03,0);LIDS['angry',s]=half(.02,s*.45);LIDS['blink',s]=sphere(.215,'#aeb6c4',GLOSS,16);LIDS['ok',s]=LIDS['shock',s]=LIDS['blink',s]
def pit(mood='day',seed=4,b=('GO TOWN','PIES £2','SINCE 1991','GO TOWN')):
    w=stadium(mood,seed,b);w.items=[it for it in w.items if it is not None];return w
def ground2(mood='day',seed=4,crowded=True):
    w=World(mood,seed);w.add(pitch(26,44));ground(w,'#4a9a3e');st,cr=stand(w.rng,34,8);w.add(st,0,0,-23);w.crowd=[(c,0,-23,0) for c in cr] if crowded else []
    for i,t in enumerate(('GO TOWN','PIES £2','0 GOALS','GO TOWN')):w.sign(sign_tex(t,460,110,('#d8262e','#2f6bff','#22252f','#2a8a4a')[i],'#ffffff',radius=4),4.4,1.05,-6.9+i*4.6,.05,-21.9)
    clouds(w) if mood=='day' else None
    w.add(grass_field(w.rng,36000,-6,6,-21,-4,.085,('#57b84b','#6cc95c','#4aa742')))
    w.sr=9;return w
D=ground2();NR=ground2('night',5,False);NT=ground2('night',6)
P_=(((0,1.9,-5.4),(0,1.5,-14),46),((0,1.8,-6.6),(0,1.5,-14),46))
S.shot("In this town, the goalposts move.",D,(((0,2.0,-5.2),(0,1.5,-14),48),((0,1.9,-6.2),(0,1.6,-14),48)),lambda F:(crowd(F,.15),gl(F,.42*math.sin(F.t*2.6),-14,run=9,look=(math.cos(F.t*2.2),0))),sfx=[(0,'whistle',.6),('move','boing'),('move','step')],hold=.1)
S.shot("I mean it. They've got legs.",D,(((-1.1,.75,-10.8),(-1.35,.55,-14),44),((-.8,.95,-9.2),(-.2,1.2,-14),48)),lambda F:(crowd(F,.1),gl(F,0,-14,run=6 if F.at('legs')>-.2 else 0,look=(-.5,-.5))),sfx=[('legs','step'),('legs+0.2','step'),('legs+0.4','step')],hold=.35)
def d3(F):
    k,k2=F.at('right'),F.at('home');s1=F.at('shoot');s2=F.at('shoot',2);x=1.5*ease(seg(k,-.35,.25)) if F.at('right',2)<-.3 else lerp(1.5,-7.5,seg(k2,-.1,1.0));crowd(F,.1);gl(F,x,-15.5,run=13 if x not in(0,1.5) else 0,ry=0 if k2<-.1 else -.7,look=(1 if k<.3 else -1,0),mood='ok')
    F.who(ED,-.2,-10.4,pose='kick',q=seg(s1,-.2,.1) if s2<-.3 else seg(s2,-.2,.1),ry=math.pi,face='smile')
    for t0,tx in((s1,-1.2),(s2,1.6)):
        if -.2<t0<1.0:q=clamp(t0/.7);F.add(BALL,T(lerp(-.2,tx,q),.17+1.0*math.sin(q*2.4),lerp(-10.9,-19,q))@RX(-F.t*14))
S.shot("You shoot left, they go right. You shoot right, they go home.",D,(((.4,2.5,-5.6),(0,1.4,-15),48),((0,2.4,-6.0),(0,1.4,-15),48)),d3,sfx=[('shoot','kick'),('right','whoosh',.6),('home','whoosh',.6),('home','groan',.7)],hold=.35)
SB=sign_tex([('GOALS SINCE 1991','#ffffff',.75),('0','#ffd23f',2.2)],620,460,'#22252f',border='#5a6a8a',radius=16)
def d4(F):crowd(F,.02);panel(F,SB,2.7,2.0,0,3.0,-12,1);F.who(KP,-.75,-10.8,pose='sleep',face='sleep',noblink=1);F.who(RF,.75,-10.8,pose='shrug',face='deadpan')
S.shot("Nobody has scored here since [1991|nineteen ninety one].",D,(((0,2.0,-4.0),(0,2.1,-11.5),46),((0,2.0,-4.8),(0,2.1,-11.5),46)),d4,sfx=[('nobody','groan',.5),('1991','boom',.6)])
ROPE=[tube((sx*1.5,1.2,0),(sx*2.6,0,.9),.035,'#c9a26a',0,6) for sx in(-1,1)];PEG=[cone(.12,.3,'#8a5a3a',0,8).move(sx*2.6,0,.9) for sx in(-1,1)];GLU=join([cyl(.24,.5,'#ffffff',GLOSS,16),cone(.24,.3,'#ff8a3c',GLOSS,16).move(0,.5),box(.3,.22,.02,'#3f7bff').move(0,.14,.24)]);SPL=join([sphere(.5,'#f4f8ff',GLOSS,14,.10).move(x,0,z) for x,z in((0,0),(.4,.1),(-.35,.15),(.1,.3))])
def d5(F):
    crowd(F,.08);a,b,c=F.at('ropes'),F.at('glue'),F.at('asking')
    if b<-.3:gl(F,0,-14,mood='smug',look=(0,0),run=0);[F.add(m,T(0,.0,-14)) for m in ROPE+PEG]
    elif c<-.3:gl(F,0,-14,mood='smug',tilt=.08*math.sin(F.t*8));[F.add(SPL,T(sx*1.5,.02,-13.8)) for sx in(-1,1)];F.add(GLU,T(.4,0,-12.6)@Sc(1.2))
    else:gl(F,0,-14.4,mood='angry',look=(-.4,-.8),blink=False);F.who(RF,-.0,-11.6,pose='shrug',face='worried',talk=True,ry=0)
S.shot("We tried ropes. We tried glue. We tried asking.",D,(((0,1.9,-6.6),(0,1.4,-14),47),((0,1.8,-7.2),(0,1.4,-14),47)),d5,sfx=[('ropes','creak',.6),('glue','boing',.5),('asking','error',.6)])
S.shot("My name's Edie. I'm the worst striker in the league.",D,(((-.3,1.6,-6.0),(0,1.25,-10.5),44),((.1,1.6,-6.5),(0,1.25,-10.5),44)),lambda F:(crowd(F,.08),F.who(ED,0,-10.5,pose='hips' if F.at('worst')<0 else 'kick',q=(F.t*2.2)%1,face='happy' if F.at('worst')<0 else 'worried',talk=True),F.add(BALL,T(.35,.17,-9.9)) if F.at('worst')<0 else F.add(BALL,T(.35+F.at('worst')*2.2,.17+abs(math.sin(F.at('worst')*5))*.5,-9.9)@RZ(-F.t*9))),sfx=[('edie','pop'),('worst','kick',.6),('league','groan',.6)])
def nl(F,x=0,z=-10):F.light(x+.4,3.0,z+3.0,'#cfe0ff',9,1.5);F.light(x,2.2,z-2,'#8fa4ff',7,1.0)
def d7(F):gl(F,0,-14,sit=True,mood='sad',look=(0,-.9));F.rain(260);nl(F,0,-13);F.who(ED,-1.05,-12.0,ry=math.pi-.5,pose='idle',face='neutral')
S.shot("But one night, I found the goal, sitting by itself, in the rain.",NR,(((-.5,2.0,-5.2),(0,1.2,-14),47),((.2,1.8,-6.6),(.1,1.2,-14),46)),d7,sfx=[(0,'rain',.9),('night','thunder',.5),('itself','heart')])
def d8(F):
    gl(F,0,-14,sit=True,mood='sad',look=(0,-.6));F.rain(200);nl(F,0,-13);F.add(TH,T(0,0,0)) if 0 else None
    for i in range(6):
        t=(F.t*1.1+i*.33)%2.0
        if t<.55:p=flyto((-3+i*1.2,3.0,-7.0),(-1.0+i*.4,1.0+.15*(i%3),-14.2),t/.55,.3);F.spr_(*p,.17,'#ffffff',.35);F.glow(*p,.3,'#c8d8ff',.18)
S.shot("And I worked it out. People have been kicking things at it, its whole life.",NR,(((.4,1.7,-8.2),(0,1.55,-14),45),((0,1.7,-10.0),(0,1.75,-14),44)),d8,sfx=[('worked','ding',.5),('kicking','kick',.5),('kicking+0.4','kick',.5),('things+0.4','kick',.4),('life','heart')],hold=.1)
SWH=join([prism(.40,.26,.10,'#f2d29a',0),prism(.34,.20,.11,'#7be07b',0).move(0,.03)]);BOOK=join([box(.40,.50,.05,'#8a5fc7',GLOSS,.01).at(T(sx*.19,0,0)@RY(-sx*.35)) for sx in(-1,1)]+[box(.36,.46,.03,'#fff8e4').at(T(sx*.19,.02,.04)@RY(-sx*.35)) for sx in(-1,1)])
def d9(F):
    k,k2=F.at('gave'),F.at('read');gl(F,0,-14.2,sit=True,mood='sad' if k<0 else 'ok',look=(-.2,-.8));F.rain(110);nl(F,0,-13);F.light(0,1.6,-11.4,'#ffd9a0',5,1.0)
    F.who(ED,-.35,-12.9,pose='sit',y=-.36,face='smile' if k2<0 else 'happy',talk=k2>0)
    if -.1<k and k2<-.2:F.add(SWH,T(-.62,.62,-12.35)@Sc(1.2*pop(k)));F.add(SWH,T(.62,.10,-12.7)@Sc(1.2*pop(k)))
    if k2>-.2:F.add(BOOK,T(-.35,.62,-12.25)@RX(-.35)@Sc(1.0*pop(k2,-.2,.05)))
S.shot("So I sat with it. I gave it half my sandwich. I read it a story.",NR,(((.4,1.6,-7.6),(0,1.15,-13.6),45),((0,1.5,-8.6),(0,1.15,-13.6),45)),d9,sfx=[('sat','thud',.4),('sandwich','pop'),('story','sparkle',.6)],hold=.1)
def d10(F):crowd(F,.35,11);floods(F);nl(F,0,-10);gl(F,0,-17,look=(0,-.3));F.who(ED,0,-10.8,pose='run',ry=math.pi+.1*math.sin(F.t*3),face='worried',sp=14);F.add(BALL,T(.12+.1*math.sin(F.t*6),.17,-11.6-.12*abs(math.sin(F.t*7)))@RX(-F.t*12));F.who(A1,-1.3,-13.4,pose='run',face='angry');F.who(A2,1.3,-13.8,pose='run',face='angry',ph=.2)
S.shot("Then came the final. Last minute. I had the ball.",NT,(((.6,2.6,-5.4),(0,1.4,-14),49),((0,2.1,-7.0),(0,1.4,-14),49)),d10,sfx=[(0,'cheer',.7),('minute','tick'),('ball','heart')])
def d11(F):
    crowd(F,.05);floods(F);nl(F,0,-10);k=F.at('missed');gl(F,-1.0,-17,look=(1 if k>0 else 0,.4),mood='shock');F.who(ED,-.35,-10.8,pose='kick',q=seg(k,-.3,0),ry=math.pi,face='shock')
    if k>-.1:q=clamp(k/2.4);F.add(BALL,T(lerp(-.2,3.4,q),.17+5.0*math.sin(min(q,.6)*2.0),lerp(-11.4,-18.5,q))@RX(-F.t*12))
S.shot("And I missed. Obviously.",NT,(((0,2.3,-5.6),(.2,2.0,-15),48),((.3,2.3,-6.2),(.8,2.4,-15),48)),d11,sfx=[('missed','kick'),('missed+0.25','gasp'),('obviously','groan',.8)],hold=.15)
S.shot("But the goal didn't.",NT,(((0,2.6,-12.9),(0,2.5,-17),42),((0,2.6,-13.9),(0,2.52,-17),40)),lambda F:(crowd(F,.05),F.light(0,3.4,-13.5,'#dfe9ff',7,1.4),gl(F,0,-17,mood='ok' if F.at('goal')<0 else 'angry',look=(0 if F.at('goal')<-.2 else .9,.5),blink=False)),sfx=[('goal','heart'),("didn't",'riser',.6),("didn't",'boom',.6)],hold=.3)
def cm13(t,u):x=lerp(-4.2,3.0,ease(seg(u,0,.72)));return ((x*.92,2.2,-8.0),(x,2.0,-17),49)
def d13(F):
    crowd(F,.45,14);floods(F);nl(F,lerp(-3,3,F.u),-14);k=F.at('caught');x=lerp(-4.2,3.0,ease(seg(F.t,0,F.dur*.72)));run=20 if k<.05 else 0;gl(F,x,-17,run=run,look=(1,.6 if k<0 else 0),mood='shock',tilt=-.14 if run else 0,y=.0,blink=False)
    p=flyto((1.4,7.0,-14),(3.0,1.3,-17.5),seg(F.t,0,F.t-k),1.2) if k<0 else (3.0,max(.8,1.3-2.2*k),-17.6);F.add(BALL,T(*p)@RX(-F.t*12));F.puff(x-1.6,.1,-16.8,(F.t*2.2)%.8,'#7fc96a',8,.5,.8,3,1.0) if run else None;F.burst(3,3.4,-16.5,k,60,speed=7,life=2)
S.shot("It ran sixty metres, and it caught the ball.",NT,cm13,d13,sfx=[('ran','step'),('ran+0.2','step'),('ran+0.4','step'),('sixty','whoosh'),('caught','kick',.6),('caught','cheer',1.1)],lines=.3,hold=.55)
MED=join([cyl(.42,.07,'#ffcf33',METAL,24).at(RX(math.pi/2)),box(.16,.7,.03,'#2f6bff').move(-.10,.36,-.03),box(.16,.7,.03,'#d8262e').move(.10,.36,-.03)])
def d14(F):crowd(F,.4,12);floods(F);nl(F,0,-12);gl(F,0,-14.6,mood='ok',look=(-.2,-.5),run=0,y=.12*abs(math.sin(F.t*6)));F.add(MED,T(0,1.62+.12*abs(math.sin(F.t*6)),-14.4)@RY(.4*math.sin(F.t*2)));F.who(ED,-.95,-13.2,pose='cheer',face='happy');F.burst(0,4,-14,(F.t*.9)%2,60,speed=6,life=2)
S.shot("And the goal got man of the match.",NT,(((0,2.0,-6.4),(0,1.6,-14),47),((0,1.9,-7.4),(0,1.6,-14),47)),d14,sfx=[('goal','sparkle'),('man','cheer',.6),('match','ding')],hold=1.0)
