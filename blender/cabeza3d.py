# cabeza de Orion: cara, casquete de pelo, mechones y auriculares. Mismas unidades que cuerpo3d.py
from cuerpo3d import *
im7=cv2.imread('../ref/azotea/07_cabeza_orion_3vistas_v02.png');m7=(np.abs(im7.astype(int)-np.median(im7[5:120].reshape(-1,3),0)).max(2)>30).astype(np.uint8);m7=cv2.morphologyEx(m7,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8));m7=cv2.morphologyEx(m7,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))*255
C7=im7.copy()
# cara limpia: fuera micrófono y mechas de los lados
q=np.zeros(m7.shape,np.uint8);cv2.fillPoly(q,[np.array([(1500,560),(1548,585),(1580,640),(1640,680),(1640,725),(1560,735),(1480,700)])],255);q[555:640,1500:1572]=255;q[555:660,1792:1880]=255
piel=np.array([112,205,255.]);C7=C7.astype(np.float32);Q=cv2.GaussianBlur(q,(0,0),5)[...,None]/255.;C7=C7*(1-Q)+piel*Q
P7=rell(np.clip(C7,0,255).astype(np.uint8),m7).astype(np.float32);K=3.56
v7f=lambda X,Y:muestra(P7,1705+X*K,540+(Y-389)*K);v7b=lambda X,Y:muestra(P7,1030-X*K,540+(Y-389)*K);v7t=lambda X,F:muestra(P7,352+X*K,590+(F+CS-434)*K)
# ---- cara
PER=[[338,494],[355,499],[370,501.5],[378,501.5],[385,500],[392,503.5],[398,507.5],[403,511.5],[406,511],[409,507],[412,502.5],[415,501.5],[418,503],[420.5,500],[422.5,499],[426,500],[431,496],[437,496.5],[443,496],[448,492],[452,484],[456,474]]
BAS=[[338,494],[370,501],[385,500],[400,501.5],[415,501],[431,496.5],[443,496],[448,492],[452,484],[456,474]]
ANC=[[338,40],[360,44],[380,43.5],[400,41.5],[415,38.5],[425,34.5],[433,29.5],[440,23.5],[446,17],[451,10],[456,3]];ATR=[[338,440],[425,440],[436,448],[446,462],[456,470]]
ys=np.r_[np.linspace(338,378,6),np.linspace(382,398,7),np.linspace(400,430,17),np.linspace(433,456,9)];u=np.linspace(-1,1,37);u=np.sign(u)*np.abs(u)**1.25
i=lambda T,y:np.interp(y,*zip(*T));Y=np.repeat(ys[:,None],37,1);w=i(ANC,ys)[:,None];fr=i(BAS,ys)[:,None]-CS;at=i(ATR,ys)[:,None]-CS;XF=w*u;cu=(1-np.abs(u)**2.5)**.42;FF=at+(fr-at)*cu
sg=np.interp(ys,[385,400,406,411,416,430,456],[4.2,4.6,6.2,8.5,10,13,16])[:,None];FF+=(i(PER,ys)-i(BAS,ys))[:,None]*np.exp(-(XF/sg)**2);FF-=2.2*np.exp(-((np.abs(XF)-20)/9)**2-((Y-389)/6)**2)
pieza('cara',XF,FF,Y,'cara',{'Head':1},cerrada=False)
# ---- casquete de pelo
PEL=[[283,172,196,450,474],[285,160,208,432,490],[290,145,222,415,505],[300,132,232,402,514],[310,124,238,396,518],[320,119,243,391,520],[335,115,247,386,521],[350,114,249,382,519],[362,115,249,380,512],[375,117,247,380,500],[390,120,243,381,480],[405,123,239,385,470],[425,129,233,392,456],[442,136,226,398,450]]
BOR=[(-180,441),(-150,441),(-120,438),(-105,426),(-92,414),(-80,407),(-66,402),(-52,390),(-42,376),(-33,366),(-20,364),(-8,360),(4,356),(12,352),(20,340),(27,341),(33,356),(42,374),(52,390),(66,402),(80,407),(92,414),(105,426),(120,438),(150,441),(180,441)]
fP=tab(PEL);nt=48;tt=np.linspace(-np.pi,np.pi,nt+1);yb=np.interp(np.degrees(tt),*zip(*BOR));nf=18;vv=np.linspace(0,1,nf)**1.35
def pelo(y,t,o=0):a0,a1,f0,f1=fP(y);s,c=np.sin(t),np.cos(t);r=(np.abs(s)**2.2+np.abs(c)**2.2)**(-1/2.2);return (a0+a1)/2-CX+((a1-a0)/2+o)*s*r,(f0+f1)/2-CS+((f1-f0)/2+o)*c*r
Y=283+(yb[None]-283)*vv[:,None];X,F=pelo(Y,tt[None]);X[0]=X[0].mean();F[0]=F[0].mean()
g=X[-1:]*.86,F[-1:]*.86+2;pieza('pelo',np.r_[X,g[0]],np.r_[F,g[1]],np.r_[Y,Y[-1:]-6],'pelo',{'Head':1},abre=1)
# ---- mechones
def del_(x,y,o):  # punto del casquete visto de frente
    a0,a1,f0,f1=fP(y);u=np.clip(abs((x-(a0+a1)/2)/((a1-a0)/2+o)),0,.98);return (f0+f1)/2+((f1-f0)/2+o)*(1-u**2.2)**(1/2.2)
