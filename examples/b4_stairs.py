from props import *; from make import Story
S=Story('b4_stairs','Count your stairs before you go to bed','block',music='horror',speed=.98,desc='Thirteen stairs. Every night. Until there were fourteen.',tags=['horror','in this town','scary story','creepy','animation'])
S.proper=('theo','mrs','bell')
TH=dict(top='#5a8fe0',hat='spiky',hair='#e0a83c',pants='#5a8fe0',sleeve='#5a8fe0',shoes='#f2c9a0',band='#ffffff');MB=dict(top='#b77fd0',hat='bun',hair='#e4e4ea',specs=1,pants='#8a5fa8',sleeve='#b77fd0',shoes='#ff8fb3')
RI,RU=.23,.32
def hall(mood,n=13,seed=2,wall='#c9a27a',carpet='#a83a34'):
    w=World(mood,seed);top=n*RI;L=n*RU;w.add(box(2.6,.1,7,'#8a5f3c').move(0,-.1,3.2));w.add(stairs(n,1.9,RI,RU,'#a8743f',carpet));w.add(join([box(.14,top+3.4,L+9,shade(wall,.96+.04*(sx>0))).move(sx*1.03,0,-L/2+1.6) for sx in(-1,1)]));w.add(box(2.6,.1,3.4,'#8a5f3c').move(0,top-.1,-L-1.7));w.add(box(2.6,3.6,.14,shade(wall,.9)).move(0,top,-L-3.2));w.add(door(.86,1.9,'#6a4a34'),0,top,-L-3.1)
    for i in range(3):w.add(join([box(.05,.62,.5,'#d8a848',METAL,.01),box(.06,.5,.38,('#5a7a9a','#7a5a8a','#5a8a6a')[i]).move(0,.06)]),-.95,1.55+i*.95,-.6-i*1.3)
    w.add(join([tube((.93,.95,.3),(.93,.95+top,-L+.3),.045,'#6a4028',GLOSS)]+[tube((.93,.0+max(0,i*RI*1.0),-i*RU),(.93,.95+i*RI,-i*RU),.022,'#6a4028') for i in range(n)]));w.sr=9;w.n=n;return w
