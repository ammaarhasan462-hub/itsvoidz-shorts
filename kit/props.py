from kit import *
def blob(rng,r,c,n=1,mat=LEAF,seg=9):
    m=sphere(r,c,mat,seg);p=m.v[:,:3];k=1+.16*np.sin(p[:,0]*5/r+rng.random()*9)*np.cos(p[:,1]*4/r+p[:,2]*5/r);m.v[:,:3]=p*k[:,None];return m
def leaves(rng,centres,n,size,cols):
    """leaf cards scattered over blobs [(x,y,z,r)]"""
    V=np.zeros((n*2,3,8),np.float32);C_=np.zeros(n*2,np.uint32);cc=[col(c,LEAF) for c in cols];w=np.array([c[3]**2 for c in centres]);w=w/w.sum();idx=rng.choice(len(centres),n,p=w)
    for i in range(n):
        cx,cy,cz,r=centres[idx[i]];d=rng.normal(size=3);d/=np.linalg.norm(d);p=np.array([cx,cy,cz])+d*r*rng.uniform(.78,1.12)*np.array([1,.8,1]);a=rng.normal(size=3);a/=np.linalg.norm(a);b=np.cross(a,d);b/=max(np.linalg.norm(b),1e-6);s=size*rng.uniform(.6,1.3);nn=d*.8+np.array([0,.45,0]);nn/=np.linalg.norm(nn)
        q=[p-a*s,p+b*s*.7,p+a*s,p-b*s*.7];k=cc[min(len(cc)-1,max(0,int((d[1]*.5+.5+rng.normal(0,.22))*len(cc))))]
        for j,t in enumerate(((0,1,2),(0,2,3))):
            for u in range(3):V[i*2+j,u,:3]=q[t[u]];V[i*2+j,u,3:6]=nn
            C_[i*2+j]=k
    return Mesh(V.reshape(-1,8),C_)
G1=('#2f7a2a','#3f9433','#58b03c','#79c94a');G2=('#8a3b1e','#c4581f','#e08a2a','#f0b23a');G3=('#7a2f5e','#b04a86','#e07fb0','#ffb3d2')
def tree(rng,h=5,big=False,cols=G1,trunk='#6b4a30'):
    ms=[tube((0,0,0),(rng.uniform(-.1,.1)*h*.3,h*.5,0),h*.055,trunk,0,8,h*.038)];cs=[];n=7 if big else 4
    for i in range(n):
        a=TAU*i/n+rng.uniform(-.3,.3);l=h*rng.uniform(.18,.30);y=h*rng.uniform(.58,.82);p=(math.cos(a)*l,y,math.sin(a)*l);cs.append((*p,h*rng.uniform(.17,.23)));ms.append(tube((0,h*rng.uniform(.3,.46),0),p,h*.026,trunk,0,6,h*.012))
    cs.append((0,h*.88,0,h*.24));cs.append((0,h*.7,0,h*.25))
    for x,y,z,r in cs:ms.append(blob(rng,r*.86,cols[1]).move(x,y,z))
    ms.append(leaves(rng,cs,2600 if big else 380,h*(.022 if big else .036),cols));return join(ms)
def pine(rng,h=5,c='#2c6e49',snow=False):
    ms=[cyl(h*.05,h*.25,'#5b4030',0,7)]
    for i in range(4):
        y=h*(.18+.2*i);r=h*(.26-.05*i);ms.append(cone(r,h*.34,shade(c,.85+.12*i),LEAF,9).move(0,y))
        if snow:ms.append(cone(r*.62,h*.21,'#f4f8ff',0,9).move(0,y+h*.135))
    return join(ms)
def bush(rng,r=.6,cols=G1):cs=[(rng.uniform(-r,r)*.7,r*.45,rng.uniform(-r,r)*.4,r*rng.uniform(.5,.75)) for _ in range(4)];return join([blob(rng,c[3]*.9,cols[1]).move(*c[:3]) for c in cs]+[leaves(rng,cs,130,r*.13,cols)])
def cloud(rng,s=5):
    ms=[]
    for i in range(7):
        x=(i-3)*s*.26+rng.uniform(-.1,.1)*s;r=s*(.36-.055*abs(i-3))*rng.uniform(.85,1.15);ms.append(sphere(r,'#ffffff',CLOUD,14,.82).move(x,r*.35,rng.uniform(-.15,.15)*s))
    return join(ms)
