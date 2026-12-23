from props import *; from make import Story
S=Story('s2_getaway','The slowest getaway driver in the world','stick',music='sneaky',speed=1.09,desc='Three bank robbers. One very careful driver.',tags=['funny','story','heist','animation','plot twist'])
DR=dict(top='#4a6fa5',tie='#e0b23a',specs=1,hat='comb',hair='#8a8a94',pants='#3a3f4e',tash='#8a8a94')
R1=dict(top='#23242c',hat='mask',stripe='#e9e9ee',fat=.31,pants='#23242c');R2=dict(top='#23242c',hat='mask',stripe='#e9e9ee');R3=dict(top='#3a2030',hat='mask',fat=.21)
CP=dict(top='#2c4a86',hat='police',hatc='#22315e',star='#ffd23f',pants='#1c2438');OL=dict(top='#b06fd0',hat='bun',hair='#e4e4ea',specs=1,pants='#6a4a8a')
def street(mood='day',seed=3):
    w=World(mood,seed);ground(w,'#8fb873');w.add(road(200,7.4,kerb='#cfc9bd'),0,0,-60);r=w.rng
    for i in range(9):
        for sx in(-1,1):
            z=-4-i*8.2
            if sx>0 and i==0:continue
            w.add(tower(r,6.4,float(r.uniform(6,15)),7.2,('#d98a6a','#8fa8c8','#e0c08a','#9fb89a','#c79ab0')[(i+(sx>0)*2)%5]),sx*9.2,0,z,ry=-sx*math.pi/2)
        w.add(lamp(),-4.6,0,-8*i,ry=0);w.add(tree(r,3.6),4.7,0,-8*i-9)
    b=join([box(7,5.2,6,'#efe6d2'),box(7.6,.5,6.6,'#d8ccb0').move(0,5.2),prism(7.6,1.5,6.6,'#e8dcc4').move(0,5.7)]+[cyl(.28,4.2,'#ffffff',0,14).move(x,.3,3.5) for x in(-2.7,-1.1,1.1,2.7)]+[box(7.6,.3,1.6,'#d8ccb0').move(0,0,3.6),box(7.4,.7,.9,'#e8dcc4').move(0,4.5,3.4),box(1.5,2.8,.1,'#5a3a26').move(0,.3,3.02)])
    w.add(b,9.6,0,-4,ry=-math.pi/2);w.sign(sign_tex('BANK',420,130,'#e8dcc4','#7a5a2a',radius=2),2.7,.62,5.72,4.55,-4,ry=-math.pi/2);clouds(w);w.sr=15;return w
C=street();CC='#e9d7a0'
CARS=[('#e8453c',-14),('#4d8dff',-23),('#ffffff',-34),('#3fae6a',-47)]
def scroll(F,v):return F.t*v
def b1(F):car(F,-1.7,-5+F.t*.5,0,CC,'open',spin=F.t*.5);driver(F,-1.7,-5+F.t*.5,DR,pose='drive',face='neutral')
S.shot("This is the slowest getaway driver in the world.",C,(((-.2,1.3,2.0),(-1.6,.95,-4.4),46),((-.8,1.35,.9),(-1.7,1.0,-4.2),44)),b1,sfx=[(0,'whoosh'),('slowest','engine',.5)])
MB=join([sphere(.36,'#c9a26a',0,12,.9).move(0,.3),cyl(.1,.14,'#a07c48',0,8).move(0,.58)])
def b2(F):
    car(F,1.9,-4,math.pi,CC,'open')
    for i,(sp,o) in enumerate(((R1,0),(R2,.35),(R3,.7))):
        x=6.0-(F.t+.2-o*.55)*1.35
        if x>2.4:F.who(sp,min(x,6.3),-3.2+i*.5,pose='run',face='scream',flip=True,talk=True,ph=i*.3);F.add(MB,T(min(x,6.3)+.45,1.0+.1*math.sin(F.t*14+i),-3.0+i*.5)@Sc(.75))