H13=hall('dim');H14=hall('dim',13,3);DAY=hall('indoor',13,4);BE=hall('indoor',12,5,'#b8c9a0','#4a7a5a')
def lampl(F,k=1.,x=0,y=4.3,z=-1.2):F.light(x,y,z,'#ffc98a',9,2.4*k);F.light(.3,1.9,2.4,'#ffb070',5,1.1*k)
NUM=[text_img(str(i),260,'#e6ff1a',stroke=22,pad=26) for i in range(15)];NT=[]
for im in NUM:q=Image.new('RGBA',(400,400),(0,0,0,0));im.thumbnail((390,390));q.paste(im,((400-im.width)//2,(400-im.height)//2),im);NT.append(Texture(np.array(q)))
def num(F,i,a,size=.42):
    q=back(seg(a,0,.16));y=(i)*RI+.42;F.sign(NT[i],size*max(q,.001),size*max(q,.001),T(-.52,y,-(i-.5)*RU+.12),GLOW)
X14=join([box(1.9,RI*14,RU,'#a8743f',0,.015).move(0,0,-RU*.5),box(1.06,.02,RU+.004,'#a83a34').move(0,RI*14,-RU*.5),box(1.06,RI,.02,shade('#a83a34',.8)).move(0,RI*13,.005)])
def extra(F,k=0,br=.02,eyes=0,sag=0):
    z=-13*RU;b=1+br*math.sin(F.t*2.6);F.add(box14(k),T(0,0,z+.0)@Sc(1+.012*math.sin(F.t*2.6),b if br else 1,1.0)@T(0,-sag,0))
    if eyes:
        for sx in(-1,1):F.sign(EY,.20,.10*eyes,T(sx*.24,13*RI+.075-sag,z+.035),GLOW)
def box14(k):return X14
s_,c_=surf(128,64);c_.save();c_.translate(64,32);c_.scale(60,28);c_.arc(0,0,1,0,TAU);c_.restore();c_.set_source_rgb(1,.93,.55);c_.fill();c_.save();c_.translate(64,32);c_.scale(9,24);c_.arc(0,0,1,0,TAU);c_.restore();c_.set_source_rgb(.05,.02,.02);c_.fill();EY=Texture(to_rgba(s_))
S.shot("In this town, everyone counts the stairs before bed.",H13,(((0,1.9,5.6),(0,1.9,-2),50),((0,1.9,4.4),(0,2.0,-2),50)),lambda F:(lampl(F),F.who(TH,0,1.0,ry=math.pi,pose='idle',face='blank')),sfx=[(0,'creak',.6),('counts','heart'),('bed','heart')],hold=.3)
def i2(F):
    lampl(F,1.2);k=F.at('thirteen')
    for i in range(1,14):num(F,i,F.t-.15-i*.07)
S.shot("My house has thirteen. It's always had thirteen.",H13,(((.2,1.9,4.0),(0,1.7,-2),50),((0,2.4,3.2),(0,2.1,-2.4),52)),i2,sfx=[(.15+i*.07,'tick',.8) for i in range(13)]+[('always','thud',.6)])
SG=sign_tex([('RIGHT NUMBER','#7be07b',.8),('go to sleep','#ffffff',.7),('WRONG NUMBER','#ff6a5a',.8),("don't move",'#ffffff',.7)],520,480,'#23283a',border='#d8a848');SW=World('dim',6);SW.add(box(6,6,.2,'#c9a27a').move(0,-1,-.2));SW.sign(SG,2.3,2.12,0,1.05,.02);SW.sr=5
S.shot("The rule is simple. If the number's right, you go to sleep. If it's wrong, you sit down, and you don't move until morning.",SW,(((.3,1.9,7.4),(0,1.62,0),44),((0,1.9,6.5),(0,1.58,0),43)),lambda F:F.light(.5,3.0,2.4,'#ffd0a0',7,3.2),sfx=[('simple','tick'),('right','ding',.6),('wrong','error',.7),('move','heart')],hold=.2)
S.shot("My name's Theo. I've counted every night since I was four.",H13,(((.4,1.7,4.8),(0,1.3,1),44),((0,1.7,4.0),(0,1.35,1),43)),lambda F:(lampl(F),F.light(.4,2.0,3.0,'#ffd0a0',5,2.0),F.who(TH,0,1.0,pose='wave' if F.at('counted')<0 else 'think',face='smile',talk=True)),sfx=[('theo','pop')])
def climb(n):return -(n-.5)*RU,n*RI
CNT=['one','two','three','four','five','six','seven','eight','nine','ten']
def i5(F):
    lampl(F);n=0;t=0
    for i,w in enumerate(CNT[:3]+['nine','ten','eleven','twelve','thirteen']):
        k=F.at(w)
        if k>-.05:n=[1,2,3,9,10,11,12,13][i];t=k
        if k>-.05:num(F,[1,2,3,9,10,11,12,13][i],k,.5)
    z,y=climb(max(n,.5));F.who(TH,.2,z-.05,y=y+.12*math.sin(math.pi*clamp(t/.2)),ry=math.pi,pose='walk',face='blank',sp=7);F.cn=n
def k5(t,u):q=ease(u);return ((-.25,lerp(1.9,5.2,q),lerp(3.6,.3,q)),(0,lerp(1.2,3.95,q),lerp(-.6,-4.2,q)),50)
S.shot("One, two, three. Nine, ten, eleven. Twelve. Thirteen.",H14,k5,i5,sfx=[(w,'step',1.1) for w in('one','two','three','nine','ten','eleven','twelve','thirteen')],hold=.35)
def i6(F):lampl(F,.9);extra(F,br=.004);num(F,14,F.at('fourteen'),.62);z,y=climb(13);F.who(TH,.22,z,y=y,ry=math.pi if F.at('fourteen')<.5 else math.pi*.2,pose='idle' if F.at('fourteen')<.5 else 'scared',face='shock',noblink=1)
S.shot("Fourteen.",H14,(((-.2,4.6,1.1),(0,3.75,-4.3),48),((-.15,4.7,.5),(.05,3.8,-4.3),47)),i6,sfx=[('fourteen','boom'),('fourteen','sting')],hold=1.3,pre=.35)
def i7(F):
    lampl(F,.8);extra(F,br=.012);k=F.at('soft');q=.5*math.sin(math.pi*clamp((k+.2)/.9));F.add(LEG,T(.1,14*RI-.02-.05*q+.5*max(0,-k)*0,-13.5*RU+.03))
LEG=join([box(.33,.15,.44,'#f2c9a0',GLOSS,.05),box(.31,.7,.36,'#5a8fe0',GLOSS,.05).move(0,.13,-.03)])
S.shot("I counted again. Fourteen. And the last one was soft.",H14,(((.6,4.3,-2.4),(.1,3.35,-4.3),42),((.5,3.9,-3.0),(.1,3.28,-4.3),40)),i7,sfx=[('fourteen','heart'),('last','heart'),('soft','creak',.7)],hold=.7)
def i8(F):lampl(F,.55);z,y=climb(6);extra(F,br=.03,eyes=.75*seg(F.at('move'),.0,.5));F.who(TH,0,z+.05,y=y-.32,pose='sit',face='worried',noblink=1,look=.2*math.sin(F.t));F.light(0,2.4,.6,'#9fb4ff',5,1.7)
S.shot("So I sat down on step six, and I didn't move.",H14,(((0,2.4,3.0),(0,2.2,-2.0),46),((0,2.7,2.4),(0,2.6,-2.6),48)),i8,sfx=[('six','thud',.6),('move','heart'),('move+0.8','heart')],hold=.9)
def i9(F):lampl(F,.35);extra(F,br=.05,eyes=.95 if F.t>.5 and (F.t%2.6)>.12 else 0);F.light(0,4.2,-2.0,'#8fa4ff',5,1.3)
S.shot("And all night long, I could hear it breathing.",H14,(((0,3.7,-1.2),(0,3.3,-4.3),44),((0,3.55,-2.4),(0,3.2,-4.3),42)),i9,sfx=[(0,'wind',.8),('hear','heart'),('breathing','heart'),('breathing+0.7','heart')],hold=.9)
def i10(F):
    for i in range(1,14):num(F,i,F.at('thirteen')+1.2-i*.05)
    F.who(TH,.52,.5,ry=math.pi*.85,pose='pointside',face='shock',sc=.9)
S.shot("When the sun came up, I counted again. Thirteen.",DAY,(((.2,1.9,4.6),(0,1.8,-2),50),((0,2.0,4.0),(0,1.9,-2),50)),i10,sfx=[(0,'whoosh',.6),('sun','bell',.5),('thirteen','ding')],flash=.7,hold=.35)
OU=World('day',7);ground(OU);OU.add(road(90,3.4,'#cfc4ae',line='#cfc4ae',mid='#cfc4ae',axis='x'),0,0,2.6);OU.add(house('#ff8a7a','#b8443a',two=True),-3.4,0,-3.5);OU.add(house('#b79bff','#4d6b57',two=True),3.4,0,-3.5);OU.add(picket(9),0,0,-.8,ry=math.pi/2);hills(OU);clouds(OU);OU.add(grass_field(OU.rng,9000,-9,9,-6,1,.22));OU.sr=11
def i11(F):F.who(TH,lerp(-3.0,2.9,F.u),2.2,ry=math.pi/2,pose='run',face='scream')
S.shot("I ran next door, to tell Mrs Bell.",OU,(((-1.6,1.9,9.6),(-1.4,1.6,0),46),((1.6,1.9,9.6),(1.4,1.6,0),46)),i11,sfx=[(i*.17,'step',.8) for i in range(9)],lines=.5)
def i12(F):F.who(MB,-.0,1.0,pose='hold',face='shock' if F.at('theo')<0 else 'worried',talk=F.at('theo')>-.1,noblink=1)
S.shot("She was standing in her hallway, white as a sheet. She said, Theo. How many stairs did you have last night?",BE,(((.3,1.8,5.2),(0,1.5,0),45),((0,1.75,3.7),(0,1.5,.4),42)),i12,sfx=[('theo','heart'),('how','heart'),('stairs','heart'),('night','boom',.6)],hold=.45)
def i13(F):
    for i in range(1,13):num(F,i,F.at('twelve')+.15-i*.02)
    F.who(MB,.52,.4,ry=math.pi*.9,pose='pointside',face='blank',sc=.85)
S.shot("Because I had twelve.",BE,(((0,1.9,4.4),(0,1.8,-2),50),((0,2.0,3.6),(0,1.95,-2),50)),i13,sfx=[('twelve','boom'),('twelve','sting')],hold=1.1)
def i14(F):lampl(F,.3);extra(F,br=.05,eyes=1 if F.at('yours')>.25 else 0);F.light(0,4.2,-2.0,'#8fa4ff',5,1.3);F.fade=seg(F.at('yours'),1.0,1.25)
S.shot("Go and count yours.",H14,(((0,3.7,-1.6),(0,3.3,-4.3),44),((0,3.5,-2.9),(0,3.18,-4.3),42)),i14,sfx=[('count','heart'),('yours','heart'),('yours+0.3','creak')],hold=1.4)
