# hornea la pintura, calcula pesos y lleva la postura del dibujo a la de reposo del esqueleto → orion3d.npz + orion3d.png
from cabeza3d import *
MQ=pickle.load(open('maniqui.pkl','rb'));GN=MQ['G'];gi={n:i for i,n in enumerate(GN)}
TAM={'torso':(1120,560),'brazo':(400,560),'pierna':(400,700),'puno':(320,120),'tobillera':(320,110),'cinturon':(1120,80),'rodillera':(220,170),'codera':(200,150),'bota':(360,320),'bolsa':(220,130),'bolsilla':(120,80),'arnes':(90,480),'solapa':(720,200),'cuelloint':(280,120),'cuello':(200,90),'cara':(560,440),'pelo':(900,440),'mechon':(96,300),'copa':(220,180),'aro':(24,64),'micro':(24,64)}
AT=2048;pos={};x=y=al=4
for n in sorted(TAM,key=lambda n:-TAM[n][1]):
    w,h=TAM[n]
    if x+w+4>AT:x=4;y+=al+6;al=0
    pos[n]=(x,y);x+=w+6;al=max(al,h)
assert y+al<AT,(y,al);tex=np.zeros((AT,AT,3),np.float32);usa=np.zeros((AT,AT),np.uint8)
def normales(X,F,Y,cerr):
    p=np.stack([X,F,-Y],-1).astype(float);du=np.gradient(p,axis=1);dv=np.gradient(p,axis=0)
    if cerr:du[:,0]=du[:,-1]=(p[:,1]-p[:,-2])/2
    n=np.cross(du,dv);l=np.linalg.norm(n,axis=2);n/=l[...,None]+1e-9;H=len(n)
    # en los polos el anillo es un punto: toma la media del vecino
    for i,j in((0,1),(H-1,H-2)):
        if np.linalg.norm(p[i]-p[i].mean(0),axis=1).max()<.4:k=n[j].mean(0);n[i]=k/(np.linalg.norm(k)+1e-9)
    return n
def denso(a,w,h):
    H,W=a.shape;mx,my=np.meshgrid(np.linspace(0,W-1,w),np.linspace(0,H-1,h));return cv2.remap(a.astype(np.float32),mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR)
