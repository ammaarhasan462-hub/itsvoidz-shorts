import sys,os,json,time,subprocess,importlib.util,ctypes as C
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *; import props
FPS=30
class Story:
    def __init__(s,id,title,style='stick',voice=None,speed=None,music='bright',desc='',tags=()):s.id,s.title,s.style,s.music,s.desc,s.tags=id,title,style,music,desc,list(tags);s.voice=voice or('am_michael' if style=='stick' else 'am_puck');s.speed=speed or 1.17;s.shots=[]
    def shot(s,text,world,cam,draw=None,mood=None,pre=0,hold=.12,sfx=(),env=None,flash=0,lines=0,speed=None,sc=None,sr=None,drift=1.,cap=True,ease_=True,min=0,fadeout=0,voice=None,capc=None):
        s.shots.append(dict(text=text,world=world,cam=cam,draw=draw,mood=mood or world.mood,pre=pre,hold=hold,sfx=list(sfx),env=env or{},flash=flash,lines=lines,speed=speed,sc=sc,sr=sr or world.sr,drift=drift,cap=cap,ease=ease_,min=min,fadeout=fadeout,voice=voice,capc=capc))
def mkenv(mood,over,eye,tgt,fov,roll,smc,smr):
    d=dict(MOODS[mood]);d.update(over);e=Env();eye,tgt=np.array(eye,float),np.array(tgt,float);f=tgt-eye;f/=np.linalg.norm(f);r=np.cross(f,(0,1,0.));r/=np.linalg.norm(r);u=np.cross(r,f)
    if roll:c,q=math.cos(roll),math.sin(roll);r,u=r*c+u*q,u*c-r*q
    e.eye,e.r,e.u,e.f=F3(*eye),F3(*r),F3(*u),F3(*f);e.ty=math.tan(math.radians(fov)/2);e.tx=e.ty*W/H;q=np.array(d['sun'],float);q/=np.linalg.norm(q);e.sun=F3(*q)
    for a in('sunc','sky','gnd'):setattr(e,a,F3(*lin(*d[a])))
    e.fogc=F3(*lin(d['fog'][0]));e.fog0,e.fog1=d['fog'][1:];e.hor=F3(*lin(d['hor']));e.zen=F3(*lin(d['zen']));k=d['flat'];fl=np.array(lin(d['sunc'][0]))*.35+np.array(lin(d['sky'][0]))*.65;fl=fl/fl.max()*k;fl=fl*.5+k*.5;e.flat=F3(*fl);e.smc=F3(*smc);e.smr=smr;e.glow,e.expo,e.sat,e.vig,e.rim=d['glow'],d['expo'],d['sat'],d['vig'],d['rim'];e.tint=F3(*d.get('tint',(1,1,1)));return e
def cam_at(sh,t,u,i):
    c=sh['cam']
    if callable(c):k=c(t,u);k=tuple(k)+((0,) if len(k)==3 else())
    else:
        if not isinstance(c[0][0],(tuple,list)):c=(c,c)
        q=(ease(u) if sh['ease'] else u)*(len(c)-1);j=min(int(q),len(c)-2);q-=j;a,b=c[j],c[j+1];k=(tuple(lerp(x,y,q) for x,y in zip(a[0],b[0])),tuple(lerp(x,y,q) for x,y in zip(a[1],b[1])),lerp(a[2],b[2],q),lerp(a[3] if len(a)>3 else 0,b[3] if len(b)>3 else 0,q))
    e,g,f,r=k;d=math.dist(e,g)*.006*sh['drift'];return (e[0]+wob(t,i)*d,e[1]+wob(t,i+5)*d*.7,e[2]),(g[0]+wob(t*.8,i+9)*d*.6,g[1]+wob(t*.8,i+3)*d*.5,g[2]),f,r
