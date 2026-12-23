# expresiones de Ada (lámina ADA02 original) -> a/ada.webp, 12 celdas iguales mirando a la derecha
import cv2,numpy as np
from PIL import Image
S=cv2.imread('../ref/vig/ada-cara/piezas/ADA02_expresiones_duelo_12.png');z=2.56;k=2;w,h=172,166;at=Image.new('RGBA',(4*w*k//2*1,3*h*k//2*1)) if 0 else Image.new('RGBA',(w*k*4,h*k*3))
pol=np.array([(0,0),(172,0),(172,120),(158,152),(140,166),(62,166),(50,140),(0,140)])
for i in range(12):
    x,y=int((i%4*200+14)*z),int((i//4*200+3)*z);im=cv2.resize(S[y:y+int(h*z),x:x+int(w*z)],(w*k,h*k),interpolation=cv2.INTER_AREA);bg=np.median(im[:16,:60].reshape(-1,3),0);d=np.abs(im.astype(int)-bg).max(2)
    n,l,s,_=cv2.connectedComponentsWithStats((d<34).astype(np.uint8),connectivity=4);bo=set(np.r_[l[0],l[:,0],l[:,-1]]);bo.discard(0);f=(~np.isin(l,list(bo))).astype(np.uint8);q=np.zeros_like(f);cv2.fillPoly(q,[pol*k],1);f&=q;f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+np.argmax(s[1:,4])).astype(np.uint8);f=cv2.erode(f,np.ones((3,3)))
    o=Image.fromarray(np.dstack([im[...,::-1],cv2.GaussianBlur(f*255.,(0,0),1)]).astype('uint8')).transpose(Image.FLIP_LEFT_RIGHT);at.paste(o,(i%4*w*k,i//4*h*k))
at.save('a/ada.webp',quality=88,method=6);v=Image.new('RGB',at.size,(40,90,200));v.paste(at,(0,0),at);v.save('/tmp/adac.jpg')