# la tira crema del perfil es la otra pierna: pasa a blanco
z=B4[3360:5500,1560:2140];cr=np.clip((z[...,2]-z[...,0]-22)/14,0,1)*(z[...,2]>150)*(z[...,1]>145);cr=cv2.GaussianBlur(cr.astype(np.float32),(0,0),2)[...,None];B4[3360:5500,1560:2140]=z*(1-cr)+np.array([232,242,248.],np.float32)*cr
BL=cv2.GaussianBlur(B4,(0,0),sigmaX=3,sigmaY=34);fb4=lambda x,y:muestra(BL,x*4,y*4)
f4=lambda x,y:muestra(B4,x*4,y*4);NAV=np.array([100,46,18.],np.float32);PEN=np.array([62,34,12.]);NEG=np.array([34,28,26.],np.float32)
def color(q,X,F,Y,N):
    n=q['tex'];nx,nf,ny=N[...,0],N[...,1],N[...,2];hw=np.abs(X-X.mean(1,keepdims=True)).max(1,keepdims=True);xc=X.mean(1,keepdims=True) if 0 else (X.max(1,keepdims=True)+X.min(1,keepdims=True))/2;hw=(X.max(1,keepdims=True)-X.min(1,keepdims=True))/2;cl=lambda m:xc+np.clip(X-xc,-(hw-m).clip(0),(hw-m).clip(0))
    P=6;wf=np.clip(nf,0,1)**P;wb=np.clip(-nf,0,1)**P;ws=np.clip(-nx,0,1)**P
    if n=='torso':x=cl(6);wf=wf+1e-3+np.where(nf>0,.02,0);wb=wb+1e-3+np.where(nf<0,.02,0);e=np.clip((.42-np.abs(nf))/.22,0,1)[...,None];A=f4(x+CX,Y)*(1-e)+fb4(x+CX,Y)*e;Bq=f4(CB-x,Y)*(1-e)+fb4(CB-x,Y)*e;r=(A*wf[...,None]+Bq*wb[...,None])/(wf+wb)[...,None];return r
    if n in('brazo','pierna','puno','tobillera','rodilla','codo'):
        x=cl(4 if n!='rodilla' else 1);fc=(F.max(1,keepdims=True)+F.min(1,keepdims=True))/2;hf=(F.max(1,keepdims=True)-F.min(1,keepdims=True))/2;ff=fc+np.clip(F-fc,-(hf-4),hf-4)
        yp=Y;fp=ff+CS
        if n=='pierna':  # la mano tapa el muslo en el perfil: sus franjas suben desde la altura libre
            u=(F-F.min(1,keepdims=True))/(F.max(1,keepdims=True)-F.min(1,keepdims=True));k=np.clip((Y-925)/40,0,1);yp=np.where(Y<965,952+(Y-Y.min())*.06,Y);yp=yp*(1-k)+Y*k;fp=(402+np.clip(u,.03,.97)*84)*(1-k)+fp*k
        if n=='codo':ws=ws*0;wf=wf*0+1e-4
        if n=='rodilla':wb=wb*0;ws=ws+np.clip(nx,0,1)**P
        if n=='brazo':Y=np.maximum(Y,np.interp(-np.abs(X)+CX,[53,74,104,122],[518,514,499,493]));yp=np.maximum(Y,522);iz=np.interp(Y,[r[0] for r in BRA],[r[1] for r in BRA])+8-CX;x=np.where(X<0,np.maximum(x,iz),np.minimum(x,-iz));fp=np.where(Y<545,np.clip(fp,402,434),fp)   # nunca por encima de la silueta
        wf=wf+1e-3*(nf>=0);wb=wb+1e-3*(nf<0);t=(wf+wb+ws)[...,None]+1e-9;e=np.clip((.42-np.abs(nf))/.22,0,1)[...,None];return ((f4(x+CX,Y)*(1-e)+fb4(x+CX,Y)*e)*wf[...,None]+(f4(CB+x,Y)*(1-e)+fb4(CB+x,Y)*e)*wb[...,None]+f4(fp,yp)*ws[...,None])/t if n!='brazo' else (lambda c,k:c*(1-k)+np.array([236,244,250.])*k)(((f4(x+CX,Y)*(1-e)+fb4(x+CX,Y)*e)*wf[...,None]+(f4(CB+x,Y)*(1-e)+fb4(CB+x,Y)*e)*wb[...,None]+f4(fp,yp)*ws[...,None])/t,np.clip(ny*2.2-.9,0,1)[...,None]*np.clip((548-Y)/14,0,1)[...,None])
    if n=='bota':yt=Y.min(1,keepdims=True);yl=Y.max(1,keepdims=True);return f4(np.clip(F+CS,371,521),np.clip(Y,yt+7,yl-4))
    if n=='bolsa':
        x=np.clip(X+CX,98,115);r=f4(x,np.clip(Y,700,752));bk=f4(np.interp(F+CS,[424,470],[638,618]),np.clip(Y,704,752));w=np.clip(nf*3-1,0,1)[...,None];return r*w+bk*(1-w)
    if n=='arnes':d=(F>-8)[...,None];xf=np.clip(X+CX,0,999);v=np.linspace(0,1,X.shape[1])[None]*6;xm=np.interp(v[0],np.arange(7),[0,0,0,0,0,0,0])[None];mid=X[:,X.shape[1]//2][:,None];x=mid+np.clip(X-mid,-9.5,9.5);lat=((v<.95)|(v>5.05))[...,None];k=np.where(d,f4(x+CX,np.clip(Y,496,702)),f4(CB+x,np.clip(Y,497,702)));return np.where(lat,np.array([12,74,98.]),k)
    if n=='solapa':
        x=X;wf=wf+1e-3;t=(wf+wb+ws)[...,None];r=(f4(np.where(nf>.1,x+CX,CX+x*.97),Y+1.5)*wf[...,None]+f4(CB-x*.97,Y+1.5)*wb[...,None]+f4(F+CS,Y+1.5)*(ws*(F<10))[...,None])/((wf+wb+ws*(F<10))[...,None]+1e-6);h=X.shape[0];v=np.linspace(0,1,h)[:,None,None];na=NAV*(1.15-.5*np.clip((v-.55)*2.2,0,1));return np.where(v>.535,na,r)
    if n=='cuelloint':w=np.clip(nf*4-1.6,0,1)[...,None];return f4(np.clip(X+CX,154,210),np.clip(Y,471,500))*w+NAV*.8*(1-w)
    if n=='cuello':w=np.clip(nf*4-1.2,0,1)[...,None];return f4(np.clip(X+CX,166,200),np.clip(Y,457,464))*w+np.array([80,124,200.])*(1-w)
    if n=='cara':x=np.clip(X,-39.5,37.5);return v7f(x,np.clip(Y,340,452))*np.array([1.13,.965,1.02],np.float32)
    if n=='pelo':
        P=4;wt=np.clip(ny,0,1)**3;wf=np.clip(nf,0,1)**P;wb=np.clip(-nf,0,1)**P;ws=np.abs(nx)**P*np.clip((Y-296)/12,0,1);yf=np.clip(Y,289,400);t=(wt+wf+wb+ws)[...,None]+1e-6
        r=(v7f(X*.93,np.minimum(yf,np.interp(np.abs(X-25),[0,12,30,70],[334,350,362,372])))*wf[...,None]+v7b(X*.93,np.clip(Y,289,436))*wb[...,None]+f4(np.clip(F+CS,386,516),np.clip(Y,291,438))*ws[...,None]+v7t(X*.9,np.clip(F,-50,48))*wt[...,None])/t
        # lo que no es pelo (piel, auriculares) se vuelve pelo oscuro
        mal=np.clip((r.max(2)-r[...,0])/14,0,1)+np.clip((r.min(2)-88)/20,0,1);mal=cv2.GaussianBlur(np.clip(mal,0,1).astype(np.float32),(0,0),2)[...,None];mal=np.clip(mal*2,0,1);return r*(1-mal)+PEN*mal
    if n=='mechon':
        h,w=X.shape;u=np.abs(np.linspace(0,6,w)[None]-2)/2;v=np.linspace(0,1,h)[:,None];rg=np.random.default_rng(3);hb=cv2.GaussianBlur(rg.random((h,w)).astype(np.float32),(0,0),sigmaX=1.3,sigmaY=60);hb=(hb-hb.mean())/hb.std()
        A=np.array([108,62,18.]);Bk=np.array([52,28,10.]);Hi=np.array([176,112,44.]);k=np.clip(.62+hb*.28-np.clip((v-.72)*2,0,.7)-np.clip(.2-v,0,.2)*2,0,1)[...,None];c=Bk+(A-Bk)*k;c=c+(Hi-A)*np.clip(hb*.6+.1-np.abs(v-.42)*3.2,0,.75)[...,None];tin=np.clip((u-.78)*7,0,1)[...,None]*(np.linspace(0,6,w)[None,:,None]<=4.05);c=c*(1-tin)+np.array([30,14,8.])*tin;return np.where(np.linspace(0,6,w)[None,:,None]>4.1,Bk*.7,c)
    if n=='copa':r=f4(np.clip(F+CS,418.5,450),np.clip(Y,363,410));m=np.linspace(0,1,X.shape[0])[:,None,None];return np.where(m>.9,NEG,r)
    if n=='micro':v=np.linspace(0,1,X.shape[0])[:,None,None];return np.where(v>.7,NEG*.9,np.array([150,140,128.])*np.ones(X.shape+(1,)))
    return np.ones(X.shape+(3,))*NEG
# ---- huesos en la postura del dibujo
H=MQ['H'];D={n:h.copy() for n,h in H.items()};px=lambda X,F,Y:np.array([X*S,-(F)*S,(Z0-Y)*S])
for s,l in((-1,'r'),(1,'l')):
    for n,(X,F,Y) in dict(thigh=(-54,0,812),calf=(-69,-10,1046),foot=(-88,-38,1289),ball=(-90,46,1356),ball_leaf=(-91,80,1358),upperarm=(-116,-37,498),lowerarm=(-130,-44,682),hand=(-136,-23,850)).items():D[n+'_'+l]=px(X*-s,F,Y)
hijo={'thigh':'calf','calf':'foot','foot':'ball','ball':'ball_leaf','upperarm':'lowerarm','lowerarm':'hand'};MB={}
def giro(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;K_=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]);return np.eye(3)+K_+K_@K_/(1+c)
for n in GN:
    M=np.eye(4);b,_,l=n.rpartition('_')
    if b in hijo:h,k=H[n],H[hijo[b]+'_'+l];dr=k-h;dd=D[hijo[b]+'_'+l]-D[n];e=dr/np.linalg.norm(dr);A=giro(dr,dd)@(np.eye(3)+(np.linalg.norm(dd)/np.linalg.norm(dr)-1)*np.outer(e,e));M[:3,:3]=A;M[:3,3]=D[n]-A@h
    MB[n]=M
