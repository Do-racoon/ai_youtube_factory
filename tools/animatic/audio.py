import numpy as np,wave
from scipy.signal import butter,sosfilt
from shots import S
from render import OFF,TOTAL
R=44100;N=int((TOTAL+.1)*R);out=np.zeros((N,2));rng=np.random.default_rng(1)
st={}
for k in S:
    t=OFF[k]
    for s in S[k]:st.setdefault(s[0],[]).append(t);t+=round(s[1]*30)/30
def T(n,d=0,i=0):return st[n][i]+d
def add(x,t,g=1,pan=0):
    a=int(t*R)
    if a>=N:return
    x=x[:N-a];out[a:a+len(x),0]+=x*g*(1-max(0,pan));out[a:a+len(x),1]+=x*g*(1+min(0,pan))
def tt(d):return np.arange(int(d*R))/R
def filt(x,lo=None,hi=None):
    if lo and hi:s=butter(2,[lo,hi],'bandpass',fs=R,output='sos')
    elif hi:s=butter(2,hi,'lowpass',fs=R,output='sos')
    else:s=butter(2,lo,'highpass',fs=R,output='sos')
    return sosfilt(s,x)
def bell(f,d=1.6,b=1):
    t=tt(d);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,1,3),(2.0,.35*b,5),(3.01,.18*b,8),(5.4,.10*b,14)))*np.minimum(1,t/.002)
def noise(d):return rng.standard_normal(int(d*R))
def tap(f=900,d=.09):
    t=tt(d);return (np.sin(2*np.pi*f*t)*np.exp(-t*60)+.5*filt(noise(d),1500)*np.exp(-t*110))
def knock():
    t=tt(.16);return np.sin(2*np.pi*140*t)*np.exp(-t*34)+.35*filt(noise(.16),300,1400)*np.exp(-t*60)
def chirp(n=6,base=2300):
    x=np.zeros(int((n*.085+.2)*R))
    for i in range(n):
        d=.07;t=tt(d);f=base+500*np.sin(i*1.7)+900*np.sin(np.pi*t/d);y=np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*t/d)**1.2;a=int(i*.085*R);x[a:a+len(y)]+=y
    return x
def crack(d,n):
    x=np.zeros(int((d+.1)*R))
    for p in np.sort(rng.random(n))**.8*d:
        L=.012+.03*rng.random();t=tt(L);y=(np.sin(2*np.pi*rng.uniform(2200,6500)*t)+.7*rng.standard_normal(len(t)))*np.exp(-t*rng.uniform(120,320))*rng.uniform(.2,1);a=int(p*R);x[a:a+len(y)]+=y
    return filt(x,900)
def wings(d,rate=17):
    t=tt(d);return filt(noise(d),500,3500)*(.5+.5*np.sin(2*np.pi*rate*t))**2*np.sin(np.pi*t/d)
def whoosh(d,lo=300,hi=1800):
    t=tt(d);return filt(noise(d),lo,hi)*np.sin(np.pi*t/d)**2
