#!/usr/bin/env python3
"""The queue of videos waiting to go on YouTube. queue.json lives on main; the video files live on the "videos" branch.
python3 q.py status                 how many are waiting, and which
python3 q.py add ID [ID...]         queue finished videos from out/ (needs out/ID.mp4 and out/ID.json) and push; add --first 2026-12-29 to put them ahead of everything, not to go out before that day
python3 q.py js N                   the script that loads the first N waiting videos into YouTube Studio's upload box
python3 q.py mark ID STATE [WHEN] [YOUTUBE_ID]   STATE = scheduled, posted or skipped; pushes
"""
import json,os,sys,subprocess as sp,tempfile,shutil,datetime,time,re
os.chdir(os.path.dirname(os.path.abspath(__file__)));Q='queue.json'
load=lambda:json.load(open(Q)) if os.path.exists(Q) else []
def save(q):json.dump(q,open(Q,'w'),indent=1,ensure_ascii=False)
def git(*a,cwd='.',ok=False):
    r=sp.run(['git',*a],cwd=cwd,capture_output=True,text=True)
    if r.returncode and not ok:sys.exit(f"git {' '.join(a)} failed:\n{r.stderr[-800:]}")
    return r
origin=lambda:git('remote','get-url','origin').stdout.strip()
def base():return 'https://raw.githubusercontent.com/'+re.sub(r'^.*github\.com[:/]','',origin()).removesuffix('.git')+'/videos/'
def push_main(msg):
    """push to main. if another chat pushed meanwhile, merge the two queues entry by entry so neither side loses anything"""
    git('add','-A')
    if git('diff','--cached','--quiet',ok=True).returncode:git('commit','-qm',msg)
    for i in range(4):
        if not git('push','-q','origin','HEAD:main',ok=True).returncode:return
        time.sleep(3);git('fetch','-q','origin','main');old=git('merge-base','HEAD','FETCH_HEAD').stdout.strip();get=lambda r:json.loads(git('show',f'{r}:{Q}').stdout)
        was={x['id']:x for x in get(old)};mine=load();theirs=get('FETCH_HEAD');me={x['id']:x for x in mine};ids={x['id'] for x in theirs}
        out=[me[x['id']] if x['id'] in me and me[x['id']]!=was.get(x['id']) else x for x in theirs]+[x for x in mine if x['id'] not in ids]
        git('rebase','-X','theirs','FETCH_HEAD',ok=True)
        if os.path.exists(git('rev-parse','--git-path','rebase-merge').stdout.strip()):git('rebase','--abort',ok=True);sys.exit('could not merge with main, nothing was lost: sort it out by hand')
        save(out);git('add',Q)
        if git('diff','--cached','--quiet',ok=True).returncode:git('commit','-qm',msg+' (merged queue)')
    sys.exit('could not push main')
def waiting(q):return sorted((x for x in q if x['state']=='waiting'),key=lambda x:(bool(x.get('first')),x['added']),reverse=True)  # videos marked first, then newest day first
def add(ids):
    fd=None
    if '--first' in ids:k=ids.index('--first');fd=ids[k+1];ids=ids[:k]+ids[k+2:]
    q=load();have={x['id'] for x in q};new=[]
    for i in ids:
        if i in have:sys.exit(f'{i} is already in the queue')
        m=json.load(open(f'out/{i}.json'));assert m['seconds']<175 and len(m['title'])<=100
        new.append(dict(id=i,title=m['title'],desc=m['desc'],tags=m['tags'],seconds=m['seconds'],file=f'{i}.mp4',added=str(datetime.date.today()),state='waiting',**({'first':fd} if fd else {})))
    w=tempfile.mkdtemp();old=w+'/old';n=w+'/new';keep=waiting(q)
    if keep:git('clone','-q','--depth','1','--branch','videos',origin(),old)
    git('init','-q',n);git('checkout','-q','--orphan','videos',cwd=n);git('remote','add','origin',origin(),cwd=n)
    for k in('user.name','user.email'):git('config',k,git('config',k).stdout.strip() or 'ItsVoidz Shorts',cwd=n)
    first=True
    for x in keep+new:
        src=f"{old}/{x['file']}" if x in keep else f"out/{x['id']}.mp4";shutil.copy(src,n);git('add',x['file'],cwd=n);git('commit','-qm','Add '+x['id'],cwd=n)
        for t in range(3):
            r=git('push','-q',*(['-f'] if first else []),'origin','HEAD:refs/heads/videos',cwd=n,ok=True)
            if not r.returncode:break
            time.sleep(6)
        else:sys.exit('push failed: '+r.stderr[-500:])
        first=False
    shutil.rmtree(w);save(q+new);push_main('Queue '+', '.join(ids));print(len(keep)+len(new),'waiting')
    for x in keep+new:print(sp.run(['curl','-sIL','-o','/dev/null','-w','%{http_code}',base()+x['file']],capture_output=True,text=True).stdout,base()+x['file'])
def js(n):
    v=[[base()+x['file'],re.sub(r'[\\/:*"<>|]',' ',x['title'])] for x in waiting(load())[:n]]
    print("window.__f="+json.dumps(v,ensure_ascii=False)+";window.__s={done:0,err:null,files:[]};(async()=>{try{for(const [u,t] of window.__f){const r=await fetch(u);if(!r.ok)throw new Error(u+' '+r.status);const b=await r.blob();window.__s.files.push(new File([b],t+'.mp4',{type:'video/mp4'}));window.__s.done++}}catch(e){window.__s.err=String(e)}})();await new Promise(r=>setTimeout(r,20000));({done:window.__s.done,err:window.__s.err})")
    print("\n// when done = "+str(len(v))+":\nconst dt=new DataTransfer();window.__s.files.forEach(f=>dt.items.add(f));const i=document.querySelector('input[type=file][name=Filedata]');i.files=dt.files;i.dispatchEvent(new Event('change',{bubbles:true}));i.files.length")
def mark(i,state,when='',yt=''):
    q=load();x=next(x for x in q if x['id']==i);x['state']=state
    if when:x['when']=when
    if yt:x['youtube']=yt
    save(q);push_main(f'{i}: {state} {when}')
if __name__=='__main__':
    a=sys.argv[1:] or ['status']
    if a[0]=='add':add(a[1:])
    elif a[0]=='js':js(int(a[1]))
    elif a[0]=='mark':mark(*a[1:])
    else:
        q=load();w=waiting(q);print(len(w),'waiting');[print(' ',(f"FIRST, not before {x['first']}" if x.get('first') else x['added']),x['id'],'|',x['title'],'|',x['desc'],'|',' '.join('#'+t.replace(' ','') for t in x['tags'][:2])) for x in w];print('last posted:',[ (x['id'],x.get('when')) for x in q if x['state']!='waiting'][-3:])