for n in GN:  # mano y dedos siguen al antebrazo sin estirarse
    if any(k in n for k in('hand','thumb','index','middle','ring','pinky')):
        l=n[-1];dr=H['hand_'+l]-H['lowerarm_'+l];A=giro(dr,D['hand_'+l]-D['lowerarm_'+l]);M=np.eye(4);M[:3,:3]=A;M[:3,3]=D['hand_'+l]-A@H['hand_'+l];MB[n]=M
MA=np.array([MB[n] for n in GN]);WV=MQ['W']/MQ['W'].sum(1,keepdims=True);V4=np.c_[MQ['V'],np.ones(len(MQ['V']))];VD=np.einsum('vb,bij,vj->vi',WV,MA,V4)[:,:3]
dom=np.array(GN)[WV.argmax(1)];base=np.array([d.rpartition('_')[0] if d[-2:] in('_l','_r') else d for d in dom]);peso=lambda k:sum(WV[:,gi[n]] for n in GN if n.startswith(k))
CAN={'torso':np.isin(base,['pelvis','spine_01','spine_02','spine_03','clavicle','neck_01','upperarm','thigh'])&(peso('upperarm')<.75)&(peso('thigh')<.7),'brazo':np.isin(base,['upperarm','lowerarm','hand','clavicle']),'pierna':np.isin(base,['thigh','calf','foot','pelvis']),'bota':np.isin(base,['foot','ball','calf'])}
TR={k:(np.where(m)[0],cKDTree(VD[m])) for k,m in CAN.items()}
def pesos(P,cand,forma):
    ix,t=TR[cand];d,j=t.query(P,k=8);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);W=np.einsum('pk,pkb->pb',w,WV[ix[j]]);W=W.reshape(forma+(-1,))
    for _ in range(3):W[1:-1]=(W[:-2]+2*W[1:-1]+W[2:])/4;W[:,1:-1]=(W[:,:-2]+2*W[:,1:-1]+W[:,2:])/4;m=(W[:,0]+W[:,-1])/2 if cand!='x' else 0;W[:,0]=W[:,-1]=(W[:,0]+W[:,-1]+W[:,1]+W[:,-2])/4
    return W.reshape(len(P),-1)
