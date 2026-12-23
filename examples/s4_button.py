from props import *; from make import Story
S=Story('s4_button','The button that does NOTHING','stick',music='sneaky',speed=1.09,desc='Dave is the greatest lift button presser alive. There is one small problem.',tags=['funny','facts','story','animation','lift'])
D=dict(top='#e0527e',tie='#33374a',hat='spiky',hair='#b5642e',pants='#33374a');RM=dict(top='#4a8a5a',hat='hard',hatc='#ffc93c',vest='#ff8a1f',pants='#3c4456',beard='#7a4a2a')
FN=[dict(top='#4d8dff',hat='hairlong',hair='#e8b23a'),dict(top='#ffd23f',hat='cap',hatc='#3f7bff'),dict(top='#8a5fc7',hat='bun',hair='#dcdce4',specs=1),dict(top='#3fae8a',hat='beanie',hatc='#e8453c'),dict(top='#f08a3c',hat='comb',hair='#4a3a2e')]
def lobby(mood='office'):
    w=World(mood,3);w.add(room(9,4.4,8,'#dfe5ee','#b9c0cc',skirt='#8f9bb0'));w.add(join([box(.22,2.9,.3,'#aab4c4',METAL).move(sx*1.02,0,-3.9) for sx in(-1,1)]+[box(2.3,.24,.3,'#aab4c4',METAL).move(0,2.8,-3.9),box(1.9,2.8,.05,'#2a2e38').move(0,0,-3.98)]));w.add(box(.9,.34,.1,'#14161c').move(0,3.2,-3.92));w.add(cyl(.32,.5,'#c9886a',GLOSS,14).move(-2.7,0,-3.2));w.add(bush(w.rng,.55),-2.7,.5,-3.2);w.sr=8;return w
LB=lobby();FL=[sign_tex(t,180,70,'#14161c','#ff9a3a',radius=2) for t in('G','1','2','3')]
def doors(F,q,x=0,z=-3.86):
    for sx in(-1,1):F.add(DOORM,T(x+sx*(.46+.88*q),0,z))
    F.sign(FL[int(F.t*1.5)%4 if q<.05 else 0],.8,.3,T(0,3.23,-3.86),GLOW)
