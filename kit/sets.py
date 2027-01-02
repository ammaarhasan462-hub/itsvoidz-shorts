"""ready-made places. from sets import * gives everything in props too."""
from props import *
def lower(w,y=-.10):
    """drop the ground just added a little, so it does not flicker through a road or pitch laid on top"""
    w.items[-1]=w.items[-1].move(0,y,0)
def townset(mood='day',seed=2,lit=None,w=6.6,n=8,x=7.6,sr=15,z0=-3,grass=16000,trees=G1,lamps=4,ground_='#63b34a',cols=None):
    """block town: houses both sides of a road running to -z"""
    s=World(mood,seed);ground(s,ground_);lower(s);dark=mood in('night','dusk','storm','noir','dim');s.add(road(200,w,'#50545e' if dark else '#8a8f9c',kerb='#d8cfbd'),0,0,-70);town(s,n=n,z0=z0,x=x,lit=lit,trees=trees);hills(s);clouds(s)
    if grass:s.add(grass_field(s.rng,grass,-13,13,-26,8,.24,avoid=lambda a,b:abs(a)<w/2+2.0,**({'cols':cols} if cols else {})))
    for i in range(lamps):
        for sx in(-1,1):s.add(lamp(lit=bool(lit),side=-sx),sx*(w/2+1.3),0,-3-i*9)
    s.sr=sr;return s
def square(mood='day',seed=2,lit=None,r=12,paving='#d8cbb0',sr=13):
    """town square: paving with houses round the back"""
    s=World(mood,seed);ground(s);s.add(cyl(r*.8,.04,paving,ROAD,40),0,0,-1);s.add(cyl(r*.8+.25,.02,shade(paving,.8),0,40),0,0,-1)
    for i,a in enumerate(np.linspace(-2.75,-.39,7)):s.add(house(WALLS[i%7],ROOFS[i%5],lit=lit,two=i%2==0),math.cos(a)*r*1.15,0,-1+math.sin(a)*r*1.0,ry=-a-math.pi/2)
    for a in(-2.95,-2.2,-1.35,-.9,-.2):s.add(tree(s.rng,s.rng.uniform(3,4)),math.cos(a)*r*.86,0,-1+math.sin(a)*r*.80)
    hills(s);clouds(s);s.add(grass_field(s.rng,9000,-15,15,-16,7,.24,avoid=lambda a,b:(a**2+(b+1)**2)**.5<r*.83));s.sr=sr;return s
def city(mood='day',seed=3,n=9,lit=False,side=None):
    s=World(mood,seed);ground(s,'#8fb873' if mood=='day' else '#4a5a48');lower(s);s.add(road(200,7.4,kerb='#cfc9bd'),0,0,-60);r=s.rng
    for i in range(n):
        for sx in(-1,1):
            if side==sx and i==0:continue
            s.add(tower(r,6.4,float(r.uniform(6,15)),7.2,('#d98a6a','#8fa8c8','#e0c08a','#9fb89a','#c79ab0')[(i+(sx>0)*2)%5],lit=lit),sx*9.2,0,-4-i*8.2,ry=-sx*math.pi/2)
        s.add(lamp(lit=lit),-4.6,0,-8*i);s.add(tree(r,3.6),4.7,0,-8*i-9)
    clouds(s);s.sr=15;return s
def field(mood='day',seed=3,c='#63b34a',trees=10,near=9,far=24,sr=14,grass=13000,kind=tree,gcols=None,hl=True,clear=0):
    """open grass with trees round the back"""
    s=World(mood,seed);ground(s,c);r=s.rng
    if hl:hills(s)
    if mood not in('noir','storm'):clouds(s)
    for i in range(trees):
        a=lerp(-2.95,-.19,(i+.5)/trees)+r.uniform(-.08,.08);d=r.uniform(near,far);s.add(kind(r,r.uniform(3.4,5.6)),math.cos(a)*d,0,math.sin(a)*d)
    if grass:s.add(grass_field(r,grass,-12,12,-20,6,.26,avoid=(lambda a,b:(a*a+b*b)**.5<clear) if clear else None,**({'cols':gcols} if gcols else {})))
    s.sr=sr;return s
def stadium(mood='day',seed=4,boards=('GOAL!','PIES £2','VOIDZ FC','KICK IT'),sides=True,rows=8):
    """pitch with the goal at z=-20 and stands; bounce the fans with crowd(F)"""
    s=World(mood,seed);ground(s,'#4a9a3e');lower(s);s.add(pitch());s.add(goal(),0,0,-20);st,cr=stand(s.rng,34,rows);s.add(st,0,0,-26);s.crowd=[(c,0,-26,0) for c in cr]
    for sx in(-1,1):
        if sides:st,cr=stand(s.rng,34,6);s.add(st,sx*19,0,-6,ry=-sx*math.pi/2);s.crowd+=[(c,sx*19,-6,-sx*math.pi/2) for c in cr]
        s.add(floodlight(13),sx*20,0,-27)
    s.add(box(24,.8,.12,'#ffffff').move(0,0,-24.2))
    for i,(a,b) in enumerate(zip(boards,('#d8463a','#2f6bff','#23283a','#e08a00'))):s.sign(sign_tex(a,512,128,b,'#ffffff',radius=4),5.6,.78,-8.6+i*5.75,0,-24.1)
    clouds(s);s.add(grass_field(s.rng,42000,-7,7,-23,-3,.085,('#57b84b','#6cc95c','#4aa742')));s.sr=14;return s