out=dict(P=[],D=[],N=[],U=[],W=[],F=[],T=[]);nv=0
for q in PIEZAS:
    X,F,Y=q['X'],q['F'],q['Y'];cerr=q['cerrada'];w,h=TAM[q['n']];x0,y0=pos[q['n']];N=normales(X,F,Y,cerr);c=np.stack([X-X.mean(1,keepdims=True),F-F.mean(1,keepdims=True),0*X],-1)
    if q['n'] in('cara',):sg=1 if N[...,1].mean()>0 else -1
    elif q['n'] in('rodillera',):sg=1 if N[1:,:,1].mean()>0 else -1
    elif q['n']=='codera':sg=1 if N[1:,:,1].mean()<0 else -1
    elif q['n']=='copa':sg=1 if N[1:-2,:,0].mean()<0 else -1
    elif q['n']=='arnes':sg=1 if N[2,3,1]>0 else -1
    elif q['n']=='solapa':sg=1 if (N[2]*c[2]).sum()>0 else -1
    elif q['n']=='mechon':o=np.stack([X,F,-(Y-362)],-1);sg=1 if (N[2:8,2]*(o[2:8,2]-0)).sum()>0 else -1
    else:sg=1 if (N*c).sum()>0 else -1
    N=N*sg
    if not q.get('reusa'):
        dX,dF,dY=(denso(a,w,h) for a in(X,F,Y));dN=np.stack([denso(N[...,k],w,h) for k in range(3)],-1);dN/=np.linalg.norm(dN,axis=2)[...,None]+1e-9;tex[y0:y0+h,x0:x0+w]=color(q,dX,dF,dY,dN);usa[y0:y0+h,x0:x0+w]=255
    H_,W_=X.shape;P=np.c_[X.ravel()*S,-F.ravel()*S,(Z0-Y.ravel())*S];uu,vv_=np.meshgrid(np.linspace(0,w-1,W_),np.linspace(0,h-1,H_));U=np.c_[(x0+uu.ravel()+.5)/AT,(y0+vv_.ravel()+.5)/AT];Nn=np.c_[N[...,0].ravel(),-N[...,1].ravel(),N[...,2].ravel()]
    ip=np.arange(H_*W_).reshape(H_,W_);a,b_,c_,d_=ip[:-1,:-1],ip[:-1,1:],ip[1:,1:],ip[1:,:-1];fa=np.stack([a,b_,c_,d_],-1).reshape(-1,4)
    if sg<0:fa=fa[:,::-1]
    for es in((0,1) if q['esp'] else (0,)):
        lado='l' if es else 'r';Pq=P*[-1,1,1] if es else P;Nq=Nn*[-1,1,1] if es else Nn
        if q['hueso']:
            hb=q['hueso'];hb={hb:1} if isinstance(hb,str) else hb;W=np.zeros((len(P),len(GN)))
            for n,v in hb.items():W[:,gi[n if n in gi else n+'_'+lado]]=v
        else:
            W=pesos(P,q['cand'],(H_,W_))
            if es:W=W[:,[gi[n[:-1]+('l' if n[-1]=='r' else 'r')] if n[-2:] in('_l','_r') else gi[n] for n in GN]]
        out['P'].append(Pq);out['N'].append(Nq);out['U'].append(U);out['W'].append(W);out['F'].append((fa[:,::-1] if es else fa)+nv);out['T']+=[q['n']]*len(P);nv+=len(P)
