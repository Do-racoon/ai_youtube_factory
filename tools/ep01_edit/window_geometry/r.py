import sys;sys.path.insert(0,'.')
from geo import *
v=np.load('v.npy');im=cv2.imread('/home/claude/new/L1.png')
def sash(ang):
    O=outline(*v[:2]);t=np.radians(ang);d=1-O[:,0]
    return proj(np.c_[1-d*np.cos(t),-O[:,1],-d*np.sin(t)],v[2:5],v[5:8])
if __name__=='__main__':
    can=cv2.copyMakeBorder(im,200,500,100,600,cv2.BORDER_CONSTANT)
    for ang,col in((0,(0,255,0)),(50,(255,255,255)),(80,(0,0,255)),(100,(255,0,255)),(120,(255,255,0)),(140,(0,165,255))):
        Q=sash(ang);print(ang,Q.min(0).round(),Q.max(0).round());cv2.polylines(can,[(Q+[100,200]).round().astype(int)],True,col,4)
    cv2.imwrite('fit2.jpg',cv2.resize(can,None,fx=.55,fy=.55))
