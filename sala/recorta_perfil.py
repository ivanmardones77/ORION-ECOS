# doce expresiones de perfil de Ada (lámina ADA05 v02) para el cuerpo -> a/adap.webp, mismo orden que ADA02, alineadas por la oreja y mirando a la derecha
import cv2,numpy as np
from PIL import Image
S=cv2.imread('../ref/lat/piezas/ADA05_expresiones_perfil_puro_12_v02.png',-1);W,H,k=404,350,.8;z=.875*k
at=Image.new('RGBA',(W*4,H*3));X0,Y0=303,241;g=lambda a:cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY);T=g(S)[Y0-45:Y0+50,X0-35:X0+35]
pol=np.array([(-345,-215),(165,-215),(165,65),(110,95),(100,122),(90,200),(-65,208),(-90,180),(-108,184),(-145,222),(-345,222)])*k
for i in range(12):
    c=S[i//4*512:i//4*512+512,i%4*512:i%4*512+512].copy();r=cv2.matchTemplate(g(c)[130:330,220:400],T,cv2.TM_CCOEFF_NORMED);_,q,_,p=cv2.minMaxLoc(r);ex,ey=p[0]+220+35,p[1]+130+45
    # el recorte de la lámina vació cristales, ojos y dientes: los huecos cerrados de la cara vuelven a ser claros
    a=c[...,3];f=(a<250).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats((a<128).astype(np.uint8),connectivity=4);fu=l==l[2,2];cara=np.zeros_like(f);cv2.fillPoly(cara,[np.array([(ex-215,ey-90),(ex-20,ey-90),(ex-20,ey+150),(ex-190,ey+165),(ex-215,ey+100),(ex-228,ey+10)])],1)
    h=(f>0)&(cara>0)&~(cv2.dilate(fu.astype(np.uint8),np.ones((5,5)))>0);v=c[...,:3].astype(float);al=a[...,None]/255.;v=np.where(h[...,None],v*al+np.array([226,238,246])*(1-al),v);c[...,:3]=v;c[...,3]=np.where(h,255,a)
    M=np.float32([[z,0,W*345/505-ex*z],[0,z,H*208/438-ey*z]]);pm=c.astype(float);pm[...,:3]*=pm[...,3:]/255.;o=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_AREA);b=np.zeros((H,W),np.uint8);cv2.fillPoly(b,[(pol+[W*345/505,H*208/438]).astype(np.int32)],1);o[b==0]=0
    A=np.clip(o[...,3:],1e-3,255);o[...,:3]=np.clip(o[...,:3]*255/A,0,255);print(i,round(q,2),(ex,ey),int(h.sum()));o=o.astype(np.uint8);at.paste(Image.fromarray(o[...,[2,1,0,3]]).transpose(Image.FLIP_LEFT_RIGHT),(i%4*W,i//4*H))
at.save('a/adap.webp',quality=88,method=6);v=Image.new('RGB',at.size,(60,150,90));v.paste(at,(0,0),at);v.save('/tmp/ap.png')
