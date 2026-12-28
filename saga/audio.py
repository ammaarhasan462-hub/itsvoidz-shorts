import numpy as np,os,re,hashlib,math,random,subprocess,soundfile as sf
SR=24000;_K=None;TTS=os.environ.get('TTS',os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'tts'))
def _model():
    global _K
    if _K is None:
        import onnxruntime as ort;p=f'{TTS}/kokoro_dur.onnx'
        if not os.path.exists(p):
            import onnx;m=onnx.load(f'{TTS}/kokoro.onnx');m.graph.output.append(onnx.helper.make_empty_tensor_value_info('/encoder/Clip_output_0'));onnx.save(m,p)
        from kokoro_onnx.tokenizer import Tokenizer
        o=ort.SessionOptions();o.intra_op_num_threads=2;_K=(ort.InferenceSession(p,o,providers=['CPUExecutionProvider']),np.load(f'{TTS}/voices.bin'),Tokenizer())
    return _K
def say(text,voice,speed,work):
    """returns (audio, [(start,end,caption word)]). [shown|spoken] sets a different caption"""
    key=hashlib.md5(f'{text}|{voice}|{speed}|v3'.encode()).hexdigest()[:16];f=f'{work}/tts_{key}.npz'
    if os.path.exists(f):z=np.load(f,allow_pickle=True);return z['a'],[tuple(x) for x in z['w'].tolist()]
    show=[];spoken=[]
    for tok in re.findall(r'\[[^\]]+\]\S*|\S+',text):
        m=re.match(r'\[([^|]+)\|([^\]]+)\](\S*)',tok)
        if m:show.append((m[1]+m[3],len(m[2].split())));spoken.append(m[2]+m[3])
        else:show.append((tok,1));spoken.append(tok)
    s,V,tk=_model();lang='en-gb' if voice[0]=='b' else 'en-us';ph=tk.phonemize(' '.join(spoken),lang);ids=tk.tokenize(ph);ph=[c for c in ph if c in tk.vocab] if hasattr(tk,'vocab') else list(ph);st=V[voice][len(ids)]
    a,d=s.run(None,{'tokens':np.array([[0,*ids,0]],np.int64),'style':st.reshape(1,256).astype(np.float32),'speed':np.array([speed],np.float32)});a=np.asarray(a).ravel().astype(np.float32);d=np.asarray(d).ravel().astype(float);e=np.concatenate([[0],np.cumsum(d)])*len(a)/d.sum()/SR
    # split phonemes into words
    W=[];cur=None
    for i,c in enumerate(ph):
        t0,t1=e[i+1],e[i+2]
        if c==' ':
            if cur:W.append(cur);cur=None
        elif c.isalpha() or c in 'ˈˌːˑʰʲʷ̩̃ᵊᵻ':cur=[t0,t1,1] if cur is None else [cur[0],t1,cur[2]+1]
    if cur:W.append(cur)
    need=sum(n for _,n in show);words=[]
    if len(W)==need:
        k=0
        for w,n in show:words.append((W[k][0],W[k+n-1][1],w));k+=n
    else:
        L=[max(1,len(tk.phonemize(x,lang).replace(' ',''))) for x in spoken];tot=sum(L);C=sum(w[2] for w in W);pos=[]
        for w in W:pos+=[(w[0]+(w[1]-w[0])*j/w[2],w[0]+(w[1]-w[0])*(j+1)/w[2]) for j in range(w[2])]
        k=0
        for (w,_),l in zip(show,L):i0=int(k*C/tot);i1=max(i0,min(C-1,int((k+l)*C/tot)-1));words.append((pos[i0][0],pos[i1][1],w));k+=l
    # trim silence
    env=np.abs(a);th=.012;nz=np.flatnonzero(env>th);i0=max(0,nz[0]-int(.02*SR));i1=min(len(a),nz[-1]+int(.06*SR));a=a[i0:i1].copy();n=int(.008*SR);a[:n]*=np.linspace(0,1,n);a[-n:]*=np.linspace(1,0,n);off=i0/SR;words=[(max(0.,float(x-off)),float(min(y-off,len(a)/SR)),w) for x,y,w in words]
    w=np.empty(len(words),object);w[:]=words;np.savez(f,a=a,w=w);return a,words