# manos del maniquí, algo más finas; blanco arriba, sombra en la palma
MH=pickle.load(open('manos.pkl','rb'));WH,VH=MH['W'],MH['V'];VDh=np.einsum('vb,bij,vj->vi',WH,MA,np.c_[VH,np.ones(len(VH))])[:,:3];fm=MH['F']
gx,gy=np.meshgrid(np.linspace(0,1,64),np.linspace(0,1,64));mx0,my0=AT-72,AT-72;gu=np.array([214,226,232.])*gy[...,None]+np.array([150,140,120.])*(1-gy[...,None]);tex[my0:my0+64,mx0:mx0+64]=gu;usa[my0:my0+64,mx0:mx0+64]=255
cm={l:D['hand_'+l] for l in'lr'};P=np.array([cm['r' if v[0]<0 else 'l']+(v-cm['r' if v[0]<0 else 'l'])*.92+[0,0,.014] for v in VDh]);VN=np.zeros_like(VH)
for f in fm:
    v=VH[list(f)];n=np.cross(v[1]-v[0],v[2]-v[0]);VN[list(f)]+=n
VN/=np.linalg.norm(VN,axis=1)[:,None]+1e-12;U=np.c_[np.full(len(VH),(mx0+32)/AT),(my0+4+56*np.clip(VN[:,2]*.9+.6,0,1))/AT];Wm=WH
quad=[f if len(f)==4 else (*f,f[-1]) for f in fm if len(f) in(3,4)];Mn=np.einsum('vb,bij->vij',Wm,MA)[:,:3,:3];N=np.einsum('vij,vj->vi',Mn,VN);N/=np.linalg.norm(N,axis=1)[:,None]
out['P'].append(P);out['N'].append(N);out['U'].append(U);out['W'].append(Wm);out['F'].append(np.array(quad)+nv);out['T']+=['mano']*len(P)
D_=np.concatenate(out['P']);N=np.concatenate(out['N']);U=np.concatenate(out['U']);W=np.concatenate(out['W']);Fq=np.concatenate(out['F'])
o=np.argsort(-W,1)[:,:4];k=np.zeros_like(W);np.put_along_axis(k,o,np.take_along_axis(W,o,1),1);W=k/k.sum(1,keepdims=True)
A=np.einsum('vb,bij->vij',W,MA);Ai=np.linalg.inv(A);R0=np.einsum('vij,vj->vi',Ai,np.c_[D_,np.ones(len(D_))])[:,:3];N0=np.einsum('vji,vj->vi',A[:,:3,:3],N);N0/=np.linalg.norm(N0,axis=1)[:,None]+1e-9
# ---- manga: nace del pecho junto a la correa, envuelve el hombro (guía: el del maniquí) y sigue por el brazo. Se construye en reposo
def rayos(o_,d_,V_,T_):  # distancia al último choque de cada rayo
    a,b,c=V_[T_[:,0]],V_[T_[:,1]],V_[T_[:,2]];e1,e2=b-a,c-a;r=np.zeros(len(o_))
    for i,(o,d) in enumerate(zip(o_,d_)):
        h=np.cross(d,e2);k=(e1*h).sum(1);ok=np.abs(k)>1e-12;k=np.where(ok,k,1);s=o-a;u=(s*h).sum(1)/k;q=np.cross(s,e1);v=q@d/k;t=(e2*q).sum(1)/k;m=ok&(u>=0)&(v>=0)&(u+v<=1)&(t>0)&(t<.17);r[i]=t[m].max() if m.any() else 0
    return r