def clouds(w,n=9,r=130,y=(26,52),arc=(-2.6,-.5)):
    for i in range(n):
        a=lerp(arc[0],arc[1],(i+.5)/n)+w.rng.uniform(-.08,.08);d=r*w.rng.uniform(.8,1.2);w.add(cloud(w.rng,w.rng.uniform(9,18)),math.cos(a)*d,w.rng.uniform(*y),math.sin(a)*d,ry=-a+math.pi/2)
def hills(w,n=9,r=95,cols=('#6fb552','#5da347','#83c25f'),h=(7,17),arc=(-2.9,-.25)):
    for i in range(n):
        a=lerp(arc[0],arc[1],(i+.5)/n);q=w.rng.uniform(16,30);w.add(sphere(q,cols[i%len(cols)],GRASS,18,w.rng.uniform(*h)/q),math.cos(a)*r*w.rng.uniform(.85,1.15),-1.5,math.sin(a)*r*w.rng.uniform(.85,1.15))
WALLS=('#ff8a7a','#5fb4ff','#ffd166','#b79bff','#7fd6a4','#ffb3d1','#fff1dc');ROOFS=('#b8443a','#3f5fa8','#8a4a2f','#4d6b57','#6b4a86')
def window(w,h,lit='#bfe6ff',frame='#ffffff',mat=METAL):return join([box(w+.16,h+.16,.08,frame,0,.02),box(w,h,.05,lit,mat).move(0,.08,.03),box(.05,h,.05,frame).move(0,.08,.045),box(w,.05,.05,frame).move(0,.08+h/2,.045),box(w+.3,.07,.18,frame).move(0,-.02,.04)])
def house(c='#ff8a7a',roof='#b8443a',w=4.4,h=3.0,d=4.0,lit=None,door='#7a4a2b',two=False):
    H_=h*(1.75 if two else 1);g=GLOW if lit else METAL;l=lit or '#a9dcff'
    ms=[box(w,H_,d,c,0,.05),box(w+.12,.28,d+.12,shade(c,.7)),prism(w,1.7,d,roof,0,.35).move(0,H_),box(.5,1.3,.5,'#a5564a').move(w*.27,H_+.7,-d*.15),box(1.0,1.95,.12,'#ffffff',0,.02).move(0,0,d/2),box(.8,1.8,.12,door,GLOSS,.02).move(0,.04,d/2+.03),sphere(.055,'#ffd23f',METAL,8).move(.27,.95,d/2+.13),box(1.3,.14,.7,'#c9c4b8').move(0,0,d/2+.35)]
    for sx in(-1,1):
        ms.append(window(.85,.95,l,mat=g).move(sx*w*.32,1.0,d/2))
        if two:ms.append(window(.85,.95,l,mat=g).move(sx*w*.32,1.0+h*.85,d/2))
        for z in(-.22,.22):ms.append(window(.8,.9,l,mat=g).at(T(sx*w/2,1.05,z*d)@RY(sx*math.pi/2)))
    if two:ms.append(window(.85,.95,l,mat=g).move(0,1.0+h*.85,d/2))
    return join(ms)
def tower(rng,w=7,h=22,d=7,c='#8fa3bd',lit=False,cols=None):
    ms=[box(w,h,d,c,0,.05),box(w*.4,1.4,d*.4,shade(c,.8)).move(0,h)];ny=int(h/2.1);nx=int(w/1.6)
    for f,(m0) in enumerate((T(0,0,d/2),T(w/2,0,0)@RY(math.pi/2),T(-w/2,0,0)@RY(-math.pi/2))):
        for i in range(nx):
            for j in range(ny):
                on=lit and rng.random()<.45;q=box(.95,1.2,.06,('#ffd98a' if rng.random()<.8 else '#bfe0ff') if on else ('#24304a' if lit else '#a5d4f5'),GLOW if on else METAL);ms.append(q.at(m0@T((i-(nx-1)/2)*1.6,1.6+j*2.1,.02)))
    return join(ms)
def driver(F,x,z,spec,ry=0,face='neutral',pose='drive',sc=.62,**kw):
    """someone at the wheel of an 'open' car at x,z"""
    s,c=math.sin(ry),math.cos(ry);lx,lz=-.36 if kw.pop('left',True) else .36,.02;F.who(spec,x+lx*c+lz*s,z-lx*s+lz*c,y=.86-.70*sc,sc=sc,pose=pose,face=face,ry=ry,**kw)
