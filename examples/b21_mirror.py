from sets import *; from make import Story
S=Story('b21_mirror','In this town, your reflection is 2 seconds late','block',music='horror',speed=1.0,desc='There is only one rule. If it is ever EARLY, leave the room.',tags=['horror','in this town','scary story','mirror','animation'])
S.proper=('nora',)
NO=dict(top='#e0527e',hat='long',hair='#3a2418',pants='#4a5a8a',sleeve='#f2c9a0',shoes='#ffffff');SH=dict(top='#5fd38a',hat='cap',hatc='#e8453c',pants='#3a4a6a');MA=dict(top='#f0a030',hat='side',hair='#d8a848',pants='#5a4a3a',specs=1);GR=dict(top='#8a5fc7',hat='bun',hair='#c8c8d4',pants='#5a4a7a',specs=1)
MW,MH=2.1,2.35;MZ=-1.6
def rm(mood='indoor',wall='#8fc7c0',floor='#8a6a52',seed=3):
    """a room, and the same room again through a hole in the wall, which is the mirror"""
    w=World(mood,seed);W2=6.4;h=3.9;D=5.2
    w.add(box(W2,.1,D,floor).move(0,-.1,MZ+D/2));w.add(box(W2,.1,D,floor).move(0,-.1,MZ-D/2-.15))
    y0=.25
    w.add(join([box((W2-MW)/2,h,.15,wall).move(s*(MW/2+(W2-MW)/4),0,MZ-.075) for s in(-1,1)]+[box(MW,y0,.15,wall).move(0,0,MZ-.075),box(MW,h-y0-MH,.15,wall).move(0,y0+MH,MZ-.075)]))
    for s in(-1,1):w.add(box(.12,h,D,shade(wall,.92)),s*W2/2,0,MZ+D/2);w.add(box(.12,h,D,shade(wall,.86)),s*W2/2,0,MZ-D/2-.15)
    w.add(box(W2,h,.12,shade(wall,.86)),0,0,MZ-D-.1);w.add(door(1.0,2.1,'#7a4a34','#e8f0f0'),.95,0,MZ-D)
    w.add(join([box(.14,MH+.28,.2,'#d8a848',METAL,.03).move(s*(MW/2+.07),y0-.14) for s in(-1,1)]+[box(MW+.28,.14,.2,'#d8a848',METAL,.03).move(0,y) for y in(y0-.14,y0+MH)]),0,0,MZ)
    w.add(join([box(.36,.03,1.4,'#e8e0d0')]),0,0,0) if 0 else None
    w.sr=6;return w
R=rm();N=rm('dim','#7a9aa8','#6a5a58')
def mir(F,k=1):
    """the glass"""
    F.spr_(-.55,2.2,MZ+.12,.03,'#ffffff',.0)
    for i,(x,y) in enumerate(((-.62,2.15),(-.50,1.98))):
        for j in range(40):F.spr_(x-.2+j*.007,y+j*.011,MZ+.10,.03,'#ffffff',.045*k,0)
def lt(F,k=1.):F.light(.6,2.9,1.6,'#ffe9d0',7,1.2*k);F.light(-.4,2.8,MZ-1.8,'#dff0ff',6,1.3*k)
Z1,Z2=-.35,-2.95
def two(F,real,ref,xr=.0,sp=NO,d=0):
    """real person from behind, reflection facing us. real/ref = dict for who()"""
    F.who(sp,xr-.73,Z1,sc=.92,**{**dict(ry=math.pi),**real});refl(F,sp,.30,**ref);mir(F)
def refl(F,sp,x,**k):F.who(sp,-x,Z2,**{**dict(ry=0,pre=Sc(-1,1,1)),**k})
C1=(((.60,1.95,5.7),(-.27,1.5,-1.6),46),((.50,1.9,5.2),(-.27,1.5,-1.6),46))
def a1(F):lt(F);k=F.at('late');w='wave';two(F,dict(pose='cheer' if F.t<1.2 else 'idle',face='smile'),dict(pose='idle' if F.t<2.0 else 'cheer',face='smile' if F.t<2.0 else 'happy'),-.05)
S.shot("In this town, your reflection is two seconds late.",R,C1,a1,sfx=[(0,'swish'),('reflection','sparkle',.6),('two','tick'),('late','tick')],hold=.5)
def a2(F):
    lt(F);k=F.at('wave');b=F.at('back');two(F,dict(pose='wave' if -.1<k<.9 else 'idle'),dict(pose='wave' if b>-.35 else 'idle',face='happy' if b>-.35 else 'smile'),-.05,SH)