DOORM=join([box(.92,2.78,.06,'#c4ccd8',METAL,.01),box(.04,2.7,.07,'#8e99ab').move(-.40,.04)])
L_=World('office',5);L_.add(room(3.4,3.2,3.0,'#c9b28c','#7a4a3a',ceil='#f4ead4',skirt='#8a6a4a'));L_.add(join([box(3.2,.08,.1,'#d8b060',METAL).move(0,1.05,-1.42)]));L_.add(box(1.0,1.9,.08,'#e4e8f0',METAL,.02).move(.0,.85,-1.44));L_.sr=5
def btn(c,lit=0):return join([cyl(.17,.06,c,GLOW if lit else GLOSS,20),cyl(.21,.03,'#8e99ab',METAL,20)]).at(RX(math.pi/2))
BC=sign_tex('>|<',200,160,'#00000000','#22252f') if 0 else None
def arrow_tex(t):im=text_img(t,120,'#22252f','titan-one');q=Image.new('RGBA',(256,256),(0,0,0,0));im.thumbnail((230,230));q.paste(im,((256-im.width)//2,(256-im.height)//2),im);return Texture(np.array(q))
AR,ARo,A1,A2,A3=[arrow_tex(t) for t in('>I<','<I>','1','2','3')]
def panel(F,press=0,lit=0,second=0):
    for i,(tx,x,y) in enumerate(((A3,-.22,2.42),(A2,.22,2.42),(A1,-.22,2.0),(ARo,.22,2.0),(AR,0,1.52))):
        l=lit if i==4 else 0;p=.03*press if i==4 else 0;F.add(btn('#ffd98a' if l else '#f2f4f8',l),T(x,y,-1.39-p)@Sc(1.35 if i==4 else 1));F.sign(tx,.26 if i==4 else .19,.26 if i==4 else .19,T(x,y-(.13 if i==4 else .095),(-1.295 if i==4 else -1.315)-p))
    if second:F.add(btn('#ff6a5a'),T(0,1.02,-1.39)@Sc(1.25));F.sign(AR,.24,.24,T(0,.90,-1.30))
def d1(F):doors(F,clamp(1-F.at('fights')*1.2) if F.at('fights')>0 else 1);F.who(D,0,-3.0,pose='hips',face='angry')
S.shot("Every morning, Dave fights the same lift.",LB,(((0,1.8,3.2),(0,1.5,-3.6),46),((0,1.7,1.6),(0,1.5,-3.6),44)),d1,sfx=[(0,'elevator',.8),('fights','whoosh',.6)])
def d2(F):k=F.at('forty');panel(F,int(F.t*13)%2,int(F.t*13)%2);F.who(D,-.84,-.75,pose='press',pa=1.95,face='angry',sp=80);F.shake=.15
S.shot("He gets in, and he smashes the close door button. Forty times.",L_,(((.1,1.75,4.0),(-.25,1.5,-1),46),((0,1.75,3.4),(-.25,1.55,-1),45)),d2,sfx=[(.5+i*.16,'tick',.9) for i in range(20)],hold=.2)
def d3(F):doors(F,1-ease(seg(F.at('doors'),-.2,.8)));F.who(D,0,-3.45,pose='cheer',face='happy')
S.shot("And it works. The doors close. Every single time.",LB,(((0,1.6,1.2),(0,1.45,-3.6),44),((0,1.6,.4),(0,1.5,-3.6),42)),d3,sfx=[('works','ding'),('close','thud'),('time','sparkle',.6)])
TH=join([box(.5,.62,.4,'#fdfaf2',GLOSS,.12),box(.24,.62,.3,'#fdfaf2',GLOSS,.10).move(-.1,.5)])
def d4(F):
    F.who(D,-.75,-1,pose='pointup',face='smug',talk=True)
    for i,x in enumerate((.35,1.25)):F.who(FN[i],x,-1.5+i*.3,pose='idle' if i else 'think',face='shock',ph=i)
S.shot("He tells everyone. It's all in the thumb.",LB,(((.2,1.75,4.6),(.15,1.5,-1.2),44),((.15,1.75,3.9),(.1,1.5,-1.2),43)),d4,sfx=[('thumb','pop')])
CS=World('indoor',6);CS.add(room(7,3.8,6,'#ffe6b8','#c98f5e',skirt='#ffffff'));CS.sign(sign_tex([('THUMB CLUB','#ffffff',1.2),('lesson 1: press it','#ffe27a',1),('lesson 2: press it again','#ffe27a',1)],640,400,'#2c5a4a',border='#b98650',radius=8),2.6,1.6,0,1.75,-2.9);CS.sr=6
def d5(F):
    F.who(D,0,-1.9,sc=.8,pose='point',face='happy',talk=True)
    for i in range(5):F.who(FN[i],-1.1+i*.55,.5+(i%2)*.35,sc=.62,pose='press' if i%2 else 'pointup',face='blank',ph=i*.3)
S.shot("He starts giving lessons. People actually pay for them.",CS,(((.3,2.1,5.2),(0,1.5,-1.4),46),((0,2.0,4.6),(0,1.55,-1.4),45)),d5,sfx=[('lessons','bell',.6),('pay','cash')])
BK=join([box(.92,1.24,.16,'#d8463a',GLOSS,.02),box(.86,1.16,.13,'#fff8e8').move(.04,.04,0)]);BT=sign_tex([('PRESS','#ffffff',1.2),('HARDER','#ffe27a',1.2),('by Dave','#ffffff',.6)],360,480,'#d8463a',radius=4)
def d6(F):
    q=F.t*1.1;F.who(D,-.72,-.9,pose='cheer',face='happy');m=T(.62,1.05+.05*math.sin(F.t*3),-.4)@RY(-.25+.25*math.sin(q*1.3))@Sc(back(seg(F.t,0,.35))+.001);F.add(BK,m);F.sign(BT,.88,1.18,m@T(0,.03,.09));F.burst(.6,1.7,-.4,F.at('press'),24,speed=3)
S.shot("He writes a book. Press Harder.",CS,(((0,1.75,5.0),(0,1.5,-.7),45),((0,1.7,4.5),(0,1.5,-.7),44)),d6,sfx=[('book','thud'),('press','ding'),('harder','ding')])
ST=join([cyl(1.15,1.5,'#b9b2a4',0,24),cyl(.9,.35,'#cfc8ba',0,24).move(0,1.5),TH.at(T(0,1.82,0)@Sc(2.5)).tone('#ffcf33',METAL)]);DV=sign_tex('DAVE',300,130,'#7a5a2a','#ffe9a8',radius=6)
def statue(F,x,z):F.add(ST,T(x,0,z));F.sign(DV,1.0,.43,T(x,.95,z+1.17),MATTE)
def crowd(F,n=5,z=.7,poses=('cheer','wave'),f='happy'):
    for i in range(n):F.who(FN[i%5],-1.35+i*.68,z+(i%2)*.4,sc=.8,pose=poses[i%len(poses)],face=f,ph=i*.37)
OUT=World('day',9);ground(OUT,'#7fc45f');OUT.add(cyl(7,.06,'#d8d0c0',0,40).move(0,0,-1));[OUT.add(tower(OUT.rng,6,float(9+3*i%8),6,('#8fa8c8','#d98a6a','#e0c08a','#9fb89a')[i]),-12+i*8,0,-16) for i in range(4)];[OUT.add(tree(OUT.rng,4),sx*4.6,0,-5) for sx in(-1,1)];clouds(OUT);OUT.sr=9
def d7(F):statue(F,0,-2.2);[F.who(FN[i],-1.15+i*.78,1.0+(i%2)*.4,sc=.62,pose=('cheer','wave')[i%2],face='happy',ph=i*.37) for i in range(4)];F.who(D,1.55,-1.0,sc=.9,pose='hips',face='smug');F.glow(0,3.3,-1.2,2.0,'#fff2b0',.35*abs(math.sin(F.t*2)))
S.shot("They build him a statue.",OUT,(((0,1.3,7.6),(0,2.0,-1),46),((0,1.1,6.8),(0,2.0,-1),46)),d7,sfx=[('statue','bell'),('statue+0.2','cheer',.8)],hold=.35)
def d8(F):
    k=F.at('opens');panel(F);F.who(RM,-.78,-.4,pose='type',face='neutral');F.light(-.3,1.9,.3,'#ffe9b0',4,2.6)
S.shot("Then one night, the repair man opens the panel.",L_,(((.5,1.8,3.4),(-.2,1.5,-1),45),((.1,1.75,2.5),(-.2,1.6,-1),43)),d8,mood='dim',sfx=[('repair','step'),('opens','creak')])
INS=World('dim',7);INS.add(box(5,4,.2,'#3a3f4c').move(0,0,-1.2));INS.add(box(.2,4,3,'#343947').move(-1.8,0,-.4));INS.add(box(5,.1,4,'#2e323e').move(0,.3,0));INS.sr=4
SPR_=join([tube((.18*math.cos(i*.7),0+i*.018,.18*math.sin(i*.7)),(.18*math.cos((i+1)*.7),.018*(i+1),.18*math.sin((i+1)*.7)),.022,'#d8dde6',METAL,5) for i in range(46)])
def d9(F):
    k=F.at('spring');q=.12*math.sin(max(0,k)*22)*math.exp(-max(0,k)*3) if k>0 else 0;F.add(SPR_,T(0,1.62,-.5)@RX(math.pi/2)@Sc(1.3,1+q*3,1.3)@T(0,-.8,0));F.add(btn('#f2f4f8'),T(0,1.62,.12+q*.6)@Sc(1.6));F.sign(AR,.3,.3,T(0,1.47,.21+q*.6));F.light(.6,2.4,1.4,'#fff0c8',4,2.8)
    if F.at('wires')>-.2:F.spr_(-.9,2.6,-.7,.02,'#ffffff',.5,1)
S.shot("And behind the button, there's nothing. No wires. No circuit. Just a spring.",INS,(((2.9,2.1,1.9),(0,1.62,-.35),42),((2.7,2.0,1.4),(0,1.62,-.4),40)),d9,sfx=[('nothing','boom',.8),('wires','tick'),('circuit','tick'),('spring','boing')],hold=.35)
def d10(F):doors(F,1-ease(seg(F.u,.25,.8)));F.who(FN[4],0,-3.3,pose='idle',face='neutral')
S.shot("This is real, by the way. In loads of lifts, that button isn't connected to anything you can use.",LB,(((0,1.7,2.8),(0,1.5,-3.6),45),((0,1.7,1.8),(0,1.5,-3.6),44)),d10,sfx=[(0,'blip'),('isn\'t','error',.7)],flash=.5)
S.shot("It's called a placebo button. The doors were always going to close. It just makes you feel in charge.",L_,(((.1,1.8,2.2),(0,1.65,-1.4),42),((0,1.65,.9),(0,1.6,-1.4),42)),lambda F:panel(F,int(F.t*2.2)%2,int(F.t*2.2)%2),sfx=[('placebo','ding'),('always','thud',.6),('charge','sparkle',.5)])
def d12(F):F.who(RM,-.72,-1,pose='shrug',face='worried',talk=True);F.who(D,.72,-1,pose='idle' if F.at('dave')<0 else 'scared',face='smile' if F.at('dave')<.1 else 'cry')
S.shot("So now somebody has to tell Dave.",OUT,(((0,1.7,5.4),(0,1.45,-1),44),((.15,1.7,4.9),(.1,1.5,-1),43)),d12,sfx=[('dave','groan',.8)],hold=.3)
def d13(F):
    statue(F,0,-3.2);k=F.at('lift') ;F.who(RM,0,.6,pose='think',face='worried' if F.at('back')<0 else 'smug',look=-.6 if F.at('statue')<.5 else .6)
S.shot("The repair man looks at the statue. He looks at Dave. And he goes back to the lift.",OUT,(((0,1.6,4.8),(0,1.7,-.6),45),((0,1.65,3.8),(0,1.7,-.2),43)),d13,sfx=[('statue','tick'),('dave','tick'),('back','whoosh',.7)])
FT_=sign_tex([('CLOSE DOOR','#ffffff',1),('(FASTER)','#ffe27a',1)],420,170,'#d8463a',radius=10)
def d14(F):q=back(seg(F.at('second'),-.1,.25));panel(F,0,0,q>0);F.sign(FT_,.92*max(q,.001),.36*max(q,.001),T(0,.50,-1.33));F.light(0,1.2,.6,'#ffe9b0',3,1.4)
S.shot("And he puts in a second button. Close door. But faster.",L_,(((0,1.45,2.4),(0,.95,-1.4),43),((0,1.0,1.7),(0,.38,-1.4),43)),d14,sfx=[('second','pop'),('faster','ding')],lines=.5,hold=.3)
def d15(F):
    panel(F,0,0,1);F.sign(FT_,.92,.36,T(0,.50,-1.33));F.who(D,-.84,-.75,pose='press',pa=1.5,face='cry',sp=80);F.burst(0,2.2,-.6,F.t,30,speed=3,life=2.2,grav=3);F.shake=.12
S.shot("Dave cried for an hour. He's up to ninety presses a minute.",L_,(((.1,1.6,4.0),(-.25,1.05,-1),46),((0,1.6,3.5),(-.25,1.0,-1),45)),d15,sfx=[('dave','cheer',.6)]+[(1.2+i*.12,'tick') for i in range(20)],hold=.6)
