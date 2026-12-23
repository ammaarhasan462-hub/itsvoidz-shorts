from props import *; from make import Story
S=Story('b3_floating','In this town, lying makes your house float','block',music='sneaky',speed=1.0,desc='The bigger the lie, the higher the house. So why is Mr Gray chained down?',tags=['in this town','story','mystery','cliffhanger','animation'])
S.proper=('nell','mr','gray',"gray's")
N=dict(top='#ffcf3f',hat='long',hair='#d8552a',badge='N',pants='#3f6bb8',shoes='#ffffff');G=dict(top='#7c8290',hat='side',hair='#9aa0ac',pants='#4a4f5c',skin='#d8cfc4',tie='#3a3f4a',shoes='#22242c');CK=dict(top='#7fd6a4',hat='bald',hair='#5a3a26',pants='#c9583a',tash='#5a3a26');EA=dict(top='#5a4ad0',hat='side',hair='#e8c25a',tie='#ff5d8f',pants='#2a2a4a');W1=dict(top='#ff8fb3',hat='bun',hair='#4a2a1a',pants='#6a4a8a')
r0=np.random.default_rng(11)
def rock(w=4.6,d=4.2,seed=1):
    r=np.random.default_rng(seed);ms=[box(w,.4,d,'#63b34a',0,.06).move(0,-.4)]
    for i,(k,h) in enumerate(((.92,.6),(.68,.7),(.42,.8),(.18,.7))):ms.append(box(w*k,h,d*k,shade('#8a6242',1-.1*i),0,.12).move(r.uniform(-.1,.1),-.4-sum((.6,.7,.8,.7)[:i+1]),r.uniform(-.1,.1)))
    return join(ms)
HS=[house(WALLS[i%7],ROOFS[i%5],w=3.9+.2*(i%3)).move(0,0,0)+rock(5.0,4.8,i) for i in range(7)];NH=house('#fff1dc','#3f5fa8');GH=house('#8b919e','#4a4f5c',door='#33363f',lit='#ffe2a0');LAD=join([box(.09,9,.09,'#c9a26a').move(sx*.3) for sx in(-1,1)]+[box(.6,.08,.08,'#c9a26a').move(0,.4+i*.45) for i in range(19)])
def mk(mood='day',seed=3,empty=False):
    w=World(mood,seed);ground(w);w.add(road(200,6.4,'#8a8f9c' if mood=='day' else '#4a4f5c',kerb='#d8cfbd'),0,0,-70);hills(w);clouds(w);w.add(grass_field(w.rng,14000,-13,13,-24,8,.24,avoid=lambda x,z:abs(x)<5.2));[w.add(tree(w.rng,w.rng.uniform(3,4.5)),sx*(6.2+w.rng.uniform(-.5,.5)),0,-1-i*7.5) for i in range(5) for sx in(-1,1)];w.sr=17;return w
D=mk();SU=mk('sunset',4);DU=mk('dusk',5);NI=mk('night',6)
SPOT=[(-9.4,3.0,-6),(9.6,6.5,-9),(-10,9.5,-16),(10,2.2,-19),(-9.5,5.0,-27),(9.8,11,-29),(0,15,-46)]
def town_(F,k=1,skip=()):
    for i,(x,y,z) in enumerate(SPOT):
        if i in skip:continue
        F.add(HS[i],T(x,(y+.35*math.sin(F.t*1.1+i*1.7))*k,z)@RY(-math.copysign(1.2,x) if x else 0)@RZ(.02*math.sin(F.t*.9+i)))