S.shot("Three robbers sprint out of the bank, jump in, and scream, go, go, go!",C,(((-1.2,1.9,3.6),(3.7,1.5,-4),48),((0,1.6,2.0),(3.4,1.3,-4),46)),b2,sfx=[(0,'siren',.5),('jump','thud'),('go','whoosh'),('go+0.25','whoosh'),('go+0.5','whoosh')])
CI=World('day',5);ground(CI,'#8a8f98',mat=ROAD);CI.add(join([box(3.0,.9,.5,'#3a3f4c',GLOSS,.1).move(0,0,1.15),box(3.2,.16,.3,'#4a4f5e',GLOSS,.05).move(0,.88,1.0),box(3.3,.18,2.2,CC,GLOSS,.05).move(0,2.75,-.3)]+[tube((sx*1.5,.9,1.2),(sx*1.45,2.8,.9),.07,CC,GLOSS) for sx in(-1,1)]+[box(.95,1.5,.3,'#6a4a3a',GLOSS,.12).move(sx*.66,.1,-.55) for sx in(-1,1)]+[box(3.0,1.3,.3,'#5a3e30',GLOSS,.12).move(0,.15,-2.35),box(.5,.18,.05,'#2a2d36',GLOSS,.03).move(0,2.48,.75)]));clouds(CI);CI.add(tower(CI.rng,6,14,6,'#8fa8c8'),-7,0,-12);CI.add(tower(CI.rng,6,10,6,'#d98a6a'),5,0,-14);CI.sr=6
WH=join([lathe([(.40,-.03),(.45,0),(.40,.03),(.36,0),(.40,-.03)],20,'#1c1d24',GLOSS,cap=False),box(.78,.05,.07,'#1c1d24',GLOSS).move(0,-.02),box(.07,.05,.4,'#1c1d24',GLOSS).move(0,-.02,.2)])
def cab(F,df='neutral',dp='drive',rf=('scream','scream','cry'),talk=False,dlook=0,ds=DR,rp='scared',seat=True):
    F.add(WH,T(-.66,1.12,.62)@RX(1.05)@RY(.12*math.sin(F.t*1.5)))
    for i,(sp,x) in enumerate(((R1,-.98),(R2,0),(R3,.98))):F.who(sp,x,-1.85,y=.22+.02*math.sin(F.t*9+i),sc=.86,pose=rp,face=rf[i],talk=talk,ph=i*.5)
    F.who(ds,-.66,.02,y=.10,sc=.94,pose=dp,face=df,look=dlook)
def b3(F):cab(F,'deadpan',dlook=.8*math.sin(F.t*3.2),talk=True)
S.shot("And he checks his mirrors.",CI,(((.7,1.75,4.6),(-.2,1.55,-.5),44),((.2,1.75,3.9),(-.3,1.6,-.5),42)),b3,sfx=[('checks','tick'),('mirrors','ding',.7)],hold=.4)
def b4(F):cab(F,'neutral',dp='pointup' if F.at('waits')>0 else 'hold',rf=('angry+','worried','cry'))
S.shot("He puts his seatbelt on. He waits until they put theirs on too.",CI,(((-1.2,1.8,3.8),(-.3,1.55,-.6),43),((.3,1.8,3.9),(0,1.6,-1),43)),b4,sfx=[('seatbelt','tick'),('waits','tick'),('theirs','tick'),('too','tick')])
def b5(F):
    z=-3+F.t*1.2;car(F,-1.7,z,0,CC,'open',spin=F.t*1.2);driver(F,-1.7,z,DR,pose='drive',face='smile')
