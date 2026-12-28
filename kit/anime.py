"""anime-style extras for block stories: from anime import * gives everything in sets too.
who(...,hold=SW['blue'],hrx=1.57) puts a sword in the right hand. hats: messy, messylong(streak=). spec: coat= trim= horns=. faces: cold demon."""
from sets import *
def sword(blade='#cfd8e6',grip='#22252f',guard='#d8a848',l=1.25,lit=False):
    m=GLOW if lit else METAL;return join([box(.07,.30,.07,grip,GLOSS,.02).move(0,-.16),box(.24,.05,.15,guard,METAL,.02).move(0,.13),box(.085,l,.03,blade,m,.01).move(0,.18),cone(.05,.16,blade,m,4).move(0,.18+l)])
SW=dict(plain=sword(),blue=sword('#7fd0ff',lit=True),red=sword('#ff7a5a',lit=True),green=sword('#8dffb0',lit=True),gold=sword('#ffe27a',lit=True),purple=sword('#d39bff',lit=True),wood=sword('#a8743f',guard='#7a4d30'))
def aura(F,x,z,c,k=1.,h=2.0,y=0,r=.55):
    """power flames round someone"""
    for i in range(22):p=(F.t*1.3+i/22)%1;a=i*2.4+F.t;F.glow(x+math.cos(a)*r*(1-.5*p),y+p*h,z+math.sin(a)*r*.6,(.34*(1-p)+.07),c,.40*k*(1-p),1.5)
    F.light(x,y+1.2,z+1.1,c,6,1.5*k)
def slash(F,t,x,y,z,c='#bfe8ff',r=1.5,a0=2.4,a1=-.6,life=.35,tilt=0):
    """a sword arc drawn at t=0"""
    if t<0 or t>life:return
    q=eout(t/(life*.5));fade=1-seg(t,life*.45,life)
    for i in range(46):
        u=i/45
        if u>q:break
        a=lerp(a0,a1,u);w=math.sin(math.pi*u);F.glow(x+math.cos(a)*r,y+math.sin(a)*r+tilt*math.cos(a),z,.10+.20*w,c,.75*fade,1.9)
def torii(c='#c23a2e',h=4.2,w=4.4):return join([cyl(.19,h,c,GLOSS,12).move(sx*w/2) for sx in(-1,1)]+[box(w+1.6,.30,.42,c,GLOSS,.04).move(0,h-.05),box(w+1.9,.16,.52,'#23202a',GLOSS,.03).move(0,h+.25),box(w+.4,.22,.26,c,GLOSS,.03).move(0,h-.85)]+[cyl(.27,.35,'#23202a',GLOSS,12).move(sx*w/2) for sx in(-1,1)])
def lantern(c='#ff9a4a'):return join([sphere(.24,c,GLOW,12,1.25),cyl(.13,.07,'#23202a',GLOSS,10).move(0,.27),cyl(.13,.07,'#23202a',GLOSS,10).move(0,-.34),tube((0,.3,0),(0,.62,0),.012,'#23202a')])
def dojo(w=5,h=2.6,d=4,wall='#e9dfca',roof='#2f3a4e',beam='#5a3a28',lit='#ffd08a'):
    ms=[box(w,h,d,wall),box(w+.2,.22,d+.2,'#8a8378')]+[box(.18,h,.12,beam).move((i-2)*w/4.05,0,d/2+.03) for i in range(5)]+[box(w,.16,.14,beam).move(0,y,d/2+.03) for y in(h-.2,1.0)]
    ms+=[box(w/4-.22,h-1.35,.06,lit,GLOW).move((i-1.5)*w/4.05,1.12,d/2) for i in range(4)];ms+=[prism(w+.6,1.5,d+.5,roof,GLOSS,.5).move(0,h),box(w+1.9,.13,d+1.7,shade(roof,.85),GLOSS,.03).move(0,h-.06)];return join(ms)
def village(mood='night',seed=3,lanterns=True,snow=False,ground_=None,trees=G3,gate=True,sr=13):
    s=World(mood,seed);ground(s,ground_ or('#dfe8f4' if snow else '#5d8a52'));s.add(plane(5,90,'#b9a98c' if not snow else '#cdd8e8',ROAD,.02).move(0,0,-30));r=s.rng
    for i in range(4):
        for sx in(-1,1):s.add(dojo(w=r.uniform(4.2,5.2),roof=('#2f3a4e','#4a2f3a','#2f4a44')[(i+(sx>0))%3]),sx*(6.8+r.uniform(0,.5)),0,-2.5-i*6.6,ry=-sx*math.pi/2);s.add(tree(r,r.uniform(3.4,4.6),cols=trees) if not snow else pine(r,r.uniform(3.4,4.8),snow=True),sx*(4.6+r.uniform(0,.3)),0,-5.8-i*6.6)
    if gate:s.add(torii(),0,0,-15)
    s.lan=[]
    if lanterns:
        for i in range(5):
            for sx in(-1,1):
                z=-.5-i*3.4;s.add(join([cyl(.06,2.7,'#3a2a22',GLOSS,8),tube((0,2.62,0),(-sx*.5,2.7,0),.04,'#3a2a22')]),sx*3.2,0,z);s.add(lantern(),sx*2.7,2.12,z);s.lan.append((sx*2.7,2.12,z))
    hills(s,cols=('#3f5a6a','#36505f','#4a6676') if not snow else('#c4d2e6','#b4c4dc','#d4e0f0'));s.sr=sr;return s
def lans(F,k=1):
    for i,(x,y,z) in enumerate(F.world.lan):
        F.glow(x,y,z,.8,'#ffb060',.34*k,1.3)
        if i<4:F.light(x*.8,y+.1,z+.5,'#ffb878',6,1.1*k)
def petals(F,n=60,c='#ffc2dc',fall=.6):F.snow(n,c,.9,fall=fall,size=.05)
