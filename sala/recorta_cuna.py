# láminas Y65-Y68 y Y72 -> fondo, canto, plataforma y cristales de La Cuna (solo partes frontales)
import cv2,numpy as np,json
from PIL import Image
D='../ref/cuna/';L=lambda n:cv2.imread(D+n);k=2048/1100
br=lambda im,g:(255*(im/255.)**g).astype('uint8')
W=L('Y65_cuna_pared_costillas_cristal.png');m=np.zeros(W.shape[:2],np.uint8)
for x0,y0,x1,y1 in((338,536,378,592),(402,532,444,566)):m[int(y0*k):int(y1*k),int(x0*k):int(x1*k)]=255# figuras pintadas de escala
W=cv2.inpaint(W,m,9,cv2.INPAINT_TELEA);W=cv2.resize(W,(1536,864),interpolation=cv2.INTER_AREA);Image.fromarray(br(W,.82)[...,::-1]).save('a/cuna1.webp',quality=76,method=6)
C=cv2.resize(L('Y72_arena_final_cuna_vacia_escala.png'),(1280,720),interpolation=cv2.INTER_AREA);m=np.zeros(C.shape[:2],np.uint8);m[430:640,0:140]=0
g=C.copy();q=np.zeros(C.shape[:2],np.uint8);q[425:580,40:130]=255;q[0:40,0:50]=255;C=cv2.inpaint(C,q,7,cv2.INPAINT_TELEA);Image.fromarray(br(C,.85)[...,::-1]).save('a/cuna2.webp',quality=74,method=6)
F=L('Y66_cuna_suelo.png')[int(402*k):int(618*k)];n=60;f=F[:,:-n].astype(float);w=np.linspace(0,1,n)[None,:,None];f[:,:n]=F[:,-n:]*(1-w)+F[:,:n]*w;F=br(cv2.resize(f.astype('uint8'),(1532,310),interpolation=cv2.INTER_AREA),.75)
P=L('Y67_cuna_plataformas_ancladas_cables_pistones.png');pol=np.array([(62,108),(70,104),(428,103),(436,116),(456,122),(468,136),(460,146),(438,164),(330,170),(60,166),(26,146),(24,132),(36,116)])*k
x0,y0,x1,y1=[int(v*k) for v in(14,96,486,176)];c=P[y0:y1,x0:x1];a=np.zeros(c.shape[:2],np.uint8);cv2.fillPoly(a,[(pol-[x0,y0]).astype(np.int32)],255);R={'plat':Image.fromarray(np.dstack([br(c,.72)[...,::-1],cv2.GaussianBlur(a,(0,0),1)]))}
O=L('Y68_cuna_props_separados.png')
def suelta(b,corta=None):
    x0,y0,x1,y1=[int(v*k) for v in b];c=O[y0:y1,x0:x1];bg=np.median(O[5:60,400:900].reshape(-1,3),0);d=np.abs(cv2.GaussianBlur(c,(0,0),1).astype(int)-bg).max(2);f=(d>26).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((9,9)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+np.argmax(s[1:,4])).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(1-f);f[np.isin(l,[i for i in range(1,n) if s[i,4]<4000])]=1
    if corta:q=np.zeros_like(f);cv2.fillPoly(q,[((np.array(corta)-[b[0],b[1]])*k).astype(np.int32)],1);f&=q
    o=Image.fromarray(np.dstack([br(c,.85)[...,::-1],cv2.GaussianBlur(f*255.,(0,0),1)]).astype('uint8'));return o.crop(Image.fromarray(f*255).getbbox())
R['cristal']=suelta((34,14,186,220),[(34,14),(186,14),(186,130),(166,138),(150,162),(140,180),(132,200),(110,204),(70,190),(40,176)]);R['tubo']=suelta((676,44,816,310))
A=1536;at=Image.new('RGBA',(A,1600));J={};x=y=2;h=0;R['canto']=Image.fromarray(F[...,::-1]).convert('RGBA')
for n,o in sorted(R.items(),key=lambda t:-t[1].height):
    if n=='plat':o=o.resize((900,round(900*o.height/o.width)),Image.LANCZOS)
    if n in('cristal','tubo'):o=o.resize((round(o.width*380/o.height),380),Image.LANCZOS)
    if x+o.width+2>A:x=2;y+=h+4;h=0
    at.paste(o,(x,y));J[n]=[x,y,o.width,o.height];x+=o.width+4;h=max(h,o.height)
H=(y+h+7)//4*4;at=at.crop((0,0,A,H));at.save('a/cunao.webp',quality=82,method=6);J['_']=[A,H];json.dump(J,open('a/cunao.json','w'));print(J);v=Image.new('RGB',at.size,(60,150,90));v.paste(at,(0,0),at);v.save('/tmp/co.jpg')
