# pinceles comunes de la ropa pintada: piezas en plano con línea de tinta, y montaje del atlas
import cv2,numpy as np
K=3;TI=(16,14,26)
class L:
    def __init__(s,r,base):s.r=r;s.w,s.h=r[2]*K,r[3]*K;s.a=np.full((s.h,s.w,3),base,np.uint8)
    def p(s,P):return np.array([(x*s.w,y*s.h) for x,y in P]).round().astype(np.int32)
    def poli(s,P,c):cv2.fillPoly(s.a,[s.p(P)],c,cv2.LINE_AA)
    def lin(s,P,g=2,c=TI):cv2.polylines(s.a,[s.p(P)],False,c,int(g*K),cv2.LINE_AA)
    def curva(s,P,g=2,c=TI):# suave por los puntos
        P=np.array(P,float);t=np.linspace(0,len(P)-1,60);Q=np.array([np.interp(t,range(len(P)),P[:,i]) for i in(0,1)]).T
        for _ in range(3):Q[1:-1]=(Q[:-2]+Q[1:-1]*2+Q[2:])/4
        s.lin(Q,g,c)
def monta(L,A=None,liso=()):
    A=np.zeros((1152,1024,3),np.uint8) if A is None else A;rn=np.random.default_rng(3)
    for l in L:
        x,y,w,hh=l.r;im=cv2.resize(l.a,(w,hh),interpolation=cv2.INTER_AREA).astype(float)
        if l not in liso:# grano de rotulador, muy suave
            g=cv2.GaussianBlur(rn.normal(0,1,(hh,w)),(0,0),1.1)*7+cv2.GaussianBlur(rn.normal(0,1,(hh,w)),(0,0),9)*50;im=im*(1+np.clip(g,-16,16)[...,None]/160)
        A[y:y+hh,x:x+w]=np.clip(im,0,255);x1,y1=x+w,y+hh
        for d in range(1,4):A[max(0,y-d),x:x1]=A[y,x:x1];A[y1-1+d,x:x1]=A[y1-1,x:x1];A[y:y1,max(0,x-d)]=A[y:y1,x];A[y:y1,min(1023,x1-1+d)]=A[y:y1,x1-1]
    return A
