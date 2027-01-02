import subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
run=lambda *a:subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
C=[('O1',3.05,5.0,1.3),('O2',.7,2.9,1),('U1',0.,4.05,1),('O4',.15,4.4,1),('A5',2.35,4.95,1),('U4',.125,5.0,1)]
T=[];t=0
for i,(c,a,b,s) in enumerate(C):
    n=round((b-a)*s*24);d=n/24
    slow=f',setpts={s}*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir' if s!=1 else ''
    fade=',fade=t=in:d=0.5' if i==0 else ''
    run('-i',f'src/{c}.mp4','-vf',f'trim={a}:{b},setpts=PTS-STARTPTS{slow},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=24,tpad=stop_mode=clone:stop_duration=1{fade},format=yuv420p','-frames:v',str(n),'-an','-c:v','libx264','-crf','17','-preset','veryfast',f'op/{c}.mp4')
    T.append(t);t+=d
open('op/l.txt','w').write(''.join(f"file '{c[0]}.mp4'\n" for c in C))
run('-f','concat','-safe','0','-i','op/l.txt','-c','copy','op/v.mp4')
print([(c[0],round(x,2)) for c,x in zip(C,T)],t)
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
mu=sosfilt(butter(3,600,'low',fs=R,output='sos'),mus);tt=np.arange(N)/R
w=np.interp(tt,[0,T[2],T[2]+2.2],[1,1,0]);g=np.interp(tt,[0,.6,T[2],T[2]+2.5,T[3],t],[.2,1,1,.55,.38,.34]);mus=(mus*w+mu*(1-w)*1.3)*g
nz=rng.standard_normal(N);wind=sosfilt(butter(2,[180,900],'band',fs=R,output='sos'),nz)*(1+.5*np.sin(2*np.pi*.23*tt)+.3*np.sin(2*np.pi*.61*tt+1))
wg=np.interp(tt,[0,T[1],T[1]+.3,T[1]+1,T[2],T[2]+.4,T[3]-.4,T[3]+1,T[4]-.02,T[4],T[5]+2.3,T[5]+2.7,t],[.06,.06,.25,.1,.2,.5,.4,.14,.14,.03,.03,.22,.16]);fx+=wind*wg
def whoosh(d,lo,hi):
    n=rng.standard_normal(int(d*R));x=X(d);o=np.zeros_like(n)
    for c in np.geomspace(lo,hi,6):o+=sosfilt(butter(2,[c*.8,c*1.25],'band',fs=R,output='sos'),n)*np.exp(-((x/d-(.25+.5*(np.log(c/lo)/np.log(hi/lo))))/.18)**2)
    return o
add(fx,whoosh(.9,350,3500),T[1]+.0,1.1);[add(fx,whoosh(.45,300,1500),T[2]+q,.45) for q in(.0,.6,1.9)]
def flap():
    x=X(.11);return sosfilt(butter(2,[250,1800],'band',fs=R,output='sos'),rng.standard_normal(len(x)))*np.sin(np.pi*x/.11)**2
for q in np.arange(.35,2.15,.15):add(fx,flap(),T[3]+q,.8)
def tap(f,dec,d=.18):
    x=X(d);return (np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.76*x)+.25*np.sin(2*np.pi*f*5.4*x))*np.exp(-x*dec)+.3*rng.standard_normal(len(x))*np.exp(-x*400)
add(fx,tap(1900,45),T[3]+2.25,.16);add(fx,tap(2100,50),T[3]+2.36,.11)
for q in(2.8,3.25,3.42):add(fx,tap(420,70),T[3]+q,.10) # quill
for q in(2.8,3.25,3.9):add(fx,tap(2600,38,.3),T[4]+q-2.35,.34);add(fx,tap(1250,60),T[4]+q-2.35,.18)
add(fx,tap(330,55),T[5]+.5,.12)
# palm on the glass, frost crackling outward, pane pushed open
add(fx,tap(210,45),T[5]+2.0,.16)
for q in np.sort(rng.uniform(2.0,2.75,46)):add(fx,tap(rng.uniform(3200,7600),rng.uniform(160,320),.05),T[5]+q,rng.uniform(.02,.07))
add(fx,whoosh(.9,200,900),T[5]+2.5,.5);add(fx,tap(140,18,.4),T[5]+2.52,.16)
for q in np.arange(2.32,3.1,.085):add(fx,flap(),T[5]+q,.85)
for q in np.arange(3.1,3.85,.13):add(fx,flap(),T[5]+q,.4)
for q in np.arange(3.85,4.45,.1):add(fx,flap(),T[5]+q,.6)
add(fx,tap(1900,45),T[5]+4.5,.15);add(fx,tap(2100,50),T[5]+4.6,.1)
y=mus/np.abs(mus).max()*.5+fx*.42;L=np.stack([y,np.roll(y,int(.011*R))*.97],1);L[-int(.5*R):]*=np.linspace(1,0,int(.5*R))[:,None];L/=max(1,np.abs(L).max()/.9)
sf.write('op/a.wav',L,R)
run('-i','op/v.mp4','-i','op/a.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-t',f'{t:.3f}','-movflags','+faststart','/mnt/user-data/outputs/ep01_opening.mp4')