S.shot("You wave. You wait. It waves back.",R,C1,a2,sfx=[('wave','swish'),('wait','tick'),('wait+0.4','tick'),('back','ding')],hold=.35)
def a3(F):
    lt(F);k=F.at('spin');q=ease(seg(k,0,.45));two(F,dict(ry=math.pi+TAU*q),dict(ry=0 if F.at('back')<-.3 else math.pi,face='happy'),-.05,MA)
S.shot("It's brilliant. If you spin round quickly, you can see the back of your own head.",R,C1,a3,sfx=[('brilliant','ding',.6),('spin','whoosh'),('head','pop'),('head+0.1','boing',.6)],hold=.35)
def a3b(F):
    lt(F);k=F.at('last');two(F,dict(pose='hips',ry=math.pi*.98),dict(pose='idle' if k<-.3 else 'point',face='deadpan' if k<-.3 else 'angry'),-.05,GR)
S.shot("My gran argues with hers. It always gets the last word.",R,C1,a3b,sfx=[('argues','groan',.5),('last','thud',.6),('word','boing',.5)],hold=.35)
RL=sign_tex([('IF YOU ARE LATE:','#ffffff',.7),('normal','#7be07b',1),('IF YOU ARE EARLY:','#ffffff',.7),('GET OUT','#ff6a5a',1.5)],600,560,'#23283a',border='#d8a848');RW=World('dim',6);RW.add(box(6,6,.2,'#7a9aa8').move(0,-1,-.2));RW.sign(sign_tex([('MIRROR LATE?','#ffffff',.75),("that's fine",'#7be07b',.9),('MIRROR EARLY?','#ffffff',.75),('GET OUT','#ff6a5a',1.5)],600,560,'#23283a',border='#d8a848'),2.3,2.15,0,1.05,.02);RW.sr=5
S.shot("There's only one rule. If it's ever early, you leave the room.",RW,(((.3,2.1,7.2),(0,1.9,0),43),((0,2.1,6.0),(0,1.9,0),43)),lambda F:F.light(.5,3.0,2.6,'#ffd8b0',7,2.8),sfx=[('one','tick'),('early','boom'),('leave','heart')],hold=.35)
BR=join([box(.07,.30,.05,'#ffd23f',GLOSS,.02),box(.15,.30,.09,'#ffd23f',GLOSS,.03).move(0,.28),box(.10,.26,.06,'#f4f4f4').move(0,.30,.06)])
def brush(F,x,z,up,y=0):F.add(BR,T(x,1.32 if up else .42,z)@RZ(.5*math.sin(F.t*5) if up else 0))
S.shot("My name's Nora. And this morning, I was brushing my hair.",R,(((.25,1.9,2.9),(0,1.55,-2.6),42),((.1,1.85,2.1),(0,1.55,-2.8),42)),lambda F:(lt(F),refl(F,NO,0,pose='think',face='happy' if F.at('morning')<0 else 'smile',talk=True),F.add(BR,T(-.52,1.42+.10*math.sin(F.t*6),Z2+.25)@RZ(-.3)),mir(F)),sfx=[('nora','pop'),('brushing','swish',.6)],hold=.2)
def nl(F,k=1):F.light(.8,2.8,1.7,'#c8d8ff',7,1.2*k);F.light(-.4,2.8,MZ-1.6,'#b8d4ff',6,1.5*k);F.light(-.3,2.0,MZ-.15,'#d0dcff',4,1.3*k)
def a6(F):
    nl(F);k=F.at('down');two(F,dict(pose='think'),dict(pose='think' if k<-.2 else 'idle',face='smile' if k<-.2 else 'blank' if 0 else 'neutral',noblink=1),-.05);F.add(BR,T(-1.26,1.36+.05*math.sin(F.t*6),Z1-.2)@RZ(.3))
    F.add(BR,T(-.22,1.42+.05*math.sin(F.t*6),Z2+.3)@RZ(.3)) if k<-.2 else F.add(BR,T(-.12,.50,Z2+.25)@RZ(2.8))