Ta=np.array(out['T']);ib=np.where(Ta=='brazo')[0];nb=len(ib)//2;NA=25;NR=nb//NA;viejo=R0[ib[:nb]].reshape(NR,NA,3);tri=lambda F_:np.array([(f[0],f[i],f[i+1]) for f in F_ for i in range(1,len(f)-1)])
VM=MQ['V'];TM=tri(MQ['F']);c_=VM[TM].mean(1);TM=TM[(c_[:,0]<-.05)&(c_[:,0]>-.4)&(c_[:,2]>1.15)&(c_[:,2]<1.6)];it=np.where(Ta=='torso')[0];TT=tri(Fq[np.isin(Fq[:,0],it)]);TT=TT[R0[TT].mean(1)[:,0]<0]
an=np.linspace(0,2*np.pi,NA);NH=13;axi=np.array([-.205,.06,1.386]);G_=np.zeros((NR,NA,3));xv=-viejo[:,:,0].mean(1);sm=lambda t:t*t*(3-2*t)
def seccion(x,g):  # la manga dibujada a la altura x del brazo, con algo más de tela
    j=np.clip(np.interp(x,xv,np.arange(NR)),0,NR-1);a=int(min(j,NR-2));q=viejo[a]*(1-j+a)+viejo[a+1]*(j-a);c=q[:-1].mean(0);q=c+(q-c)*np.array([1,1+g*.5,1+g]);q[:,0]=-x;return q