S.shot("In this town, every time you lie, your house floats higher.",D,(((0,1.6,11),(0,6.0,-14),58),((0,2.4,8.5),(0,6.6,-14),58)),lambda F:(town_(F,lerp(.35,1,ease(F.u*1.3))),F.who(N,0,1.5,pose='pointup' if F.at('floats')>-.3 else 'idle',face='smile',ry=.2)),sfx=[(0,'whoosh'),('lie','error',.5),('floats','slideup',.8)],hold=.2)
def h2(F):
    a,b=F.at('small'),F.at('ten');y=.9*back(seg(F.at('one'),0,.35))+6.5*eout(seg(b,-.05,.9));F.add(HS[0],T(0,y+.05,-6)@RZ(.03*math.sin(F.t*3)));F.puff(0,.1,-3.5,F.at('one'),n=10,spread=3);F.puff(0,.1,-3.5,b,n=12,spread=3);F.who(CK,-1.6,-1.6,pose='wave',face='happy' if b<0 else 'shock')
S.shot("Small lie? One metre. I've read the terms and conditions? Ten.",D,(((1.0,1.7,6.0),(0,2.2,-5),50),((.3,1.4,6.6),(0,4.6,-6),54)),h2,sfx=[('one','pop'),('ten','slideup'),('ten+0.1','whoosh')],hold=.55)
def h3(F):F.add(HS[3],T(.6,5.2+.1*math.sin(F.t*1.4),-4.5));F.add(LAD,T(-1.0,0,-1.9)@RX(-.10));F.who(CK,-1.0,-1.55,y=.9+F.t*.32,ry=math.pi,pose='walk',face='blank',sp=6);F.who(W1,1.2,-.4,pose='hips',face='deadpan')
S.shot("See that guy? He told his wife her cooking was amazing. He needs a ladder now.",D,(((1.4,1.6,7.0),(.1,1.7,-2),47),((.4,1.4,7.6),(0,3.2,-3),50)),h3,sfx=[(0,'swish'),('amazing','slideup',.6),('ladder','step'),('ladder+0.3','step')])
def h4(F):F.add(NH,T(0,0,-5));F.who(N,0,0,pose='hips',face='happy',talk=True)
S.shot("My name's Nell. My house is on the ground, because I never lie.",D,(((-.7,1.7,6.0),(0,1.5,-2),46),((.2,1.7,5.2),(0,1.5,-2),46)),h4,sfx=[('nell','pop'),('never','ding',.6)])
SPC=World('night',7);SPC.add(sphere(60,'#3f8fd8',GRASS,40),0,-66,-20);[SPC.add(sphere(q,'#6fbf5f',GRASS,16,.3),x,y,z) for q,x,y,z in((14,-12,-9.5,-16),(10,16,-10.5,-26))];SPC.sr=9
def h5(F):F.stars(260);y=.25*math.sin(F.t*1.2);F.add(HS[5],T(0,.4+y,-3.5)@RZ(.08*math.sin(F.t*.8))@RY(.3));F.who(EA,1.15,-.4,y=1.2+y,pose='float',face='worried',sc=.8,rot=.2*math.sin(F.t));F.glow(-4,9,-40,3,'#fff4c8',.7)
S.shot("The estate agent lives in space.",SPC,(((-.6,1.8,8.4),(0,1.6,-3),48),((.4,1.8,7.4),(.2,1.7,-3),46)),h5,env=dict(zen='#03040c',hor='#0a1440',expo=1.35),sfx=[('space','sparkle',.7),(0,'wind',.6)],hold=.35)
def h6(F):F.add(GH,T(0,0,-5));F.who(G,0,-1.3,pose='idle',face='neutral')
S.shot("But the strangest house is Mr Gray's. He's the quietest man in town. And his house has never moved. Not once.",DU,(((-1.8,1.8,7.4),(0,1.7,-4),46),((.3,1.7,5.2),(0,1.55,-3),45)),h6,sfx=[(0,'thud',.6),('quietest','tick'),('never','heart'),('once','heart')],hold=.2)
LK=join([lathe([(.085,-.03),(.115,0),(.085,.03),(.055,0),(.085,-.03)],10,'#9aa3b2',METAL,cap=False).at(Sc(1,1,1.5))])
def chain(F,a,b,snap=-1,seed=0):
    a,b=np.array(a,float),np.array(b,float);n=int(np.linalg.norm(b-a)/.2)
    for i in range(n+1):
        p=a+(b-a)*i/n;m=T(*p)
        if snap>=0:
            v=random.Random(seed*50+i);p=p+np.array([v.uniform(-3,3),v.uniform(2,6),v.uniform(0,4)])*snap-np.array([0,9*snap*snap,0])
            if p[1]<0:continue
            m=T(*p)@RX(snap*v.uniform(-9,9))
        d=(b-a)/np.linalg.norm(b-a);F.add(LK,m@RZ(-math.atan2(d[0],d[1]))@RX(math.atan2(d[2],math.hypot(d[0],d[1])))@RZ(math.pi/2)@RX(math.pi/2*(i%2)))
