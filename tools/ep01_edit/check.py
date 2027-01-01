import cv2,numpy as np,json
O=json.load(open('order.json'));L={}
def fr(c):
    v=cv2.VideoCapture(f'seg/{c}.mp4');r=[]
    while 1:
        k,f=v.read()
        if not k:break
        r.append(cv2.resize(f,(270,480)))
    return r
F={c:fr(c) for c in O}
g=lambda f:cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(float)
for c in O:
    d=[np.abs(g(a)-g(b)).mean() for a,b in zip(F[c],F[c][1:])]
    m=np.median(d);cut=[(round(i/24,2),round(x,1)) for i,x in enumerate(d) if x>max(12,5*m)]
    fz=run=0
    for x in d: run=run+1 if x<.15 else 0;fz=max(fz,run)
    print(c,len(F[c]),'med%.1f max%.1f'%(m,max(d)),'CUT' if cut else '',cut[:4],'FREEZE%.1fs'%(fz/24) if fz>8 else '')
print('--seams')
for a,b in zip(O,O[1:]):
    x,y=F[a][-1],F[b][0];print(a,b,'diff%.1f'%np.abs(g(x)-g(y)).mean(),'bright%+.1f'%(y.mean()-x.mean()))