for k in range(NH):
    t=k/(NH-1);th=np.radians(36*(1-t)**.9);piv=axi+np.array([-.05*t,0,0]);up=np.array([np.sin(th),0,np.cos(th)]);h=.058;cen=piv+up*h;dr=np.cos(an)[:,None]*np.array([0,-1.,0])-np.sin(an)[:,None]*up
    rm=rayos(np.repeat(cen[None],NA,0),dr,VM,TM);rt=rayos(np.repeat(cen[None],NA,0),dr,R0,TT)
    fin=seccion(.255,.2);cf=fin[:-1].mean(0);rf=np.linalg.norm((fin-cf)[:,1:],axis=1)
    rh=rf+(np.where(rm>0,rm,rf)-rf).clip(-.01,.06)*.22+.002;b=np.where(rt>0,rt-.004+.007*min(1,t*4),rh);u=sm(np.clip(t/.45,0,1));v=sm(np.clip((t-.45)/.55,0,1));r=(b*(1-u)+np.maximum(rh,b*(t<.6))*u)*(1-v)+rf*v;c=cen*(1-v)+np.array([-.255,cf[1],cf[2]])*v
    if k==0:r=r*.55;c=c+[.035,0,-.012]
    r=np.r_[r[:-1],r[:1]];
    for _ in range(3):r[:-1]=(np.roll(r[:-1],1)+2*r[:-1]+np.roll(r[:-1],-1))/4
    r[-1]=r[0];G_[k]=c+dr*r[:,None]
xs_=np.linspace(.255,xv[-1],NR-NH+1)[1:]
for k,x in enumerate(xs_):G_[NH+k]=seccion(x,np.interp(x,[.255,.36,.46,.6,.7],[.2,.17,.12,.12,.04]))
z=G_[:NH,:,2];z[z>1.44]=1.44+(z[z>1.44]-1.44)*np.repeat(np.linspace(.15,.9,NH)[:,None]**.8,NA,1)[z>1.44]
for _ in range(2):G_[2:-2]=(G_[1:-3]+2*G_[2:-2]+G_[3:-1])/4
d,j=cKDTree(VM).query(G_.reshape(-1,3),k=8);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);w=np.einsum('pk,pkb->pb',w,WV[j]).reshape(NR,NA,-1)
q=G_[:NH].reshape(-1,3);d,j=cKDTree(R0[it]).query(q,k=6);z=1/(d+.004)**2;z/=z.sum(1,keepdims=True);z=np.einsum('pk,pkb->pb',z,W[it[j]]).reshape(NH,NA,-1);u=sm(np.clip((-G_[:NH,:,0]-.155)/.115,0,1))[...,None]*sm(np.clip(np.arange(NH)/3,0,1))[:,None,None];w[:NH]=z*(1-u)+w[:NH]*u   # el borde va con el torso
for _ in range(4):w[1:-1]=(w[:-2]+2*w[1:-1]+w[2:])/4;w[:,:-1]=(np.roll(w[:,:-1],1,1)+2*w[:,:-1]+np.roll(w[:,:-1],-1,1))/4;w[:,-1]=w[:,0]
ua,la=gi['upperarm_r'],gi['lowerarm_r'];cod=lambda x:sm(np.clip((x-.411)/.11,0,1))
k=-G_[...,0]>.33;k&=-G_[...,0]<.6;z=cod(-G_[...,0][k]);w[k]=0;w[k,ua]=1-z;w[k,la]=z
w=w.reshape(nb,-1);o=np.argsort(-w,1)[:,:4];z=np.zeros_like(w);np.put_along_axis(z,o,np.take_along_axis(w,o,1),1);w=z/z.sum(1,keepdims=True)
def nor(p):
    du=np.gradient(p,axis=1);du[:,0]=du[:,-1]=(p[:,1]-p[:,-2])/2;n=np.cross(np.gradient(p,axis=0),du);n/=np.linalg.norm(n,axis=2)[...,None]+1e-9;c=p-p[:,:-1].mean(1,keepdims=True);return n if (n*c).sum()>0 else -n