def crowd(F,amp=.12,sp=7):
    for i,(m,x,z,r) in enumerate(F.world.crowd):F.add(m,T(x,amp*abs(math.sin(F.t*sp+i*1.3)),z)@RY(r))
def floods(F):
    for sx in(-1,1):
        for i in range(4):F.glow(sx*20-.9+i*.6,13.7,-26.7,1.5,'#fff6d8',.55,1.4)
    F.light(0,9,-14,'#eaf2ff',26,3.4);F.light(-6,6,-10,'#cfe0ff',18,1.8);F.light(6,6,-10,'#cfe0ff',18,1.8)
def inside(mood='indoor',wall='#e9c99a',floor='#9a6a44',w=6.4,h=3.6,d=6,seed=4,skirt='#fff3dc',light=None,sr=6,ceil=None):
    s=World(mood,seed);s.add(room(w,h,d,wall,floor,skirt=skirt,ceil=ceil));s.sr=sr
    if light:s.lights=[light]
    return s
def warm(F,x=.4,y=2.4,z=3.2,k=2.0,c='#ffe0b0',r=7):F.light(x,y,z,c,r,k)
def flyto(a,b,q,arc=.6):return (lerp(a[0],b[0],q),lerp(a[1],b[1],q)+arc*math.sin(math.pi*clamp(q)),lerp(a[2],b[2],q))
def mug(c='#ffffff'):return join([cyl(.10,.20,c,GLOSS,14),cyl(.085,.012,'#5a3420',0,14).move(0,.196),tube((.10,.05,0),(.17,.10,0),.018,c,GLOSS,6),tube((.17,.10,0),(.10,.16,0),.018,c,GLOSS,6)])
def steam(F,x,y,z,k=1):
    for i in range(4):p=(F.t*.45+i/4)%1;F.spr_(x+.05*math.sin(F.t*2+i*2),y+p*.45,z,.05+.07*p,'#ffffff',(1-p)*.35*k,0)
def fire(F,x=0,y=0,z=0,k=1.):
    for i in range(12):
        p=(F.t*1.5+i/12)%1;F.glow(x+math.sin(i*2.4+F.t*3)*.16*(1-p)*k,y+.12+p*.85*k,z+math.cos(i*1.7)*.12*(1-p)*k,(.26*(1-p)+.05)*k,('#ffb347','#ff7a2a','#ffd97a')[i%3],.75*(1-p),1.6)
    F.light(x,y+.9,z+.5,'#ff9a4a',9*k,(2.6+.35*math.sin(F.t*17)+.25*math.sin(F.t*29)))
LOGS=join([tube((-.42,.06,.1),(.42,.10,-.12),.07,'#6b4a30'),tube((-.36,.08,-.2),(.38,.08,.22),.07,'#5b3d28'),tube((-.05,.10,-.4),(.06,.14,.4),.065,'#7a5638')]+[sphere(.12,'#8a8f98',0,7,.7).move(math.cos(a)*.58,.0,math.sin(a)*.58) for a in np.arange(9)*TAU/9])
def local_rain(F,x,y,z,w=1.2,d=1.0,h=2.0,n=60,c='#9fd0ff',a=.8,k=1.):
    """rain falling only under one spot: (x,y,z) is the bottom middle of the cloud"""
    r=random.Random(7)
    for i in range(n):
        xx=x+r.uniform(-w/2,w/2);zz=z+r.uniform(-d/2,d/2);q=(r.random()+F.t*(1.5+r.random()*.5))%1;dd=max(.6,math.dist(F.eye,(xx,y,zz)));L=900/dd*.05*k;F.spr_(xx,y-q*h,zz,.014*k,c,a,2,ax=L*.05,ay=L)
def cloudman(F,x,y,z,s=1.,face='smile',c=None,seed=3,rain=0,w=None):
    """a small grey cloud with a face"""
    k=(round(s,2),c)
    if k not in _CL:_CL[k]=join([sphere(r,c or '#a8b2c4',0,16,.85).move(a,b,q) for r,a,b,q in((.34,0,.06,0),(.27,-.33,-.02,.02),(.27,.33,-.02,.02),(.24,-.16,.22,-.04),(.24,.18,.24,-.04),(.18,-.55,-.06,0),(.18,.55,-.06,0))])
    m=T(x,y+.04*math.sin(F.t*2.2),z)@Sc(s)
    if w is not None:m=m@RY(w)
    F.add(_CL[k],m);F.add(CARD(.44,.44,MATTE),m@T(0,-.18,.36),tex=face_tex(face))
    if rain:local_rain(F,x,y-.2*s,z,1.0*s,.5*s,rain,int(26+20*s),k=.7+.3*s)
_CL={}
def panel(F,tex,w,h,x,y,z,q=1,r=0,mat=FLAT):
    """a floating card centred on (x,y,z), popped in by q 0..1"""
    q=max(q,.001);F.sign(tex,w*q,h*q,T(x,y-h*q/2,z)@RZ(r),mat)
def pop(k,a=-.12,b=.1):return back(seg(k,a,b))
