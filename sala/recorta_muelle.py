# láminas Y11 y Y13 (mejora tanda 01) -> frentes de bloque y objetos de fondo
import cv2,numpy as np,json
from PIL import Image
D='../ref/mejora/piezas/';A=cv2.imread(D+'Y13_muelle_atlas_materiales.png');B=cv2.imread(D+'Y11_muelle_gruas_contenedores_props.png');k=2048/1500;q=2560/1500
t=lambda x0,y0,x1,y1:A[int(y0*k)+4:int(y1*k)-4,int(x0*k)+4:int(x1*k)-4]
P={'cont':t(618,36,881,407),'panel':t(31,460,293,790),'viga':t(913,36,1176,407)}
gr=lambda c:cv2.cvtColor(np.clip(cv2.cvtColor(c,cv2.COLOR_BGR2GRAY)*1.75,0,255).astype('uint8'),cv2.COLOR_GRAY2BGR)
P['panel']=np.clip(P['panel']*1.15,0,255).astype('uint8');P={n:cv2.resize(c,(256,round(256*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_AREA) for n,c in P.items()};P.update({n+'G':gr(c) for n,c in list(P.items())})
O={}# los objetos de Y11 están en tres cuartos desde arriba: no sirven en una cámara lateral
P['bidon']=gr(t(337,470,573,784));P['bidon']=cv2.resize(P['bidon'],(256,300))
def rec(b):
    x0,y0,x1,y1=[int(v*q) for v in b];im=B[y0:y1,x0:x1];g=cv2.GaussianBlur(im,(0,0),1).astype(int);bg=np.median(np.r_[im[:6].reshape(-1,3),im[-6:].reshape(-1,3)],0);d=np.abs(g-bg).max(2);m=np.full(d.shape,cv2.GC_PR_BGD,np.uint8);m[d>30]=cv2.GC_PR_FGD;m[d>60]=cv2.GC_FGD;m[:3]=m[-3:]=0;m[:,:3]=m[:,-3:]=0
    n,l,s,_=cv2.connectedComponentsWithStats((d<9).astype(np.uint8));bo=set(np.r_[l[0],l[-1],l[:,0],l[:,-1]]);bo.discard(0);m[np.isin(l,list(bo))]=0;cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);f=((m==1)|(m==3)).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((5,5)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=np.isin(l,[i for i in range(1,n) if s[i,4]>600]).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(1-f);f[np.isin(l,[i for i in range(1,n) if s[i,4]<900])]=1
    o=Image.fromarray(np.dstack([im[...,::-1],cv2.GaussianBlur(f*255.,(0,0),.8)]).astype('uint8'));o=o.crop(Image.fromarray(f*255).getbbox());z=min(1,380/o.width);return o.resize((round(o.width*z),round(o.height*z)),Image.LANCZOS)
R={n:Image.fromarray(c[...,::-1]).convert('RGBA') for n,c in P.items()};R.update({n:rec(b) for n,b in O.items()})
W=1024;at=Image.new('RGBA',(W,2048));J={};x=y=4;f=0
for n,o in sorted(R.items(),key=lambda t:-t[1].height):
    if x+o.width+4>W:x=4;y+=f+6;f=0
    at.paste(o,(x,y));J[n]=[x,y,o.width,o.height];x+=o.width+6;f=max(f,o.height)
H=(y+f+7)//4*4;at=at.crop((0,0,W,H));at.save('a/muelle.webp',quality=84,method=6);J['_']=[W,H];json.dump(J,open('a/muelle.json','w'));print(J);v=Image.new('RGB',at.size,(200,90,40));v.paste(at,(0,0),at);v.save('/tmp/mu.jpg')