S.shot("And my reflection, put the brush down.",N,C1,a6,sfx=[('reflection','heart'),('down','thud',.7)],hold=.4)
S.shot("I was still holding mine.",N,(((.5,1.8,4.7),(-.40,1.45,-.9),45),((.4,1.75,4.1),(-.44,1.45,-.9),45)),lambda F:(nl(F),two(F,dict(pose='think',ry=math.pi*.97),dict(pose='idle',face='neutral',noblink=1),-.05),F.add(BR,T(-1.26,1.36,Z1-.15)@RZ(.3))),sfx=[('holding','heart'),('mine','heart')],hold=.4)
def a8(F):
    nl(F);k=F.at('put');two(F,dict(pose='think' if k<0 else 'idle'),dict(pose='idle',face='neutral',noblink=1),-.05);q=clamp(k/.4)
    F.add(BR,T(-1.26+.05*q,1.36-.86*q,Z1-.2)@RZ(.3+2.5*q))
S.shot("Two seconds later, I put it down. I didn't want to. My arm just did it.",N,(((.55,1.9,5.4),(-.28,1.5,-1.6),45),((.45,1.85,4.9),(-.28,1.5,-1.6),45)),a8,sfx=[('two','tick'),('seconds','tick'),('put','thud'),('arm','heart')],hold=.35)
def a9(F):nl(F);F.who(NO,0,Z2,face='neutral' if F.at('tilted')<0 else 'worried' if F.at('looked')<0 else 'worried',noblink=1,hz=.35*ease(seg(F.at('tilted'),-.1,.3))*(1-seg(F.at('looked'),-.2,.2)),ry=2.6*ease(seg(F.at('looked'),-.1,.6)) if 0 else 0,look=-1.0*ease(seg(F.at('looked'),0,.6)));mir(F)
S.shot("She tilted her head. Two seconds. I tilted mine. Then she looked over her shoulder.",N,(((.25,1.8,2.2),(0,1.6,-2.8),42),((.05,1.75,1.0),(0,1.62,-2.8),41)),a9,sfx=[('tilted','creak',.5),('seconds','heart'),('looked','riser',.6)],hold=.35)
DRK_=0;DRK=box(1.0,2.05,.03,'#020206',0)
def a10(F):
    nl(F,.8);k=F.at('screamed');F.who(NO,-.38,Z2,face='scream' if k>-.05 else 'worried',pose='scared' if k>-.05 else 'idle',noblink=1,ry=math.pi*.0,look=0 if k>-.05 else -1.0);mir(F)
    F.add(DRK,T(.95,0,MZ-5.05));q=seg(k,-1.1,-.2)
    for s in(-1,1):F.glow(.95+s*.13,1.72,MZ-4.9,.11,'#ffffff',.95*q,1.6);F.spr_(.95+s*.13,1.72,MZ-4.85,.05,'#ffffff',q)
    F.shake=.35*seg(k,0,.1)*max(0,1-k)
def a10b(F):
    nl(F,.7);F.who(NO,-.42,Z2,face='worried',pose='idle',noblink=1,look=-1.0);mir(F);F.add(DRK,T(.95,0,MZ-5.05));q=seg(F.at('open'),-.1,.6)
    for s in(-1,1):F.glow(.95+s*.13,1.72,MZ-4.9,.11,'#ffffff',.9*q,1.6);F.spr_(.95+s*.13,1.72,MZ-4.85,.05,'#ffffff',q)
S.shot("The door behind her was open. I'd shut that door.",N,(((-.0,1.8,2.9),(.13,1.55,-3),44),((-.0,1.75,2.3),(.13,1.55,-3),44)),a10b,sfx=[('door','heart'),('open','creak',.7),('shut','heart'),('door+0.3','heart')],hold=.5)
S.shot("And she screamed.",N,(((-.0,1.75,2.3),(.13,1.55,-3),44),((-.0,1.7,1.8),(.10,1.55,-3),44)),a10,sfx=[(0,'heart'),('screamed','sting'),('screamed','boom')],hold=1.0,pre=.4)
def a11(F):F.light(.3,1.9,1.6,'#b8ccff',6,1.6);F.light(0,2.8,-3.4,'#6a86c8',5,.9);k=F.at('ago');F.who(NO,0,Z1,face='worried' if k<.1 else 'shock',noblink=1);d=seg(k,.55,.75);F.env.update(expo=lerp(1.12,.42,d));q=seg(k,.8,1.1);[(F.glow(s*.15,2.48,-1.2,.10,'#ffffff',q,1.8),F.spr_(s*.15,2.48,-1.19,.05,'#ffffff',q)) for s in(-1,1)]
S.shot("That was one second ago.",N,(((0,1.75,3.4),(0,1.55,-.4),42),((0,1.65,1.9),(0,1.6,-.4),40)),a11,sfx=[('one','heart'),('second','heart'),('ago','heart'),('ago+1.0','boom')],hold=1.7)