def road(l=120,w=7,c='#50545e',line='#f7f3e6',mid='#ffc93c',axis='z',dash=True,kerb=None):
    ms=[plane(w,l,c,ROAD,.02)];ms+=[plane(.13,l,line,0,.035).move(sx*(w/2-.35)) for sx in(-1,1)]
    if dash:n=int(l/3.2);ms+=[plane(.16,1.7,mid,0,.035).move(0,0,-l/2+(i+.5)*3.2) for i in range(n)]
    else:ms+=[plane(.11,l,mid,0,.035).move(sx*.13) for sx in(-1,1)]
    if kerb:ms+=[box(1.9,.16,l,kerb).move(sx*(w/2+1.0)) for sx in(-1,1)]+[box(.18,.19,l,shade(kerb,.82)).move(sx*(w/2+.09)) for sx in(-1,1)]
    m=join(ms);return m if axis=='z' else m.at(RY(math.pi/2))
def wheel(r=.36,w=.26):return join([cyl(r,w,'#1c1d22',0,16),cyl(r*.55,w+.03,'#c9ced8',METAL,10).move(0,-.015)]).at(RZ(math.pi/2)@T(0,-w/2,0))
WHEEL=wheel()
def car_body(c='#e8453c',kind='sedan',c2=None):
    g=GLOSS;gl='#22303f';ms=[box(1.8,.52,4.2,c,g,.14).move(0,.34)]
    if kind=='van':ms+=[box(1.76,1.25,3.5,c,g,.14).move(0,.76,-.3),box(1.5,.6,.08,gl,METAL,.03).move(0,1.18,1.42)]+[box(.05,.55,.95,gl,METAL).move(sx*.88,1.2,.75) for sx in(-1,1)]
    elif kind=='open':
        r_=c2 or c;ms+=[box(1.58,.10,1.75,r_,g,.05).move(0,1.62,-.35)]+[tube((sx*.74,.84,.62),(sx*.70,1.66,.38),.05,r_,g,6) for sx in(-1,1)]+[tube((sx*.74,.84,-1.25),(sx*.70,1.66,-1.12),.05,r_,g,6) for sx in(-1,1)]+[box(.55,.62,.16,'#5a3e30',g,.05).move(sx*.36,.8,-.42) for sx in(-1,1)]+[box(1.4,.5,.16,'#5a3e30',g,.05).move(0,.8,-1.2),box(1.5,.02,1.7,'#3a2c26').move(0,.86,-.3)]
    else:
        ms+=[box(1.56,.60,2.1,gl,METAL,.16).move(0,.80,-.22),box(1.5,.10,1.7,c2 or c,g,.05).move(0,1.38,-.24)]+[box(.08,.6,.12,c2 or c,g).move(sx*.75,.82,z) for sx in(-1,1) for z in(-.24,)]
    ms+=[box(.40,.16,.06,'#fff6cf',GLOW,.02).move(sx*.58,.58,2.09) for sx in(-1,1)]+[box(.42,.14,.06,'#ff3a30',GLOW,.02).move(sx*.58,.60,-2.09) for sx in(-1,1)]+[box(1.86,.16,.18,'#2a2d36',0,.04).move(0,.30,z) for z in(-2.08,2.08)]+[box(.7,.16,.05,'#ffffff').move(0,.42,z) for z in(-2.17,2.17)]+[box(.9,.14,.04,'#1a1c22').move(0,.62,2.10)]
    if kind=='police':ms+=[box(1.83,.30,1.9,'#ffffff',g,.02).move(0,.46,-.1),box(1.0,.09,.34,'#20222a').move(0,1.46,-.24)]
    if kind=='taxi':ms+=[box(.7,.24,.3,'#fff3b0',GLOW,.04).move(0,1.47,-.24)]
    return join(ms)
_CB={}
def car(F,x,z,ry=0,c='#e8453c',kind='sedan',spin=0,y=0,c2=None,sc=1,roll=0,pitch=0,siren=False,lamps=False):
    """F.t driven car. ry=0 faces +z"""
    k=(c,kind,c2)
    if k not in _CB:_CB[k]=car_body(c,kind,c2)
    m=T(x,y,z)@RY(ry)@S(sc)@RX(pitch)@RZ(roll);F.add(_CB[k],m@T(0,.02*math.sin(F.t*17+x),0))
    for sx in(-1,1):
        for zz in(-1.32,1.32):F.add(WHEEL,m@T(sx*.80,.36,zz)@RX(spin/.36))
    if siren:
        on=int(F.t*5)%2
        for i,(sx,cc) in enumerate(((-.27,'#ff2a2a'),(.27,'#2a6bff'))):
            p=m@np.array([sx,1.62,-.24,1.]);F.add(SIREN[(cc,on==i)],m@T(sx,1.53,-.24))
            if on==i:F.glow(*p[:3],.9,cc,.8,1.6);F.light(p[0],p[1]+.5,p[2],cc,9,2.2)
    if lamps:
        for sx in(-1,1):p=m@np.array([sx*.58,.66,2.25,1.]);F.glow(*p[:3],.42,'#fff2c0',.7,1.5)
        p=m@np.array([0,.9,5.2,1.]);F.light(*p[:3],'#ffe9b0',7,1.8)