MEC=[]
for p,w in [([(200,318),(182,348),(176,379)],13),([(192,316),(168,344),(161,377)],13),([(184,314),(155,344),(149,380)],13),([(176,312),(142,342),(140,384)],14),([(165,312),(131,342),(131,390)],14),([(206,322),(197,350),(193,373)],10),([(212,322),(221,350),(223,380)],12),([(216,322),(233,348),(234,388)],14)]:MEC.append(([(x-CX,del_(x,y,4+3*k)-1.5*k*k,y) for k,(x,y) in enumerate(p)],w))
E3=[((38,492,322),(46,502,296),(18,499,272),15),((46,490,324),(56,495,303),(46,490,282),12),((50,484,326),(64,489,314),(62,494,294),11),((50,480,326),(73,487,322),(80,490,348),14),((38,500,320),(40,524,320),(34,535,350),14),((24,502,318),(24,520,317),(20,524,300),10),((10,474,300),(-2,486,286),(-18,480,277),14),((-2,430,300),(-4,412,288),(-6,404,283),16),((-20,418,304),(-26,402,297),(-30,388,300),15),((-14,470,298),(-38,470,287),(-58,466,297),11),((10,440,292),(-10,420,280),(-34,402,300),14),((26,430,296),(38,412,294),(48,394,306),16),
((-44,414,344),(-66,394,362),(-85,372,354),17),((-44,410,354),(-67,390,370),(-87,366,364),16),((-42,406,364),(-64,386,380),(-81,366,393),16),((-42,404,378),(-60,388,394),(-73,374,407),15),((46,430,322),(70,420,344),(78,404,374),17),((44,414,342),(66,392,360),(77,368,352),16),((42,408,362),(63,386,380),(70,366,394),16),((42,404,378),(58,388,396),(64,376,412),14)]
for s in(-1,1):E3+=[((s*46,406,418),(s*53,391,433),(s*56,379,424),11),((s*38,402,424),(s*45,390,440),(s*52,386,444),11),((s*52,456,378),(s*50,458,398),(s*46,473,405),10),((s*52,450,386),(s*50,449,410),(s*47,455,426),11),((s*50,438,410),(s*50,434,432),(s*54,428,446),13)]
rn=np.random.default_rng(7)
for fila,(y0,L,k) in enumerate(((396,40,7),(410,36,8))):
    for x in np.linspace(-44,44,k)+rn.uniform(-3,3,k):j=rn.uniform(-1,1,3);E3.append(((x*.9,408+abs(x)*.25,y0),(x*1.02+2*j[0],391+abs(x)*.22,y0+L*.55),(x*1.12+7*j[1],385+abs(x)*.2+5*j[2],y0+L+5*j[0]),17+3*j[2]))
