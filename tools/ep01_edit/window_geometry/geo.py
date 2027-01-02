import numpy as np,cv2
from scipy.optimize import least_squares
def outline(H,k,n=40):                       # pointed arch sash, width 1, hinge edge x=0, y up
    r=k;cx=1-r                               # left arc centre at x=r, right arc centre at x=1-r
    top=np.sqrt(r*r-(r-.5)**2);a=np.linspace(0,np.arcsin(top/r),n)
    R=np.c_[cx+r*np.cos(a),H+r*np.sin(a)];L=np.c_[1-R[:,0],R[:,1]][::-1]
    return np.r_[[[0,0],[1,0]],R,L]
def proj(P,rv,tv,f=1650,c=(470,835)):
    R,_=cv2.Rodrigues(np.array(rv,float));q=P@R.T+tv;return np.c_[f*q[:,0]/q[:,2]+c[0],f*q[:,1]/q[:,2]+c[1]]
def to3(xy,ang=0):                           # rotate outward (toward camera) round x=0; y down, z away
    x,y=xy.T;t=np.radians(ang);return np.c_[x*np.cos(t),-y,-x*np.sin(t)]
