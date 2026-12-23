# láminas cenitales de Iván (ORION_AZOTEA_TOPDOWN_V02) -> a/azo_*.webp, a/tejado.webp, a/azo.json
import cv2,numpy as np,json
A='/home/claude/dlc/ref/azotea/';L=lambda n:cv2.imread(A+n)
W=lambda n,i,q=84:cv2.imwrite('a/'+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q])
z=lambda i,w,h:cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA)
W('azo_s1',z(L('01_suelo_azotea_tileable_2048_v02.png'),1024,1024));W('azo_s2',z(L('02_suelo_tecnico_tileable_2048_v02.png'),1024,1024));W('tejado',z(L('04_tejados_vecinos_tileable_2048_v02.png'),1024,1024));W('azo_calle',z(L('05_calle_muy_abajo_1152x2048_v02.png'),768,1365),78)
h=z(L('03_helipuerto_2048_v02.png'),1024,1024);y,x=np.mgrid[:1024,:1024];r=np.hypot(x-512,y-512);W('azo_heli',np.dstack([h,(np.clip(458-r,0,1)*255).astype(np.uint8)]))
t=L('06_tapas_objetos_4x2_magenta_v02.png').astype(int);b,g,R=t[...,0],t[...,1],t[...,2];fondo=((R-g>90)&(b-g>90)).astype(np.uint8);m=1-cv2.morphologyEx(fondo,cv2.MORPH_CLOSE,np.ones((3,3)));m=cv2.erode(m,np.ones((3,3)));n,_,st,_=cv2.connectedComponentsWithStats(m);S=sorted([s for s in st[1:] if s[4]>20000],key=lambda s:(s[1]>512,s[0]));print(len(S))
at=np.zeros((512,1024,4),np.uint8);J=[]
for i,(X,Y,w,H,_) in enumerate(S):
    c=np.dstack([t[Y:Y+H,X:X+w].astype(np.uint8),m[Y:Y+H,X:X+w]*255]);k=min(248/w,248/H);c=z(c,int(w*k),int(H*k));u,v=i%4*256+4,i//4*256+4
    a=c[...,3]>200;c[...,:3]=cv2.inpaint(c[...,:3],(~a).astype(np.uint8),4,cv2.INPAINT_TELEA) if (~a).any() else c[...,:3]
    at[v:v+c.shape[0],u:u+c.shape[1]]=c;J.append([u/1024,v/512,c.shape[1]/1024,c.shape[0]/512])
W('azo_tapas',at,88)
# cabeza: arriba, espalda, frente; el fondo se rellena con pelo para que los bordes del volumen no salgan grises
c=L('07_cabeza_orion_3vistas_v02.png');d=np.abs(c.astype(int)-c[8:40,8:40].reshape(-1,3).mean(0)).max(2);m=(d>38).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));n,_,st,_=cv2.connectedComponentsWithStats(m);S=sorted([s for s in st[1:] if s[4]>40000],key=lambda s:s[0]);print([tuple(s[:4]) for s in S]);hd=np.zeros((512,1536,3),np.uint8);K=[]
for i,(X,Y,w,H,_) in enumerate(S[:3]):
    p=c[Y:Y+H,X:X+w].copy();q=cv2.erode(m[Y:Y+H,X:X+w],np.ones((7,7)));dist,lab=cv2.distanceTransformWithLabels(1-q,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);idx=np.zeros(lab.max()+1,int);ys,xs=np.where(q);idx[lab[ys,xs]]=ys*w+xs;p=p.reshape(-1,3)[idx[lab]].reshape(H,w,3);k=512/max(w,H);p=z(p,int(w*k),int(H*k));hd[:p.shape[0],i*512:i*512+p.shape[1]]=p;K.append([i/3,0,p.shape[1]/1536,p.shape[0]/512])
W('azo_cabeza',hd,88);json.dump({'tapas':J,'cabeza':K},open('a/azo.json','w'))