# capas sobre el casquete: caen desde el remolino hacia los lados y la espalda
def sup(g,y,o):X,F=pelo(np.array(float(y)),np.radians(g),o);return (float(X),float(F)+CS,y)
for y0,L,gs in((288,46,range(-170,-40,19)),(290,44,range(62,180,20)),(326,50,[-172,-150,-128,-108,108,128,150,172]),(306,48,[-160,-138,-116,-94,-72,96,118,140,162])):
    for g in gs:j=rn.uniform(-1,1,4);y1=y0+4*j[0];l=L+7*j[1];q=9*np.sign(g)*-1+6*j[2];E3.append((sup(g+q,y1,-1.5),sup(g,y1+l*.5,2.2+j[3]),sup(g-q*.8,y1+l,3.5+1.5*j[3]),19+3*j[2]))
for p,w in(([(24,316),(0,299),(-36,303)],17),([(22,318),(-8,306),(-48,322)],17),([(20,311),(-2,293),(-26,289)],16),([(26,312),(20,295),(4,286)],15),([(30,314),(38,298),(38,289)],14),([(32,318),(50,306),(56,318)],14)):E3.append(tuple((x,del_(x+CX,y,1+3.5*k),y-2*k) for k,(x,y) in enumerate(p))+(w,))
for *p,w in E3:MEC.append(([(a,b,c) for a,b,c in p],w))
cen=np.array([0,447.,362.]);n=11;X=[];F=[];Y=[]
for p,w in MEC:
    p=np.array(p,float);t=np.linspace(0,1,n)[:,None];c=2*p[1]-(p[0]+p[2])/2;B=(1-t)**2*p[0]+2*t*(1-t)*c+t*t*p[2];d=np.gradient(B,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];r=B-cen;r/=np.linalg.norm(r,axis=1)[:,None];l=np.cross(d,r);l/=np.linalg.norm(l,axis=1)[:,None]+1e-6;h=np.cross(l,d);t=t[:,0];W=w*.62*np.minimum(1,(t+.12)*2.4)*(1-t**2.2)**.8+.15
    G=[(-1,-.1),(-.55,.42),(0,.62),(.55,.42),(1,-.1),(0,-.35),(-1,-.1)];q=np.array([B+l*(a*W)[:,None]+h*(b*W)[:,None] for a,b in G]).transpose(1,0,2);X.append(q[...,0]);F.append(q[...,1]-CS);Y.append(q[...,2])
MX=X,F,Y
for k in range(len(X)):pieza('mechon',X[k],F[k],Y[k],'mechon',{'Head':1},reusa=k>0)
# ---- auriculares: copa, aro y micrófono
r=np.linspace(0,1,7)[:,None]**.75;a=np.linspace(0,2*np.pi,25)[None];s,c=np.sin(a),np.cos(a);k=(np.abs(s)**3.2+np.abs(c)**3.2)**(-1/3.2);Fc=434+17.5*r*s*k-CS;Yc=386-26*r*c*k;Xc=-(54+15*(1-r**3.4)**.5)-0*Yc;o=lambda v,e:np.r_[v,e]
pieza('copa',o(Xc,Xc[-1:]+9),o(Fc,Fc[-1:]*.9-1.3),o(Yc,Yc[-1:]*.96+15),'copa',{'Head':1},esp=True)
t=np.linspace(-1,1,33);an=t*np.radians(97);XB=69*np.sin(an);YB=356-73*np.cos(an)**.9999 if 0 else 352-70*np.cos(an);X=[];F=[];Y=[]
for q,h in((-3.4,-1),(-3.4,2),(3.4,2),(3.4,-1)):X.append(XB+np.sin(an)*h);Y.append(YB-np.cos(an)*h);F.append(np.full(33,437.-CS+q))
pieza('aro',np.array(X).T,np.array(F).T,np.array(Y).T,'negro',{'Head':1},cerrada=False)
B=np.array([(-62,440,400),(-59,447,408),(-52,457,416),(-41,468,422),(-31,478,426.5),(-28.5,480,427),(-28,481,427),(-24,488,428.5),(-23,490,428.7)],float);rr=np.array([3.4,2.4,1.7,1.5,1.5,1.6,3.3,3.2,.5]);d=np.gradient(B,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];l=np.cross(d,[0,0,1.]);l/=np.linalg.norm(l,axis=1)[:,None];h=np.cross(l,d);a=np.linspace(0,2*np.pi,9)
q=np.array([B+l*(rr*np.cos(x))[:,None]+h*(rr*np.sin(x))[:,None] for x in a]).transpose(1,0,2);pieza('micro',q[...,0],q[...,1]-CS,q[...,2],'micro',{'Head':1})