Dm=np.einsum('vb,bij,vj->vi',w,MA,np.c_[G_.reshape(-1,3),np.ones(nb)])[:,:3].reshape(NR,NA,3);nR,nD=nor(G_),nor(Dm);sw=[gi[n[:-1]+('l' if n[-1]=='r' else 'r')] if n[-2:] in('_l','_r') else gi[n] for n in GN];es=np.array([-1,1,1])
for a,q in((ib[:nb],(G_,Dm,nR,nD,w)),(ib[nb:],(G_*es,Dm*es,nR*es,nD*es,w[:,sw]))):R0[a],D_[a],N0[a],N[a]=(v.reshape(-1,3) for v in q[:4]);W[a]=q[4]
ic=np.where(Ta=='codera')[0]
for l,q in(('r',ic[R0[ic,0]<0]),('l',ic[R0[ic,0]>0])):z=cod(np.abs(R0[q,0]));W[q]=0;W[q,gi['upperarm_'+l]]=1-z;W[q,gi['lowerarm_'+l]]=z;e=1+.16*(1-np.clip(np.abs(np.abs(R0[q,0])-.47)/.07,0,1)**2);R0[q,1]=.06+(R0[q,1]-.06)*e
bw,bh=TAM['brazo'];bx,by=pos['brazo'];dX,dY,dZ=(denso(Dm[...,k],bw,bh) for k in range(3));dN=np.stack([denso(nD[...,k],bw,bh) for k in range(3)],-1);dN=np.stack([dN[...,0],-dN[...,1],dN[...,2]],-1);dN/=np.linalg.norm(dN,axis=2)[...,None]+1e-9;tex[by:by+bh,bx:bx+bw]=color({'tex':'brazo'},dX/S,-dY/S,Z0-dZ/S,dN)
z=tex[by:by+158,bx+195:bx+335];m=cv2.GaussianBlur(cv2.dilate((z.min(2)<205).astype(np.float32),np.ones((13,13))),(0,0),4)[...,None];m[-14:]*=np.linspace(1,0,14)[:,None,None];z[:]=z*(1-m)+np.array([232,241,248.])*m   # tinta del contorno detrás del hombro
# relleno de bordes del atlas
_,l=cv2.distanceTransformWithLabels((usa==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ys_,xs_=np.where(usa>0);lut=np.zeros((l.max()+1,2),int);lut[l[ys_,xs_]]=np.c_[ys_,xs_];q=lut[l];tex=tex[q[...,0],q[...,1]]
c4=D_[Fq];fn=np.cross(c4[:,1]-c4[:,0]+c4[:,2]-c4[:,3],c4[:,3]-c4[:,0]+c4[:,2]-c4[:,1]);mal=(fn*N[Fq].sum(1)).sum(1)<0;Fq[mal]=Fq[mal][:,::-1]
cv2.imwrite('orion3d_color.png',np.clip(tex,0,255).astype(np.uint8));np.savez('orion3d.npz',D=D_,R=R0,N=N0,ND=N,U=U,W=W,F=Fq,G=np.array(GN),T=np.array(out['T']));print(len(D_),'vértices',len(Fq)*2,'triángulos')
