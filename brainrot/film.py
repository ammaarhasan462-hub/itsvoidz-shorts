"""python3 brainrot/film.py sheet [n] | render out.mp4"""
import sys,os,json,subprocess;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,H_+'/../kit']
import make,cv2,soundfile as sf;from make import *;from cast import *;import sound as Z;from sound import B,SR,sing,speak,fx
TITLE='HR called my cat in for a meeting';DESC="His name is Kevin. There have been complaints. #shorts #brainrot #cat"
S0=make.Story('brainrot_hr',TITLE,'block');S0.proper=('kevin','linda','i','im');TL=[];CUE=[]
def shot(cam,draw,world,parts=(),sfx=(),dur=None,hold=.08,pre=0,fxs=(),top=None,**k):
    """parts: [(offset or None=after previous, audio, words, gain)]"""
    S0.shot('',world,cam,draw,**k);q=dict(S0.shots[-1]);t0=TL[-1]['t0']+TL[-1]['dur'] if TL else 0;e=pre;W_=[];V=[]
    for o,a,w,g in parts:o=e if o is None else o;W_+=[(o+x,o+y,c) for x,y,c in w];V.append((o,a,g));e=max(e,o+(w[-1][1] if w else len(a)/SR))
    d=dur if dur else e+hold;d=round(d*30)/30;n=int(d*SR)+SR;lv=np.zeros(n,np.float32)
    for o,a,g in V:i=int(o*SR);m=min(len(a),n-i);lv[i:i+m]+=a[:m]
    en=np.sqrt(np.convolve(lv**2,np.ones(1000)/1000,'same'));q.update(t0=t0,dur=d,voice=np.zeros(0),words=W_,en=en/(en.max()+1e-6),fxs=fxs,top=top);TL.append(q)
    for o,a,g in V:CUE.append((t0+o,a,g,'v'))
    for o,nme,g in sfx:CUE.append((t0+o,fx(nme),g,'f'))
