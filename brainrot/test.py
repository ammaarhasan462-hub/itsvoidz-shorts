import sys,os;H_=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H_,H_+'/../kit']
import make;from make import *;from cast import *
S0=make.Story('t','t','block');W1=inside('office','#cfe0ee','#8a8f9f',sr=5)
def a(F):cat(F,-.62,0,0,tie=True,mouth=0);cat(F,.62,0,0,pal='grey',mouth=1,eyes='wide',arm=1.6)
def b(F):flamingo(F,-.75,0,0,ry=.7,snap=1);walrus(F,.65,0,0,ry=-.2,pr=.6)
def c(F):cat(F,0,0,0,tie=True,mouth=.8,eyes='slit',laser=True)
for d,cm in((a,((0,1.0,5.2),(0,.75,0),40)),(b,((0,1.4,6.6),(0,1.1,0),40)),(c,((0,1.1,2.6),(0,1.0,0),40))):S0.shot('',W1,cm,d,min=1)
tl=[]
for i,s in enumerate(S0.shots):q=dict(s);q.update(t0=i,dur=1,voice=np.zeros(0),words=[]);tl.append(q)
R=Renderer(S0,tl);o=Image.new('RGB',(1500,890))
import time
for i in range(3):t=time.time();f=R.frame(i+.5);print(time.time()-t);o.paste(Image.fromarray(f).resize((500,889)),(i*500,0))
o.save(sys.argv[1])
