import sys;sys.path.insert(0,'.')
from r import *
ang=47;t=np.radians(ang);O=outline(*v[:2]);h=O[:,1].max()
I=np.c_[.065+.87*O[:,0],.05+O[:,1]*(h-.11)/h]
def P(Q,out=0.):
    d=1-Q[:,0];n=np.array([np.sin(t),0,-np.cos(t)])*out     # thickness
    return proj(np.c_[1-d*np.cos(t),-Q[:,1],-d*np.sin(t)]+n,v[2:5],v[5:8])
g=im.astype(np.float32)
# frost from the closed pane, moved with the sash
src=proj(to3(np.array([[0,0],[1,0],[1,.6],[0,.6]],float)),v[2:5],v[5:8]).astype(np.float32);dst=P(np.array([[0,0],[1,0],[1,.6],[0,.6]],float)).astype(np.float32)
M=cv2.getPerspectiveTransform(src,dst)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);m=np.zeros(im.shape[:2],np.uint8);cv2.fillPoly(m,[proj(to3(I),v[2:5],v[5:8]).round().astype(int)],255)
core=np.zeros_like(m);J=np.c_[.17+.66*O[:,0],.14+O[:,1]*(h-.3)/h];cv2.fillPoly(core,[proj(to3(J),v[2:5],v[5:8]).round().astype(int)],255)
fr=((hsv[...,2]>105)&(hsv[...,1]<130)&(m>0)&(core==0)).astype(np.float32);fr=cv2.GaussianBlur(fr,(3,3),0)
W=lambda a:cv2.warpPerspective(a,M,(941,1671))
def fill(img,poly,col,a=1):
    k=np.zeros(im.shape[:2],np.float32);cv2.fillPoly(k,[x.round().astype(int) for x in poly],1,cv2.LINE_AA);k=(cv2.GaussianBlur(k,(3,3),0)*a)[...,None];return img*(1-k)+np.array(col,np.float32)*k
back=P(O,.035);front=P(O)
g=fill(g,[cv2.convexHull(np.r_[front,back].astype(np.float32)).reshape(-1,2)],(26,26,34)) if 0 else g
g=fill(g,[front],(70,45,30),.25)
k=W(fr)[...,None];g=g*(1-k)+np.array((255,225,205),np.float32)*k
g=fill(g,[front,P(I)],(38,48,66))
for i in range(len(front)):                                    # visible thickness on the free edge
    a=[front[i],front[(i+1)%len(front)],back[(i+1)%len(front)],back[i]]
    if O[i,0]<.02 and O[(i+1)%len(front),0]<.02:g=fill(g,[np.array(a)],(24,30,44))
g=np.clip(g,0,255).astype(np.uint8).copy()
cv2.polylines(g,[P(I).round().astype(int)],True,(60,90,130),2,cv2.LINE_AA);cv2.polylines(g,[front.round().astype(int)],True,(50,75,110),2,cv2.LINE_AA)
for y in(.12,.56):                                              # hinges on the far right jamb
    q=proj(np.array([[1.0,-y,0],[1.0,-y-.06,0]]),v[2:5],v[5:8]).round().astype(int);cv2.line(g,tuple(map(int,q[0])),tuple(map(int,q[1])),(70,150,200),12)
q=P(np.array([[.03,.36]]))[0].round().astype(int);cv2.ellipse(g,(int(q[0]),int(q[1])),(5,26),0,0,360,(70,160,215),-1)
cv2.imwrite('/home/claude/ai_youtube_factory/assets/keyframes/ep01_guide_sash_open.png',cv2.resize(g,(1080,1920)));cv2.imwrite('g.png',g)
