from props import *; from make import Story
S=Story('s3_camera','There are 8 cameras. Tonight there are 9.','stick',music='horror',speed=1.0,desc='Night shift. Eight cameras. Then one more turns on.',tags=['horror','scary story','creepy','animation','night shift'])
G=dict(top='#40548a',hat='police',hatc='#2b375e',star='#ffd23f',pants='#232a40',tash='#6b4a30',fat=.29);IT=dict(top='#0c0c10',pants='#0c0c10',skin='#d9dcd6',shoes='#0c0c10',fat=.17,gloves='#d9dcd6')
def corridor(i,t):
    s_,c=surf(256,192);r=random.Random(i);b=.16+.05*r.random();c.set_source_rgb(b,b*1.12,b*1.05);c.paint();x,y=128+r.uniform(-30,30),84+r.uniform(-8,8);w,h=26,22
    for q,k in(((0,192,256,192,x+w,y+h,x-w,y+h),.24),((0,0,256,0,x+w,y-h,x-w,y-h),.12),((0,0,0,192,x-w,y+h,x-w,y-h),.19),((256,0,256,192,x+w,y+h,x+w,y-h),.21)):c.set_source_rgb(k,k*1.1,k*1.05);c.move_to(q[0],q[1]);c.line_to(q[2],q[3]);c.line_to(q[4],q[5]);c.line_to(q[6],q[7]);c.fill()
    for j in range(3):z=.25+j*.25;a=lerp(0,x-w,z);h2=lerp(96,h,z);cy=lerp(96,y,z);c.set_source_rgb(.34,.38,.36);c.rectangle(a-2 if i%2 else 256-lerp(0,256-x-w,z)-10,cy-h2*.45,12*(1-z*.7),h2*1.25);c.fill()
    c.set_source_rgb(.55,.6,.56);c.rectangle(x-8,y-h+2,16,3);c.fill();return fin(s_,f'CAM {i}',t,i)
_N=np.random.default_rng(4).integers(-20,20,(6,192,256,1))
def fin(s_,label,t,i=0,big=False):
    im=Image.fromarray(to_rgba(s_));d=ImageDraw.Draw(im);d.text((74 if label=='CAM 9' and big else 8,6),label,fill='#e9ffe9',font=pf('fredoka',22));d.ellipse((230,12,242,24),fill='#ff4040' if int(t*2+i)%2 else '#401010');a=np.array(im).astype(np.int16);n=_N[int(t*12+i)%6];a[:,:,:3]+=n;a[::3,:,:3]=a[::3,:,:3]*8//10;a[:,:,0]=a[:,:,0]*88//100;a[:,:,2]=a[:,:,2]*94//100;return Texture(np.clip(a,0,255).astype(np.uint8))
