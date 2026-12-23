# piezas de las láminas de Iván -> atlas con fondo transparente. Cada pieza queda con el cuerpo mirando a la derecha y la articulación de arriba arriba.
from PIL import Image,ImageDraw
import numpy as np,json
from scipy import ndimage as nd
A=Image.open('../ref/orion_L_v03.png').convert('RGB');D=Image.open('../ref/orion_D01-D04.png').convert('RGB');print(A.size,D.size)
def pieza(im,b,trans=False,fondo=True,k=3,lum=243):
    c=im.crop(b);c=c.resize((c.width*k,c.height*k),Image.LANCZOS);a=np.asarray(c).astype(int)
    if fondo:
        cl=(a.min(2)>lum)&(a.max(2)-a.min(2)<26);l,n=nd.label(cl);bor=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);bor.discard(0);m=~np.isin(l,list(bor))
        m=nd.binary_opening(nd.binary_closing(np.pad(m,20),iterations=9)[20:-20,20:-20] if lum>230 else m,iterations=3);l,n=nd.label(m);t=nd.sum(m,l,range(1,n+1));m=l==(1+int(np.argmax(t)));m=nd.binary_fill_holes(m)
        al=nd.gaussian_filter(nd.binary_erosion(m,iterations=1).astype(float),.8)*255
    else:al=np.full(a.shape[:2],255.)
    o=Image.fromarray(np.dstack([a.astype('uint8'),al.astype('uint8')]));o=o.crop(o.getchannel('A').point(lambda v:255*(v>60)).getbbox())
    return o.transpose(Image.TRANSPOSE) if trans else o
P={'cabeza':pieza(A,(856,58,984,186),k=4,lum=215),'casco':pieza(A,(992,82,1054,164),k=4,lum=215),'torso':pieza(A,(1056,62,1172,229)),'brazo':pieza(A,(1180,90,1311,158),True),'ante':pieza(A,(1325,103,1461,158),True),'mano':pieza(A,(1471,107,1546,173),True),
 'pelvis':pieza(A,(869,212,970,412)),'muslo':pieza(A,(1204,199,1292,409)),'musloF':pieza(A,(1338,204,1422,406)),'tibia':pieza(A,(1028,402,1099,551)),'bota':pieza(A,(1149,400,1278,557)),
 'brazoF':pieza(A,(1161,744,1206,912),k=3),'frente':pieza(D,(84,120,168,236),fondo=False),'espalda':pieza(D,(524,120,606,236),fondo=False)}
# auriculares sobre la cabeza, en el sitio de L01
h=P['cabeza'];c=P.pop('casco');c=c.resize((round(h.width*.40),round(h.width*.40*c.height/c.width)),Image.LANCZOS);h.alpha_composite(c,(round(h.width*.36),round(h.height*.27)))
print({n:o.size for n,o in P.items()});W=1024;at=Image.new('RGBA',(W,1152));x=y=f=4;J={};x=4;y=4;f=0
for n,o in sorted(P.items(),key=lambda t:-t[1].height):
    s=min(1,(440 if n=='cabeza' else 330)/o.height);o=o.resize((round(o.width*s),round(o.height*s)),Image.LANCZOS)
    if x+o.width+6>W:x=4;y+=f+8;f=0
    if n!='cabeza':q=Image.new('RGBA',o.size,(236,236,234,255));q.alpha_composite(o);q2=q
    at.paste(o if n=='cabeza' else q2,(x,y));f=max(f,o.height);a=np.asarray(o.getchannel('A'))>150
    fi=[];N=32
    for i in range(N):
        r=np.where(a[min(o.height-1,int((i+.5)*o.height/N))])[0];fi.append([int(r[0])+3,int(r[-1])-3] if len(r)>8 else None)
    for i in range(N):
        if fi[i] is None:fi[i]=next((fi[j] for d in range(N) for j in(i-d,i+d) if 0<=j<N and fi[j]),[0,o.width])
    co=[]
    for i in range(N):
        r=np.where(a[:,min(o.width-1,int((i+.5)*o.width/N))])[0];co.append([int(r[0])+3,int(r[-1])-3] if len(r)>8 else [o.height//2,o.height-1])
    J[n]={'x':x,'y':y,'w':o.width,'h':o.height,'f':fi,'c':co};x+=o.width+8
print(y+f);at.save('a/orion.webp',quality=90,method=6);json.dump(J,open('a/orion.json','w'))
v=Image.new('RGB',(W,1152),(60,20,80));v.paste(at,(0,0),at);v.save('/tmp/atlas.jpg',quality=90)