# wind
env=np.zeros(N);tn=np.arange(N)/R
def reg(a,b,g,f=.5):global env;env=np.maximum(env,g*np.clip((tn-a)/f,0,1)*np.clip((b-tn)/f,0,1))
reg(-1,T('p3_sill_landing_v3'),1);reg(T('p3_sill_landing_v3')-.3,T('p6_open_window_v5'),.35);reg(T('p6_open_window_v5')-.1,T('p6c_dodo_hops_on_v1'),.95);reg(T('p6c_dodo_hops_on_v1')-.3,T('s2_lonely_wide_v1',4),.25);reg(T('q9_frozen_bed_v1'),T('s5_sky_end_v1'),.25);reg(T('s5_sky_end_v1')-.3,TOTAL-.3,.8,1.4)
w=filt(noise(N/R+.01)[:N],150,700)*(.7+.3*np.sin(tn*.9)+.2*np.sin(tn*2.3));w2=filt(noise(N/R+.01)[:N],150,700)
out[:,0]+=w*env*.10;out[:,1]+=(w*.7+w2*.5)*env*.10
# music box: original waltz (3/4), A minor -> C
n2f=lambda m:440*2**((m-69)/12)
MEL=[76,None,72, 74,72,71, 72,None,69, 64,None,None, 69,71,72, 76,None,74, 71,None,67, 71,None,None, 72,None,76, 79,77,76, 77,None,74, 69,None,None, 76,74,72, 71,None,68, 69,None,None, None,None,None]
CH=[(45,57,60),(43,55,59),(45,57,60),(40,52,56),(41,53,57),(48,55,60),(43,55,59),(43,55,59),(48,55,60),(48,55,64),(50,57,62),(50,57,62),(45,57,60),(40,52,56),(45,57,60),(45,57,60)]
def waltz(a,b,g,beat=.40,bright=1,chords=1,start=0):
    t=a;i=start
    while t<b:
        j=i%48;m=MEL[j];bar=j//3;f=min(1,(t-a)/1.2+.25)*min(1,(b-t)/1.4)
        if m:add(bell(n2f(m),1.9,bright),t+rng.uniform(0,.008),g*f,.12)
        if chords:
            if j%3==0:add(bell(n2f(CH[bar][0]),1.8,.3),t,g*.55*f,-.15)
            else:
                for c in CH[bar][1:]:add(bell(n2f(c),.9,.3),t,g*.22*f,-.1)
        t+=beat;i+=1
waltz(.6,T('p3a_tea_warm_v1',1.6),.055,.42,.25)
waltz(T('p6c_dodo_hops_on_v1',1.0),T('s2_lonely_wide_v1',.2),.12,.44,.8)
waltz(T('n1_knock_v3',0),T('k1_behind_peek_v3',.3),.05,.36,.4,1,24)
waltz(T('n4_elian_scratch_grin_v2',.3),T('n8_pov_wing_name_v1',1.8),.065,.34,.7,1,0)
waltz(T('n9_offer_v4'),T('q2_elian_panics_v1'),.085,.55,.4,0,12)
waltz(T('q7_left_alone_v2',1.6),TOTAL-1.2,.115,.46,.8,1,0)
# strings-like pad under emotional parts
def pad(a,b,notes,g):
    d=b-a;t=tt(d);x=sum(np.sin(2*np.pi*n2f(n)*q*t+rng.uniform(0,6))*u for n in notes for q,u in((1,1),(1.004,.8),(2,.25),(3,.08)));x*=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);add(x,a,g)
pad(T('p6b_reach_and_stop_v1'),T('p6c_dodo_hops_on_v1',1.2),(57,60,64),.012)
pad(T('p7c_first_smile_v1',-.5),T('s2_hands_bird_v4',2),(48,55,64,67),.014)
pad(T('q1_tear_v1',-.5),T('q2_elian_panics_v1',.3),(57,60,64),.013)
pad(T('q9_frozen_bed_v1'),T('s5_sky_end_v1',5),(45,52,60,64),.011)
# sfx
add(wings(1.4,11),1.2,.10);add(whoosh(2.4,250,1500),T('p2b_pov_dodo_dive_v1_upscaled',-.2),.32);add(wings(.6),T('p3_sill_landing_v3',.1),.16)
add(crack(2.2,150),T('p3x_ice_from_fingertips_v1',.05),.16);add(crack(2.0,170),T('p3a_tea_warm_v1',.35,1),.17);add(bell(2637,1.2),T('p3a_tea_warm_v1',.35,1),.04)
for i,d in enumerate((.35,.75,1.15,1.75)):add(tap(3200,.03),T('p4_peck_headturn_v1',d),.18)
for d in(1.44,1.58):add(tap(500,.07),T('p4_peck_headturn_v1',d),.3)
for d in(.15,.5,.85):add(tap(1500,.12),T('p3b_tea_freezes_v2',d),.55)
add(tap(700,.08),T('p6_open_window_v5',.02),.4);add(whoosh(1.6,200,1200),T('p6_open_window_v5'),.28)
add(whoosh(1.2,1500,5000),T('p6b_reach_and_stop_v1',.5),.05)
add(tap(1100,.05),T('p6c_dodo_hops_on_v1',.15),.3);add(chirp(3,2500),T('p6c_dodo_hops_on_v1',.7),.07)
for d in(3.2,3.55):add(knock(),T('s2_et_insert_v2',d+.9),.45,.3)
for d in(0,.45,.9,1.35):add(knock()*.5,T('s2_lonely_wide_v1',3.0+d*.8),.12-.05*d,.4)
for d in(.05,.38):add(knock(),T('n1_knock_v3',d),.8,.35)
add(whoosh(.5,800,3000),T('n2_tidy_v3',.2),.08);t=tt(.9);add(filt(noise(.9),180,600)*np.sin(np.pi*t/.9)*(.6+.4*np.sin(t*70)),T('n2b_pov_door_gap_v1',.1),.16)
add(wings(2.0,21),T('k1_behind_peek_v3',0),.30);add(whoosh(1.0,300,2500),T('k1_behind_peek_v3',1.4),.5);add(knock(),T('k2_dodo_looks_back_v3',.15),.8)
add(chirp(9,2400),T('k2_dodo_looks_back_v3',.8),.13);x=tap(260,.14);add(x,T('n6a_midair_snatch_v4',.02),.9);add(wings(.9,19),T('n6a_midair_snatch_v4',.3),.18)
add(chirp(3,2200),T('n7_pov_her_dodo_peek_v2',3.0),.08);add(wings(.5,9),T('n8_pov_wing_name_v1',.2),.08)
for d in(0,.95,1.9):
    for q,g in((0,1),(.16,.7)):
        t=tt(.18);add(np.sin(2*np.pi*58*t)*np.exp(-t*22),T('q3_hands_touch_v1',.5+d+q),.5*g)
