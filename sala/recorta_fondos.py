# fondos dibujados: archivo (Y50, Y51 v02), dormitorios (Y33) y talleres (Y28). todo sale de las láminas originales
import cv2,numpy as np,json
from PIL import Image
Q='../ref/orig/piezas/';S50=cv2.imread(Q+'Y50_v02_archivo_suelo_lateral_tileable.png');S51=cv2.imread(Q+'Y51_v02_archivo_plataformas_lateral_tileable.png');M=cv2.imread(Q+'Y45_v02.png' if 0 else Q+'Y45_dormitorios_modulo_montaje_capas_v02.png');Y33=cv2.imread('../ref/vig/tanda03-dormitorios/piezas/Y33_dormitorios_pared_capsulas_integradas.png');y3=lambda x0,y0,x1,y1:cv2.resize(Y33[int((y0-4)*2.048):int((y1-4)*2.048),int((x0-4)*2.048):int((x1-4)*2.048)],(384,384),interpolation=cv2.INTER_AREA);mo=lambda x0,y0,x1,y1:cv2.resize(M[y0*2:y1*2,x0*2:x1*2],(384,384),interpolation=cv2.INTER_AREA);T=cv2.imread('../ref/mejora2/piezas/Y28_atlas_materiales_taller.png');k=2048/1400
def sube(im,z):
    im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_LANCZOS4);return cv2.addWeighted(im,1.55,cv2.GaussianBlur(im,(0,0),2.2),-.55,0)
def costura(im,n):# funde los extremos para que repita
    r=im[:,:-n].astype(float);w=np.linspace(0,1,n)[None,:,None];r[:,:n]=im[:,-n:]*(1-w)+im[:,:n]*w;return r.astype('uint8')
t=lambda x0,y0,x1,y1:cv2.resize(T[int(y0*k)+3:int(y1*k)-3,int(x0*k)+3:int(x1*k)-3],(320,240),interpolation=cv2.INTER_AREA)
br=lambda im,g:(255*(im/255.)**g).astype('uint8')
P={'canto':br(cv2.resize(S50[118:472],(1470,254),interpolation=cv2.INTER_AREA),.85),'d0':mo(131,23,331,185),'d1':mo(339,23,541,185),'d2':mo(573,23,765,185),'d3':y3(291,254,490,456),'d4':y3(532,256,742,456),'d5':y3(783,256,974,455),'tubos':t(389,528,692,755),'persiana':t(70,528,372,755),'roja':t(709,288,1009,512),'chapa':t(70,44,372,271)}
for n in list(P):
    if n[0]=='d':P[n]=br(P[n],.72)
W=1536;at=Image.new('RGB',(W,2048));J={};x=y=2;f=0
for n,c in sorted(P.items(),key=lambda q:-q[1].shape[0]):
    o=Image.fromarray(c[...,::-1])
    if x+o.width+2>W:x=2;y+=f+4;f=0
    at.paste(o,(x,y));J[n]=[x,y,o.width,o.height];x+=o.width+4;f=max(f,o.height)
H=(y+f+7)//4*4;at=at.crop((0,0,W,H));at.save('a/fondos.webp',quality=80,method=6);J['_']=[W,H];json.dump(J,open('a/fondos.json','w'));at.save('/tmp/fo.jpg')
L=br(S51,.82);h=L.shape[0];n=24;q=L[:-n].astype(float);w=np.linspace(0,1,n)[:,None,None];q[:n]=L[-n:]*(1-w)+L[:n]*w;L=cv2.resize(q.astype('uint8'),(2048,512),interpolation=cv2.INTER_AREA);Image.fromarray(L[...,::-1]).save('a/libros.webp',quality=78,method=6);cv2.imwrite('/tmp/li.jpg',L);print(J)
