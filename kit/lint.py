# check every sfx word and sound name for the given stories
import sys,re;sys.path.insert(0,'kit');import make,audio
for i in sys.argv[1:]:
    S=make.load(f'stories/{i}.py');tl,t=make.timeline(S,'work');bad=0
    for k,sh in enumerate(tl):
        for q in sh['sfx']:
            try:
                audio.get(q[1])
                if isinstance(q[0],str):
                    m=re.match(r'(.+?)([+-][\d.]+)?$',q[0]);assert [1 for a,b,x in sh['words'] if ''.join(c for c in x.lower() if c.isalnum() or c=="'")==m[1]],q
            except Exception as e:bad+=1;print(i,k,repr(e))
    print(i,round(t,1),'bad' if bad else 'ok')
