from props import *; from make import Story
S=Story('b5_slowest','In this town, the LAST car to finish wins','block',music='bright',speed=1.0,desc='A race that started in 1987 and nobody has finished. Can you solve it before she says it?',tags=['riddle','in this town','cars','race','funny','story'])
S.proper=('kit','dave','sue')
K=dict(top='#38b48a',hat='cap',hatc='#ffcf3f',badge='K',pants='#2c3a63');DAD=dict(top='#e8453c',hat='side',hair='#6b4326',beard='#6b4326',pants='#3a3f4e');GR=dict(top='#c98fd8',hat='bun',hair='#e4e4ea',specs=1,pants='#6a5a9a');DV=dict(top='#4d8dff',hat='long',hair='#c9a24a',beard='#c9a24a',pants='#2c3a63');SU_=dict(top='#ffd23f',hat='bun',hair='#8a3a5a',pants='#5a3a6a');CR=dict(top='#ff8a3c',hat='bald',hair='#4a4a55',tash='#4a4a55')
CC=['#4d8dff','#e8453c','#ffd23f'];DR=[DV,DAD,SU_];LX=[-2.35,0,2.35]
def arch(txt,c='#d8463a'):return sign_tex(txt,720,150,c,radius=4)
FIN=sign_tex('FINISH',720,150,'#d8463a','#ffffff',radius=4)
def mk(mood='day',seed=5):
    w=World(mood,seed);ground(w);w.add(road(240,8.2,kerb='#d8cfbd',dash=False,mid='#50545e'),0,0,-40);town(w,n=8,z0=-9,x=9.2);hills(w);clouds(w);w.add(join([box(.5,.03,.5,'#ffffff' if (i+j)%2 else '#17181d').move(-3.75+i*.5,.03,-.25+j*.5) for i in range(16) for j in range(3)]));w.add(join([box(.3,5.2,.3,'#d8463a',GLOSS,.04).move(sx*4.7) for sx in(-1,1)]+[box(9.7,1.3,.3,'#d8463a',GLOSS,.04).move(0,4.4)]));w.sign(FIN,7.0,1.12,0,4.5,.7)
    w.items[-1]=w.items[-1].at(T(0,0,.45));w.add(grass_field(w.rng,14000,-14,14,-22,8,.24,avoid=lambda x,z:abs(x)<6.2))
    for sx in(-1,1):
        for i in range(5):w.add(box(1.0,.5,.4,('#ffffff','#e8453c')[i%2],0,.06),sx*5.4,0,1.5+i*1.1,ry=math.pi/2)
    w.sr=13;return w
D=mk();SU=mk('sunset',5)
def cars(F,z=-3.4,face=('sleep','deadpan','worried'),dr=DR,skip=(),talk=False,ps='drive',look=0):
    for i,x in enumerate(LX):
        zz=z[i] if isinstance(z,(list,tuple)) else z;car(F,x,zz,0,CC[i],'open',spin=zz)
        F.light(x-.2,1.7,zz+2.0,'#fff2dc',3.4,1.5)
        if i not in skip:driver(F,x,zz,dr[i],face=face[i],pose=ps,talk=talk,look=look,noblink=1)
S.shot("In this town, the last car to finish wins a million pounds.",D,(((0,3.4,11),(0,2.2,-4),50),((0,2.0,7.4),(0,1.9,-3),50)),lambda F:(cars(F),F.burst(0,5,-1,F.at('million'),40,('#8fd19a','#6abf7a','#cfeccf'),4,2,.14,grav=3)),sfx=[(0,'whoosh'),('last','thud'),('million','cash')],hold=.2)
B1=sign_tex([('RACE STARTED','#ffffff',.8),('1987','#ffd23f',1.5),('FINISHED: 0','#ffffff',.8)],520,400,'#23283a',border='#d8a848');BW=mk('day',6);post_sign(BW,B1,2.2,1.7,3.0,4.4,1.1,ry=-.2)
S.shot("The race started in [1987|nineteen eighty seven]. Nobody has ever crossed the line.",BW,(((2.7,1.9,11.2),(2.75,1.95,3),44),((2.8,1.9,10.4),(2.75,1.95,3),44)),lambda F:cars(F),sfx=[('1987','bell',.6),('crossed','error',.6)])
def j3(F):cars(F);F.add(box(.05,.012,.62,'#ff3a30',GLOW),T(-1.2,.06,-1.0));
S.shot("They're all just parked. Half a metre away. Waiting.",D,(((-4.0,.75,2.6),(-.4,.75,-2.2),44),((-1.6,.7,2.6),(.6,.75,-2.2),44)),j3,sfx=[('parked','thud',.6),('waiting','tick'),('waiting+0.4','tick'),('waiting+0.8','tick')],hold=.7)
def j4(F):cars(F);F.add(BRD,T(LX[0]-.36,.97,-3.16)@RX(.1))
BRD=join([box(.27-.03*i,.22,.09,shade('#c9a24a',1-.05*i),0,.03).move(0,-.16*i,.07+.17*i) for i in range(6)])
S.shot("See that guy? He grew that beard on lap one.",D,(((-1.6,1.7,1.6),(-2.6,1.35,-3),42),((-2.2,1.65,.5),(-2.7,1.35,-3),40)),j4,sfx=[(0,'swish'),('beard','boing',.6)])
SW=join([box(.46,.10,.34,'#e8b870',0,.03),box(.44,.05,.36,'#6fbf4f',0,.01).move(0,.10),box(.46,.10,.34,'#e8b870',0,.03).move(0,.15)])
def j5(F):
    cars(F,face=('sleep','happy','worried'));F.who(K,1.25,-2.2,pose='hold',face='smile',talk=True,ry=-.5);q=ease(seg(F.at('sandwiches'),-.6,.1));F.add(SW,T(lerp(1.05,.15,q),lerp(1.0,1.55,q)+.4*math.sin(math.pi*q),lerp(-1.75,-2.6,q)))