SIREN={(c,o):box(.40,.2,.28,c if o else shade(c,.45),GLOW if o else GLOSS,.04) for c in('#ff2a2a','#2a6bff') for o in(True,False)}
def lamp(h=4.2,c='#2f3440',lit=False,side=1):return join([cyl(.16,.3,c,GLOSS,10),cyl(.07,h,c,GLOSS,8),tube((0,h,0),(side*.9,h+.15,0),.05,c,GLOSS,6),box(.5,.12,.26,c,GLOSS,.03).move(side*1.0,h+.08),box(.4,.05,.2,'#ffe9a8',GLOW if lit else MATTE).move(side*1.0,h+.04)])
def fence(n=10,sp=1.6,h=1.0,c='#a97c50'):return join([box(.12,h,.12,c,0,.02).move((i-(n-1)/2)*sp) for i in range(n)]+[box((n-1)*sp,.09,.06,c).move(0,y) for y in(h*.4,h*.8)])
def picket(n=14,c='#ffffff'):return join([box(.16,.85,.06,c).move((i-(n-1)/2)*.3)+prism(.16,.12,.06,c).move((i-(n-1)/2)*.3,.85) for i in range(n)]+[box(n*.3,.07,.05,c).move(0,y,-.04) for y in(.3,.62)])
def post_sign(w,tex,sw,sh,x,z,h=1.6,ry=0,c='#7a5a3c',y0=0):
    a=RY(ry);w.add(join([box(.14,h+.1,.14,c,0,.02).move(sx*sw*.32) for sx in((-1,1) if sw>1.4 else(0,))]+[box(sw+.12,sh+.12,.08,shade(c,.8),0,.02).move(0,h)]).at(T(x,y0,z)@a));w.tx.append((card(sw,sh,MATTE),T(x,y0,z)@a@T(0,h+.06,.05),tex))
def goal(w=7.32*.62,h=2.44*.72,d=1.5):
    r=.06;c='#ffffff';ms=[tube((-w/2,0,0),(-w/2,h,0),r,c,GLOSS),tube((w/2,0,0),(w/2,h,0),r,c,GLOSS),tube((-w/2-.03,h,0),(w/2+.03,h,0),r,c,GLOSS)];n='#dfe6ee'
    for i in range(int(w/.32)+1):x=-w/2+i*.32;ms+=[tube((x,h,0),(x,h*.75,-d*.55),.011,n,FLAT,3),tube((x,h*.75,-d*.55),(x,0,-d),.011,n,FLAT,3)]
    for j in range(int(h/.32)):y=j*.32;q=-d*(1-.45*y/(h*.75)) if y<h*.75 else -d*.55*(h-y)/(h*.25);ms+=[tube((-w/2,y,q),(w/2,y,q),.011,n,FLAT,3)]+[tube((sx*w/2,y,0),(sx*w/2,y,q),.011,n,FLAT,3) for sx in(-1,1)]
    return join(ms)
def pitch(w=26,l=40):
    ms=[]
    for i in range(10):ms.append(plane(w+8,l/10,'#4fae45' if i%2 else '#5cbd50',GRASS,.0).move(0,.004*(i%2),-l/2+(i+.5)*l/10))
    L_=lambda a,b,x,z:ms.append(plane(a,b,'#ffffff',0,.03).move(x,0,z));L_(w,.14,0,-l/2);L_(w,.14,0,l/2);L_(.14,l,-w/2,0);L_(.14,l,w/2,0);L_(w,.14,0,0)
    for s in(-1,1):L_(14,.14,0,s*(l/2-6.2));[L_(.14,6.2,sx*7,s*(l/2-3.1)) for sx in(-1,1)];L_(7.4,.14,0,s*(l/2-2.4));[L_(.14,2.4,sx*3.7,s*(l/2-1.2)) for sx in(-1,1)];ms.append(cyl(.13,.032,'#ffffff',0,12).move(0,0,s*(l/2-4.6)))
    for i in range(36):a=TAU*i/36;ms.append(box(.62,.03,.14,'#ffffff').at(T(math.cos(a)*3.5,0,math.sin(a)*3.5)@RY(-a+math.pi/2)))
    return join(ms)
