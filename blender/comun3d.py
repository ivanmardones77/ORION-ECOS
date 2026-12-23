# funciones puras de modelado que comparte Ada con el método de Orion (cuerpo3d.py y monta3d.py)
import cv2,numpy as np,pickle
from scipy.spatial import cKDTree
sm=lambda t:t*t*(3-2*t)
def muestra(im,x,y):return cv2.remap(im,np.asarray(x,np.float32),np.asarray(y,np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def tab(t):t=np.array(t,float);return lambda y:[np.interp(y,t[:,0],t[:,k]) for k in range(1,t.shape[1])]
def anillo(a0,a1,f0,f1,t,n=2.35):s,c=np.sin(t),np.cos(t);r=(np.abs(s)**n+np.abs(c)**n)**(-1/n);return (a0+a1)/2+(a1-a0)/2*s*r,(f0+f1)/2+(f1-f0)/2*c*r
def normales(p,cerr):
    du=np.gradient(p,axis=1);dv=np.gradient(p,axis=0)
    if cerr:du[:,0]=du[:,-1]=(p[:,1]-p[:,-2])/2
    n=np.cross(du,dv);n/=np.linalg.norm(n,axis=2)[...,None]+1e-12;H=len(n)
    for i,j in((0,1),(H-1,H-2)):
        if np.linalg.norm(p[i]-p[i].mean(0),axis=1).max()<.0007:k=n[j].mean(0);n[i]=k/(np.linalg.norm(k)+1e-9)
    return n
def denso(a,w,h):H,W=a.shape[:2];mx,my=np.meshgrid(np.linspace(0,W-1,w),np.linspace(0,H-1,h));return cv2.remap(a.astype(np.float32),mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR)
def giro(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K+K@K/(1+c)
def rayos(o_,d_,V,T,lim=.17):  # distancia al último choque de cada rayo
    a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]];e1,e2=b-a,c-a;r=np.zeros(len(o_))
    for i,(o,d) in enumerate(zip(o_,d_)):
        h=np.cross(d,e2);k=(e1*h).sum(1);ok=np.abs(k)>1e-12;k=np.where(ok,k,1);s=o-a;u=(s*h).sum(1)/k;q=np.cross(s,e1);v=q@d/k;t=(e2*q).sum(1)/k;m=ok&(u>=0)&(v>=0)&(u+v<=1)&(t>0)&(t<lim);r[i]=t[m].max() if m.any() else 0
    return r
tri=lambda F:np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)])
