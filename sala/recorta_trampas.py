# lámina E04 -> atlas de trampas y objetos sin fondo
import cv2,numpy as np,json
from PIL import Image
S=cv2.imread('../ref/alta/03_enemigos_trampas/03_enemigos_trampas/ECOS_ENEMIGO_E04_trampas_props_estados.png')
def c(x0,y0,x1,y1,quita=[],k=1,hueco=1500):
    m=8;im=S[y0-m:y1+m,x0-m:x1+m];im=cv2.copyMakeBorder(im,2,2,2,2,cv2.BORDER_REPLICATE);bg=np.array([224,241,247]);d=np.abs(im.astype(int)-np.median(S[5:30,5:30].reshape(-1,3),0)).max(2);f=(d<20).astype(np.uint8);n,l,s,_=cv2.connectedComponentsWithStats(f);b=set(np.r_[l[0],l[-1],l[:,0],l[:,-1]]);b.discard(0);q=np.isin(l,[i for i in range(1,n) if i in b or s[i,4]>hueco]);q=cv2.dilate(q.astype(np.uint8),np.ones((3,3)));q[:m+1]=1;q[-m-1:]=1;q[:,:m+1]=1;q[:,-m-1:]=1
    g=1-q
    for a in quita:g[a[1]-y0+m+2:a[3]-y0+m+2,a[0]-x0+m+2:a[2]-x0+m+2]=0
    n,l,s,_=cv2.connectedComponentsWithStats(g.astype(np.uint8));g=np.isin(l,[i for i in range(1,n) if s[i,4]>400]).astype(np.uint8);al=cv2.GaussianBlur(g*255.,(0,0),.7);o=Image.fromarray(np.dstack([im[...,::-1],al]).astype('uint8')).crop((m+2,m+2,m+2+x1-x0,m+2+y1-y0));return o if k==1 else o.resize((round(o.width*k),round(o.height*k)),Image.LANCZOS)
P={'marco':c(28,32,376,590,[(105,188,297,556)]),'maza':c(503,384,680,614,hueco=60),'emisorA':c(1110,55,1350,184),'emisorB':c(1120,549,1340,670),'plataf':c(727,988,1656,1098),'gancho':c(926,893,988,1008),'bidon':c(398,750,662,1106),'cuba':c(1388,566,2018,670)}
W=1024;at=Image.new('RGBA',(W,1200));J={};x=y=4;f=0
for n,o in sorted(P.items(),key=lambda t:-t[1].height):
    if x+o.width+4>W:x=4;y+=f+6;f=0
    at.paste(o,(x,y));J[n]=[x,y,o.width,o.height];x+=o.width+6;f=max(f,o.height)
H=(y+f+7)//4*4;at=at.crop((0,0,W,H));at.save('a/trampas.webp',quality=86,method=6);J['_']=[W,H];json.dump(J,open('a/trampas.json','w'));print(J);v=Image.new('RGB',at.size,(120,20,130));v.paste(at,(0,0),at);v.save('/tmp/tr.jpg')
