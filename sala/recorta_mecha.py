# láminas del mecha de Iván en alta (PROTA_06, v03 lateral puro; mano cerrada de la v02) -> atlas sin fondo y mapa de relieve
from PIL import Image
import numpy as np,json
from scipy import ndimage as nd
A=Image.open('../ref/alta/01_protagonista_nilo/01_protagonista_nilo/ECOS_PROTA_06_mecha_despiece_lateral.png').convert('RGB');V=Image.open('../ref/mecha/contacto_recortes_mecha_v02.jpg').convert('RGB')
def limpia(a,m):
    al=np.clip(nd.gaussian_filter(nd.binary_erosion(m,iterations=1).astype(float),.8)*1.15,0,1)*255
    d,(iy,ix)=nd.distance_transform_edt(~nd.binary_erosion(m,iterations=3),return_indices=True);a=a[iy,ix]*(d>0)[...,None]+a*(d==0)[...,None]
    o=Image.fromarray(np.dstack([a,al]).astype('uint8'));return o.crop(o.getchannel('A').point(lambda v:255*(v>90)).getbbox())
def liso(c,bg=(244,243,238)):
    # fondo casi blanco como el marfil del mecha: se llena desde fuera y lo frena la línea negra
    a=np.asarray(c).astype(int);g=np.abs(a-np.array(bg)).max(2)<6;g=nd.binary_erosion(g,iterations=1,border_value=1);lb,n=nd.label(g);b=set(lb[0])|set(lb[-1])|set(lb[:,0])|set(lb[:,-1]);b.discard(0);f=nd.binary_dilation(np.isin(lb,list(b)),iterations=3);m=nd.gaussian_filter((~f).astype(float),1.6)>.5;lb,n=nd.label(m);t=nd.sum(m,lb,range(1,n+1));m=np.isin(lb,[i+1 for i in range(n) if t[i]>t.max()*.03]);m=nd.binary_fill_holes(m);return limpia(a,m)
def corta(c,k=1):
    if k!=1:c=c.resize((round(c.width*k),round(c.height*k)),Image.LANCZOS)
    a=np.asarray(c).astype(int);sat=a.max(2)-a.min(2);l=a.mean(2);g=(sat<13)&(l>128)&(l<216)
    g=nd.binary_closing(np.pad(g,4,constant_values=True),iterations=2)[4:-4,4:-4]&(sat<16)&(l>124)&(l<219)
    lb,n=nd.label(g);t=nd.sum(g,lb,range(1,n+1));bor=set(lb[0])|set(lb[-1])|set(lb[:,0])|set(lb[:,-1])
    f=np.isin(lb,[i for i in range(1,n+1) if i in bor or t[i-1]>700]);m=nd.binary_opening(~f);lb,n=nd.label(m);t=nd.sum(m,lb,range(1,n+1));m=np.isin(lb,[i+1 for i in range(n) if t[i]>t.max()*.02]);m=nd.binary_closing(np.pad(m,14),iterations=5)[14:-14,14:-14];lb,n=nd.label(~m);t=nd.sum(~m,lb,range(1,n+1));m|=np.isin(lb,[i+1 for i in range(n) if t[i]<900])
    al=np.clip(nd.gaussian_filter(nd.binary_erosion(m,iterations=1).astype(float),.8)*1.15,0,1)*255
    # el borde toma el color de dentro, para que no asome el gris de los cuadros
    d,(iy,ix)=nd.distance_transform_edt(~nd.binary_erosion(m,iterations=3),return_indices=True);a=a[iy,ix]*(d>0)[...,None]+a*(d==0)[...,None]
    o=Image.fromarray(np.dstack([a,al]).astype('uint8'));return o.crop(o.getchannel('A').point(lambda v:255*(v>90)).getbbox())
N=['cabeza','cuello','torso','mochila','abdomen','cintura','pelvis','ala','hombro','biceps','codo','antebrazo','muneca','_','_','_','_','_','_','_','muslo','rodilla','espinilla','tobillo','pie']
P={}
S=[['abdomen','ala','antebrazo','biceps','codo','hombro'],['','muneca'],['','','cabeza','canon','cintura','cuello'],['empunadura','escudo','mochila','pelvis','espinilla','muslo'],['pie','rodilla','tobillo'],['','','','torso']]
Y=[80,540,1000,1450,1920,2370]
for j,f in enumerate(S):
    for i,n in enumerate(f):
        if n and n not in('canon','empunadura','escudo'):P[n]=liso(A.crop((i*420+6,Y[j],i*420+416,Y[j]+(384 if j!=3 else 390))))
B=Image.open('../ref/alta/05_transformacion_armadura_A/05_transformacion_armadura_A/ECOS_ARMADURA_A03_despiece_sobre_cuerpo.png').convert('RGB');f=2800/2156
for n,b in(('cabeza',(112,156,288,396)),('mochila',(406,110,582,428)),('ala',(156,460,708,755)),('torso',(1550,110,1868,490))):P[n]=liso(B.crop([round(v*f) for v in b]),B.getpixel((40,1500)))
P['ala']=P['ala'].transpose(Image.FLIP_LEFT_RIGHT)
P={n:(o if o.height<=420 else o.resize((round(o.width*420/o.height),420),Image.LANCZOS)) for n,o in P.items()}
P['mano']=corta(V.crop((2,566,256,820)),1.3)
W=1024;at=Image.new('RGBA',(W,2048));x=y=4;f=0;J={}
for n,o in sorted(P.items(),key=lambda t:-t[1].height):
    if x+o.width+6>W:x=4;y+=f+8;f=0
    at.paste(o,(x,y));J[n]=[x,y,o.width,o.height];x+=o.width+8;f=max(f,o.height)
H=(y+f+7)//4*4;at=at.crop((0,0,W,H));print(at.size,J)
al=np.asarray(at.getchannel('A'))/255.;L=np.asarray(at.convert('L'))/255.
d=nd.distance_transform_edt(al>.5);h=np.sqrt(np.minimum(d,42)/42)*30;h=nd.gaussian_filter(h,3)+nd.gaussian_filter(L*al,1)*2.2
gy,gx=np.gradient(h);nz=np.ones_like(h);q=np.sqrt(gx**2+gy**2+1);nm=np.dstack([-gx/q,gy/q,nz/q])*.5+.5
Image.fromarray((nm*255).astype('uint8')).resize((W//2,H//2),Image.LANCZOS).save('a/mecha_n.webp',quality=82)
at.save('a/mecha.webp',quality=88,method=6);J['_']=[W,H];json.dump(J,open('a/mecha.json','w'))
v=Image.new('RGB',at.size,(120,20,130));v.paste(at,(0,0),at);v.save('/tmp/mecha.jpg',quality=90)
