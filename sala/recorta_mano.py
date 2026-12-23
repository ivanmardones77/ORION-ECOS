# mano de ORION-03 (lámina Y31), sin fondo
import cv2,numpy as np
from PIL import Image
S=cv2.imread('../ref/vig/tanda02-talleres/piezas/Y31_mock_jefe_orion03_fondo.png')[480:1000,1780:2240]
pol=np.array([(214,38),(290,38),(350,66),(392,110),(408,160),(404,200),(436,240),(448,310),(430,370),(396,425),(340,446),(300,450),(262,436),(256,412),(280,372),(236,396),(196,382),(204,350),(240,290),(230,230),(206,205),(140,200),(108,216),(104,262),(74,306),(44,300),(48,230),(78,160),(110,110),(160,92),(186,66)])-[0,0]
m=np.full(S.shape[:2],cv2.GC_BGD,np.uint8);f=np.zeros_like(m);cv2.fillPoly(f,[pol.astype(np.int32)],1);m[cv2.dilate(f,np.ones((15,15)))>0]=cv2.GC_PR_BGD;m[f>0]=cv2.GC_PR_FGD
i=S.astype(int);neu=(i[...,0]-i[...,2]<12)&(i.max(2)>28);m[(f>0)&neu]=cv2.GC_FGD;m[(cv2.dilate(f,np.ones((15,15)))>0)&(i.max(2)>120)&(np.ptp(i,axis=2)<60)]=cv2.GC_FGD
cv2.grabCut(S,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);f=((m==1)|(m==3)).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((5,5)));b=cv2.GaussianBlur(S,(0,0),2).astype(int);az=((b[...,0]-b[...,2]>9)&(b.max(2)<85)).astype(np.uint8);f[cv2.dilate(cv2.morphologyEx(az,cv2.MORPH_OPEN,np.ones((7,7))),np.ones((5,5)))>0]=0;n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
o=Image.fromarray(np.dstack([(255*(S/255.)**.85).astype('uint8')[...,::-1],cv2.GaussianBlur(f*255.,(0,0),.9)]).astype('uint8')).crop(Image.fromarray(f*255).getbbox());o.save('a/mano.webp',quality=88);print(o.size);v=Image.new('RGB',o.size,(60,150,90));v.paste(o,(0,0),o);v.save('/tmp/mn.png')
