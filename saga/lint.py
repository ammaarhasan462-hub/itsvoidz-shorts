"""python3 kit/lint.py stories/X.py ...   catches wrong words in sfx and draw code before a long render"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import make,re,audio,traceback
for p in sys.argv[1:]:
    S=make.load(p);tl,tot=make.timeline(S,'work');R=make.Renderer(S,tl);bad=0
    for i,sh in enumerate(tl):
        for q in sh['sfx']:
            try:audio.get(q[1])
            except Exception as e:bad+=1;print(p,i,e)
            if isinstance(q[0],str):
                w=re.match(r'(.+?)([+-][\d.]+)?$',q[0])[1]
                if not any(''.join(c for c in x.lower() if c.isalnum() or c=="'")==w for _,_,x in sh['words']):bad+=1;print(p,i,'no word',w,'in',sh['text'])
        for k in(.02,.25,.5,.75,.97):
            try:R.frame(sh['t0']+sh['dur']*k)
            except Exception as e:bad+=1;print(p,i,k,repr(e)[:200]);break
    print(p,round(tot,1),'s','OK' if not bad else f'{bad} problems')
