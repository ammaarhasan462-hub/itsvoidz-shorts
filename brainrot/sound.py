"""singing voices (free TTS + autotune) and meme sound effects, all synthesised here"""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','kit'))
import numpy as np,math,pyworld as pw,audio
from audio import SR,noise,bp,env,sweep,tone,nrm,tt,sfx as base_sfx
WORK=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','work');BPM=140;B=60/BPM
hz=lambda n:440*2**((n-69)/12)
def speak(text,voice='bf_emma',speed=1.15,pitch=1.,form=1.):
    a,w=audio.say(text,voice,speed,WORK)
    if pitch!=1 or form!=1:
        f,sp,ap,_=ana(a);a=syn(f*pitch,warp(sp,form),ap)
    return a/(np.abs(a).max()+1e-6)*.9,w
def ana(a):x=np.ascontiguousarray(a,np.float64);f,t=pw.harvest(x,SR,f0_floor=60,f0_ceil=600);return f,pw.cheaptrick(x,f,t,SR),pw.d4c(x,f,t,SR),t
def warp(sp,k):
    if k==1:return sp
    n=sp.shape[1];i=np.clip(np.arange(n)/k,0,n-1);j=i.astype(int);r=i-j;return np.ascontiguousarray(sp[:,j]*(1-r)+sp[:,np.minimum(j+1,n-1)]*r)
def syn(f,sp,ap):return pw.synthesize(np.ascontiguousarray(f),np.ascontiguousarray(sp),np.ascontiguousarray(ap),SR).astype(np.float32)
def note(word,midi,dur,voice,form=1.,vib=.25,slide=0):
    """one sung word at a pitch, stretched to dur seconds"""
    a,_=audio.say(word,voice,1.,WORK);f,sp,ap,_=ana(a);n=len(f);v=np.flatnonzero(f>0);e0,e1=(v[0],v[-1]) if len(v) else(0,n-1)
    m=int(dur/.005);on=min(e0,int(m*.25));off=min(n-1-e1,int(m*.18));mid=max(2,m-on-off)
    idx=np.concatenate([np.linspace(0,e0,on,endpoint=False),np.linspace(e0,e1,mid),np.linspace(e1,n-1,off)]) if on+off else np.linspace(e0,e1,mid);j=np.clip(np.round(idx).astype(int),0,n-1)
    t=np.arange(len(j))*.005;p=midi+vib*np.sin(2*math.pi*5.8*t)*np.clip((t-.12)/.15,0,1)+slide*np.clip(1-t/.09,0,1);ff=np.where(f[j]>0,hz(p),0);ff[on:on+mid]=hz(p[on:on+mid])
    y=syn(ff,warp(sp[j],form),ap[j]);k=int(.006*SR);y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);return y/(np.sqrt((y**2).mean())+1e-6)*.2
def sing(line,voice='am_puck',form=1.,octave=0,layers=((0,1.,1.),),vib=.25,slide=-3):
    """line=[(word,midi,beats[,caption])...]  -> audio, words"""
    tot=sum(x[2] for x in line)*B;out=np.zeros(int((tot+.3)*SR),np.float32);words=[];t=0
    for x in line:
        w,m,b=x[:3];d=b*B
        if m is not None:
            for dm,fm,g in layers:y=note(w,m+octave+dm,d*.96,voice,form*fm,vib,slide);i=int((t+(.012 if dm else 0))*SR);out[i:i+len(y)]+=y[:len(out)-i]*g
            words.append((t,t+d*.95,x[3] if len(x)>3 else w))
        t+=d
    return out,words
def verb(x,d=1.4,g=.35):
    n=int(d*SR);ir=noise(d)*np.exp(-tt(d)/d*6);L=len(x)+n;y=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L);y=y/(np.abs(y).max()+1e-9)*np.abs(x).max();o=np.zeros(L,np.float32);o[:len(x)]=x;return o+y*g
_C={}
def fx(n):
    if n not in _C:_C[n]=_fx(n)
    return _C[n]