# ================= sound effects (all synthesised) =================
R=np.random.default_rng(7);tt=lambda d:np.arange(int(d*SR))/SR
def noise(d):return R.standard_normal(int(d*SR)).astype(np.float32)
def bp(x,lo,hi):
    f=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);g=1/(1+(lo/np.maximum(q,1))**4)*1/(1+(q/hi)**4);return np.fft.irfft(f*g,len(x))
def env(d,a=.005,p=3.):t=tt(d);return np.minimum(t/a,1)*np.exp(-t/d*p*1.6)
def sweep(f0,f1,d,k=1):t=tt(d)/d;f=f0*(f1/f0)**(t**k);return np.sin(2*math.pi*np.cumsum(f)/SR)
def tone(f,d,h=((1,1),(2,.4),(3,.2))):t=tt(d);return sum(a*np.sin(2*math.pi*f*m*t) for m,a in h)
def nrm(x,p=.9):return (x/(np.abs(x).max()+1e-9)*p).astype(np.float32)
def sfx(n):
    if n=='whoosh':d=.42;x=noise(d);t=tt(d)/d;y=sum(bp(x,f,f*2)*np.exp(-((t-c)/.16)**2) for f,c in((400,.25),(900,.45),(1800,.6),(1100,.75)));return nrm(y,.55)
    if n=='swish':d=.22;t=tt(d)/d;return nrm(bp(noise(d),1500,5000)*np.sin(math.pi*t)**2,.45)
    if n=='pop':return nrm(sweep(380,1100,.09)*env(.09,.003,2.2),.6)
    if n=='blip':return nrm(tone(880,.1,((1,1),(2,.2)))*env(.1),.4)
    if n=='ding':return nrm(tone(1320,1.1,((1,1),(2.76,.45),(5.4,.2)))*env(1.1,.002,3.2),.5)
    if n=='bell':return nrm(tone(523,1.8,((1,1),(2.01,.6),(2.99,.4),(4.2,.25)))*env(1.8,.003,2.8),.55)
    if n=='boom':return nrm(sweep(120,34,1.2,.5)*env(1.2,.004,2.4)+bp(noise(1.2),30,240)*env(1.2,.004,4)*3,.95)
    if n=='thud':return nrm(sweep(150,52,.3,.6)*env(.3,.002,2.6)+bp(noise(.3),60,500)*env(.3,.002,5)*1.4,.85)
    if n=='step':return nrm(bp(noise(.11),90,900)*env(.11,.002,3),.45)
    if n=='creak':
        d=.9;t=tt(d);f=170+90*np.sin(t*5)+40*np.sin(t*17);x=np.sign(np.sin(2*math.pi*np.cumsum(f)/SR))*np.sin(math.pi*t/d)*(.6+.4*np.sin(t*70));return nrm(bp(x,400,2600),.4)
    if n=='knock':x=np.zeros(int(.95*SR));k=nrm(bp(noise(.09),120,900)*env(.09,.001,3)+sweep(210,120,.09)*env(.09,.001,2.4));[x.__setitem__(slice(int(o*SR),int(o*SR)+len(k)),k) for o in(0,.26,.52)];return x.astype(np.float32)*.8
    if n=='crash':return nrm(bp(noise(1.),300,7000)*env(1.,.002,3.6)+sweep(180,40,1.)*env(1.,.002,4)*1.3+sum(tone(f,1.,((1,1),))*env(1.,.001,5)*.2 for f in(1730,2410,3170)),.95)
    if n=='glass':return nrm(sum(np.roll(np.pad(tone(f,.4,((1,1),))*env(.4,.001,4),(0,int(.5*SR))),int(o*SR)) for f,o in zip((2300,3100,4100,2700,3600,5000),(0,.03,.07,.12,.19,.28)))+np.pad(bp(noise(.3),2500,9000)*env(.3,.001,4)*2,(0,int(.6*SR)))[:int(.9*SR)],.55)
    if n=='whistle':t=tt(.75);x=np.sin(2*math.pi*2350*t+3*np.sin(2*math.pi*34*t))+.3*bp(noise(.75),2000,3200);g=np.where((t<.16)|(t>.22),1,0.);return nrm(x*g*np.minimum(1,(.75-t)/.05),.45)
    if n=='kick':return nrm(sweep(260,70,.16,.6)*env(.16,.001,2.3)+bp(noise(.16),300,3000)*env(.16,.001,6),.9)
    if n in('cheer','gasp','groan'):
        d={'cheer':2.2,'gasp':.8,'groan':1.4}[n];t=tt(d)/d;x=sum(bp(noise(d),f*.8,f*1.25)*g*(1+.4*np.sin(2*math.pi*t*d*(2+i)+i)) for i,(f,g) in enumerate(((420,1),(760,1.2),(1250,.9),(2300,.5)))) ;g=np.minimum(t/.12,1)*np.minimum(1,(1-t)/.45) if n=='cheer' else np.sin(math.pi*t**.6)**1.5 if n=='gasp' else np.sin(math.pi*t)*(1-.4*t);return nrm(x*g,.55)
    if n=='siren':t=tt(1.6);f=700+260*np.sign(np.sin(2*math.pi*1.6*t));return nrm(bp(np.sin(2*math.pi*np.cumsum(f)/SR)+.3*np.sin(4*math.pi*np.cumsum(f)/SR),300,3000)*np.minimum(1,np.minimum(t/.1,(1.6-t)/.4)),.34)
    if n=='engine':t=tt(1.5);f=58+44*np.minimum(t/.8,1);p=2*math.pi*np.cumsum(f)/SR;x=sum(np.sin(p*k)/k for k in(1,2,3,4,6))*(1+.3*np.sin(p*.5));return nrm(bp(x+.5*noise(1.5),50,900)*np.minimum(1,np.minimum(t/.1,(1.5-t)/.5)),.55)
    if n=='skid':t=tt(.8);return nrm(bp(noise(.8),900,2600)*(1+.5*np.sin(2*math.pi*1180*t))*np.sin(math.pi*t/.8)**.6,.45)
    if n=='horn':return nrm(sum(tone(f,.5,((1,1),(2,.6),(3,.5),(4,.3))) for f in(370,466))*np.minimum(1,np.minimum(tt(.5)/.02,(.5-tt(.5))/.05)),.4)
    if n=='shiphorn':t=tt(2.6);return nrm(sum(tone(f,2.6,((1,1),(2,.7),(3,.45),(4,.3),(5,.2))) for f in(87,110,131))*np.minimum(1,np.minimum(t/.25,(2.6-t)/.8)),.85)
    if n=='thunder':d=2.4;return nrm(bp(noise(d),25,300)*env(d,.02,2.4)*(1+.6*np.sin(tt(d)*9)),.9)
    if n=='buzz':t=tt(.6);return nrm(np.sign(np.sin(2*math.pi*155*t))*(np.sin(2*math.pi*3.3*t)>-.3)*.5+tone(155,.6)*.5,.35)
    if n=='error':return nrm(np.concatenate([tone(196,.16,((1,1),(2,.5),(3,.4))),np.zeros(int(.04*SR)),tone(147,.3,((1,1),(2,.5),(3,.4)))]),.42)
    if n=='heart':x=np.zeros(int(.8*SR));[x.__setitem__(slice(int(o*SR),int(o*SR)+int(.2*SR)),x[int(o*SR):int(o*SR)+int(.2*SR)]+sweep(85,42,.2)*env(.2,.004,2.4)*g) for o,g in((0,1),(.24,.7))];return nrm(x,.9)
    if n=='riser':d=1.5;t=tt(d)/d;return nrm((sweep(120,900,d)*.5+bp(noise(d),500,4000)*.6)*t**2.2,.5)
    if n=='sting':d=2.;return nrm(sum(tone(f,d,((1,1),(2,.5),(3,.3),(4,.2))) for f in(98,104,147,156,311))*env(d,.004,1.9),.7)
    if n=='zap':t=tt(.35);return nrm(np.sign(np.sin(2*math.pi*np.cumsum(900+700*np.sin(2*math.pi*37*t))/SR))*env(.35,.003,2.5)+bp(noise(.35),2000,8000)*env(.35),.4)
    if n=='sparkle':x=np.zeros(int(1.*SR));[x.__setitem__(slice(int(i*.06*SR),int(i*.06*SR)+int(.4*SR)),x[int(i*.06*SR):int(i*.06*SR)+int(.4*SR)]+tone(f,.4,((1,1),(3,.2)))*env(.4,.002,3.4)) for i,f in enumerate((1047,1319,1568,2093,2637,3136))];return nrm(x,.4)
    if n=='boing':t=tt(.55);return nrm(np.sin(2*math.pi*np.cumsum(180+120*np.exp(-t*5)*np.sin(2*math.pi*9*t)+60*t)/SR)*env(.55,.004,2.2),.6)
    if n=='slide':return nrm(sweep(1250,260,.75)*np.sin(math.pi*tt(.75)/.75)**.4,.4)
    if n=='slideup':return nrm(sweep(260,1250,.6)*np.sin(math.pi*tt(.6)/.6)**.4,.4)
    if n=='cash':return nrm(np.concatenate([bp(noise(.05),2000,7000)*2,np.zeros(int(.03*SR)),tone(1865,.6,((1,1),(1.5,.6),(2.7,.3)))*env(.6,.002,3)]),.5)
    if n=='type':x=np.zeros(int(.7*SR));k=bp(noise(.03),1200,5000)*env(.03,.001,2);[x.__setitem__(slice(int(o*SR),int(o*SR)+len(k)),k*g) for o,g in((0,1),(.09,.7),(.16,.9),(.27,.8),(.34,1),(.45,.7),(.52,.9),(.6,.8))];return nrm(x,.35)
    if n=='splash':return nrm(bp(noise(1.),500,5000)*env(1.,.03,3)+bp(noise(1.),100,700)*env(1.,.01,4),.6)
    if n=='wind':d=3.;t=tt(d);return nrm(bp(noise(d),200,900)*(.6+.4*np.sin(t*2.3))*np.sin(math.pi*t/d),.4)
    if n=='rain':d=4.;return nrm(bp(noise(d),900,7000)*np.minimum(1,np.minimum(tt(d)/.4,(d-tt(d))/.5)),.18)
    if n=='tick':return nrm(bp(noise(.03),2200,6000)*env(.03,.001,2),.4)
    if n=='elevator':t=tt(1.);return nrm(np.concatenate([tone(988,.45,((1,1),(2,.3)))*env(.45,.003,2.6),tone(784,.8,((1,1),(2,.3)))*env(.8,.003,2.8)]),.42)
    if n=='clap':return nrm(sum(np.pad(bp(noise(.09),700,3800)*env(.09,.001,3),(int(o*SR),int((.05-o)*SR)))[:int(.13*SR)] for o in(0,.012,.026)),.6)
    if n=='crack':return nrm(bp(noise(.16),500,5200)*env(.16,.001,4.5)+sweep(420,120,.16)*env(.16,.001,4),.7)
    if n=='slash':d=.5;t=tt(d)/d;return nrm(bp(noise(d),1800,9000)*np.exp(-((t-.18)/.10)**2)+.5*sweep(5200,1500,d)*np.exp(-t*7)*np.sin(2*math.pi*31*t*d)**2+.35*tone(3100,d,((1,1),(1.47,.6)))*np.exp(-np.maximum(0,t-.2)*9)*(t>.2),.7)
    if n=='clang':return nrm(sum(tone(f,1.1,((1,1),))*env(1.1,.001,k)*g for f,k,g in((1870,3,1),(2790,3.6,.8),(4210,4.4,.6),(5630,5,.4)))+np.pad(bp(noise(.06),2500,9000)*env(.06,.001,2)*3,(0,int(1.1*SR)-int(.06*SR))),.6)
    if n=='unsheathe':d=.7;t=tt(d)/d;return nrm(bp(noise(d),2600,8000)*np.minimum(t/.1,1)*np.exp(-t*2)*.7+tone(2350,d,((1,1),(1.51,.5)))*np.where(t>.35,np.exp(-(t-.35)*5),0)*.6,.5)
    if n=='jingle':x=np.zeros(int(.9*SR));[x.__setitem__(slice(int(o*SR),int(o*SR)+int(.5*SR)),x[int(o*SR):int(o*SR)+int(.5*SR)]+tone(f,.5,((1,1),(2.4,.5),(3.9,.3)))*env(.5,.001,3.6)*g) for o,f,g in((0,2637,1),(.11,2489,.8),(.22,2637,.9),(.33,2489,.6))];return nrm(x,.42)
    if n=='gong':t=tt(3.);return nrm(sum(tone(f,3.,((1,1),))*env(3.,.01,k)*g for f,k,g in((98,1.8,1),(147,2.1,.7),(233,2.4,.6),(311,2.8,.4),(466,3.2,.25))),.8)
    if n=='taiko':return nrm(sweep(160,58,.9,.45)*env(.9,.003,2.2)+bp(noise(.9),60,420)*env(.9,.002,6)*.6,.95)
    if n=='roar':d=2.;t=tt(d);f=70+40*np.sin(t*2.2)+12*np.sin(t*31);p=2*math.pi*np.cumsum(f)/SR;return nrm((sum(np.sin(p*k)/k for k in range(1,9))*(1+.5*np.sin(p*.5))+bp(noise(d),120,1400)*1.6)*np.sin(math.pi*np.minimum(t/d,1)**.6),.8)
    if n=='flute':d=1.8;t=tt(d);f=np.where(t<.5,587,np.where(t<.95,622,np.where(t<1.3,466,440)))*(1+.006*np.sin(2*math.pi*5.5*t));p=2*math.pi*np.cumsum(f)/SR;return nrm((np.sin(p)+.25*np.sin(2*p)+.12*bp(noise(d),900,4000))*np.minimum(1,np.minimum(t/.08,(d-t)/.4)),.4)
    if n=='firewhoosh':d=1.4;t=tt(d)/d;return nrm(bp(noise(d),90,1600)*np.minimum(t/.12,1)*np.exp(-t*2.2)*(1+.5*np.sin(t*60)),.8)
    raise KeyError('no such sound: '+n)
