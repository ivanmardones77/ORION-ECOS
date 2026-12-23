# cabeza de Ada (se ejecuta dentro de ada3d.py). Medidas en píxeles de ADA01: x de frente, f de perfil (mira a la derecha), y de perfil
A1=cv2.imread('../ref/vig/ada-cara/piezas/ADA01_turnaround_cabeza.png').astype(np.float32);A3=cv2.imread('../ref/vig/ada-cara/piezas/ADA03_atlas_blendshape_uv.png').astype(np.float32);A7=cv2.imread('../ref/lat/piezas/ADA07_atlas_blendshape_lateral_v02.png',-1);A5=cv2.imread('../ref/lat/piezas/ADA05_expresiones_perfil_puro_12_v02.png',-1)
KH=.4625;hx=lambda x:CX+(x-275)*KH;hf=lambda f:1068+(f-1275)*KH;hy=lambda y:205+(y-643)*KH;yf=lambda y:237+(y-237)*1.028   # yf: la misma altura en el dibujo de frente
aP=lambda P:(P[...,0]/S/KH+275,(CS-P[...,1]/S-1068)/KH+1275,(Z0-P[...,2]/S-205)/KH+643)   # metros → ADA01
i2=lambda T,y:np.interp(y,*zip(*T));PIEL,PSOM,PENU=np.array([150,205,248.]),np.array([92,146,212.]),np.array([44,30,8.])
# de ADA01 (relativo a la nariz, a hacia atrás) a los perfiles que miran a la izquierda, girados unos 7 grados
lat=lambda a,b,nx,ny,s:(nx+s*(.9925*a+.122*b),ny+s*(-.122*a+.9925*b))
def limpio(I,alfa=226):al=I[...,3:].astype(np.float32)/255;return I[...,:3]*al+np.array([226,238,246.])*(1-al)
# ---- cara
PER=[[290,1380],[318,1410],[345,1434],[370,1443],[400,1447],[425,1447],[450,1441],[466,1440],[480,1444],[495,1454],[510,1468],[521,1478],[528,1475],[535,1462],[543,1450],[550,1449],[561,1452],[570,1451],[577,1444],[585,1447],[593,1446],[602,1438],[612,1438],[624,1439],[634,1433],[641,1420],[646,1396],[650,1360]]
BAS=[[290,1380],[318,1410],[345,1434],[370,1443],[400,1446],[450,1441],[480,1441],[520,1445],[550,1447],[577,1444],[602,1438],[624,1438],[634,1432],[641,1420],[646,1396],[650,1360]]
ANC=[[290,70],[330,92],[380,108],[430,111],[480,110],[520,107],[545,101],[570,91],[590,79],[606,66],[620,52],[632,38],[641,25],[646,14],[650,4]];ATR=[[290,1215],[540,1222],[556,1240],[580,1278],[604,1316],[622,1342],[638,1356],[650,1356]]
ys=np.r_[np.linspace(318,430,9),np.linspace(442,500,8),np.linspace(507,612,22),np.linspace(618,650,9)];nu=41;u=np.linspace(-1,1,nu);u=np.sign(u)*np.abs(u)**1.2;yy=np.repeat(ys[:,None],nu,1)
def caraXF(u,y):
    w=i2(ANC,y);fr,at=i2(BAS,y),i2(ATR,y);p=np.interp(y,[430,520,560],[2.35,2.2,2.05]);X=w*u;F=at+(fr-at)*np.clip(1-np.abs(u)**p,0,1)**np.interp(y,[430,520,560],[.44,.47,.5]);sg=np.interp(y,[440,470,500,521,535,560,600,650],[9,10,13,17,20,30,34,34])
    F=F+(i2(PER,y)-i2(BAS,y))*np.exp(-(X/sg)**2)-6*np.exp(-((np.abs(X)-52)/24)**2-((y-468)/15)**2)+2.5*np.exp(-((np.abs(X)-66)/26)**2-((y-520)/22)**2);return X,F