def stand(rng,w=30,rows=7,c='#5a6a8a',cols=('#ff5d5d','#ffffff','#4d8dff','#ffd23f','#ff8a3c','#5fd38a'),people=True):
    """returns (steps mesh, [3 crowd meshes to bounce]) facing +z"""
    st=[];P=[[],[],[]]
    for r in range(rows):
        st.append(box(w,.7*(r+1),1.1,shade(c,.8+.05*(r%2))).move(0,0,-r*1.1))
        if people:
            for i in range(int(w/.82)):
                if rng.random()<.9:x=-w/2+.4+i*.82+rng.uniform(-.08,.08);k=cols[rng.integers(len(cols))];sk=('#f2c9a0','#d9a273','#8d5a3a','#ffe0c2')[rng.integers(4)];P[rng.integers(3)].append(join([box(.5,.55,.34,k),box(.36,.34,.34,sk).move(0,.55),box(.38,.12,.36,('#2a1d14','#6b4326','#d8b060','#1a1a1e')[rng.integers(4)]).move(0,.83)]).move(x,.7*(r+1),-r*1.1+.1))
    return join(st),[join(p) for p in P]
def ball_mesh(r=.17):
    m=sphere(r,'#ffffff',GLOSS,20,1,12);p=m.v[:,:3].reshape(-1,3,3).mean(1);p/=np.linalg.norm(p,axis=1)[:,None];g=(1+5**.5)/2;ic=np.array([(0,a,b*g) for a in(-1,1) for b in(-1,1)]+[(a,b*g,0) for a in(-1,1) for b in(-1,1)]+[(b*g,0,a) for a in(-1,1) for b in(-1,1)],float);ic/=np.linalg.norm(ic[0]);m.c[(p@ic.T).max(1)>.93]=col('#1d1f26',GLOSS);return m
BALL=ball_mesh()
def floodlight(h=11):return join([cyl(.18,h,'#8892a4',GLOSS,8),box(2.6,1.5,.25,'#3a4152').move(0,h)]+[cyl(.24,.1,'#fffbe0',GLOW,10).at(T(-.9+i*.6,h+.4+j*.65,.13)@RX(math.pi/2)) for i in range(4) for j in range(2)])
def room(w=6,h=3.4,d=6,wall='#e8d9c0',floor='#b98a5c',ceil=None,skirt='#ffffff',front=False):
    """open-front room centred on origin, back wall at z=-d/2"""
    ms=[box(w,.1,d,floor).move(0,-.1),box(w,h,.12,wall).move(0,0,-d/2-.06),box(.12,h,d,shade(wall,.93)).move(-w/2-.06),box(.12,h,d,shade(wall,.93)).move(w/2+.06),box(w,.16,.04,skirt).move(0,0,-d/2+.02)]+[box(.04,.16,d,skirt).move(sx*(w/2-.02)) for sx in(-1,1)]+[box(.02,.012,d,shade(floor,.72)).move(-w/2+(i+1)*w/12) for i in range(11)]
    if ceil:ms.append(box(w+.2,.1,d+.2,ceil).move(0,h))
    if front:ms.append(box(w,h,.12,wall).move(0,0,d/2+.06))
    return join(ms)