_S={}
def get(n):
    if n not in _S:_S[n]=sfx(n)
    return _S[n]
# ================= music beds =================
def midi(n):return 440*2**((n-69)/12)
def pluck(f,d,b=.5):t=tt(d);return (np.sin(2*math.pi*f*t)+.45*np.sin(4*math.pi*f*t)*np.exp(-t*6)+.25*np.sin(6*math.pi*f*t)*np.exp(-t*9))*np.exp(-t*(3.2/d+b))*np.minimum(t/.004,1)
def pad(f,d):t=tt(d);return sum(np.sin(2*math.pi*f*k*(1+e)*t)/k**1.5 for k in(1,2,3) for e in(-.0025,.002))*np.minimum(1,np.minimum(t/(d*.25),(d-t)/(d*.25)))
def music_koto(kind,dur,seed):
    """koto = soft Japanese scale, epic = taiko drums and low strings, tender = slow piano-like"""
    r=random.Random(seed);n=int((dur+4)*SR);x=np.zeros(n,np.float32)
    def put(t,s,g):
        i=int(t*SR)
        if 0<=i<n:e=min(n,i+len(s));x[i:e]+=(s[:e-i]*g).astype(np.float32)
    def ko(f,d=1.8):t=tt(d);return sum(np.sin(2*math.pi*f*m*(1+.0004*m*m)*t)*np.exp(-t*(1.5+m*1.6))/m**.9 for m in range(1,7))*np.minimum(t/.002,1)
    def pi(f,d=2.6):t=tt(d);return sum(np.sin(2*math.pi*f*m*t)*np.exp(-t*(1.1+m*.8))/m**1.5 for m in range(1,6))*np.minimum(t/.006,1)
    def taiko(f=92,d=.8):return sweep(f*1.7,f*.62,d,.45)*env(d,.003,2.3)+bp(noise(d),60,420)*env(d,.002,6)*.5
    sc=(0,1,5,7,8) if kind in('koto','epic') else (0,2,3,7,10);rt=50 if kind!='epic' else 45;bpm={'koto':74,'epic':138,'tender':70}[kind];b=60/bpm;t=0;bar=0;roots=(0,-4,-2,0) if kind!='tender' else (0,-4,-7,-2);mel=2
    while t<dur+1:
        q=rt+roots[bar%4]
        if kind=='epic':
            for o in(0,1,2,3):put(t+o*b,pad(midi(q-12),b*1.1)*(1 if o%2==0 else .7),.34)
            put(t,pad(midi(q),b*4.3)+pad(midi(q+7),b*4.3),.17)
            if bar%2:put(t,pad(midi(q+15),b*4.3),.09)
            for o,g in((0,1),(1.5,.55),(2,.8),(3,.6),(3.5,.75)):put(t+o*b,taiko(88+8*(o%1>0)),.62*g)
            for o in range(8):
                if r.random()<.62:put(t+o*b/2,ko(midi(rt+24+sc[(o*2+bar)%5]),.6),.12)
        else:
            put(t,pad(midi(q),b*4.4)+.7*pad(midi(q+7),b*4.4)+.5*pad(midi(q+12),b*4.4),.17 if kind=='koto' else .20);f_=ko if kind=='koto' else pi
            for o in((0,1,1.5,2.5,3) if bar%2==0 else (0,.5,1.5,2,3)):
                mel=max(0,min(9,mel+r.choice((-2,-1,-1,1,1,2))));put(t+o*b,f_(midi(rt+12+12*(mel//5)+sc[mel%5])),.34 if o else .42)
            put(t,f_(midi(q-0)),.34)
        t+=4*b;bar+=1
    d=int(.31*SR);x[d:]+=x[:-d]*.28;d=int(.47*SR);x[d:]+=x[:-d]*.18;return x[:int(dur*SR)]/(np.sqrt((x**2).mean())+1e-9)
def music(kind,dur,seed=1):
    if kind in('koto','epic','tender'):
        x=music_koto(kind,dur,seed);f=int(min(1.,dur/3)*SR);x[-f:]*=np.linspace(1,0,f);return x
    r=random.Random(seed);n=int((dur+3)*SR);x=np.zeros(n,np.float32)
    def put(t,s,g):
        i=int(t*SR)
        if i<n:e=min(n,i+len(s));x[i:e]+=(s[:e-i]*g).astype(np.float32)
    P=dict(bright=(112,[(48,52,55),(45,48,52),(41,45,48),(43,47,50)],(0,2,4,7,9,12)),sneaky=(104,[(45,48,52),(45,48,52),(41,45,48),(40,44,47)],(0,3,5,7,10,12)),sport=(126,[(45,48,52),(41,45,48),(48,52,55),(43,47,50)],(0,3,5,7,10,12)),wonder=(84,[(48,55,64),(45,52,60),(41,48,57),(43,50,59)],(0,2,4,7,9,12)),horror=(60,[(38,41,45),(38,41,44),(37,41,44),(38,41,45)],(0,1,3,6,7,12)),night=(88,[(45,52,60),(43,50,58),(41,48,57),(40,47,56)],(0,2,3,7,8,12)))
    bpm,ch,sc=P[kind];b=60/bpm;t=0;bar=0
    while t<dur+1:
        c=ch[bar%4]
        if kind=='horror':
            put(t,pad(midi(c[0]-12),b*4.4),.5);put(t,pad(midi(c[1]),b*4.4),.12);put(t,pad(midi(c[2]),b*4.4),.10)
            if r.random()<.75:put(t+r.choice((1,1.5,2.5,3))*b,pluck(midi(c[0]+24+r.choice(sc)),2.4,.2),.13)
            put(t,sweep(60,40,.4)*env(.4,.01,2),.5)
        else:
            for n_ in c:put(t,pad(midi(n_),b*4.3),.10 if kind!='wonder' else .17)
            st={'bright':(0,1,1.5,2,3,3.5),'sneaky':(0,.75,1.5,2,3,3.5),'sport':(0,.5,1,1.5,2,2.5,3,3.5),'wonder':(0,1,2,3),'night':(0,1.5,2.5,3)}[kind]
            for j,o in enumerate(st):put(t+o*b,pluck(midi(c[j%3]+24+(12 if r.random()<.25 else 0) if r.random()<.6 else c[0]+24+r.choice(sc)),.5 if kind!='wonder' else 1.3),.20)
            for o in((0,2) if kind!='sport' else(0,1,2,3)):put(t+o*b,pluck(midi(c[0]-(0 if kind!='sport' else 12)),.55,1.),.34)
            if kind in('bright','sneaky','sport'):
                for o in range(4):put(t+(o+.5)*b,bp(noise(.05),5000,9000)*env(.05,.001,2),.10)
                k_=sweep(140,48,.17,.6)*env(.17,.002,2)
                for o in((0,2) if kind!='sport' else(0,1,2,3)):put(t+o*b,k_,.42)
                sn=bp(noise(.13),700,5000)*env(.13,.001,2.6)
                for o in(1,3):put(t+o*b,sn,.13 if kind!='sport' else .2)
        t+=4*b;bar+=1
    d=int(.23*SR);x[d:]+=x[:-d]*.22;x=x[:int(dur*SR)];f=int(1.*SR);x[-f:]*=np.linspace(1,0,f);return x/(np.sqrt((x**2).mean())+1e-9)
def mix(story,tl,dur,out):
    n=int(dur*SR)+SR//10;v=np.zeros(n,np.float32);fx=np.zeros(n,np.float32)
    def put(b,t,s,g=1.):
        i=int(t*SR)
        if i<0:s=s[-i:];i=0
        e=min(n,i+len(s))
        if e>i:b[i:e]+=s[:e-i]*g
    for sh in tl:
        if len(sh['voice']):
            q=sh['voice'];put(v,sh['t0']+sh['pre'],q*(.1/max(1e-4,np.sqrt((q[np.abs(q)>.01]**2).mean()))) if getattr(story,'anime',False) else q)
        for q in sh['sfx']:
            when,name=q[0],q[1];g=q[2] if len(q)>2 else 1.
            if isinstance(when,str):
                off=0.;m=re.match(r'(.+?)([+-][\d.]+)?$',when);w=m[1];off=float(m[2] or 0);cand=[a for a,b,x in sh['words'] if ''.join(c for c in x.lower() if c.isalnum() or c=="'")==w]
                if not cand:raise KeyError(f"sfx word {w!r} not in: {sh['text']}")
                when=cand[0]+off
            put(fx,sh['t0']+when,get(name),g)
    rv=np.sqrt((v[np.abs(v)>.01]**2).mean());v*=.14/rv;env_=np.convolve(np.abs(v),np.ones(2400)/2400,'same')[:n];duck=1/(1+env_*7);seed=sum(map(ord,story.id))
    if isinstance(story.music,str):m=music(story.music,n/SR,seed)[:n];m=np.pad(m,(0,n-len(m)))
    else:   # [(shot number, kind), ...] with 'none' for silence
        m=np.zeros(n,np.float32);cue=[(tl[i]['t0'] if i else 0,k) for i,k in story.music]+[(n/SR,None)]
        for (t0_,k),(t1_,_) in zip(cue,cue[1:]):
            if k=='none':continue
            z=music(k,min(t1_+.6,n/SR)-t0_,seed);f=int(.25*SR);z[:f]*=np.linspace(0,1,f);i0=int(t0_*SR);z=z[:n-i0];m[i0:i0+len(z)]+=z;y=v+fx*.17+m*.030*(.55+.75*duck);y=np.tanh(y*1.25)/1.25
    tmp=out+'.raw.wav';sf.write(tmp,y,SR);j=subprocess.run(['ffmpeg','-hide_banner','-i',tmp,'-af','loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr;import json;q=json.loads(j[j.rindex('{'):j.rindex('}')+1])
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',tmp,'-af',f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={q['input_i']}:measured_TP={q['input_tp']}:measured_LRA={q['input_lra']}:measured_thresh={q['input_thresh']}:offset={q['target_offset']}:linear=true",'-ar','48000','-ac','2',out]);os.remove(tmp)