AN=[((-1.9,1.6,-3.1),(-2.9,.1,-.6)),((1.9,1.6,-3.1),(2.9,.1,-.6)),((-2.2,2.6,-4.6),(-3.9,.1,-3.0)),((2.2,2.6,-4.6),(3.9,.1,-3.0))]
def gray(F,broken=0,y=0,tm=(),tilt=0):
    F.add(GH,T(0,y,-5)@RZ(tilt))
    for i,(a,b) in enumerate(AN):
        s=tm[i] if i<len(tm) else -1
        if s>1.5:continue
        chain(F,(a[0],a[1]+y,a[2]),b,s if s>=0 else -1,i)
    for i,(a,b) in enumerate(AN):F.add(box(.4,.12,.4,'#4a4f5c',METAL,.02),T(b[0],0,b[2]))
S.shot("Until one night, I noticed the chains.",NI,(((-3.2,1.2,3.6),(-1.6,1.2,-2.6),46),((-3.6,.9,2.2),(-2.4,.9,-2),44)),lambda F:(gray(F),F.light(-2.4,2.4,1.2,'#bcd0ff',7,2.2)),sfx=[('noticed','heart'),('chains','sting',.8)],hold=.4)
S.shot("Huge ones. Bolted to the road. And every single one was pulled tight.",NI,(((3.6,.7,1.8),(2.4,.9,-2),44),((1.0,1.3,5.4),(0,1.5,-3.4),48)),lambda F:(gray(F,tilt=.006*math.sin(F.t*38)),F.light(2.4,2.4,1.4,'#bcd0ff',8,2.2)),sfx=[('bolted','thud'),('tight','creak')],hold=.3)
def h9(F):gray(F);F.who(N,-.75,-.5,pose='hips',face='worried',talk=F.at('what')>-.5,ry=.5);F.who(G,.75,-1.0,pose='idle',face='neutral',ry=-.4);F.light(0,2.2,2.2,'#ffdcA8',7,2.6)
S.shot("So I knocked. I asked him, Mr Gray, what did you lie about?",NI,(((-.4,1.7,5.4),(0,1.35,-1),45),((0,1.7,4.6),(0,1.4,-1),44)),h9,sfx=[('knocked','knock',.9),('lie','heart')],hold=.2)
def h10(F):
    k=F.at('nothing');F.who(G,0,-1.0,pose='idle',face='neutral' if k<-.6 else 'creepy',noblink=1,talk=False);gray(F,tm=(k-.25 if k>.25 else -1,));F.light(0,2.2,1.8,'#ffdca8',7,2.6);F.shake=.7*max(0,1-abs(k-.35)*3)
S.shot("He smiled, and said, nothing.",NI,(((0,1.7,3.8),(0,1.5,-1),43),((-.3,1.7,3.6),(-.4,1.4,-1.4),46)),h10,sfx=[('smiled','heart'),('nothing+0.25','crash',.9)],hold=.8)
def h11(F):
    k=F.at('just');gray(F,tm=(9,k+.05 if k>-.05 else -1,k-.45 if k>.45 else -1),y=.25*seg(k,0,.6),tilt=.05*seg(k,0,.5));F.who(N,-.8,.4,pose='scared',face='shock',ry=.4);F.who(G,.75,-1.0,pose='shrug',face='creepy',ry=-.3,noblink=1,talk=True);F.light(0,2.2,2.4,'#ffdca8',7,2.4);F.shake=.6*seg(k,0,.1)*max(0,1-k*.6)