def cam9(t,pose='sit',face='deadpan',it=0,itpose='idle',off=0,lean=0):
    s_,c=surf(256,192)
    if off:
        c.set_source_rgb(.03,.03,.04);c.paint();im=Image.fromarray(to_rgba(s_));a=np.array(im).astype(np.int16)
        if off<1:a[:,:,:3]+=np.random.default_rng(int(t*30)).integers(0,150,(192,256,1))
        return Texture(np.clip(a,0,255).astype(np.uint8))
    c.set_source_rgb(.10,.115,.11);c.paint();c.set_source_rgb(.15,.17,.16);c.rectangle(0,138,256,60);c.fill();c.set_source_rgb(.055,.06,.06);c.rectangle(150,34,52,106);c.fill();c.set_source_rgb(.2,.22,.21);c.set_line_width(3);c.rectangle(150,34,52,106);c.stroke();c.set_source_rgb(.18,.2,.19);c.rectangle(16,40,44,60);c.fill();im=Image.fromarray(to_rgba(s_))
    def put(sp,p,f,h,x,y,dim):
        a=draw_stick(sp,p,f,t,int(h),False,0,{});a=a.astype(np.float32);a[:,:,:3]*=dim;q=Image.fromarray(a.astype(np.uint8));im.alpha_composite(q,(int(x-h/2),int(y))) if y>=0 else im.alpha_composite(q.crop((0,-int(y),q.width,q.height)),(int(x-h/2),0))
    if it:put(IT,itpose,'creepy' if it>1 else 'blank',214,166,-34,.62 if it>1 else .4)
    q=150*(1+lean*.35);put(G,pose,face,q,112,168-q*.72-lean*6,.72)
    s2,c2=surf(256,192);b=np.array(im);al=b[:,:,3:4]/255.;arr=np.ndarray((192,s2.get_stride()//4,4),np.uint8,s2.get_data());arr[:,:256,:3]=(b[:,:,[2,1,0]]*al).astype(np.uint8);arr[:,:256,3]=255;s2.mark_dirty();return fin(s2,'CAM 9',t,9,True)
R=World('dim',3);R.add(room(6.4,3.8,6,'#4c5874','#3a3d4c',ceil='#2a2e3e',skirt='#2c3448'));R.add(box(4.4,.1,1.0,'#5a4a3e',GLOSS,.02).move(0,.86,-1.9));R.add(box(4.2,.86,.9,'#3c342e').move(0,0,-1.95));POS=[(-1.1,2.62),(0,2.62),(1.1,2.62),(-1.1,1.86),(0,1.86),(1.1,1.86),(-1.1,1.10),(0,1.10),(1.1,1.10)]
for x,y in POS:R.add(box(1.02,.70,.12,'#161820',GLOSS,.02).move(x,y-.03,-2.5))
R.add(cyl(.09,.16,'#c9583a',GLOSS,12).move(1.7,.96,-1.75));R.add(box(.5,.03,.34,'#d8d4c4').move(-1.5,.96,-1.75));R.sr=6
def wall(F,nine=1,**k):
    for i,(x,y) in enumerate(POS):
        if i<8:F.sign(C_[i][int(F.t*8)%3],.94,.64,T(x,y,-2.43),GLOW)
        elif nine:F.sign(cam9(F.t,**k),.94,.64,T(x,y,-2.43),GLOW)
        else:F.add(box(.94,.64,.02,'#08090c',GLOSS),T(x,y,-2.44))
    F.light(0,2.0,-1.6,'#9fd8c0',7,1.9)
C_=[[corridor(i+1,j*.25) for j in range(3)] for i in range(8)]
def back(F,z=-.55,**k):F.add(chair('#2a2d3a'),T(0,0,z+.35)@RY(math.pi)@Sc(1.0));F.who(dict(G,tash=None,star=None),0,z,y=.18,pose=k.get('pose','sit'),face='blank',sc=1.05)
def c1(F):wall(F,0);back(F,-.3)
S.shot("This security guard watches eight cameras.",R,(((0,2.0,4.6),(0,1.75,-2),46),((0,2.0,3.5),(0,1.8,-2),46)),c1,sfx=[(0,'boom',.5),('eight','tick')],hold=.35)
def c2(F):wall(F,0)
S.shot("Same building. Same empty corridors. Every single night.",R,(((-.9,2.4,-.2),(-.6,2.3,-2.5),48),((.6,2.1,-.2),(.5,2.0,-2.5),48)),c2,sfx=[('building','tick'),('corridors','tick'),('night','tick')],hold=.35)
def c3(F):k=F.at('nine');wall(F,1 if k>-.1 else 0,off=.5 if -.1<k<.12 else 0)
S.shot("But tonight, there are nine.",R,(((.4,1.9,.6),(.4,1.8,-2.5),46),((1.0,1.35,-.8),(1.08,1.15,-2.5),44)),c3,sfx=[('nine-0.1','zap',.6),('nine','sting')],hold=.7)
def full(**kw):
    def f(F):
        q={a:(b(F) if callable(b) else b) for a,b in kw.items()};F.sign(cam9(F.t,**q),3.0,2.25,T(0,1.0,0),GLOW)
    return f
X=World('noir',1);X.add(box(3.5,2.7,.3,'#14161e',GLOSS,.06).move(0,.78,-.2));X.sr=5
VC=(((0,2.12,7.6),(0,1.95,0),42),((0,2.12,6.2),(0,1.95,0),42))
S.shot("Camera nine shows a man, sitting in a dark room, watching screens.",X,VC,full(),sfx=[(0,'buzz',.35)],hold=.3)
S.shot("He leans closer. The man on the screen leans closer.",X,(((0,2.12,6.4),(0,1.95,0),42),((-.1,2.1,5.2),(-.1,1.9,0),42)),full(lean=lambda F:eout(seg(F.at('man'),.5,1.4))),sfx=[('leans','creak',.35),('screen','creak',.35)],hold=.3)
def front(F,face,pose='sit',eyes=0,look=0,hand=None,**k):
    F.add(box(3.4,.1,.7,'#5a4a3e',GLOSS,.02),T(0,.78,1.0));F.add(chair('#2a2d3a'),T(0,0,0)@Sc(1.25));F.who(G,0,.12,y=.2,pose=pose,face=face,look=look,sc=1.05,**k);F.light(0,1.5,2.0,'#a8e0c8',5,2.6)
    if eyes:
        for sx in(-1,1):F.glow(.95+sx*.10,2.62,-2.4,.09,'#ffffff',eyes,1.3)
Q=World('noir',2);Q.add(room(6.4,3.8,6,'#4c5874','#3a3d4c',skirt='#2c3448'));Q.add(box(1.3,2.9,.1,'#0a0b10').move(.95,0,-2.98));Q.add(join([box(.12,3.0,.14,'#6a7490').move(.95+sx*.7,0,-2.95) for sx in(-1,1)]+[box(1.52,.12,.14,'#6a7490').move(.95,2.95,-2.95)]));Q.add(shelf(Q.rng,1.5,2.3,'#4a4452'),-1.9,0,-2.7);Q.sr=6
S.shot("So he waves.",Q,(((0,1.75,5.2),(0,1.5,0),44),((0,1.75,4.5),(0,1.55,0),43)),lambda F:front(F,'neutral','wave',dy=-.42,lL=1.1,kL=-1.1,lR=1.1,kR=-1.1),sfx=[('waves','swish')],hold=.25)
S.shot("It waves.",X,(((-.2,2.1,5.4),(-.15,1.85,0),42),((-.2,2.1,4.9),(-.15,1.85,0),42)),full(pose='wave',face='neutral'),sfx=[(0,'swish'),('waves','heart')],hold=.4)
S.shot("And he laughs. It's him. Somebody's just put a camera in his office.",Q,(((.2,1.75,4.8),(0,1.5,0),44),((-.1,1.75,4.2),(0,1.55,0),42)),lambda F:front(F,'happy','laugh',dy=-.42,lL=1.1,kL=-1.1,lR=1.1,kR=-1.1),sfx=[('him','ding',.4)],hold=.25)
S.shot("So he looks at himself for a bit. Fixes his hat.",X,(((-.2,2.1,5.4),(-.15,1.85,0),42),((-.2,2.1,5.0),(-.15,1.85,0),42)),full(pose=lambda F:'pointup' if F.at('fixes')>0 else 'sit',face='smile'),sfx=[('fixes','swish',.6)],hold=.4)
S.shot("And that's when he counts the people on the screen.",Q,(((0,1.8,4.4),(0,1.6,0),42),((0,1.85,3.0),(0,1.75,0),40)),lambda F:front(F,'deadpan' if F.at('counts')<0 else 'worried'),sfx=[('counts','heart'),('people','heart'),('screen','heart')],hold=.45)
S.shot("One. That's him. In the chair.",X,(((-.35,2.0,3.0),(-.25,1.75,0),40),((-.35,2.0,2.7),(-.25,1.78,0),40)),full(face='worried',it=0),sfx=[(0,'heart'),('him','heart'),('chair','heart')],hold=.6)
S.shot("Two.",X,(((.05,2.12,5.6),(.05,1.9,0),42),((.15,2.2,4.5),(.15,2.0,0),42)),full(face='worried',it=2),sfx=[(0,'sting',1.2),(0,'boom')],hold=1.3,flash=.35)
S.shot("He doesn't turn around. He just watches the screen.",Q,(((0,1.8,4.6),(0,1.6,0),42),((.15,1.95,3.4),(.1,1.8,0),42)),lambda F:front(F,'shock','scared',dy=-.42,lL=1.1,kL=-1.1,lR=1.1,kR=-1.1,eyes=.9*seg(F.at('screen'),-.5,.4)),sfx=[(0,'heart'),('around','heart'),('just','heart'),('screen','heart')],hold=.7)
S.shot("It lifts one hand. And it waves.",X,(((.15,2.2,4.8),(.15,1.98,0),42),((.4,2.3,3.3),(.4,2.12,0),42)),full(face='shock',it=2,itpose=lambda F:'wave' if F.at('hand')>0 else 'idle'),sfx=[('hand','creak',.6),('waves','heart')],hold=.9)
S.shot("Then camera nine switched off.",R,(((1.0,1.6,.4),(.9,1.3,-2.5),44),((1.05,1.4,-.6),(1.08,1.15,-2.5),42)),lambda F:wall(F,1,off=1 if F.at('off')>.12 else .5 if F.at('off')>-.1 else 0,face='shock',it=2),sfx=[('off','zap',.7)],hold=.5)
def c15(F):
    k=F.at('lights')+.35;front(F,'shock','scared',dy=-.42,lL=1.1,kL=-1.1,lR=1.1,kR=-1.1,eyes=1);F.fade=1 if 0<k<.95 else 0
    if k>0:F.lights=[]
    if k>=.95:
        F.add(box(9,9,.05,'#000000',GLOW),T(0,-3,1.5));q=seg(k,.95,1.1)*(0 if 1.38<k<1.46 else 1)
        for sx in(-1,1):F.glow(sx*.085,1.84,1.7,.045,'#ffffff',q,1.3)
S.shot("And so did the lights.",Q,(((0,1.8,3.8),(0,1.65,0),42),((0,1.85,3.3),(0,1.7,0),42)),c15,sfx=[('lights-0.35','thud'),('lights+0.5','creak',.8)],hold=1.3)
