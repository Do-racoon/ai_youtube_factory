import cv2,numpy as np,subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
from shots import S
cv2.setNumThreads(1)
W,H,F=720,1280,30;K='/home/claude/ai_youtube_factory/assets/keyframes/ep01_'
def load(n):return cv2.cvtColor(cv2.imread(K+n+'.png'),cv2.COLOR_BGR2RGB)
rng=np.random.default_rng(3)
def snow(n,r,b):
    m=np.zeros((H,W),np.uint8)
    for x,y,a in zip(rng.integers(12,W-12,n),rng.integers(12,H-12,n),rng.integers(110,235,n)):cv2.circle(m,(int(x),int(y)),r,int(a),-1,cv2.LINE_AA)
    return cv2.GaussianBlur(m,(0,0),b)
SN=[(snow(150,1,.8),60,9),(snow(60,3,1.6),120,-18),(snow(14,7,4),230,30)]
yy,xx=np.mgrid[0:H//4,0:W//4].astype(np.float32)
vig=cv2.resize((255*np.clip(1.12-.55*(((xx/(W/4)-.5)*1.25)**2+((yy/(H/4)-.5)*1.15)**2)*1.6,.45,1)).astype(np.uint8),(W,H));vig=cv2.merge([vig]*3)
ease=lambda t:t*t*(3-2*t)
def cam(im,c,rot=0,dx=0,dy=0,inter=cv2.INTER_LINEAR):
    h,w=im.shape[:2];s=max(W/w,H/h)*c[2];hw,hh=W/2/s,H/2/s
    cx=min(max(c[0]*w,hw),w-hw);cy=min(max(c[1]*h,hh),h-hh)
    M=cv2.getRotationMatrix2D((cx,cy),rot,s);M[0,2]+=W/2-cx+dx;M[1,2]+=H/2-cy+dy
    return cv2.warpAffine(im,M,(W,H),flags=inter,borderMode=cv2.BORDER_REFLECT),(M)
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc';FS='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
def text(t,k='s'):
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
    if t=='title':
        for s,y,z in(('신세카이',960,30),('식지 않는 온기',1010,58)):
            f=ImageFont.truetype(FS,z,index=1);d.text((W/2,y),s,font=f,fill=(255,240,214,255),anchor='mt',stroke_width=2,stroke_fill=(8,12,34,190))
    else:
        col={'s':(255,255,255),'vo':(196,214,255),'song':(255,226,168),'e':(255,255,255),'x':(214,214,222)}[k]
        f=ImageFont.truetype(FS if k in('vo','song') else FB,37,index=1);L=t.split('\n');y=1050-26*(len(L)-1)
        for s in L:
            q=f;z=37
            while d.textlength(s,font=q)>W-70:z-=1;q=ImageFont.truetype(FS if k in('vo','song') else FB,z,index=1)
            d.text((W/2,y),s,font=q,fill=col+(255,),anchor='mt',stroke_width=4,stroke_fill=(8,10,26,235));y+=52
    a=np.array(im);ys=np.where(a[...,3].any(1))[0];y0,y1=ys[0],ys[-1]+1
    return y0,y1,a[y0:y1,:,:3],a[y0:y1,:,3]
def put(fr,T,op):
    y0,y1,c,a=T;m=cv2.merge([cv2.convertScaleAbs(a,alpha=op)]*3);r=fr[y0:y1]
    fr[y0:y1]=cv2.add(cv2.multiply(r,255-m,scale=1/255),cv2.multiply(c,m,scale=1/255))
IM={}
def draw(sh,i,n,t0):
    name,dur,a,b,o=sh;t=i/F;p=min(1,i/max(1,n-1));e=p**2.4 if o.get('accel') else (1-(1-p)**3 if (o.get('out') or o.get('whip')) else ease(p)*.6+p*.4)
    c=[a[j]+(b[j]-a[j])*e for j in range(3)];rot=dx=dy=0
    if o.get('jerk'):
        for at,r in((.35,5),(.75,-6),(1.15,3),(1.75,-4)):
            if t>=at:rot=r*min(1,(t-at)/.08)
        if 1.35<t<1.7:dy=26*np.sin((t-1.35)/.35*np.pi*2)**2
        c[2]+=.12
    if o.get('taps'):
        for at in(.15,.5,.85):
            if at<=t<at+.2:dx=7*np.sin((t-at)*60)*(1-(t-at)/.2)
    if o.get('punch') and t<.35:c[2]+=.10*(1-t/.35)
    if o.get('shake'):dx+=2.4*np.sin(t*15);dy+=1.8*np.sin(t*19+1)
    if o.get('whip') and t<.28:dx=-(1-t/.28)**2*420
    im=IM.setdefault(name,load(name)) if name not in IM else IM[name]
    fr,M=cam(im,c,rot,dx,dy)
    if 'ice' in o or 'ice0' in o:
        if 'ice' in o:
            g=IM.setdefault(o['ice'],None)
            if g is None:g=IM[o['ice']]=load(o['ice'])
            f2,_=cam(g,c)
            org=M@np.array([.40*im.shape[1],.648*im.shape[0],1]);R=max(0,(t-.35)/1.9)*1000*(1 if t<9 else 1)
            ox,oy=org/4;ang=np.arctan2(yy-oy,xx-ox);d=np.hypot(xx-ox,yy-oy)*4
            jag=26*np.sin(ang*13+1)+17*np.sin(ang*29)+9*np.sin(ang*61+2)
            m=np.clip((R*.55-d-jag)/14,0,1);m8=cv2.resize((m*255).astype(np.uint8),(W,H));m3=cv2.merge([m8]*3)
            fr=cv2.add(cv2.multiply(fr,255-m3,scale=1/255),cv2.multiply(f2,m3,scale=1/255))
            if R*.55<900:
                ed=cv2.resize((np.clip(1-np.abs(R*.55-d-jag)/16,0,1)*np.clip((230-d)/90,0,1)*95*(t>.35)).astype(np.uint8),(W,H));fr=cv2.add(fr,cv2.merge([cv2.convertScaleAbs(ed,alpha=.7),cv2.convertScaleAbs(ed,alpha=.9),ed]))
    if o.get('zb'):
        q=e if o.get('accel') else .7
        s=1+.05*q
        for _ in range(2):
            Mz=cv2.getRotationMatrix2D((W/2,H*.45),0,s);fr=cv2.addWeighted(fr,.5,cv2.warpAffine(fr,Mz,(W,H),borderMode=cv2.BORDER_REFLECT),.5,0);s=1+(s-1)/2
    if o.get('whip') and t<.28:fr=cv2.blur(fr,(max(1,int(130*(1-t/.28))),1))
    if 'glow' in o:
        q=M@np.array([o['glow'][0]*im.shape[1],o['glow'][1]*im.shape[0],1])/4
        g=np.exp(-((xx-q[0])**2+(yy-q[1])**2)/(2*(34*c[2])**2))*(46+20*np.sin(t*3.1)+8*np.sin(t*7.3));g=cv2.resize(np.clip(g,0,255).astype(np.uint8),(W,H))
        fr=cv2.add(fr,cv2.merge([g,cv2.convertScaleAbs(g,alpha=.62),cv2.convertScaleAbs(g,alpha=.18)]))
    k=o.get('snow',0)
    T=t0+t
    if k:
        for m,v,u in SN:
            v2=v*(2.2 if o.get('zb') else 1);s=cv2.warpAffine(m,np.float32([[1,0,(u*T+14*np.sin(T*.8+v))%W],[0,1,(v2*T)%H]]),(W,H),borderMode=cv2.BORDER_WRAP)
            fr=cv2.add(fr,cv2.merge([cv2.convertScaleAbs(s,alpha=min(1,k*.75))]*3))
    fr=cv2.multiply(fr,vig,scale=1/255)
    return fr
TX={}
def scene(k,times=None):
    sh=S[k];t0=OFF[k];tmp=f'{k}.tmp.mp4'
    if times is None:p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-an','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-video_track_timescale','30000',tmp],stdin=subprocess.PIPE)
    n0=0;out=[]
    for j,s in enumerate(sh):
        n=round(s[1]*F);o=s[4];xf=round(o.get('xf',0)*F)
        for i in range(n):
            if times is not None and not any(abs((n0+i)/F-t)<.5/F for t in times):continue
            fr=draw(s,i,n,t0+n0/F)
            if i<xf and j:
                q=sh[j-1];m=round(q[1]*F);old=draw((q[0],q[1],q[2],q[3],{**q[4]}),m-1,m,t0+n0/F+i/F-(m-1)/F);w=ease((i+1)/(xf+1));fr=cv2.addWeighted(old,1-w,fr,w,0)
            t=i/F
            for u in o.get('sub',[]):
                if u[0]<=t<u[0]+u[1]:
                    op=min(1,(t-u[0])/.18,(u[0]+u[1]-t)/.18) if u[2]!='title' else min(1,(t-u[0])/.7,(u[0]+u[1]-t)/.7)
                    key=u[2:];TX.setdefault(key,None)
                    if TX[key] is None:TX[key]=text(*key)
                    fr=fr.copy();put(fr,TX[key],max(0,op))
            g=1
            if t<o.get('fade_in',0):g=t/o['fade_in']
            r=(n-1-i)/F
            if r<o.get('fade_out',0):g=min(g,r/o['fade_out'])
            if g<1:fr=cv2.convertScaleAbs(fr,alpha=g)
            if times is None:p.stdin.write(fr.tobytes())
            else:out.append(fr)
        n0+=n
    if times is None:
        p.stdin.close();assert p.wait()==0;os.rename(tmp,f'{k}.mp4')
    return out
OFF={};_=0
for k in S:OFF[k]=_;_+=sum(round(s[1]*F) for s in S[k])/F
TOTAL=_
if __name__=='__main__':
    if sys.argv[1]=='test':
        import time;t=time.time();fs=[]
        for a in sys.argv[2:]:
            k,x=a.split(':');fs+=scene(k,[float(x)])
        r=(len(fs)+5)//6;M=np.zeros((r*480,6*270,3),np.uint8)
        for i,f in enumerate(fs):M[i//6*480:i//6*480+480,i%6*270:i%6*270+270]=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA)
        cv2.imwrite('/tmp/t.jpg',M[...,::-1]);print(TOTAL,OFF,len(fs),time.time()-t)
    else:scene(sys.argv[1])