def speedlines(k,seed):
    s_,c=surf(W//2,H//2);r=random.Random(seed);c.translate(W/4,H/4)
    for i in range(46):
        a=r.random()*TAU;r0=r.uniform(260,420);c.set_source_rgba(1,1,1,k*r.uniform(.4,.95));c.set_line_width(1);w=r.uniform(.004,.02);c.move_to(math.cos(a)*r0,math.sin(a)*r0*1.25);c.line_to(math.cos(a-w)*900,math.sin(a-w)*900);c.line_to(math.cos(a+w)*900,math.sin(a+w)*900);c.close_path();c.fill()
    a=to_rgba(s_);return np.ascontiguousarray(a.repeat(2,0).repeat(2,1))
CAPC={}
class Captions:
    SMALL=set('a an the in is it of to and or my at on as but so if was were be by for with he she they we i you his her their our do did not that this'.split())
    def __init__(s,story,tl):
        s.st=story.style;s.items=[];ev=[]
        for k,sh in enumerate(tl):
            if not sh['cap']:continue
            ws=[(sh['t0']+a,sh['t0']+b,x) for a,b,x in sh['words']]
            for a_,_,_ in ws:CAPC[round(a_,4)]=sh.get('capc')
            if s.st=='stick':
                j=0
                while j<len(ws):
                    g=[ws[j]];
                    while j+len(g)<len(ws) and len(g)<3 and len(' '.join(x[2] for x in g)+ws[j+len(g)][2])<=11 and not g[-1][2][-1] in '.,?!' :g.append(ws[j+len(g)])
                    ev.append((g[0][0],g[-1][1],' '.join(x[2] for x in g)));j+=len(g)
            else:ev+=ws
        for i,(a,b,x) in enumerate(ev):
            nx=ev[i+1][0] if i+1<len(ev) else b+.35;e=min(nx,b+.45);w=x.strip('"');low=''.join(c for c in w.lower() if c.isalnum())
            if getattr(story,'anime',False):im=text_img(w.strip(',') if w!='...' else w,88 if len(w)<11 else 76,CAPC.get(round(a,4)) or '#ffffff','lilita-one',13,'#101014',pad=18)
            elif s.st=='stick':im=text_img(w,92,'#ffffff','lilita-one',13,'#101014',pad=16)
            else:
                z=104 if low not in s.SMALL else 74
                if low not in s.SMALL and (len(low)>=7 or w[-1] in '!?'):z=118
                im=text_img(w if w[:1].isupper() and low in getattr(story,'proper',()) else w.lower(),z,'#e6ff1a','lilita-one',14,'#121212',pad=18)
            if im.width>W-90:q=(W-90)/im.width;im=im.resize((int(im.width*q),int(im.height*q)),Image.LANCZOS)
            s.items.append((a,e,im,{}))
        s.i=0
    def draw(s,buf,t):
        for a,e,im,cache in s.items:
            if a-.02<=t<e:
                p=clamp((t-a+.034)/.13);z=lerp(.74,1,back(p)) if s.st!='stick' else lerp(.88,1,eout(p));z=round(z,2)
                if z not in cache:cache[z]=np.ascontiguousarray(np.array(im if z==1 else im.resize((int(im.width*z),int(im.height*z)),Image.BILINEAR)))
                g=cache[z];y=int(H*(.695 if s.st=='stick' else .672));L.blend(buf.ctypes.data_as(C.c_void_p),g.ctypes.data_as(C.c_void_p),g.shape[1],g.shape[0],(W-g.shape[1])//2,y-g.shape[0]//2,C.c_float(1));return
def inst_arrays(lst,texs):
    A=(Inst*max(1,len(lst)))()
    for i,(me,m,tint,tex,fl) in enumerate(lst):
        b=me.bound();q=A[i];q.m[:]=m[:3].astype(np.float32).ravel().tolist();q.v=me.v.ctypes.data;q.c=me.c.ctypes.data;q.n=len(me.c);q.bx,q.by,q.bz,q.br=b;q.flags=fl
        if tint is not None:q.tint=col(tint)|0xff000000;q.flags|=4
        if tex is None:q.tex=-1
        else:q.tex=len(texs);texs.append(tex)
    return A
class Renderer:
    def __init__(s,story,tl):s.story=story;s.tl=tl;s.cap=Captions(story,tl);s.key=None;s.buf=np.zeros((H,W,3),np.uint8);s.ln={}
    def frame(s,t):
        i=max(k for k,x in enumerate(s.tl) if x['t0']<=t+1e-6);sh=s.tl[i];lt=t-sh['t0'];u=clamp(lt/sh['dur']);cam=cam_at(sh,lt,u,i);w=sh['world'];st=w.build();F=Frame(w,lt,u,sh['dur'],{},cam,sh['words'],s.story.style);F.shot=sh;F.T=t
        if sh['draw']:sh['draw'](F)
        eye,tgt,fov,roll=F.eye,F.tgt,F.fov,F.roll
        if F.shake:k=F.shake;eye=(eye[0]+math.sin(t*91)*k*.09,eye[1]+math.sin(t*77+1)*k*.09,eye[2]);tgt=(tgt[0]+math.sin(t*83+2)*k*.07,tgt[1]+math.sin(t*97)*k*.07,tgt[2]);roll+=math.sin(t*71)*k*.008
        mid=cam_at(sh,sh['dur']/2,.5,i);sc=sh['sc'] or tuple(lerp(mid[1][j],mid[0][j],.15) if j!=1 else 0 for j in range(3));ov=dict(sh['env']);ov.update(F.env);e=mkenv(sh['mood'],ov,eye,tgt,fov,roll,sc,sh['sr'])
        e.nl=min(8,len(F.lights));k=0
        for l in sorted(F.lights,key=lambda l:math.dist(l[:3],tgt))[:8]:e.L[k*8:k*8+7]=[float(v) for v in l];k+=1
        texs=[];stl=[(m,np.eye(4),None,None,0) for m in st]+[(m,mm,None,tx,1) for m,mm,tx in w.tx];SA=inst_arrays(stl,texs);DA=inst_arrays(F.inst,texs);TA=(Tex*max(1,len(texs)))()
        for j,x in enumerate(texs):TA[j].w,TA[j].h,TA[j].p=x.w,x.h,x.buf.ctypes.data
        if s.key!=(i,):L.shadow_static(C.byref(e),SA,len(stl),TA);s.key=(i,)
        P=(Spr*max(1,len(F.spr)))(*[Spr(*x) for x in F.spr]);L.render(C.byref(e),SA,len(stl),DA,len(F.inst),TA,P,len(F.spr),s.buf.ctypes.data_as(C.c_void_p));B=s.buf
        ln=max(F.over[0] if F.over else 0,sh['lines']*(1-seg(lt,.12,.5)) if sh['lines'] else 0)
        if ln>.03:
            q=(round(ln*4)/4 or .25,int(t*15)%3)
            if q not in s.ln:s.ln[q]=speedlines(*q)
            L.blend(B.ctypes.data_as(C.c_void_p),s.ln[q].ctypes.data_as(C.c_void_p),W,H,0,0,C.c_float(1))
        fl=max(F.flash,sh['flash']*(1-lt/.22) if sh['flash'] else 0)
        if fl>.01:B[:]=(B+(255-B.astype(np.uint16))*int(clamp(fl)*256)//256).astype(np.uint8)
        fd=max(F.fade,seg(lt,sh['dur']-sh['fadeout'],sh['dur']) if sh['fadeout'] else 0)
        if fd>.01:B[:]=(B.astype(np.uint16)*int((1-clamp(fd))*256)//256).astype(np.uint8)
        s.cap.draw(B,t);return B
def load(path):
    sp=importlib.util.spec_from_file_location('st_'+os.path.basename(path)[:-3],path);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m.S
def timeline(story,work):
    import audio
    t=0;tl=[]
    for i,sh in enumerate(story.shots):
        a,words=audio.say(sh['text'],sh.get('voice') or story.voice,sh['speed'] or story.speed,work) if sh['text'] else(np.zeros(0,np.float32),[]);d=max(sh['pre']+len(a)/audio.SR+sh['hold'],sh['min']);d=round(d*FPS)/FPS;q=dict(sh);q.update(t0=t,dur=d,voice=a,words=[(x+sh['pre'],y+sh['pre'],w) for x,y,w in words]);tl.append(q);t+=d
    return tl,t
def main():
    path=sys.argv[1];mode=sys.argv[2];work=os.environ.get('WORK',os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'work'));os.makedirs(work,exist_ok=True);S_=load(path);tl,tot=timeline(S_,work);R=Renderer(S_,tl)
    if mode=='info':
        print(S_.id,round(tot,2),'s',sum(len(x['words']) for x in tl),'words');[print(f"{x['t0']:6.2f} {x['dur']:5.2f} {x['text'][:90]}") for x in tl];return
    if mode=='sheet':
        # one or more frames per shot -> contact sheet
        n=int(sys.argv[3]) if len(sys.argv)>3 else 1;sel=[int(k) for k in sys.argv[4].split(',')] if len(sys.argv)>4 else range(len(tl));T_=[(i,tl[i]['t0']+tl[i]['dur']*(j+.55)/n if n>1 else tl[i]['t0']+tl[i]['dur']*.6) for i in sel for j in range(n)];th=[];w0=300 if len(T_)>8 else 430
        for i,t in T_:im=Image.fromarray(R.frame(t).copy()).resize((w0,w0*16//9),Image.LANCZOS);ImageDraw.Draw(im).text((6,4),f'{i} {t:.1f}s',fill='#ff0',font=pf('fredoka',18),stroke_width=2,stroke_fill='#000');th.append(im)
        cols=min(len(th),6 if len(T_)>8 else 4);rows=(len(th)+cols-1)//cols;o=Image.new('RGB',(cols*(w0+4),rows*(w0*16//9+4)))
        for k,im in enumerate(th):o.paste(im,((k%cols)*(w0+4),(k//cols)*(w0*16//9+4)))
        o.save(f'{work}/{S_.id}_sheet.jpg',quality=88);print(f'{work}/{S_.id}_sheet.jpg');return
    if mode=='patch':
        # patch out.mp4 3,7 : redraw only those shots inside a finished video, keep the rest and the sound
        out=sys.argv[3];sel={int(k) for k in sys.argv[4].split(',')};n=int(round(tot*FPS));tmp=out[:-4]+'.part.mp4';t0=time.time()
        rd=subprocess.Popen(['ffmpeg','-v','error','-i',out,'-f','rawvideo','-vf','scale=in_color_matrix=bt709','-pix_fmt','rgb24','-threads','1','-'],stdout=subprocess.PIPE,bufsize=W*H*3)
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',out,'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','copy','-movflags','+faststart',tmp],stdin=subprocess.PIPE)
        for i in range(n):
            t=i/FPS+1e-4;old=rd.stdout.read(W*H*3);k=max(j for j,x in enumerate(tl) if x['t0']<=t)
            if len(old)<W*H*3 and k not in sel:break
            p.stdin.write(R.frame(t).tobytes() if k in sel else old)
        p.stdin.close();rd.kill();assert p.wait()==0;os.replace(tmp,out);print(S_.id,f'patched shots {sorted(sel)} in {time.time()-t0:.0f}s');return
    import audio
    out=sys.argv[3] if len(sys.argv)>3 else f'{work}/{S_.id}.mp4';wav=f'{work}/{S_.id}.wav';audio.mix(S_,tl,tot,wav);n=int(round(tot*FPS));tmp=out[:-4]+'.part.mp4'
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',tmp],stdin=subprocess.PIPE);t0=time.time()
    for i in range(n):p.stdin.write(R.frame(i/FPS+1e-4).tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(tmp,out);json.dump(dict(id=S_.id,title=S_.title,desc=S_.desc,tags=S_.tags,seconds=round(tot,2)),open(out[:-4]+'.json','w'));print(S_.id,f'{tot:.1f}s video, {n} frames in {time.time()-t0:.0f}s')
if __name__=='__main__':main()