S.shot("My name's Kit. My dad's been in that red car my whole life. We throw him sandwiches.",D,(((.5,1.8,3.4),(.55,1.3,-2.6),45),((.3,1.75,2.6),(.45,1.3,-2.6),44)),j5,sfx=[('kit','pop'),('sandwiches','swish')])
def j6(F):
    cars(F,(-3.4,-3.4,-3.4),('deadpan','deadpan','sleep'))
    for i in range(3):p=(F.t*.5+i/3)%1;F.spr_(2.35+p*.6,1.9+p*1.2,-3.0,.08+.05*p,'#ffffff',(1-p)*.8,0)
    [F.add(WHEEL,T(-3.9,.13,-1.2+i*.5)@RZ(1.57)) for i in range(2)]
S.shot("People have tried everything. Dave took his wheels off. Sue has pretended to be asleep for nine years.",D,(((-3.6,1.5,3.0),(-2.2,1.1,-3),46),((3.4,1.6,2.4),(2.3,1.2,-3),44)),j6,sfx=[('wheels','thud'),('asleep','slide',.4)])
def j7(F):
    k=F.at('sneezed');q=eout(seg(k,0,.35));cars(F,(-3.4,-3.4+.32*q,-3.4),('deadpan','angry' if k<-.1 else 'shock' if k<1.1 else 'cry','deadpan'));F.puff(-.3,1.35,-2.3,k,'#ffffff',7,.25,spread=.7);F.shake=max(0,.5-k*2) if k>0 else 0
S.shot("Last week, my dad sneezed, and rolled forward one inch. He cried for a month.",D,(((1.0,1.6,1.8),(0,1.15,-3),44),((-.9,1.4,1.4),(-.1,1.1,-2.8),43)),j7,sfx=[('sneezed','splash',.6),('rolled','creak',.7),('cried','groan',.5)])
GH=World('indoor',7);GH.add(room(6,3.6,6,'#f0c9a8','#a87850',skirt='#fff3dc'));GH.add(shelf(GH.rng),-1.9,0,-2.7);GH.add(window(1.3,1.3,'#bfe6ff'),1.6,1.3,-2.95);GH.add(join([box(1.1,.5,1.0,'#5a8f7a',GLOSS,.12).move(0,.1),box(1.1,.9,.3,'#5a8f7a',GLOSS,.12).move(0,.4,-.45)]+[box(.24,.55,1.0,'#4f806c',GLOSS,.08).move(sx*.6,.2) for sx in(-1,1)]),.75,0,-1.1);GH.sr=6
def j8(F):F.who(GR,.75,-.85,y=.14,pose='sit',face='neutral' if F.at('whispered')<-.3 else 'smug',ry=-.45,talk=False);F.who(K,-.75,-.3,pose='think' if F.at('whispered')<-.2 else 'idle',face='worried' if F.at('whispered')<.4 else 'shock',ry=.6)
S.shot("So I went to see my gran. She looked at me, and she whispered two words.",GH,(((-.4,1.8,4.8),(0,1.2,-.8),45),((.3,1.6,3.6),(.25,1.2,-.8),43)),j8,sfx=[(0,'whoosh',.5),('two','heart'),('words','heart')],hold=.35)
def j9(F):cars(F,face=('sleep','shock' if F.at('huge')>-.5 else 'neutral','sleep'));F.who(K,.95,-2.6,pose='idle',face='smile',ry=-1.0,talk=False)
S.shot("I told my dad. And his eyes went huge.",D,(((.6,1.7,1.8),(.1,1.3,-3),43),((.1,1.65,.2),(-.2,1.4,-3),40)),j9,sfx=[('eyes','riser',.5),('huge','ding')],hold=.3)
S.shot("He told the others.",D,(((0,2.2,5.4),(0,1.3,-3),47),((0,2.0,4.6),(0,1.3,-3),47)),lambda F:cars(F,face=('shock','happy','shock'),look=.0),sfx=[('others','pop'),('others+0.2','pop')],hold=.2)
S.shot("There was one second of total silence.",D,(((0,1.7,1.4),(0,1.3,-3),62),((0,1.7,1.0),(0,1.3,-3),62)),lambda F:cars(F,face=('deadpan','deadpan','deadpan'),look=.9*math.sin(F.t*3)),mood='sunset',sfx=[('second','tick'),('total','tick'),('silence','tick')],hold=.75)
def j12(F):
    cars(F,skip=(0,1,2));q=F.u*1.15
    for i,(sp,a,b) in enumerate(((DV,LX[0],LX[1]),(DAD,LX[1],LX[2]),(SU_,LX[2],LX[0]))):x=lerp(a,b,clamp(q));F.who(sp,x,-.6-.5*i*.8,ry=math.copysign(math.pi/2,b-a),pose='run',face='scream',talk=True,ph=i*.2)
