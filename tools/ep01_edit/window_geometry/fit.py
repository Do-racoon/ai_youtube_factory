import sys;sys.path.insert(0,'.')
from geo import *
im=cv2.imread('/home/claude/new/L1.png')
C=np.array([[52,1345],[732,1160]],float)
A=np.array([[50,700],[52,540],[85,400],[130,300],[200,212],[300,140],[380,105],[455,75],[530,125],[590,190],[645,280],[685,380],[710,500],[722,700],[728,900]],float)
def dist(p,Q):
    a=Q;b=np.roll(Q,-1,0);d=b-a;t=np.clip(((p[None]-a)*d).sum(1)/((d**2).sum(1)+1e-9),0,1);return np.sqrt(((a+t[:,None]*d-p)**2).sum(1)+1e-9).min()
def res(v):
    H,k=v[:2];Q=proj(to3(outline(H,k)),v[2:5],v[5:8]);Q=np.nan_to_num(np.clip(Q,-1e5,1e5))
    r=list((Q[:2]-C).ravel()*2)+[dist(p,Q) for p in A];return r+list((Q[41]-np.array([455,75]))*1.5)
best=None
for ry in(-.3,-.6,-.9,.3,.6,.9):
    for k in(.8,1.1):
        s=least_squares(res,[1.0,k,0,ry,0,-.6,.7,2.2],bounds=([.5,.55]+[-2]*3+[-5,-5,.5],[2.5,2.5]+[2]*3+[5,5,9]))
        if best is None or s.cost<best.cost:best=s
v=best.x;print(best.cost,np.round(v,3));np.save('v.npy',v)
can=cv2.copyMakeBorder(im,300,500,900,100,cv2.BORDER_CONSTANT)
for ang,col in((0,(0,255,0)),(60,(0,0,255)),(80,(255,0,255)),(100,(255,255,0)),(120,(0,165,255))):
    Q=proj(to3(outline(*v[:2]),ang),v[2:5],v[5:8]);print(ang,Q.min(0).round(),Q.max(0).round());cv2.polylines(can,[(Q+[900,300]).round().astype(int)],True,col,4)
cv2.imwrite('fit.jpg',cv2.resize(can,None,fx=.5,fy=.5))
