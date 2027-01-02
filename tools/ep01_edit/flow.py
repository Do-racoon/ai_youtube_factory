import subprocess,cv2,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
run=lambda *a:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
OUT='/mnt/user-data/outputs/ep01_opening_flow/';os.makedirs(OUT,exist_ok=True)
# (clip, output name, in, out, [(source second, speed)...]); every join is the same picture
# so the whole opening reads as one camera move; slow tails are sped up to keep it moving
C=[('N2','01_stairs',0,4.96,[(0,1.1),(3,1.15),(4,1.9),(5,2.0)]),
   ('O2','02_lookup',.708,2.875,[(.7,1),(2.2,1),(2.9,1.3)]),
   ('N1','03_castle_ride',.042,5.0,[(0,1.1),(3.4,1.05),(4,1.25),(5,1.35)]),
   ('U1','04_wall_flight',.042,5.0,[(0,1.2),(3,1.1),(4,1.5),(5,1.9)]),
   ('O4','05_landing',.042,4.33,[(0,1.4),(.6,1.1),(2.4,1),(3,1.7),(4.33,1.9)]),
   ('N3','06_to_window',.042,4.96,[(0,1.15),(2,1),(5,1)]),
   ('U4','07_open_window',.125,5.0,[(0,1),(5,1)])]
def warp(a,b,S):                       # output time -> source time
    x=[a]
    while x[-1]<b-.02:x.append(x[-1]+np.interp(x[-1],*zip(*S))/24)
    return np.array(x[:-1] if x[-1]>b+.02 else x)
T=[];MAP=[];t=0
for c,o,a,b,S in C:
    x=warp(a,b,S);n=len(x)
    if all(s==1 for _,s in S):src=f'src/{c}.mp4';K=24
    else:
        src=f'op/{c}_72.mp4';K=72
        if not os.path.exists(src):run('-i',f'src/{c}.mp4','-vf','minterpolate=fps=72:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:scd=none,format=yuv420p','-an','-c:v','libx264','-crf','14','-preset','veryfast',src)
    v=cv2.VideoCapture(src);want=np.round(x*K).astype(int)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','24','-i','-','-vf','format=yuv420p'+(',fade=t=in:d=0.5' if not T else ''),'-c:v','libx264','-crf','17','-preset','veryfast',OUT+o+'.mp4'],stdin=subprocess.PIPE)
    i=-1;f=None
    for w in want:
        while i<w:
            k,g=v.read()
            if not k:break
            f=g;i+=1
        h=cv2.resize(f,(1083,1921));p.stdin.write(h[:1920,1:1081].tobytes())
    p.stdin.close();assert p.wait()==0
    T.append(t);MAP.append(x);t+=n/24
E_=lambda i,s:T[i]+float(np.searchsorted(MAP[i],s))/24      # when source second s of clip i is on screen
open('op/l.txt','w').write(''.join(f"file '{OUT}{c[1]}.mp4'\n" for c in C))
run('-f','concat','-safe','0','-i','op/l.txt','-c','copy','op/v.mp4')
print([(c[1],round(x,2)) for c,x in zip(C,T)],round(t,2))
# ---- sound, all synthesised here
R=48000;N=int((t+.5)*R);rng=np.random.default_rng(4);X=lambda d:np.arange(int(d*R))/R
mus=np.zeros(N);fx=np.zeros(N)
def add(b,y,at,g=1):
    i=int(at*R)
    if i<0 or i>=N:return
    y=y[:N-i];b[i:i+len(y)]+=g*y
hz=lambda m:440*2**((m-69)/12)
def strings(m,d):
    x=X(d+.35);y=sum(np.sin(2*np.pi*hz(m)*k*(1+c)*x+k)/k**1.7 for k in range(1,7) for c in(-.0016,.0,.0019));return y/6*np.minimum(1,x/.12)*np.minimum(1,(d+.35-x)/.35)
def bell(m,d=1.6):
    x=X(d);return sum(a*np.sin(2*np.pi*hz(m)*k*x)*np.exp(-x*q) for k,a,q in((1,1,3),(2.0,.35,5),(3.01,.18,8),(5.4,.06,14)))*np.minimum(1,x/.004)
def pizz(m):
    x=X(.5);return sum(np.sin(2*np.pi*hz(m)*k*x)*np.exp(-x*(7+3*k))/k for k in range(1,6))*np.minimum(1,x/.004)
b=60/150;bar=3*b
H=[(45,57,60,64),(38,57,62,65),(43,55,59,65),(48,55,60,64),(41,57,60,65),(38,57,62,65),(40,56,59,64),(45,57,60,64)]
M=[[(0,76,2),(2,77,1)],[(0,74,2),(2,69,1)],[(0,74,1),(1,77,1),(2,76,1)],[(0,72,3)],[(0,72,1),(1,76,1),(2,81,1)],[(0,77,2),(2,74,1)],[(0,76,1),(1,75,1),(2,76,1)],[(0,69,3)]]
k=0
while k*bar<t:
    h=H[k%8];s=k*bar;add(mus,pizz(h[0]),s,.5)
    for q in(1,2):
        for n in h[1:]:add(mus,pizz(n),s+q*b,.16)
    for n in h[1:]:add(mus,strings(n,bar),s,.07)
    for p,n,d in M[k%8]:add(mus,strings(n,d*b),s+p*b,.22);add(mus,bell(n+12),s+p*b,.10)
    k+=1