S.shot("Then he pulls out, at exactly twenty miles an hour.",C,(((-3.7,.8,5.2),(-1.6,1.0,-2),46),((-3.4,.9,6.2),(-1.6,1.0,-.6),46)),b5,sfx=[('pulls','engine',.7),('twenty','ding',.6)])
def b6(F):
    z=-9+F.t*1.4;car(F,-1.7,z,0,CC,'open',spin=F.t*1.4)
    for i in range(4):zz=-46+F.t*26-i*8;car(F,1.5 if i%2 else .6,zz,0,'#ffffff','police',spin=F.t*26,siren=True)
    hx=math.sin(F.t*1.2)*2.5;hel=join([sphere(.8,'#2c4a86',GLOSS,14,.85),tube((0,.1,-.5),(0,.35,-2.6),.13,'#2c4a86',GLOSS),box(.1,.7,.35,'#e8453c').move(0,.2,-2.7)]) if not hasattr(b6,'h') else b6.h;b6.h=hel;F.add(hel,T(hx,7.6,-9+F.t*3)@RY(.3));F.add(box(4.6,.04,.16,'#22242e'),T(hx,8.45,-9+F.t*3)@RY(F.t*31));F.shake=.25
S.shot("The police fly straight past him. Sirens. Helicopters. The lot.",C,(((-4.0,1.3,3.6),(-.3,2.6,-10),52),((-3.6,1.2,4.6),(-.2,2.8,-8),52)),b6,sfx=[(0,'siren',.9),('sirens','siren',.7),('helicopters','whoosh'),('helicopters+0.2','whoosh',.8),('helicopters+0.4','whoosh',.6)],lines=.7)
DK=join([sphere(.24,'#ffe9a0',GLOSS,12,.8).move(0,.26),sphere(.16,'#ffe9a0',GLOSS,12).move(0,.56,.15),cone(.07,.2,'#ff9a2a',GLOSS,6).at(T(0,.54,.27)@RX(1.57)),sphere(.03,'#111111',GLOSS,6).move(.09,.61,.27),sphere(.03,'#111111',GLOSS,6).move(-.09,.61,.27)])
def b7(F):
    car(F,-1.7,-7,0,CC,'open');driver(F,-1.7,-7,DR,pose='wave',face='happy')
    for i in range(6):F.add(DK,T(-4.4+F.t*1.15-i*.62+1.8,abs(math.sin(F.t*9+i))*.07,-2.3+(i%2)*.15)@RY(math.pi/2)@Sc(1.25 if i==0 else .75))
S.shot("Because they're looking for a getaway car. And getaway cars don't stop for ducks.",C,(((-.6,.75,2.6),(-1.4,.75,-4),46),((-1.0,.7,1.8),(-1.5,.75,-4),44)),b7,sfx=[('stop','skid',.5),('ducks','pop'),('ducks+0.15','pop'),('ducks+0.3','pop')],hold=.3)
def b8(F):
    car(F,-1.7,-7,0,CC,'open');driver(F,-1.7,-7,DR,pose='wave',face='smile');F.who(OL,-2.2+F.t*.45,-2.9,pose='walk',face='happy',sp=6);F.who(CP,1.15,-4.2,pose='wave',face='happy')
S.shot("He lets an old lady cross. She waves. A policeman waves too.",C,(((.6,1.5,3.2),(-.4,1.2,-4),46),((.2,1.5,2.4),(-.2,1.25,-4),46)),b8,sfx=[('lady','boing',.4),('policeman','siren',.25)])
RB=street('day',7);[RB.add(join([box(2.2,.35,.12,'#ffffff').move(0,.75)]+[box(.3,.36,.13,'#e8453c').move(-.9+k*.6,.75) for k in range(4)]+[box(.1,.8,.4,'#4a4f5e').move(sx*.9) for sx in(-1,1)]),x,0,-9) for x in(1.4,)]
def b9(F):
    k=F.at('thumbs');z=lerp(-9,-3,ease(F.u));car(F,-1.7,z,0,CC,'open',spin=z);driver(F,-1.7,z,DR,pose='drive',face='smile');F.who(CP,.2,-3.6,pose='pointup' if k>-.2 else 'cross',face='happy' if k>-.2 else 'angry');car(F,2.9,-6.5,.5,'#ff3f7a');car(F,3.0,-11.5,.3,'#ff8a1f');F.who(dict(top='#ffd23f',hat='spiky',hair='#222222'),1.75,-5.2,pose='cheer',face='cry')