def mo(F):e=F.shot['en'];return clamp(float(e[min(len(e)-1,int(F.t*SR))])*1.35)
def say(t,v='bf_emma',sp=1.28,g=.8,**k):a,w=speak(t,v,sp,**k);return(None,a,w,g)
# ---------- worlds ----------
OF=inside('office','#d5e2ee','#8d93a5',w=6.4,h=3.6,d=6,sr=5);PST=sign_tex([('YOU ARE','#ffffff',1),('VALUED','#ffe27a',1.3),('(legally)','#ffffff',.6)],420,560,'#2f7f86',radius=6)
OF.sign(PST,1.0,1.33,-1.0,1.35,-2.9);OF.add(window(1.3,1.3,'#bfe6ff'),1.35,1.3,-2.95);OF.add(cyl(.28,.45,'#c9886a',GLOSS,14).move(-2.2,0,-2.3));OF.add(bush(OF.rng,.55),-2.2,.45,-2.3)
CH=join([box(.95,.12,.85,'#2f3650',GLOSS,.04).move(0,.42),box(.95,1.15,.14,'#2f3650',GLOSS,.05).move(0,.5,-.45),cyl(.05,.42,'#8a93a5',METAL,8)]+[tube((0,.08,0),(.42*math.cos(a),.05,.42*math.sin(a)),.03,'#8a93a5',METAL,6) for a in np.arange(5)*TAU/5])
OC=World('office',3);OC.items=list(OF.items);OC.tx=list(OF.tx);OC.add(CH,0,0,-.4);OC.sr=4
OL=World('office',4);OL.items=list(OF.items);OL.add(table(2.6,.92,1.0,'#a8703f'),0,0,.35);OL.sign(sign_tex('LINDA - HR',420,110,'#20242f','#ffffff',radius=6),.95,.25,0,.92,.72);OL.add(mug('#ff5d5d').move(.95,.92,.3));OL.add(box(.5,.05,.65,'#ffffff').move(-.8,.92,.35));OL.sr=5
KT=inside('indoor','#ffe2b0','#b9855a',sr=4);KT.add(box(5.5,.95,1.0,'#ffffff',GLOSS,.03).move(0,0,-1.2));KT.add(box(5.6,.08,1.1,'#5a4a44',GLOSS,.02).move(0,.95,-1.2))
MW=join([box(1.5,.95,.08,'#2a2d38',GLOSS).move(0,0,-.40),box(1.5,.09,.85,'#2a2d38',GLOSS),box(1.5,.09,.85,'#2a2d38',GLOSS).move(0,.86),box(.09,.95,.85,'#2a2d38',GLOSS).move(-.71),box(.36,.95,.85,'#2a2d38',GLOSS).move(.57),box(.24,.12,.02,'#3dff7a',GLOW).move(.57,.68,.43)]+[cyl(.045,.02,'#c9ced8',METAL,10).at(T(.49+.08*(i%3),.22+.12*(i//3),.43)@RX(math.pi/2)) for i in range(9)]);KT.add(MW,.0,1.03,-1.1);KT.sign(sign_tex('9:00:00',200,70,'#10131a','#3dff7a',radius=2),.27,.1,.57,1.72,-.655)
FI=join([ell((0,0,0,.30,.13,.07),'#6fb6d8',GLOSS),cone(.13,.2,'#4d93b8',GLOSS,8).at(T(-.42,0,0)@RZ(-math.pi/2)@S(1,1,.4)),ell((.17,.04,.06,.035,.035,.02),'#ffffff',GLOSS,10),ell((.175,.04,.075,.017,.017,.012),'#0b0b10',GLOSS,8)])
CO=World('office',6);CO.add(room(5,3.5,14,'#e8e2d2','#6f7fa0'));CO.sr=6
for i in range(4):[CO.add(door(1,2.1,'#8a5a3a').at(RY(-sx*math.pi/2)),sx*2.45,0,-5+i*3) for sx in(-1,1)]
DI=World('noir',7)
for i in range(9):
    for j in range(9):DI.add(box(.96,.05,.96,('#ff3d8b','#3dc3ff','#ffd23f','#7a4dff')[(i*2+j*3)%4],GLOSS,.01).move(i-4,-.05,j-6))
DI.add(box(12,7,.2,'#20183a').move(0,0,-6));DI.sr=6
LINDA=dict(top='#3a4a7a',hat='bun',hair='#8a5a3a',specs=1,skin='#f2c9a0',tie='#ff8fb5',pants='#2c3a63')
def linda(F,face='deadpan',pose='idle',**k):F.who(LINDA,0,-.45,face=face,pose=pose,talk=True,noblink=1,**k)
def kev(F,**k):k.setdefault('mouth',mo(F));k.setdefault('eyes','flat');cat(F,0,.46,-.35,tie=True,**k)
KC=((0,1.35,3.4),(0,1.22,-.3),38);KZ=((0,1.55,1.75),(0,1.48,-.3),38);LC=((0,1.65,3.5),(0,1.45,-.4),38)
# ---------- songs ----------
CAT=((0,1.,1.),(-12,.86,.45));CHO=((0,1.,1.),(12,1.25,.5),(7,1.12,.35),(-12,.85,.5))
bb=sing([('bing',57,.5),('bong',52,.9)],'am_puck',.9,layers=CAT);bb2=sing([('bing',60,.5),('bong',55,.5),('bing',57,.5),('bong',48,1.2)],'am_puck',.9,layers=CAT,vib=.5)
stp=sing([('stapler',69,.75,'STAPLERINO'),('eeno',69,.5,'STAPLERINO'),('flamin',72,.5,'FLAMINGINO'),('geeno',69,.75,'FLAMINGINO')],'af_bella',1.28,layers=((0,1,1),(-12,.8,.3)))
prn=sing([('printer',48,.5,'PRINTERELLO'),('ello',51,.5,'PRINTERELLO'),('walrus',48,.5,'WALRUSELLO'),('ello',43,.75,'WALRUSELLO')],'am_michael',.76)
L1=sing([('bing',57,.5),('bong',52,.5),('bing',57,.5),('bong',52,.5),('I',60,.5),("don't",60,.5),('work',62,.5),('here',57,.5)],'am_puck',.95,layers=CHO)
L2=sing([('bing',57,.5),('bong',52,.5),('bing',57,.5),('bong',52,.5),('not',60,.5),('one',64,.25),('day',62,.25),('this',60,.5),('year',57,.5)],'am_puck',.95,layers=CHO)
P=lambda s,g=.8,o=None:(o,s[0],s[1],g)
# ---------- the film ----------
shot((KC,((0,1.5,2.5),(0,1.4,-.3),38)),lambda F:kev(F,mouth=0),OC,[say('Kevin. Do you know why you are here?',sp=1.18)],[(0,'megaboom',.9),(.55,'tick',.6),(1.0,'tick',.6)],fxs=('punch',),hold=.02)
shot(KZ,lambda F:kev(F,sq=.10*math.sin(F.t*22)*math.exp(-F.t*4)),OC,[P(bb,.95)],[(0,'airhorn',.38),(0,'megaboom',.7)],fxs=('fry','shake'),dur=B*2)
def l1(F):linda(F,'angry' if F.t>.45 else 'deadpan')
shot((LC,((0,1.7,2.7),(0,1.55,-.4),38)),l1,OL,[say('This is serious.')],[(0,'scratch',.32)],hold=.05,pre=.10)
shot(((0,1.5,1.35),(0,1.45,-.3),40,.12),lambda F:kev(F,eyes='slit',hz=.10*math.sin(F.t*15)),OC,[P(bb2,.95)],[(0,'megaboom',.8),(B*1.5,'raspberry',.5)],fxs=('fry','shake'),dur=B*3)
def mk(F):
    F.add(FI,T(-.10,1.50,-1.05)@RY(F.t*9)@RZ(.2*math.sin(F.t*8)));F.light(-.1,1.7,-.7,'#ffd98a',2.6,3.5);cat(F,-.78,.60,.25,ry=2.75,sc=.62,hz=.1);k=F.t-1.72
    if k>0:F.flash=clamp(1.0-k*5);F.shake=1.2;F.burst(0,1.5,-.6,k,34,('#ff8a2a','#ffd23f','#ff4a2a','#6fb6d8'),speed=6);F.puff(0,1.4,-.5,k,'#8a8078',12,.5)
shot((((0,1.75,3.0),(-.1,1.45,-1),40),((-.05,1.6,1.9),(-.1,1.5,-1),40)),mk,KT,[say('You microwaved a fish. For nine hours.',sp=1.38)],[(0,'whoosh',.25),(.1,'hum',.6),(1.72,'explode',1.),(1.72,'bonk',.6)],dur=2.3,top='EXHIBIT A',fxs=('punch',))
def fl(F):
    q=F.t;flamingo(F,.95-1.05*ease(q/.35)+.10*math.sin(q*9),0,-.2,ry=-.45+.15*math.sin(q*14)+(TAU*2*ease((q-.72)/.6) if q>.72 else 0),snap=max(mo(F),abs(math.sin(q*math.pi/B)) if q>.6 else 0),rot=.10*math.sin(q*7),kick=.4*math.sin(q*14))
a_=say('You promoted a flamingo.',sp=1.42)
shot((((0,1.5,5.6),(0,1.42,0),38),((0,1.5,4.9),(0,1.42,0),38)),fl,CO,[a_,P(stp,.85)],[(0,'whoosh',.25),(.1,'slide',.14)]+[(1.2+i*B,'kachunk',.55) for i in range(3)],top='EXHIBIT B',hold=.0,fxs=('punch',))
def wa(F):
    k=F.t-len(b_[1])/SR+.05;walrus(F,0,0,-.2,ry=.12*math.sin(F.t*5),pr=max(0,k*.8),hz=.16*math.sin(F.t*13)*(k>0),sc=1+.05*abs(math.sin(F.t*math.pi/B)));F.shake=.35*(k>0)
b_=say('And what is THAT?',sp=1.35)
shot((((0,1.2,2.4),(0,1.35,0),38),((0,1.4,4.4),(0,1.05,0),38)),wa,CO,[b_,P(prn,1.)],[(0,'whoosh',.25),(.55,'sus',.6),(.95,'brrrt',.5),(1.5,'brrrt',.5)],top='EXHIBIT C',hold=.0,fxs=('punch','late_fry'))
shot((LC,((0,1.75,1.9),(0,1.62,-.4),38)),lambda F:linda(F,'angry',hy=0),OL,[say('Kevin! Any last words?',sp=1.3)],[(0,'scratch',.32)],hold=.05,pre=.10)
shot(((0,1.5,1.7),(0,1.45,-.3),38),lambda F:kev(F,mouth=0,look=0),OC,[],[(0,'crickets',.9),(.62,'meow',.75)],dur=1.25,fxs=('bw','slowzoom'),drift=0)
# drop: the cut lands on the beat
DROP=TL[-1]['t0']+TL[-1]['dur']
def lights(F):
    k=int(F.t/(B/2)+1e-3);c=('#ff3d8b','#3dc3ff','#ffd23f','#7a4dff');F.light(-2,2.6,2.2,c[k%4],8,3.4);F.light(2,2.6,2.2,c[(k+2)%4],8,3.4);F.light(0,2.8,3.5,'#fff2e0',9,1.6);F.flash=.16*max(0,1-(F.t%B)/.09)
    for i in range(7):a=F.t*2+i*.9;F.glow(3.2*math.sin(a),2.3+.9*math.cos(a*1.3),-4,.7,c[(i+k)%4],.5,1.4)
hop=lambda F,o=0:abs(math.sin((F.t+o)*math.pi/B))
def dn(F):
    lights(F);h=hop(F)
    for i,(p,x,z,s) in enumerate((('grey',-.95,-1.0,.85),('black',.95,-1.0,.85),('cream',0,-1.7,.85),('ginger',0,.15,1.0))):
        q=hop(F,i*.1);u=1.2+1.2*q;cat(F,x,.28*q,z,ry=.22*math.sin(F.t*math.pi/B+i),sc=s,pal=p,tie=p=='ginger',mouth=mo(F),eyes='flat' if p=='ginger' else 'wide',arm=(u,2.4-u+1.0),hz=.18*math.sin(F.t*math.pi/B*(1 if i%2 else -1)),sq=.10*(1-q))
shot((((0,1.3,5.2),(0,.95,-.4),40),((0,1.4,3.9),(0,1.0,-.3),40)),dn,DI,[P((L1[0][:int(B*2*SR)],L1[1][:4]),.9,0)],[(0,'megaboom',.8)],dur=B*2,fxs=('beat',))
shot(((0,1.3,1.75),(0,1.12,0),40,.10),lambda F:(lights(F),cat(F,0,.10*hop(F),0,tie=True,mouth=mo(F),eyes='slit',hz=.2*math.sin(F.t*math.pi/B),laser=True)),DI,[P((L1[0][int(B*2*SR):],[(a-B*2,b-B*2,w) for a,b,w in L1[1][4:]]),.9,0)],[(0,'zap',.5)],dur=B*2,fxs=('fry','beat','shake'))
def d2(F):
    lights(F);h=hop(F);flamingo(F,-.72,.2*h,-.2,ry=.4+.3*math.sin(F.t*7),snap=h,rot=.12*math.sin(F.t*7),kick=.5*math.sin(F.t*15));walrus(F,.72,.14*hop(F,.2),-.3,ry=-.25,sc=.92,hz=.2*math.sin(F.t*7),pr=F.t*.9);cat(F,0,.55+.3*h,-1.3,sc=.8,tie=True,mouth=mo(F),eyes='wide',arm=2.4,m=T(0,.95,-1.6)@RY(F.t*11))
shot((((0,1.4,5.6),(0,1.1,-.4),40),((0,1.5,4.7),(0,1.1,-.4),40)),d2,DI,[P((L2[0][:int(B*2*SR)],L2[1][:4]),.9,0)],[(0,'airhorn',.35)],dur=B*2,fxs=('beat',))
shot(((0,.95,6.8),(0,1.35,-.8),42),lambda F:(lights(F),[cat(F,(i%4-1.5)*.92,1.0*(i//4)+.16*hop(F,i*.05),-1.6*(i//4),sc=.72,pal=('ginger','grey','black','cream')[(i*3+i//4)%4],mouth=mo(F),eyes='wide',arm=1.3+1.2*hop(F,i*.1),hz=.2*math.sin(F.t*7+i)) for i in range(12)]),DI,[P((L2[0][int(B*2*SR):],[(a-B*2,b-B*2,w) for a,b,w in L2[1][4:]]),.9,0)],[(0,'cheer',.4)],dur=B*2,fxs=('beat','fry'))
DEND=TL[-1]['t0']+TL[-1]['dur']
shot((LC,((0,1.72,2.3),(0,1.6,-.4),38)),lambda F:linda(F,'shock'),OL,[say("You don't... work here?",sp=1.05)],[(0,'scratch',.38)],hold=.12,pre=.14)
shot(((0,1.5,2.0),(0,1.42,-.3),38),lambda F:kev(F),OC,[say("I'm a cat, Linda.",'am_puck',1.0,g=.9,pitch=.72,form=.88)],[(0,'megaboom',.75)],hold=.4,fxs=('slowzoom',),drift=0)
shot(None or ((0,1.6,3.3),(0,1.6,-3),38),lambda F:EOM(F),OF,[say('You were employee of the month! Four times!',sp=1.3)],[(0,'whoosh',.5)]+[(.45+i*.28,'ding' if i<3 else 'bonk',.5) for i in range(4)],hold=.35,fxs=('punch',))
shot(((0,1.5,1.25),(0,1.47,-.3),40,-.1),lambda F:kev(F,eyes='slit',laser=F.t>.12),OC,[P(bb,1.)],[(0,'megaboom',1.),(.1,'airhorn',.4)],fxs=('fry','shake','punch'),dur=B*2+.12)
TOT=TL[-1]['t0']+TL[-1]['dur']
PORT=[None];MONTH=[sign_tex([(m,'#ffffff',1)],300,70,'#8a5a1a',radius=4) for m in('MARCH','JUNE','JULY','DECEMBER')];HEADT=sign_tex([('EMPLOYEE','#ffe27a',1),('OF THE MONTH','#ffffff',.8)],620,200,'#23283a',border='#ffd23f',radius=12)
FRM=box(.92,1.12,.06,'#c8962f',METAL,.02)
def EOM(F):
    F.add(box_bg,T(0,0,-2.0));F.sign(HEADT,1.75,.56,T(0,2.62,-1.93));z=-1.93
    for i in range(4):
        q=back(seg(F.t,.42+i*.28,.60+i*.28))
        if q>0:x,y=(-.5 if i%2==0 else .5),(1.40 if i<2 else .28);m=T(x,y+.02,z)@T(0,.5,0)@RZ((.05,-.04,.03,-.06)[i])@S(q*.93)@T(0,-.5,0);F.add(FRM,m);F.sign(PORT[0],.76,.86,m@T(0,.20,.045));F.sign(MONTH[i],.6,.14,m@T(0,.04,.05))
box_bg=box(6,3.6,.1,'#b7c9da')
# ---------- picture effects ----------
TOPS={}
def toptext(t):
    if t not in TOPS:TOPS[t]=np.array(text_img(t,128,'#ffffff','titan-one',12,'#000000',pad=16))
    return TOPS[t]
def paste(B_,g,cx,cy):
    h,w=g.shape[:2];y,x=int(cy-h/2),int(cx-w/2);r=B_[y:y+h,x:x+w];a=g[:,:,3:4].astype(np.float32)/255;r[:]=(r*(1-a)+g[:,:,:3]*a).astype(np.uint8)
def zoom(im,z,dx=0,dy=0,rot=0):
    M=cv2.getRotationMatrix2D((W/2,H*.45),rot,z);M[0,2]+=dx;M[1,2]+=dy;return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def fry(im,k=1.):
    f=im.astype(np.float32);g=f.mean(2,keepdims=True);f=g+(f-g)*(1+1.1*k);f=(f-118)*(1+.55*k)+128;f[:,:,0]*=1+.10*k;f[:,:,2]*=1-.18*k;bl=cv2.GaussianBlur(f,(0,0),5);f=f+(f-bl)*1.1*k;return np.clip(f,0,255).astype(np.uint8)
class R2(make.Renderer):
    def frame(s,t):
        i=max(k for k,x in enumerate(s.tl) if x['t0']<=t+1e-6);sh=s.tl[i];lt=t-sh['t0'];X=sh['fxs'];cap=s.cap;s.cap=type('N',(),{'draw':lambda *a:None})();im=super().frame(t);s.cap=cap
        z=1.;dx=dy=r=0
        if 'punch' in X:z+=.22*math.exp(-lt*11)
        if 'beat' in X:z+=.10*math.exp(-(lt%B)*12)
        if 'slowzoom' in X:z+=.16*lt
        if 'shake' in X:q=math.exp(-lt*2.2);dx,dy,r=26*q*math.sin(t*97),26*q*math.sin(t*83+1),1.6*q*math.sin(t*61);z=max(z,1.05)
        if z!=1 or dx:im=zoom(im,z,dx,dy,r)
        if 'fry' in X or('late_fry' in X and lt>.95):im=fry(im)
        if 'bw' in X:im=np.repeat(im.mean(2,keepdims=True).astype(np.uint8),3,2)
        sp=int(16*math.exp(-lt*14)) if i and 'bw' not in X else 0
        if sp>1:im=np.stack([np.roll(im[:,:,0],sp,1),im[:,:,1],np.roll(im[:,:,2],-sp,1)],2)
        im=np.ascontiguousarray(im)
        if sh['top']:
            q=back(seg(lt,0,.14));g=toptext(sh['top'])
            if q>.05:g=cv2.resize(g,None,fx=q,fy=q);paste(im,g,W/2,330)
        ('bw' in X) or cap.draw(im,t);s.last=im;return im
def renderer():
    a=dict(TL[0]);tl=[dict(a,t0=0,dur=1,cam=((0,1.22,2.0),(0,1.08,0),40),draw=lambda F:cat(F,0,0,0,tie=True,mouth=0,arm=.1),fxs=(),words=[],top=None,world=PW)];p=make.Renderer(S0,tl).frame(.5).copy()
    PORT[0]=Texture(np.dstack([p[330:1530,10:1070],np.full((1200,1060),255,np.uint8)]).astype(np.uint8).copy());r_=R2(S0,TL);r_.cap.items=[(a,min(e,min(x['t0']+x['dur'] for x in TL if x['t0']+x['dur']>a+1e-3)),i,c) for a,e,i,c in r_.cap.items];return r_
PW=World('indoor',2);PW.add(box(8,6,.1,'#4d9dd8').move(0,-1,-1.2))
def mixdown(out):
    n=int((TOT+.02)*SR);v=np.zeros(n,np.float32);f=np.zeros(n,np.float32);m=np.zeros(n,np.float32)
    def put(b,t,s,g):
        i=int(t*SR);k=min(n-i,len(s))
        if k>0:b[i:i+k]+=s[:k]*g
    for t,a,g,k in CUE:put(v if k=='v' else f,t,a,g)
    bt=Z.beat(3);sf_=bt.copy();qf=np.fft.rfft(sf_);fr=np.fft.rfftfreq(len(sf_),1/SR);low=np.fft.irfft(qf/(1+(fr/260)**4),len(sf_)).astype(np.float32);q0=TL[8]['t0'];lp=np.tile(low,8)
    put(m,0,lp[:int(q0*SR)],.30);put(m,DROP,Z.beat(2),.42);put(m,TL[-1]['t0'],Z.beat(1),.42)
    
    bd=lambda x:Z.bp(x,350,3800)
    vb,ob=bd(v*.95),bd(f*.62+m)
    for x in TL:
        for a,e,w in x['words']:
            i,j=int((x['t0']+a)*SR),int((x['t0']+e)*SR);r=20*np.log10(np.sqrt((vb[i:j]**2).mean()+1e-9)/np.sqrt((ob[i:j]**2).mean()+1e-9));print(w,round(r,1),end=' | ')
    print()
    k=int(.003*SR);y=np.tanh((v*.95+f*.62+m)*1.15);y[-k:]*=np.linspace(1,0,k);raw=out+'.raw.wav';sf.write(raw,y,SR)
    j=subprocess.run(['ffmpeg','-hide_banner','-i',raw,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;q=json.loads(j[j.rindex('{'):j.rindex('}')+1])
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',raw,'-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}:linear=true",'-ar','48000','-ac','2',out]);os.remove(raw)
if __name__=='__main__':
    WK=H_+'/../work/';mode=sys.argv[1]
    if mode=='sheet':
        n=int(sys.argv[2]);R=renderer();th=[]
        for i,x in enumerate(TL):
            print(i,round(x['t0'],2),round(x['dur'],2),' '.join(w for _,_,w in x['words']))
            for j in range(n):im=Image.fromarray(R.frame(x['t0']+x['dur']*(j+.5)/n)).resize((270,480));ImageDraw.Draw(im).text((5,3),f'{i}',fill='#ff0',font=pf('fredoka',22),stroke_width=2,stroke_fill='#000');th.append(im)
        c=9;o=Image.new('RGB',(c*272,-(-len(th)//c)*482));[o.paste(im,((k%c)*272,(k//c)*482)) for k,im in enumerate(th)];o.save(WK+'br_sheet.jpg',quality=85);print('total',round(TOT,2),'drop',DROP)
    else:
        out=sys.argv[2];wav=WK+'br.wav';mixdown(wav);R=renderer();N=int(round(TOT*30));p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i',wav,'-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',out],stdin=subprocess.PIPE)
        for i in range(N):p.stdin.write(R.frame(i/30+1e-4).tobytes())
        p.stdin.close();assert p.wait()==0;print('done',N,'frames',round(TOT,2))
