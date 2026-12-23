# Orion en volumen: piezas levantadas con las tres vistas del turnaround (píxeles) y pintadas con los trazos del propio dibujo
import cv2,numpy as np,pickle
from scipy.spatial import cKDTree
S=.001644;CX,CS,CB,Z0=181.5,447,699,1372  # metros por píxel; centro de frente, perfil y espalda; suelo
b=cv2.resize(cv2.imread('../ref/alta/01_protagonista_nilo/01_protagonista_nilo/ECOS_PROTA_01_turnaround_nilo.png'),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);mk=cv2.imread('mask4.png',0)
def rell(im,m):  # el fondo toma el color del borde más cercano, sin la línea de tinta
    m=cv2.erode(m,np.ones((7,7),np.uint8));_,l=cv2.distanceTransformWithLabels((m==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.where(m>0);lut=np.zeros((l.max()+1,2),int);lut[l[ys,xs]]=np.c_[ys,xs];q=lut[l];return im[q[...,0],q[...,1]]
B4=rell(b,mk).astype(np.float32)
def muestra(im,x,y):return cv2.remap(im,x.astype(np.float32),y.astype(np.float32),cv2.INTER_AREA if 0 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def tab(t):t=np.array(t,float);return lambda y:[np.interp(y,t[:,0],t[:,k]) for k in range(1,t.shape[1])]
PIEZAS=[]
def pieza(n,X,F,Y,tex,hueso=None,cerrada=True,cand=None,esp=False,**k):PIEZAS.append(dict(n=n,X=X,F=F,Y=Y,tex=tex,hueso=hueso,cerrada=cerrada,cand=cand,esp=esp,**k))
def anillo(a0,a1,f0,f1,nu,n=2.35):  # superelipse: ángulo 0 = delante, crece hacia x positiva
    t=np.linspace(0,2*np.pi,nu+1);s,c=np.sin(t),np.cos(t);r=(np.abs(s)**n+np.abs(c)**n)**(-1/n);return (a0+a1)/2+(a1-a0)/2*s*r,(f0+f1)/2+(f1-f0)/2*c*r
def tubo(T,ys,nu,n=2.35):
    f=tab(T);R=[anillo(*[q for q in f(y)],nu,n) for y in ys];return np.array([r[0] for r in R])-CX,np.array([r[1] for r in R])-CS,np.repeat(np.array(ys,float)[:,None],nu+1,1)
# ---- medidas [y, izquierda, derecha (frente), atrás, delante (perfil)]
TOR=[[474,132,231,398,470],[480,122,241,390,476],[487,104,259,382,480],[495,84,279,376,484],[503,74,289,371,487],[520,74,289,365,493],[540,79,284,362,501],[560,84,279,361,510],[580,88,275,362,516],[600,90,273,366,519],[620,92,271,371,520],[640,96,267,377,517],[660,105,258,384,514],[680,110,253,390,512],[700,111,252,394,511],[728,110,253,396,510],[745,108,255,393,509],[760,105,258,391,509],[780,99,264,390,509],[800,94,269,390,508],[820,90,273,392,507],[840,88,275,396,505],[856,92,271,402,500],[866,120,243,425,480]]
BRA=[[501,66,74,402,416],[504,59,82,392,428],[510,53,87,386,436],[520,49,90,381,445],[540,45,92,379,450],[560,42,92,379,449],[580,40,92,379,446],[600,39,92,379,443],[620,36,92,378,440],[640,33,91,378,438],[660,30,86,379,435],[680,24,80,381,434],[700,21,79,382,435],[720,19,78,383,437],[740,18,77,385,440],[760,18,74,388,443],[780,18,71,392,447],[800,19,69,394,449],[840,23,66,398,449]]
PIE=[[780,100,176,398,500],[800,95,178,396,502],[820,91,179,396,502],[840,87,180,398,501],[860,83,179,399,499],[880,81,176,399,498],[900,79,172,399,496],[920,77,168,398,494],[940,77,164,397,491],[960,78,160,398,485],[980,80,156,400,479],[1000,79,153,400,473],[1020,78,152,396,468],[1040,77,149,395,464],[1060,76,146,391,461],[1080,73,145,387,456],[1100,70,145,381,451],[1120,65,147,375,450],[1140,63,148,372,449],[1160,64,144,373,447],[1180,67,137,376,444],[1200,68,132,378,442],[1220,68,130,379,440],[1240,68,128,379,439],[1290,70,122,383,430]]
fT,fTo=tab(TOR),TOR
def sobreT(X,y,del_=1,n=2.35):  # superficie del torso delante (1) o detrás (-1)
    a0,a1,f0,f1=fT(y);u=np.clip(np.abs((X+CX-(a0+a1)/2)/((a1-a0)/2)),0,.999);return (f0+f1)/2-CS+del_*(f1-f0)/2*(1-u**n)**(1/n)
R=lambda a,b,d:list(np.linspace(a,b,int(round((b-a)/d))+1))
pieza('torso',*tubo(TOR,[474,480,487,495,503]+R(512,860,9.4)+[866],40),'torso',cand='torso')
_b=tubo(BRA,[501,504,510]+R(520,840,10),24,2.2)
pieza('brazo',*[np.r_[v[:1]*0+v[:1].mean()-(1 if i==2 else 0),v] for i,v in enumerate(_b)],'brazo',cand='brazo',esp=True)
pieza('pierna',*tubo(PIE,R(780,1290,11),28,2.2),'pierna',cand='pierna',esp=True)
def labio(X,F,Y,g,dentro=6):  # cierra una pieza hueca por los dos bordes
    c=X.mean(1,keepdims=True),F.mean(1,keepdims=True);e=lambda i:(X[i:i+1 or None]+(c[0][i:i+1 or None]-X[i:i+1 or None])*g,F[i:i+1 or None]+(c[1][i:i+1 or None]-F[i:i+1 or None])*g)
    a,z=e(0),e(-1);return np.r_[a[0],X,z[0]],np.r_[a[1],F,z[1]],np.r_[Y[:1]+dentro*.4,Y,Y[-1:]-dentro]
PUN=[[790,15,72,391,453],[800,15,72,390,454],[820,15,71,388,458],[838,16,71,388,460],[847,18,69,391,459]];pieza('puno',*labio(*tubo(PUN,[790,800,812,825,838,847],24,2.5),.13),'brazo','lowerarm',esp=True)
TOB=[[1246,64,130,376,443],[1252,60,131,373,445],[1268,57,132,370,444],[1284,58,131,369,440],[1294,62,129,372,434]];pieza('tobillera',*labio(*tubo(TOB,[1246,1252,1262,1273,1284,1294],24,2.6),.12),'pierna','calf',esp=True)
CIN=[[700,107,256,391,516],[704,106,257,390,517],[724,106,257,391,516],[729,107,256,393,514]];pieza('cinturon',*labio(*tubo(CIN,[699,704,714,724,729],40,2.5),.05,1),'torso','pelvis')
def domo(cx,cy,rx,ry,borde,cima,nr=7,na=24,e=2.6):  # rodillera y codera
    r=np.linspace(0,1,nr)[:,None]**.8;a=np.linspace(0,2*np.pi,na+1)[None];Y=cy+ry*r*np.cos(a)*-1;X=cx+rx*r*np.sin(a);t=(1-r**e)**.5;return X-CX,borde+(np.interp(Y,*zip(*cima))-borde)*t-CS,Y
pieza('rodillera',*domo(108.5,1049,30.5,55,430,[(994,462),(1005,474),(1020,479),(1040,480),(1060,478),(1080,470),(1104,452)]),'rodilla',{'thigh':.5,'calf':.5},esp=True)
x,f,y=domo(566-CB+CX,700,20,40,392,[(660,374),(675,370),(690,368),(710,370),(740,380)]);pieza('codera',x[:,::-1],f[:,::-1],y[:,::-1],'codo',{'upperarm':.45,'lowerarm':.55},esp=True)
# bota: anillos de talón a punta
fb=tab([[366,1346,1361,24],[369,1322,1366,29],[374,1298,1367,31],[384,1286,1367,33],[400,1282,1367,33],[420,1280,1363,32],[436,1279,1361,32],[450,1284,1366,33],[463,1295,1369,35],[478,1307,1370,37],[494,1316,1370,37],[508,1322,1370,34],[518,1331,1369,28],[525,1345,1366,18],[528,1355,1362,6]])
xs=[366,369,374,384,398,412,424,436,448,460,472,484,496,508,518,525,528];X=[];F=[];Y=[]
for p in xs:
    t0,t1,w=fb(p);t=np.linspace(0,2*np.pi,25);s,c=np.sin(t),np.cos(t);m=3.2;r=(np.abs(s)**m+np.abs(c)**m)**(-1/m);k=np.where(c>0,1-.32*np.clip(c*r,0,1)**1.5*min(1,(t1-t0)/60),1.);X.append(-88-3*(p-400)/100+w*s*r*k);Y.append((t0+t1)/2-(t1-t0)/2*c*r);F.append(np.full(25,p-CS+0.))
X,F,Y=map(np.array,(X,F,Y));o=lambda v:np.r_[v[:1]*0+v[:1].mean(),v,v[-1:]*0+v[-1:].mean()]
pieza('bota',o(X),o(F),o(Y),'bota',cand='bota',esp=True)
# bolsas del cinturón
def caja(x0,x1,f0,f1,y0,y1,q=5):
    t=np.linspace(0,2*np.pi,21);s,c=np.sin(t),np.cos(t);r=(np.abs(s)**5+np.abs(c)**5)**(-.2);ys=[y0,y0,y0+q,y1-q,y1,y1];g=[.0,.86,1,1,.86,0];return np.array([(x0+x1)/2+(x1-x0)/2*s*r*k for k in g])-CX,np.array([(f0+f1)/2+(f1-f0)/2*c*r*k for k in g])-CS,np.repeat(np.array(ys,float)[:,None],21,1)
pieza('bolsa',*caja(94,121,424,470,696,757),'bolsa','pelvis',esp=True);pieza('bolsilla',*caja(127,148,500,524,701,734),'torso','pelvis',esp=True)
# arnés: cinta con grosor que sube por el pecho, pasa el hombro y baja por la espalda
fr=[(138,703,9.5),(136,690,10),(133,660,10.5),(128,620,11.5),(122,580,12.5),(118,545,13),(117,520,13),(117,500,13),(117,488,12.5)];at=[(633,488,12.5),(641,505,13),(647,522,13),(653,550,12.5),(660,600,12),(666,650,11),(669,690,10),(670,703,10)]
C=[];
for x,y,w in fr:C.append((x-CX,sobreT(x-CX,y)+4,y,w))
for k in(.7,.35,0,-.35,-.7):C.append((-64.8,CS*0+(-12+26*k*1.2),479-7*(1-k*k),12.5))
for x,y,w in at:C.append((x-CB,sobreT(x-CB,y,-1)-4,y,w))
C=np.array(C);from scipy.interpolate import make_interp_spline as mis;_t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C[:,:3],axis=0),axis=1))];C=mis(_t,C,3)(np.linspace(0,_t[-1],40));d=np.gradient(C[:,1:3],axis=0);N=np.c_[-d[:,1],d[:,0]];N/=np.linalg.norm(N,axis=1)[:,None]+1e-9
if N[5,0]<0:N=-N
X=[];F=[];Y=[]
for q,h in((-1,-3),(-1,1.6),(-.82,2.6),(0,2.8),(.82,2.6),(1,1.6),(1,-3)):X.append(C[:,0]+q*C[:,3]);F.append(C[:,1]+N[:,0]*h);Y.append(C[:,2]+N[:,1]*h)
pieza('arnes',np.array(X).T,np.array(F).T,np.array(Y).T,'arnes',cerrada=False,cand='torso',esp=True)
# cuello alto abierto, cuello interior y cuello
nu=36;t=np.linspace(0,1,nu+1);X=[];F=[];Y=[];cb=lambda p,a,c,e:np.where(np.cos(p)>0,c+(e-c)*np.cos(p)**2,c+(a-c)*np.cos(p)**2)
for lado,vs in((1,(0,.25,.5,.75,1)),(0,(1,.75,.5,.25,0))):
    for v in vs:
        p0=np.radians(12+24*v);p=p0+(2*np.pi-2*p0)*t;g=0 if lado else 3.2;a=53+5*v-g;bq=47-2*v-g;y=cb(p,481,477,514)*(1-v)+cb(p,443,448,463)*v;X.append(a*np.sin(p));F.append(-11-1*v+bq*np.cos(p));Y.append(y)
pieza('solapa',np.array(X),np.array(F),np.array(Y),'solapa',{'spine_03':.7,'neck_01':.3},cerrada=False)
pieza('cuelloint',*tubo([[458,150,213,424,482],[470,150,213,424,486],[500,148,215,424,487],[520,146,217,424,484]],[458,464,475,488,504,520],24),'cuelloint',{'spine_03':.5,'neck_01':.5})
pieza('cuello',*tubo([[425,152,211,404,470],[450,156,207,412,470],[475,158,205,425,472]],[425,440,455,475],20),'cuello',{'neck_01':.6,'Head':.4})
if __name__=='__main__':
    for q in PIEZAS:print(q['n'],q['X'].shape)