S.shot("I said, who are you? He said, just a neighbour.",NI,(((-.2,1.7,6.0),(0,1.5,-1.4),47),((.1,1.5,5.6),(0,1.7,-1.8),48)),h11,sfx=[('just','crash',.9),('just+0.45','crash',.8),('neighbour','riser',.5)],hold=.35)
HOLE=join([cyl(3.1,.02,'#050309',GLOW,30).move(0,.05)]+[box(w_,.3,.9,'#3a2c24',0,.08).at(T(math.cos(a)*3.1,-.05,math.sin(a)*3.1)@RY(-a)) for a,w_ in zip(np.arange(18)*TAU/18,[.5,.8,.6]*6)])
def h12(F):
    q=ease(F.u);F.add(GH,T(0,.4+4.6*q,-5)@RZ(.07*math.sin(F.t*2)));F.add(HOLE,T(0,0,-4.6));F.glow(0,.6,-4.4,3.6,'#ff4a2a',.40*q);F.light(0,1.2,-3.6,'#ff5a30',9,3.0*q);F.who(N,-.5,1.0,ry=math.pi,pose='scared',face='blank');F.shake=.45
    for i in range(20):p=(F.t*.7+i*.137)%1;F.spr_(math.sin(i*2.4)*2.4,p*4,-4.6+math.cos(i*1.7)*1.5,.05,'#ff9a50',(1-p)*.9*q,1,True)
S.shot("Then the whole street started to shake. And I finally saw what was under his house.",NI,(((.8,1.7,6.8),(0,1.9,-4),50),((.3,2.7,6.0),(0,2.0,-4.4),52)),h12,sfx=[(0,'thunder',.8),('shake','creak'),('finally','riser',.7),('under','boom')],hold=.2)
def h13(F):
    q=eout(seg(F.t,.0,.5));F.add(HOLE,T(0,0,-4.6)@Sc(1.2));F.glow(0,.3,-4.4,4,'#ff4a2a',.3);F.light(0,1.6,-3.2,'#ff5a30',9,2.6)
    for i,(x,s) in enumerate(((-.95,1),(.95,1))):b=0 if (F.t%2.2)<.12 and F.t>.8 else 1;F.add(EYE,T(x,.12,-4.3)@RX(-1.02)@Sc(s*.9,max(.04,s*.9*q*b),s*.9))
    F.add(GH,T(0,8.4+F.t,-6)@RZ(.1))
EYE=join([sphere(.72,'#ffd84a',GLOW,24,.72),box(.16,.9,.12,'#120406',GLOW,.05).move(0,-.45,.68)])
S.shot("It wasn't a house. It was a lid.",NI,(((0,3.4,4.0),(0,.5,-4.4),48),((0,3.9,1.2),(0,.1,-4.4),48)),h13,sfx=[(0,'heart'),('house','heart'),('lid','sting',1.2),('lid','boom')],hold=1.0,lines=.4)
def h14(F):F.who(N,0,.4,pose='point',face='deadpan' if F.at('mr')<0 else 'worried',talk=True);town_(F,1,(6,));F.light(.6,2.4,3.4,'#ffc9a0',6,2.0)
S.shot("So if a quiet man moves in next door, please. Don't ask him any questions.",NI,(((0,1.7,5.2),(0,1.6,0),44),((0,1.72,4.0),(0,1.62,0),42)),lambda F:(F.who(N,0,.4,pose='point',face='worried',talk=True),town_(F,1,(6,)),F.light(.6,2.4,3.4,'#ffc9a0',6,2.0)),sfx=[('please','heart'),('questions','boom',.8)],hold=.9)