ir=rng.standard_normal(int(1.8*R))*np.exp(-X(1.8)*3.4);ir/=np.sqrt((ir**2).sum());mus=mus*.75+.45*fftconvolve(mus,ir)[:N]
# the waltz moves away as Dodo climbs: full -> muffled behind walls
A=E_(1,1.0);B=E_(2,1.2);Cn=E_(2,3);Ln=E_(4,2.35);Gl=E_(5,.05);Op=E_(6,2.5)
mu=sosfilt(butter(3,600,'low',fs=R,output='sos'),mus);tt=np.arange(N)/R
w=np.interp(tt,[0,B,Cn],[1,1,0]);g=np.interp(tt,[0,.6,B,Cn,T[3],Ln,t],[.2,1,1,.6,.5,.36,.34]);mus=(mus*w+mu*(1-w)*1.3)*g
nz=rng.standard_normal(N);wind=sosfilt(butter(2,[180,900],'band',fs=R,output='sos'),nz)*(1+.5*np.sin(2*np.pi*.23*tt)+.3*np.sin(2*np.pi*.61*tt+1))
wg=np.interp(tt,[0,A-.2,A+.15,A+.9,T[2],B,Cn,T[4],Ln,Gl+2,Op,Op+.5,t],[.06,.06,.25,.12,.16,.42,.52,.42,.15,.1,.1,.18,.14]);fx+=wind*wg
def whoosh(d,lo,hi):
    n=rng.standard_normal(int(d*R));x=X(d);o=np.zeros_like(n)
    for c in np.geomspace(lo,hi,6):o+=sosfilt(butter(2,[c*.8,c*1.25],'band',fs=R,output='sos'),n)*np.exp(-((x/d-(.25+.5*(np.log(c/lo)/np.log(hi/lo))))/.18)**2)
    return o
add(fx,whoosh(.9,350,3500),A-.4,1.1)
for s_ in(1.3,2.0,2.8):add(fx,whoosh(.6,280,1500),E_(2,s_)-.25,.5)
for s_ in(.3,1.4,2.6):add(fx,whoosh(.45,300,1500),E_(3,s_),.35)
def flap():
    x=X(.11);return sosfilt(butter(2,[250,1800],'band',fs=R,output='sos'),rng.standard_normal(len(x)))*np.sin(np.pi*x/.11)**2
def tap(f,dec,d=.18):
    x=X(d);return (np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.76*x)+.25*np.sin(2*np.pi*f*5.4*x))*np.exp(-x*dec)+.3*rng.standard_normal(len(x))*np.exp(-x*400)
# footsteps on snowy stone
def step():
    x=X(.16);return sosfilt(butter(2,[300,2600],'band',fs=R,output='sos'),rng.standard_normal(len(x)))*np.exp(-x*28)*np.minimum(1,x/.01)+.5*np.sin(2*np.pi*95*x)*np.exp(-x*40)
for i,q in enumerate(np.arange(.25,E_(0,3.6),.47)):add(fx,step(),q,.3 if i%2 else .24);add(fx,step(),q+.07,.14)
for q in np.arange(E_(4,.85),Ln-.05,.15):add(fx,flap(),q,.8)
add(fx,tap(1900,45),Ln,.16);add(fx,tap(2100,50),Ln+.11,.11)
for s_ in(.4,1.1,2.4,3.1):add(fx,tap(420,70),E_(5,s_),.08) # quill
for s_ in(3.42,3.79,4.35):add(fx,tap(2600,38,.3),E_(5,s_),.34);add(fx,tap(1250,60),E_(5,s_),.18)
add(fx,tap(330,55),E_(6,.9),.12)
# palm on the glass, frost crackling outward, pane pushed open
U=E_(6,0)-T[6]+T[6]-.125
add(fx,tap(210,45),U+2.0,.16)
for q in np.sort(rng.uniform(2.0,2.75,46)):add(fx,tap(rng.uniform(3200,7600),rng.uniform(160,320),.05),U+q,rng.uniform(.02,.07))
add(fx,whoosh(.9,200,900),U+2.5,.5);add(fx,tap(140,18,.4),U+2.52,.16)
for q in np.arange(2.32,3.1,.085):add(fx,flap(),U+q,.85)
for q in np.arange(3.1,3.85,.13):add(fx,flap(),U+q,.4)
for q in np.arange(3.85,4.45,.1):add(fx,flap(),U+q,.6)
add(fx,tap(1900,45),U+4.5,.15);add(fx,tap(2100,50),U+4.6,.1)
m=mus/np.abs(mus).max()*.5;f=fx*.42;k=.8/np.abs(m+f).max()
for n,z in(('08_music',m),('09_effects',f)):
    L=np.stack([z,np.roll(z,int(.011*R))*.97],1)*k;L=L[:int(t*R)];L[-int(.4*R):]*=np.linspace(1,0,int(.4*R))[:,None];sf.write(OUT+n+'.wav',L,R,subtype='PCM_16')
run('-i','op/v.mp4','-i',OUT+'08_music.wav','-i',OUT+'09_effects.wav','-filter_complex','[1][2]amix=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]','-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{t:.3f}','-movflags','+faststart',OUT+'ep01_opening_flow.mp4')