def door(w=1.0,h=2.05,c='#7a4a2b',frame='#ffffff',knob='#ffd23f'):return join([box(w+.24,h+.12,.10,frame,0,.02),box(w,h,.14,c,GLOSS,.02)]+[box(w*.34,h*.34,.03,shade(c,.82),GLOSS,.01).move(sx*w*.22,y,.07) for sx in(-1,1) for y in(h*.10,h*.55)]+[sphere(.055,knob,METAL,10).move(w*.38,h*.48,.12)])
def bed(c='#4d7dff',w=1.6,l=2.7):return join([box(w,.36,l,'#8a5a3a',0,.05).move(0,.12),box(w-.08,.26,l-.1,'#ffffff',0,.08).move(0,.46),box(w,.20,l*.62,c,0,.08).move(0,.60,l*.17),box(w*.62,.18,.5,'#fff7ea',0,.08).move(0,.68,-l*.38),box(w+.1,1.15,.12,'#7a4d30',0,.04).move(0,0,-l/2)])
def table(w=1.6,h=.78,d=.9,c='#a8703f'):return join([box(w,.08,d,c,GLOSS,.02).move(0,h-.08)]+[box(.09,h-.08,.09,shade(c,.8)).move(sx*(w/2-.1),0,sz*(d/2-.1)) for sx in(-1,1) for sz in(-1,1)])
def chair(c='#6b7a99'):return join([box(.62,.08,.6,c,GLOSS,.02).move(0,.48),box(.62,.72,.08,c,GLOSS,.02).move(0,.52,-.28)]+[box(.07,.5,.07,shade(c,.7)).move(sx*.25,0,sz*.24) for sx in(-1,1) for sz in(-1,1)])
def monitor(w=1.0,h=.62,c='#1d2028'):return join([box(w+.1,h+.1,.09,c,GLOSS,.02).move(0,.2),box(.1,.24,.08,c),box(.4,.04,.26,c)])
def shelf(rng,w=1.6,h=2.2,c='#8a5a3a'):
    ms=[box(w,h,.08,shade(c,.7)).move(0,0,-.16)]+[box(.07,h,.4,c).move(sx*w/2) for sx in(-1,1)]
    for j in range(5):
        y=j*h/4.2;ms.append(box(w,.06,.4,c).move(0,y))
        if j<4:
            x=-w/2+.1
            while x<w/2-.18:q=rng.uniform(.06,.13);ms.append(box(q,rng.uniform(.28,.42),.24,('#d8463a','#3f7bff','#ffd166','#4fae7a','#8a5fc7','#f4efe4')[rng.integers(6)]).move(x+q/2,y+.06));x+=q+.012
    return join(ms)
def stairs(n=13,w=1.7,rise=.23,run=.32,c='#b07a4a',carpet='#b8443a',skip=()):
    ms=[]
    for i in range(n):
        if i in skip:continue
        ms+=[box(w,rise*(i+1),run,shade(c,.92+.05*(i%2)),0,.015).move(0,0,-run*(i+.5)),box(w*.56,.02,run+.004,carpet).move(0,rise*(i+1),-run*(i+.5)),box(w*.56,rise,.02,shade(carpet,.8)).move(0,rise*i,-run*i+.005)]
    return join(ms)
def bench(c='#9a6a42'):return join([box(1.8,.08,.5,c,0,.02).move(0,.46),box(1.8,.4,.07,c,0,.02).move(0,.62,-.24)]+[box(.08,.48,.44,'#3a3f4c').move(sx*.75) for sx in(-1,1)])
def crate(s=.9,c='#b98650'):return join([box(s,s,s,c,0,.02)]+[box(s+.04,.12,s+.04,shade(c,.78)).move(0,y) for y in(0,s-.12)])
def cactus(h=2.2,c='#4f9a5a'):return join([cyl(.24,h,c,0,10),sphere(.24,c,0,10).move(0,h),tube((0,h*.45,0),(.6,h*.5,0),.15,c),tube((.6,h*.48,0),(.6,h*.82,0),.15,c),sphere(.15,c,0,8).move(.6,h*.82),tube((0,h*.6,0),(-.5,h*.64,0),.13,c),tube((-.5,h*.62,0),(-.5,h*.92,0),.13,c),sphere(.13,c,0,8).move(-.5,h*.92)])
def tv(w=1.6,h=.95):return join([box(w+.12,h+.12,.1,'#15171d',GLOSS,.03)])
def town(w,rng=None,n=7,z0=-6,dz=6.2,x=7.6,lit=None,two=.4,fences=True,trees=G1):
    """two rows of colourful houses along a z road"""
    r=rng or w.rng
    for i in range(n):
        for sx in(-1,1):
            zz=z0-i*dz+r.uniform(-.4,.4);w.add(house(WALLS[(i*2+(sx>0))%7],ROOFS[(i+(sx>0)*2)%5],lit=lit if lit and r.random()<.75 else None,two=r.random()<two,w=r.uniform(3.9,4.7)),sx*(x+r.uniform(0,.6)),0,zz,ry=-sx*math.pi/2)
            if r.random()<.7:w.add(tree(r,r.uniform(3,4.6),cols=trees),sx*(x-2.7+r.uniform(-.2,.2)),0,zz+dz/2)
            if fences and r.random()<.6:w.add(picket(9),sx*(x-2.6),0,zz-1.2,ry=math.pi/2)
def ground(w,c='#63b34a',s=420,mat=GRASS):w.add(plane(s,s,c,mat,0))