X,F=caraXF(np.repeat(u[None],len(ys),0),yy);TW,TH=300,400;mar=3
uv=np.stack([(np.repeat(np.abs(np.linspace(-1,1,nu))[None],len(ys),0)*(TW-1-2*mar)+mar+.5)/(TW*4),(np.repeat(np.linspace(0,1,len(ys))[:,None],nu,1)*(TH-1-2*mar)+mar+.5)/(TH*3)],-1)
pieza('cara',hx(275+X),hf(F),hy(yy),'Head',cerr=False,tex='cara',sg=None,uv=uv,cen=np.array([0,-(hf(1300)-CS)*S,(Z0-hy(480))*S]))
# doce caras: nariz y piel del dibujo de frente; ojos, cejas y boca de cada perfil de ADA05, que es como se la ve en el duelo
P=PZ[-1]['P'];mid=nu//2;ms=np.linspace(0,1,TW-2*mar)*(nu-1-mid)+mid;mv=np.linspace(0,1,TH-2*mar)*(len(ys)-1);mm=np.meshgrid(ms.astype(np.float32),mv.astype(np.float32));Nc=normales(P,False);Nc*=1 if (Nc*(P-PZ[-1]['cen'])).sum()>0 else -1
dd=lambda V:cv2.remap(V.astype(np.float32),mm[0],mm[1],cv2.INTER_LINEAR);xx,ff,yy1=aP(dd(P));nn=dd(Nc);nn/=np.linalg.norm(nn,axis=2)[...,None];ax=np.abs(xx-275);ay=yf(yy1)
FB=A1[:, :560].copy();Yg,Xg=np.mgrid[0:1024,0:560].astype(np.float32);q=np.zeros((1024,560),np.uint8)
for cx in(212,340):cv2.circle(q,(cx,490),57,255,-1)
cv2.rectangle(q,(262,440),(292,512),255,-1);cv2.line(q,(385,478),(410,470),255,22);q[425:470,170:390]=255
q[:455]=255
qb=cv2.GaussianBlur(q,(0,0),4)[...,None]/255.;FB=FB*(1-qb)+PIEL*qb
qs=np.zeros_like(q);cv2.fillPoly(qs,[np.array([(376,420),(420,420),(420,560),(372,560),(384,500)])],255);qs=cv2.GaussianBlur(qs,(0,0),6)[...,None]/255.;FB=FB*(1-qs)+PIEL*.93*qs
def tile(e):
    I=FB.copy();q=np.zeros((1024,560),np.uint8);cv2.ellipse(q,(276,594),(56,34),0,0,360,255,-1);q=cv2.GaussianBlur(q,(0,0),5)[...,None]/255.;I=I*(1-q)+PIEL*q
    fr=muestra(I,275+ax,ay)
    c=limpio(A5[e//4*512:e//4*512+512,e%4*512:e%4*512+512]);nx,ny=[(87,300),(80,301),(79,306),(79,300),(83,291),(82,302),(84,306),(83,305),(92,322),(78,297),(82,298),(85,298)][e]
    # la patilla de las gafas es ahora de verdad: fuera del dibujo
    ex,ey=nx+219,ny-65;m=np.zeros((512,512),np.uint8);cv2.ellipse(m,(nx+33,ny-50),(17,44),-4,-110,110,255,14);cv2.line(m,(nx+92,ny-79),(ex-14,ey-28),255,11);c=cv2.inpaint(np.clip(c,0,255).astype(np.uint8),m,6,cv2.INPAINT_TELEA).astype(np.float32)
    # borde de la cara en este dibujo: con la boca abierta la barbilla se retira, y todo se corre hasta la línea del modelo
    pi=(c[...,2]>105)&(c[...,2]-c[...,0]>38);pi=cv2.morphologyEx(pi.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8));bo=np.array([np.where(f[max(0,nx-4):])[0].min()+max(0,nx-4) if f[max(0,nx-4):].any() else nx+60 for f in pi],float);bo=cv2.GaussianBlur(np.maximum(bo,cv2.erode(cv2.dilate(bo[:,None],np.ones((5,1))),np.ones((5,1)))[:,0])[:,None].astype(np.float32),(0,0),1.5)[:,0]
    h=[]   # la boca abierta también es abertura en el perfil: entre labio y labio, la línea recta
    for q_ in [(y_,bo[y_]) for y_ in range(ny+14,min(ny+118,500))]:
        while len(h)>1 and (h[-1][1]-h[-2][1])*(q_[0]-h[-2][0])>=(q_[1]-h[-2][1])*(h[-1][0]-h[-2][0]):h.pop()
        h.append(q_)
    ry=np.arange(512);hu=np.where((ry>=h[0][0])&(ry<=h[-1][0]),np.interp(ry,*zip(*h)),bo);ab=cv2.dilate((bo-hu>15).astype(np.uint8)[:,None],np.ones((7,1)))[:,0];bo=np.where(ab>0,np.minimum(bo,hu+3),bt:=bo)
    yn=np.linspace(400,648,125);fx,fy=lat(1473-i2(PER,yn),yn-521,nx,ny,.91);a=1473-ff;a0=1473-i2(PER,yy1);sx,sy=lat(a,yy1-521,nx,ny,.91);de=np.interp(sy,fy,np.interp(fy,np.arange(512),bo)-fx)*np.clip((yy1-524)/14,0,1);sx=sx+np.maximum(de,0)*np.clip(1-(a-a0)/150,0,1)+3.5;sx=np.maximum(sx,np.interp(sy,ry,np.where(ab>0,bt+11,0)));la=muestra(c,sx,sy)
    w0=np.where((yy1>424)&(yy1<530),np.clip((a-np.interp(yy1,[424,436,460,512,530],[40,55,58,62,40]))/8,0,1),1);osc=np.clip((la[...,0]-la[...,2]+34)/20,0,1);pel=osc*np.where(yy1<470,1-np.clip((yy1-414)/8,0,1)*np.clip((a-34)/8,0,1)*np.clip((122-a)/8,0,1),0);pel=cv2.GaussianBlur(cv2.dilate(np.maximum(pel,osc*(a>128)*(yy1<560)).astype(np.float32),np.ones((5,5))),(0,0),1.5)
    w=sm(np.clip((np.abs(nn[...,0])-np.interp(yy1,[400,440,498,512,532,548],[.5,.4,.4,.5,.5,-.2]))/np.interp(yy1,[530,550],[.2,.14]),0,1))*(1-pel)*w0;w=np.where(yy1>636,w*np.clip((646-yy1)/10,0,1),w);w=cv2.GaussianBlur(w.astype(np.float32),(0,0),1.5)[...,None];r=fr*(1-w)+la*w
    cu=np.clip((yy1-634)/12,0,1)[...,None];return (r*(1-cu)+PSOM*cu)*np.array([.84,.95,1.03])
CAR=np.zeros((TH*3,TW*4,3),np.float32)
for e in range(12):CAR[e//4*TH:e//4*TH+TH,e%4*TW:e%4*TW+TW]=cv2.copyMakeBorder(np.clip(tile(e),0,255),mar,mar,mar,mar,cv2.BORDER_REPLICATE)
cv2.imwrite('ada_caras.png',CAR.astype(np.uint8))
# ---- cuello de la chaqueta (abierto), cuello del jersey con hebilla y nuca
def colr(n,P,N):
    x=P[...,0]/S+CX;f=CS-P[...,1]/S;y=Z0-P[...,2]/S;nx,nf=N[...,0],-N[...,1];k=.4625;y1=np.clip(237+(y-14)/k,640,742);wf=np.clip(nf,0,1)**4+1e-3*(nf>=0);wb=np.clip(-nf,0,1)**4+1e-3*(nf<0);ws=np.abs(nx)**4
    if n=='cuelloint':xs=275+np.clip((x-CX)/k,-52,52);r=muestra(A1,xs,np.clip(237+(y-14)/k,690,776));o=np.clip(nf*3-.9,0,1)[...,None];return r*o+np.array([46,38,8.])*(1-o)
    dx=(x-CX)/k;fr=muestra(A1,275+np.sign(dx)*np.clip(np.abs(dx),78,97),y1+8);es=muestra(A1,1771-np.clip(dx,-92,92),np.clip(y1,642,716));pe=muestra(A1,np.clip(1172+(f-1017)/k,1182,1372),np.clip(y1+np.interp(f,[1017,1118],[0,14]),640,750));r=(fr*wf[...,None]+es*wb[...,None]+pe*ws[...,None])/(wf+wb+ws)[...,None]
    h,w=x.shape;v=np.linspace(0,1,h)[:,None,None];return np.where(v>.93,np.array([50,28,62.]),r)
t0=np.radians(31);t=np.linspace(t0,2*np.pi-t0,37);X,F,Y=[],[],[]
for v in np.linspace(0,1,6):a=[CX-49-7*v,CX+49+7*v,1018-7*v,1119+4*v];x,f=anillo(*a,t,2.2);d=(1+np.cos(t))/2;X.append(x);F.append(f);Y.append(193+9*d+(46+7*d)*v)
X,F,Y=map(np.array,(X,F,Y));den=lambda V,c,g:c+(V-c)*g;X=np.r_[den(X[2:3],CX,.9),den(X[:1],CX,.93),X];F=np.r_[den(F[2:3],1068,.9),den(F[:1],1068,.93),F];Y=np.r_[Y[2:3],Y[:1]+1,Y]
pieza('cuello',X[::-1],F[::-1],Y[::-1],'spine_03',cerr=False,pinta=colr)
pieza('cuelloint',*tubo([[205,428,487,1034,1110],[212,426,489,1031,1112],[250,420,495,1026,1118]],[205,208,216,228,240,250],28),hueso='spine_03',pinta=colr)
pieza('nuca',*tubo([[176,440,475,1040,1094],[196,437,478,1036,1092],[224,433,482,1032,1096]],[176,186,196,208,224],20),hueso='neck_01',pinta=lambda n,P,N:PIEL*np.clip(.86+N[...,1:2]*-.1,.7,1)*(o_:=np.clip(((Z0-P[...,2:3]/S)-203)/9,0,1))+(PSOM*.45+PIEL*.45)*(1-o_))
# ---- oreja izquierda (la otra la tapa el pelo)
r=np.linspace(0,1,7)[:,None];a=vu(22)[None];dx,dy=24*r*np.sin(a),-50*r*np.cos(a);f=1229-dx+dy*.1;y=492+dy;x=275+103+11*(1-r**3)+np.clip(1229-f,-20,30)*.28
pieza('oreja',hx(x),hf(f),hy(y),'Head',sg=1,pinta=lambda n,P,N:(lambda x,f,y:muestra(limpio(A7),*lat(1473-f,y-521,100,400,1.185)))(*aP(P)))
# ---- melena: casquete con la silueta del dibujo; el borde baja por la derecha, deja la frente y pasa por detrás de la oreja izquierda
PEL=[[238,285,322,1240,1290],[242,262,332,1222,1312],[250,228,352,1203,1340],[260,208,374,1186,1364],[275,184,393,1165,1390],[300,158,408,1141,1424],[340,131,427,1118,1460],[380,115,440,1105,1474],[430,100,454,1092,1478],[480,88,466,1078,1470],[530,79,473,1070,1455],[560,77,474,1069,1450],[590,83,468,1078,1440],[610,92,458,1096,1425],[640,104,446,1108,1415]]
BOR=[(-180,598),(-150,602),(-120,610),(-95,618),(-75,628),(-62,634),(-55,628),(-50,560),(-46,462),(-40,430),(-28,424),(-12,412),(2,392),(9,350),(14,318),(20,300),(38,303),(55,328),(70,372),(80,414),(86,474),(89,494),(93,466),(98,444),(110,444),(117,474),(122,560),(127,602),(138,606),(150,602),(180,598)]
fP=tab(PEL);g=np.r_[np.linspace(-180,-64,27),np.linspace(-60,-36,13),np.linspace(-32,72,28),np.linspace(75,125,22),np.linspace(130,180,12)];tt=np.radians(g);yb=np.interp(g,*zip(*BOR));vv=np.linspace(0,1,24)**1.3
def melena(y,t,o=0):a0,a1,f0,f1=fP(y);s,c=np.sin(t),np.cos(t);r=(np.abs(s)**2.15+np.abs(c)**2.15)**(-1/2.15);return (a0+a1)/2+((a1-a0)/2+o)*s*r,(f0+f1)/2+((f1-f0)/2+o)*c*r
Y=238+(yb[None]-238)*vv[:,None];X,F=melena(Y,tt[None]);X[0]=X[0].mean();F[0]=F[0].mean();cx,cf=275,1270;X=np.r_[X,cx+(X[-1:]-cx)*.93];F=np.r_[F,cf+(F[-1:]-cf)*.93];Y=np.r_[Y,Y[-1:]-10]
A7l=limpio(A7)
def pinP(n,P,N):
    x,f,y=aP(P);nx,nf,nz=N[...,0],-N[...,1],N[...,2];w4=lambda v:np.clip(v,0,1)**4;wt=np.clip(nz-.35,0,1)**2*1.5;fy=yf(y)
    v=[(muestra(A1,np.clip(x,100,452),np.clip(fy,262,600)),w4(nf)*np.clip((478-y)/30,.02,1)),(muestra(A1,1773-np.clip(x-275,-185,185),np.clip(y,262,618)),w4(-nf)),(muestra(A1,np.clip(f,1082,1466),np.clip(y,262,618)),w4(-nx)),(muestra(A7l,*lat(np.maximum(1473-f,18),y-521,100,400,1.185)),w4(nx)),(np.broadcast_to(np.array([62,42,10.]),P.shape),wt)]
    r=sum(c*w[...,None] for c,w in v)/(sum(w for _,w in v)+1e-6)[...,None];mal=np.clip((r[...,2]-r[...,0]-4)/14,0,1)+np.clip((r.min(2)-190)/20,0,1);mal=np.clip(cv2.GaussianBlur(np.clip(mal,0,1).astype(np.float32),(0,0),2.5)*2.2,0,1)[...,None];return (r*(1-mal)+PENU*1.2*mal)*.72
pieza('pelo',hx(X),hf(F),hy(Y),'Head',cen=np.array([0,-(hf(cf)-CS)*S,(Z0-hy(440))*S]),pinta=pinP)
# ---- mechones sueltos: puntas, flequillo y mechón plateado
MEC=[];rn=np.random.default_rng(4)
def sup(g,y,o):X,F=melena(np.array(float(y)),np.radians(g),o);return float(X),float(F),y
for g_ in list(np.linspace(-178,-66,17))+list(np.linspace(126,177,9)):
    b=np.interp(g_,*zip(*BOR));j=rn.uniform(-1,1,4);MEC.append((sup(g_,b-150+30*j[0],-2),sup(g_+2*j[1],b-60,2),sup(g_+4*j[1],b+12+14*j[2],-6+5*j[3]),30+9*j[3],0))
def frente(x,y,o):  # superficie del casquete vista de frente
    a0,a1,f0,f1=fP(y);u=np.clip(abs((x-(a0+a1)/2)/((a1-a0)/2+o)),0,.98);return x,(f0+f1)/2+((f1-f0)/2+o)*(1-u**2.15)**(1/2.15),y
for p,w in((((338,300),(262,340),(176,446)),30),(((340,300),(272,345),(200,440)),30),(((343,300),(284,350),(224,432)),29),(((345,301),(298,352),(250,426)),27),(((347,302),(310,350),(276,414)),25),(((349,303),(322,348),(301,402)),22),(((351,304),(333,344),(322,384)),17)):MEC.append(tuple(frente(x,y,4+2.5*k) for k,(x,y) in enumerate(p))+(w,0))
for p,w in((((352,300),(376,345),(393,412)),24),(((356,296),(396,340),(414,420)),26)):MEC.append(tuple(frente(x,y,2+2*k) for k,(x,y) in enumerate(p))+(w,0))
MEC+=[(sup(-58,296,4),sup(-61,470,9),sup(-58,660,3),36,1),(sup(-64,420,0),sup(-66,540,2),sup(-61,646,-8),30,0)]
MEC+=[((275+118,1290,400),(275+121,1282,462),(275+110,1284,520),30,0)]
# cortina de pelo que cae por delante, en su lado derecho (asoma tras el perfil, como en ADA05), y mechones peinados hacia la oreja
MEC+=[((182,1436,318),(152,1482,455),(170,1462,632),36,2),((196,1446,322),(172,1494,440),(184,1480,585),28,2),((172,1430,330),(146,1466,480),(158,1444,650),34,2),((170,1442,300),(138,1502,462),(160,1492,664),26,3)]   # 2 y 3: cortina, que solo se ve cuando mira a la izquierda
MEC+=[(sup(22,293,1),sup(56,330,4),sup(93,458,1),30,0),(sup(30,284,1),sup(66,322,4),sup(100,446,2),30,0),(sup(42,274,0),sup(80,330,3),sup(108,470,2),30,0),(sup(58,270,0),sup(94,350,3),sup(119,540,1),32,0),(sup(84,290,0),sup(112,400,3),sup(130,600,-2),34,0)]
for g_,b,w in((131,634,26),(139,618,22),(150,630,28),(163,622,24),(-172,632,28),(-150,628,26),(-128,636,26),(-104,642,28)):MEC.append((sup(g_-4,b-170,0),sup(g_-1,b-70,4),sup(g_+5,b,-9),w,0))
cen=np.array([275,1270,440.]);n=11
def pinM(n,P,N):
    h,w=P.shape[:2];u=np.abs(np.linspace(0,6,w)[None]-2)/2;v=np.linspace(0,1,h)[:,None];hb=cv2.GaussianBlur(np.random.default_rng(3).random((h,w)).astype(np.float32),(0,0),sigmaX=1.3,sigmaY=60);hb=(hb-hb.mean())/hb.std();pl=n=='plata'
    A,Bk,Hi=(np.array(c,float) for c in(((176,166,160),(120,104,98),(214,208,204)) if pl else ((44,29,8),(17,11,3),(112,94,84))));k=np.clip(.62+hb*.28-np.clip((v-.72)*2,0,.7),0,1)[...,None];c=Bk+(A-Bk)*k;c=c+(Hi-A)*np.clip(hb*.5-.05-np.abs(v-.3)*3.4+(.3 if pl else 0),0,.6)[...,None];t=np.clip((u-.8)*7,0,1)[...,None]*(np.linspace(0,6,w)[None,:,None]<=4.05);c=c*(1-t)+(Bk*.5)*t;return np.where(np.linspace(0,6,w)[None,:,None]>4.1,Bk*.7,c)
ya=set()
for *p,w,pl in MEC:
    p=np.array(p,float);t=np.linspace(0,1,n)[:,None];c=2*p[1]-(p[0]+p[2])/2;Q=(1-t)**2*p[0]+2*t*(1-t)*c+t*t*p[2];d=np.gradient(Q,axis=0);d/=np.linalg.norm(d,axis=1)[:,None];r=Q-cen;r/=np.linalg.norm(r,axis=1)[:,None];l=np.cross(d,r);l/=np.linalg.norm(l,axis=1)[:,None]+1e-6;h=np.cross(l,d);t=t[:,0];W_=w*.6*np.minimum(1,(t+.12)*2.4)*(1-t**2.4)**.8+.3
    q=np.array([Q+l*(a*W_)[:,None]+h*(b*W_)[:,None] for a,b in((-1,-.1),(-.55,.15),(0,.2),(.55,.15),(1,-.1),(0,-.22),(-1,-.1))]).transpose(1,0,2);x='plata' if pl%2 else 'mechon'
    pieza('cortina' if pl>1 else 'mechon',hx(q[...,0]),hf(q[...,1]),hy(q[...,2]),'Head',tex=x,reusa=x in ya,pinta=pinM);ya.add(x)
# ---- gafas
ORO=lambda n,P,N:np.array([70,140,176.])*np.clip(.8+N[...,2:3]*.5,.35,1.3)
def cable(p,r,cerr=False,m=5):  # tubo fino por una lista de puntos (x,f,y)
    p=np.array(p,float);d=np.gradient(p,axis=0)
    if cerr:d[0]=d[-1]=p[1]-p[-2]
    d/=np.linalg.norm(d,axis=1)[:,None];l=np.cross(d,[0,1.,.01]);l/=np.linalg.norm(l,axis=1)[:,None]+1e-9;h=np.cross(l,d);q=np.array([p+(l*np.cos(a)+h*np.sin(a))*r for a in np.linspace(0,2*np.pi,m+1)]).transpose(1,0,2);pieza('gafa',hx(q[...,0]),hf(q[...,1]),hy(q[...,2]),'Head',tex='gafa',reusa='gafa' in ya,pinta=ORO);ya.add('gafa')
plano=lambda x:1462-np.abs(x)/110*24
for s in(-1,1):
    a=vu(26);x=s*64+46*np.sin(a);cable(np.c_[275+x,plano(x),482-45*np.cos(a)],3.4,True);cable([(275+s*108,1438,456),(275+s*114,1428,449),(275+s*113,1380,447),(275+s*111,1300,446),(275+s*110,1240,449),(275+s*107,1212,466)],2.2)
cable([(275-19,1461,474),(275-9,1466,467),(275+9,1466,467),(275+19,1461,474)],3)