S.shot("At the roadblock, every fast car gets pulled over. He gets a thumbs up.",RB,(((-.2,1.7,3.4),(-.1,1.25,-4),47),((-.6,1.6,2.4),(-.4,1.25,-4),46)),b9,sfx=[('roadblock','skid',.6),('thumbs','ding')])
def b10(F):cab(F,'smile',rf=('cry','happy','happy'),rp='hold');[F.glow(0,1.9,-1.5,1.5,'#ffe9b0',.15)]
S.shot("In the back, the boss starts crying. It's the most beautiful thing he's ever seen.",CI,(((.35,1.8,.5),(-.35,1.55,-1.85),60),((.1,1.75,.1),(-.6,1.6,-1.85),56)),b10,sfx=[('crying','sparkle',.7)])
def b11(F):cab(F,'smile',rf=('happy+','happy','scream'),rp='cheer');F.burst(0,2.3,-1,F.at('five'),34,('#8fd19a','#6abf7a','#cfeccf'),3,1.8,.10,grav=3)
S.shot("They've done it. Five million pounds.",CI,(((.3,1.75,4.2),(0,1.55,-.8),44),((0,1.75,3.6),(0,1.6,-.8),42)),b11,sfx=[('five','cash')])
CB=join([box(.52,.7,.04,'#a8703f',GLOSS,.01),box(.44,.58,.05,'#ffffff').move(0,.04),box(.2,.08,.08,'#c9ced8',METAL,.02).move(0,.64)]+[box(.3,.02,.06,'#9aa3b2').move(0,.14+i*.09) for i in range(5)])
def b12(F):
    cab(F,'deadpan',dp='hold',rf=('worried','worried','worried'),rp='idle');q=back(seg(F.at('clipboard'),-.5,-.1));F.add(CB,T(-.02,.78+q*.42,.5)@Sc(max(.01,q)*.95)@RZ(-.1))
S.shot("Then the driver turns around. He's holding a clipboard.",CI,(((-.2,1.7,4.2),(-.4,1.5,-.6),43),((-.3,1.6,3.1),(-.45,1.5,-.4),40)),b12,sfx=[(0,'heart',.8),('turns','creak',.8),('clipboard','sting',.8)],hold=.3)
def b13(F):
    car(F,-1.7,-6,0,CC,'open');driver(F,-1.7,-6,DR,pose='hold',face='deadpan')
    m=T(-1.7,1.72,-6.3);F.add(box(1.5,.5,.12,'#ffffff',GLOSS,.03),m);F.sign(LT,1.4,.46,m@T(0,.02,.07))
LT=sign_tex('DRIVING TEST',420,140,'#ffffff','#d8262e',radius=6)
S.shot("Because this isn't the getaway car. It's a driving test.",C,(((-1.2,1.5,2.2),(-1.7,1.2,-5.6),42),((-1.5,1.45,0),(-1.7,1.35,-5.6),40)),b13,sfx=[('test','boom'),('test+0.1','error',.6)],lines=.6,hold=.35)
def b14(F):cab(F,'smug',dp='hold',rf=('shock','shock','shock'),rp='scared');F.add(CB,T(.0,1.14,.4)@Sc(.85)@RZ(-.1))
S.shot("And they just got in with the examiner.",CI,(((.2,1.75,4.4),(0,1.55,-1),44),((.1,1.75,3.7),(0,1.6,-1.2),43)),b14,sfx=[('examiner','sting')],hold=.2)
def b15(F):
    car(F,1.7,-4,.35,'#d8463a','open');driver(F,1.7,-4,dict(top='#e8b23a',hat='cap',hatc='#22242e'),ry=.35,face='worried',look=.8*math.sin(F.t*2))
S.shot("The real getaway driver? He's still outside the bank.",C,(((1.4,1.5,3.4),(1.8,1.15,-4),43),((1.6,1.5,1.9),(1.75,1.25,-4),41)),b15,sfx=[('outside','horn',.6)],hold=.7)