def _fx(n):
    if n=='megaboom':d=1.1;x=np.tanh(3*(sweep(95,38,d,.4)*env(d,.002,1.9)+bp(noise(d),40,400)*env(d,.002,7)));return nrm(verb(x,1.6,.5),1.)
    if n=='airhorn':
        o=np.zeros(int(1.05*SR))
        for t0,d in((0,.11),(.15,.11),(.30,.11),(.45,.55)):
            t=tt(d);y=sum(np.sign(np.sin(2*math.pi*f*t*(1-.02*np.exp(-t*30))))*.5+np.sin(4*math.pi*f*t) for f in(466,587,699));y*=np.minimum(1,np.minimum(t/.008,(d-t)/.03));i=int(t0*SR);o[i:i+len(y)]+=y
        return nrm(bp(o,350,4500),.7)
    if n=='scratch':d=.5;t=tt(d);f=900+800*np.sin(2*math.pi*(3+4*t)*t);return nrm(bp(noise(d),500,3500)*(.4+.6*np.abs(np.sin(2*math.pi*7*t)))*np.sin(math.pi*t/d)**.5+.5*np.sin(2*math.pi*np.cumsum(f)/SR)*np.sin(math.pi*t/d),.75)
    if n=='bonk':d=.35;return nrm(sum(tone(f,d,((1,1),))*env(d,.001,p)*g for f,p,g in((410,4,1),(870,6,.6),(1530,9,.35)))+bp(noise(d),300,2500)*env(d,.001,12),.85)
    if n=='squeak':d=.2;t=tt(d);return nrm(np.sin(2*math.pi*np.cumsum(900+900*np.sin(math.pi*t/d))/SR)*np.sin(math.pi*t/d)+.3*np.sin(4*math.pi*np.cumsum(900+900*np.sin(math.pi*t/d))/SR)*np.sin(math.pi*t/d),.5)
    if n=='meow':
        d=.62;t=tt(d);u=t/d;f=520+330*np.sin(math.pi*u**.7)-120*u;p=2*math.pi*np.cumsum(f)/SR;o=np.zeros(len(t));fm=700+1500*np.sin(math.pi*u)**1.2
        for k in range(1,14):o+=np.sin(p*k)*(np.exp(-((f*k-fm)/500)**2)+.35*np.exp(-((f*k-3100)/700)**2)+.05)
        return nrm(o*np.minimum(1,np.minimum(t/.06,(d-t)/.16)),.7)
    if n=='raspberry':
        d=.75;t=tt(d);f=95+45*np.sin(9*t)-40*t+12*np.sin(61*t);p=np.cumsum(f)/SR;return nrm(bp((p%1<.35)*1.-.35+.25*noise(d)*(p%1<.35),70,1300)*np.minimum(1,np.minimum(t/.02,(d-t)/.1)),.8)
    if n=='trombone':
        o=[]
        for m,d in((58,.3),(57,.3),(56,.3),(55,.95)):
            t=tt(d);f=hz(m)*(1+.018*np.sin(2*math.pi*6*t)*(d>.5))*(1-.03*(t/d)*(d>.5));p=2*math.pi*np.cumsum(f)/SR;o.append(sum(np.sin(p*k)/k**.8 for k in range(1,9))*np.minimum(1,np.minimum(t/.03,(d-t)/.06))*(.65+.35*np.sin(2*math.pi*5*t)))
        return nrm(bp(np.concatenate(o),150,1800),.65)
    if n=='crickets':d=1.3;t=tt(d);return nrm(np.sin(2*math.pi*4300*t)*(np.sin(2*math.pi*31*t)>0)*((t%.42)<.2),.22)
    if n=='kachunk':x=np.concatenate([fx('bonk')[:int(.07*SR)]*.6,bp(noise(.09),1500,8000)*env(.09,.001,3)*2]);return nrm(x,.8)
    if n=='brrrt':d=.55;t=tt(d);return nrm(bp(noise(d),600,6000)*(np.sin(2*math.pi*34*t)>0)+.6*np.sign(np.sin(2*math.pi*170*t))*(np.sin(2*math.pi*34*t)>0),.6)
    if n=='hum':d=1.6;t=tt(d);return nrm(tone(100,d,((1,1),(2,.6),(3,.3)))+.2*bp(noise(d),200,900),.35)
    if n=='explode':d=1.3;return nrm(np.tanh(4*(bp(noise(d),25,900)*env(d,.002,2.6)*2+sweep(130,28,d,.4)*env(d,.002,2))),1.)
    if n=='sus':d=1.;return nrm(sum(np.pad(tone(hz(m),.28,((1,1),(2,.5),(3,.35),(4,.2)))*env(.28,.004,2),(int(o*SR),int((d-.28-o)*SR)))[:int(d*SR)-2] for m,o in((48,0),(51,.14),(53,.28),(54,.42),(53,.56),(51,.70))),.6)
    if n=='glitch':d=.24;t=tt(d);return nrm(np.sign(np.sin(2*math.pi*(300+1400*((t*37).astype(int)*7919%11)/11)*t)),.35)
    return base_sfx(n)
def beat(bars,drop=True):
    """distorted cowbell-and-bass loop, original pattern"""
    n=int(bars*4*B*SR);x=np.zeros(n+SR*2,np.float32)
    def put(b,s,g):i=int(b*B*SR);x[i:i+len(s)]+=(s*g).astype(np.float32)
    kick=np.tanh(3*sweep(170,42,.26,.5)*env(.26,.001,1.7));sn=nrm(bp(noise(.2),500,6000)*env(.2,.001,2.6),.8);hat=nrm(bp(noise(.05),6000,11000)*env(.05,.001,2),.4)
    def bell(m,d=.22):f=hz(m);t=tt(d);return nrm(bp(np.sign(np.sin(2*math.pi*f*t))+np.sign(np.sin(2*math.pi*f*1.482*t)),500,5000)*env(d,.001,2.4),.5)
    def bass(m,d):t=tt(d);return np.tanh(2.6*(np.sin(2*math.pi*hz(m)*t)+.3*np.sin(4*math.pi*hz(m)*t)))*np.minimum(1,np.minimum(t/.004,(d-t)/.03))*.6
    riff=[69,None,69,72,None,69,67,64, 65,None,65,69,None,67,64,62]
    for b in range(bars):
        for q in range(4):put(b*4+q,kick,.95);put(b*4+q+.5,hat,.5);put(b*4+q+.5,bass((33,33,29,31)[b%4],B*.45),.8)
        for q in(1,3):put(b*4+q,sn,.6)
        for k in range(8):
            m=riff[(b%2)*8+k]
            if m:put(b*4+k*.5,bell(m),.55)
    return np.tanh(x[:n]*1.1)