S.shot("Then everybody jumped out, and ran.",SU,(((0,2.0,6.4),(0,1.2,-2),48),((0,1.8,5.8),(0,1.2,-2),48)),j12,mood='day',sfx=[('jumped','whoosh'),('ran','step'),('ran+0.15','step'),('ran+0.3','step'),(.2,'gasp')],lines=.8,hold=.45)
SWP=[SU_,DV,DAD]
def j13(F):
    z0=[-30+F.t*17+math.sin(F.t*3+i*2)*1.6 for i in range(3)]
    for i,x in enumerate(LX):
        zz=z0[i];car(F,x,zz,.05*math.sin(F.t*8+i),CC[i],'open',spin=zz*1.5,pitch=-.03);driver(F,x,zz,SWP[i],face='scream',talk=True,noblink=1)
        for j in range(5):p=(F.t*3+j/5)%1;F.spr_(x+math.sin(j*3)*.4,.3+p*.8,zz-2.2-p*2.4,.35+.6*p,'#d8dce4',.5*(1-p),0)
    F.shake=.4;F.tgt=(0,1.0,max(z0)-2);F.eye=(1.2,1.5,max(z0)+6.5)
S.shot("Engines screaming. Tyres smoking. The fastest race this town has ever seen.",D,(((0,1.5,-20),(0,1,-30),52),((0,1.5,8),(0,1,0),52)),j13,sfx=[(0,'engine',1.2),('screaming','skid',.8),('smoking','engine'),('fastest','skid',.7),('seen','cheer',.8)],lines=.6)
def j14(F):F.who(GR,0,-.6,pose='idle',face='smug',talk=True)
S.shot("Have you worked out what she said?",GH,(((0,1.7,4.2),(0,1.35,-.6),42),((0,1.65,3.0),(0,1.45,-.6),40)),j14,sfx=[('worked','tick'),('what','tick'),('said','tick'),('said+0.5','tick'),('said+0.9','tick')],hold=1.3)
SCT=sign_tex([('SWAP','#ffffff',1),('CARS','#ffd23f',1.2)],520,360,'#d8463a',border='#ffffff')
def j15(F):q=back(seg(F.at('swap'),0,.2));F.who(GR,0,-1.2,y=.25,pose='cheer',face='happy');F.sign(SCT,1.75*max(q,.001),1.2*max(q,.001),T(0,.12,-.5),MATTE)
S.shot("Swap cars.",GH,(((0,1.7,4.6),(0,1.25,-.6),44),((0,1.7,3.9),(0,1.25,-.6),44)),j15,cap=False,sfx=[('swap','boom'),('cars','ding')],lines=.8,hold=.6)
def j16(F):
    cars(F,(1.6,-1.0,-5.5),('scream','scream','happy'),SWP);F.who(K,-1.2,3.6,pose='cheer',face='happy');F.who(GR,1.2,3.6,pose='hips',face='smug');F.burst(0,4.6,1,F.t,50,speed=5,life=2.6,size=.12,grav=3)
S.shot("Because it's the last car that wins. Not the last driver.",D,(((0,1.9,10.4),(0,1.7,0),48),((0,1.8,9.2),(0,1.6,0),47)),j16,sfx=[(0,'cheer'),('car','thud',.7),('driver','ding')],hold=.8)