add(crack(.7,45),T('q4_she_fears_v1',.02),.14);add(whoosh(.5,600,4000),T('q4_she_fears_v1'),.3)
t=tt(.7);add(filt(np.sign(np.sin(2*np.pi*(150-30*t)*t))*.5+noise(.7)*.3,250,900)*np.sin(np.pi*t/.7),T('q5_elian_fine_v1',2.3),.16,-.5)
for i in range(16):add(tap(180+20*(i%2),.08),T('q6_uh_oh_v2',.35+i*.19),.5*(1-i/19),-.3-.03*i);add(tap(3800,.04),T('q6_uh_oh_v2',.4+i*.19),.10*(1-i/18),-.3)
add(chirp(11,2350),T('q8_bird_trills_smile_v1',.3),.14);add(chirp(6,2600),T('q8_bird_trills_smile_v1',1.7),.10)
add(knock(),T('q8_bird_trills_smile_v1',3.0),.9);add(crack(1.0,90),T('q9_frozen_bed_v1',.35),.16);add(crack(2.5,30),T('q9_frozen_bed_v1',1.6),.06)
fi=T('q10_by_the_stove_v1');add(crack(4.4,55)*.6+0,fi,.07);t=tt(4.4);add(filt(noise(4.4),60,300)*np.sin(np.pi*t/4.4),fi,.12)
t=tt(4.0);add(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((196,1,.9),(392.6,.6,1.3),(466,.4,1.7),(588,.35,2),(784,.2,3))),T('s5_sky_end_v1',2.4),.11)
# simple reverb
from scipy.signal import fftconvolve
ir=rng.standard_normal((int(1.7*R),2))*np.exp(-np.arange(int(1.7*R))/R*3.6)[:,None];wet=np.stack([fftconvolve(out[:,c],ir[:,c])[:N] for c in(0,1)],1);wet/=np.abs(wet).max()+1e-9
m=out+wet*np.abs(out).max()*.22
m=np.tanh(m/np.percentile(np.abs(m),99.7)*.55);m*=.89/np.abs(m).max();m*=np.minimum(1,(TOTAL-np.arange(N)/R).clip(0)/1.0)[:,None]
with wave.open('a.wav','wb') as f:f.setnchannels(2);f.setsampwidth(2);f.setframerate(R);f.writeframes((m*32767).astype('<i2').tobytes())
print(TOTAL,[round(float(np.sqrt((m[i*R*10:(i+1)*R*10]**2).mean())),3) for i in range(int(TOTAL//10))])
