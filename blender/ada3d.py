# Ada en volumen: mismo método que Orion (piezas con las siluetas de la lámina, pintadas con ella, pesos del maniquí femenino) → ada3d.npz, ada3d_color.png, ada_caras.png
from comun3d import *
S=.0016;CX,CS,CB,Z0=457.5,1078,1599,1135   # metros por píxel; centro de frente, perfil y espalda; suelo (lámina Y54)
B=cv2.imread('ada_limpia.png').astype(np.float32);BR=cv2.imread('ada_brazo.png').astype(np.float32)
MQ=pickle.load(open('maniqui_f.pkl','rb'));GN=MQ['G'];gi={n:i for i,n in enumerate(GN)}
PZ=[]
def pieza(n,x,f,y,hueso=None,cand=None,cerr=True,esp=False,tex=None,**k):P=np.stack(np.broadcast_arrays((x-CX)*S,-(f-CS)*S,(Z0-y)*S),-1).astype(float);PZ.append(dict(n=n,P=P,hueso=hueso,cand=cand,cerr=cerr,esp=esp,tex=tex or n,**k))
vu=lambda n:np.linspace(0,2*np.pi,n+1)
def tubo(T,ys,nu,n=2.35,t=None):f=tab(T);t=vu(nu) if t is None else t;q=[anillo(*f(y),t,n) for y in ys];return np.array([a for a,_ in q]),np.array([b for _,b in q]),np.repeat(np.array(ys,float)[:,None],len(t),1)
def cierra(X,F,Y,g0=.0,g1=.0,d=3):  # tapa los dos extremos hacia dentro
    c=X.mean(1,keepdims=True),F.mean(1,keepdims=True);e=lambda i,g:(c[0][[i]]+(X[[i]]-c[0][[i]])*g,c[1][[i]]+(F[[i]]-c[1][[i]])*g);a,z=e(0,g0),e(-1,g1);return np.r_[a[0],X,z[0]],np.r_[a[1],F,z[1]],np.r_[Y[:1]+d*(g0>.5),Y,Y[-1:]-d*(g1>.5)]
R=lambda a,b,d:list(np.linspace(a,b,int(round((b-a)/d))+1))
CHA=[[234,404,511,1020,1112],[241,382,533,1010,1120],[248,360,555,1005,1127],[256,346,569,1001,1132],[270,346,569,997,1140],[290,352,563,995,1150],[310,359,556,994,1160],[330,366,551,995,1167],[345,367,550,998,1169],[360,369,549,1002,1167],[380,371,547,1008,1161],[400,371,547,1010,1156],[420,370,547,1008,1153],[440,369,548,1004,1151],[446,369,548,1004,1150]]
JER=[[226,420,495,1030,1104],[250,405,510,1018,1112],[270,398,517,1008,1122],[300,384,531,1005,1145],[340,385,530,1006,1158],[380,390,525,1016,1151],[420,395,520,1019,1146],[455,394,521,1019,1143],[474,390,525,1019,1142]]
CAD=[[450,393,522,1020,1144],[460,392,523,1020,1144],[468,386,527,1020,1145],[480,378,536,1022,1146],[500,366,547,1020,1149],[520,357,552,1013,1150],[540,351,556,1007,1148],[560,347,558,1005,1146],[580,345,560,1005,1145],[600,344,560,1008,1143],[612,348,556,1013,1139]]
PIE=[[560,360,447,1020,1134],[580,353,449,1013,1138],[600,347,450,1010,1139],[616,344.5,450,1014,1140],[640,345,450,1020,1139],[680,351,450,1023,1134],[700,356,449,1023,1130],[740,366,448,1025,1121],[780,374,448,1026,1114],[800,375,448,1023,1111],[820,377,447,1021,1108],[840,379,446,1017,1105],[860,376,449,1010,1098],[880,374,451,1005,1096],[892,376,450,1007,1093],[902,383,443,1012,1084]]
BOT=[[897,376,449,1005,1090],[905,377,449,1005,1090],[920,380,448,1005,1087],[960,386,446,1007,1082],[1000,391,444,1011,1077],[1020,392,443,1012,1075],[1036,391,443,1011,1075],[1046,389,446,1008,1078],[1056,392,443,1010,1077],[1070,396,442,1010,1076]]
MAN=[[254,334,346,1034,1058],[258,331,351,1024,1072],[266,328,356,1016,1082],[280,327,362,1012,1092],[300,327,367,1010,1094],[320,328,368,1014,1088],[330,324,369,1016,1084],[345,328,371,1019,1084],[360,327,372,1021,1082],[380,325,373,1022,1081],[400,322,372,1021,1080],[420,319,369,1021,1081],[440,315,366,1021,1084],[460,308,363,1024,1086],[480,303,361,1028,1088],[500,301,358,1031,1090],[520,299,355,1035,1094],[540,297,352,1039,1097],[556,296,350,1041,1099]]
PUN=[[543,291,345,1043,1106],[546,289,347,1041,1108],[570,287,345,1045,1110],[592,286,342,1050,1112],[598,287,340,1052,1111]]
# jersey y chaqueta abierta (c: de borde a borde por detrás)
pieza('jersey',*cierra(*tubo(JER,[226,238]+R(250,474,11),36),.0,.8),cand='torso')
ab=tab([[234,27],[262,24],[285,22],[337,22.5],[446,28]]);ys=[234,240,247]+R(256,440,10)+[446];X=[];F=[]
td=np.linspace(0,2*np.pi,721)
for y in ys:
    a=tab(CHA)(y);x,f=anillo(*a,td);w=ab(y)[0];dx=np.abs(x-CX);t0=td[np.where((f>(a[2]+a[3])/2)&(td<np.pi/2)&(dx>=w))[0][0]];x,f=anillo(*a,np.linspace(t0,2*np.pi-t0,43));c=(a[0]+a[1])/2;q=lambda i:(np.r_[x[i]+(c-x[i])*.1],np.r_[f[i]-9]);p,z=q(0),q(-1);X.append(np.r_[p[0],x,z[0]]);F.append(np.r_[p[1],f,z[1]])
X,F=np.array(X),np.array(F);Y=np.repeat(np.array(ys,float)[:,None],X.shape[1],1);c=X.mean(1,keepdims=True)[-1],F.mean(1,keepdims=True)[-1]
pieza('chaqueta',np.r_[X,c[0]+(X[-1:]-c[0])*.9],np.r_[F,c[1]+(F[-1:]-c[1])*.9],np.r_[Y,Y[-1:]-5],cand='torso',cerr=False)
pieza('cadera',*cierra(*tubo(CAD,[450,455,461,468,476]+R(486,612,9.5),40),.94,.35,2),cand='torso')
pieza('pierna',*tubo(PIE,R(560,860,12)+[868,876,884,892,902],26,2.2),cand='pierna',esp=True)
pieza('bota',*cierra(*tubo(BOT,[897,903,912]+R(926,1030,13)+[1037,1044,1050,1057,1070],24,2.3),.86,1,8),cand='bota',esp=True)
fb=tab([[1005,1092,1132,12],[1008,1076,1134,18],[1013,1066,1134,21],[1022,1060,1134,22.5],[1036,1058,1134,23.5],[1050,1058,1133,23.5],[1064,1060,1134,24],[1076,1066,1135,25.5],[1086,1079,1135,27],[1096,1091,1135,28.5],[1108,1103,1135,29],[1120,1110,1135,27.5],[1131,1115,1135,22.5],[1139,1119,1134,14.5],[1143,1123,1131,6]]);X,F,Y=[],[],[]
for p in(1005,1008,1013,1022,1036,1050,1064,1076,1086,1096,1108,1120,1131,1139,1143):
    t0,t1,w=fb(p);t=vu(22);s,c=np.sin(t),np.cos(t);m=2.9;r=(np.abs(s)**m+np.abs(c)**m)**(-1/m);k=np.where(c>0,1-.3*np.clip(c*r,0,1)**1.5*min(1,(t1-t0)/60),1.);y=(t0+t1)/2-(t1-t0)/2*c*r;arco=(p>1040)&(p<1058)&(c<-.3);X.append(CX-46-3*(p-1040)/100+w*s*r*k);Y.append(np.where(arco,np.minimum(y,1124),y));F.append(np.full(23,p+0.))
o=lambda v:np.r_[v[:1]*0+v[:1].mean(),v,v[-1:]*0+v[-1:].mean()];X,F,Y=map(np.array,(X,F,Y));pieza('pie',o(X),o(F),o(Y),cand='bota',esp=True)
x,f,y=tubo(MAN,[254,258,264]+R(272,556,9.8),24,2.2);pieza('manga',np.r_[x[:1]*0+x[:1].mean(),x],np.r_[f[:1]*0+f[:1].mean(),f],np.r_[y[:1]-1,y],cand='brazo',esp=True)
pieza('puno',*cierra(*tubo(PUN,[543,546,558,570,581,592,598],24,2.5),.8,.82,4),hueso='lowerarm',esp=True)
exec(open('ada_cabeza.py').read()) if __import__('os').path.exists('ada_cabeza.py') else None
# ---- atlas
TAM={'jersey':(500,420),'chaqueta':(1000,470),'cadera':(760,330),'pierna':(400,640),'bota':(330,360),'pie':(300,300),'manga':(400,600),'puno':(300,130),'cuello':(420,110),'cuelloint':(260,130),'nuca':(200,110),'pelo':(1000,640),'mechon':(96,300),'plata':(96,300),'gafa':(24,24),'oreja':(130,150)}
AT=2048;pos={};x=y=al=4;usa=set(p['tex'] for p in PZ)-{'cara'}
for n in sorted(usa,key=lambda n:-TAM[n][1]):
    w,h=TAM[n]
    if x+w+4>AT:x=4;y+=al+6;al=0
    pos[n]=(x,y);x+=w+6;al=max(al,h)
assert y+al<AT-80,(y,al);tex=np.zeros((AT,AT,3),np.float32);lleno=np.zeros((AT,AT),np.uint8)
im=lambda x,y,I=B:muestra(I,x,y)
def cuerpo(n,P,N):
    x=P[...,0]/S+CX;f=CS-P[...,1]/S;y=Z0-P[...,2]/S;nx,nf,nz=N[...,0],-N[...,1],N[...,2];I=BR if n in('manga','puno') else B;E=6
    a,b=x.min(1,keepdims=True),x.max(1,keepdims=True);c,d=f.min(1,keepdims=True),f.max(1,keepdims=True);m=4.5;xc=np.clip(x,a+m,np.maximum(b-m,a+m));fc=np.clip(f,c+m,np.maximum(d-m,c+m));wf=np.clip(nf,0,1)**E;wb=np.clip(-nf,0,1)**E;ws=np.abs(nx)**E
    if n=='manga':y=np.maximum(y,np.interp(np.abs(x-CX),[88,100,112,124,131],[262,262,265,270,284]));fc=np.where(y<300,np.clip(fc,1022,1084),fc);iz=np.interp(y,[r[0] for r in MAN],[r[1] for r in MAN])+5;xc=np.maximum(xc,iz);ws=ws*(nx<0)+1e-3
    if n=='puno':ws=ws*(nx<0)+1e-3
    if n in('pierna','bota'):ws=ws*1.;fc=np.clip(fc,c+m,np.minimum(d-m,1092 if n=='pierna' else d-m-4))
    if n=='bota':y=np.maximum(y,908)
    if n=='pierna':y=np.minimum(y,893)
    if n=='pie':
        r=im(np.clip(f,1013,1136),np.clip(y,np.interp(f,[1006,1022,1076,1096,1120,1140],[1082,1068,1072,1099,1117,1126]),1127),B);return r
    if n=='jersey':ws=ws*0+1e-6;y=np.clip(y,212,447);xc=CX+np.clip(xc-CX,-19,19)*1.;wb=wb*0
    if n=='chaqueta':
        y=np.clip(y,238,441);xc=np.where(y<262,CX+(xc-CX)*.96,xc);sep=np.maximum(np.abs(xc-CX),np.interp(y,[262,285,337,446],[24,23,23.5,28])+3.5);xf=CX+np.sign(xc-CX+1e-6)*sep
        r=(im(xf,y)*wf[...,None]+im(CB-(xc-CX),y)*wb[...,None]+im(fc,y)*ws[...,None])/(wf+wb+ws+1e-9)[...,None];h,w=y.shape;v=np.linspace(0,43+2,w)[None];den=np.clip(1.4-np.minimum(v,45-v),0,1)[...,None];return r*(1-den)+np.array([38,22,52.])*den
    if n=='cadera':y=np.clip(y,455,609)
    wf=wf+1e-3*(nf>=0);wb=wb+1e-3*(nf<0);e=np.clip((.42-np.abs(nf))/.22,0,1)[...,None];sv=lambda q,p:im(q,p,I)*(1-e)+im(q,p,I_[id(I)])*e
    xb=CB+(xc-CX)*(1 if n not in('chaqueta','cadera') else -1);xb=np.minimum(xb-13,np.interp(y,[900,960,1040,1070],[1569,1566,1560,1560])) if n=='bota' else xb
    return (sv(xc,y)*wf[...,None]+sv(xb,y)*wb[...,None]+im(fc,y,I)*ws[...,None])/(wf+wb+ws)[...,None]
I_={id(I):cv2.GaussianBlur(I,(0,0),sigmaX=3,sigmaY=26) for I in(B,BR)}
# ---- huesos en la postura del dibujo
H=MQ['H'];D={n:h.copy() for n,h in H.items()};px=lambda x,f,y:np.array([(x-CX)*S,-(f-CS)*S,(Z0-y)*S])
for s,l in((1,'r'),(-1,'l')):
    for n,(X,F,Y) in dict(thigh=(-58,1079,552),calf=(-46,1066,826),foot=(-41,1046,1070),ball=(-47,1118,1126),ball_leaf=(-48,1142,1127),upperarm=(-105,1048,256),lowerarm=(-114,1050,432),hand=(-143,1084,604)).items():D[n+'_'+l]=px(CX+X*s,F,Y)
hijo={'thigh':'calf','calf':'foot','foot':'ball','ball':'ball_leaf','upperarm':'lowerarm','lowerarm':'hand'};MB={}
for n in GN:
    M=np.eye(4);b,_,l=n.rpartition('_')
    if b in hijo:h,k=H[n],H[hijo[b]+'_'+l];dr=k-h;dd=D[hijo[b]+'_'+l]-D[n];e=dr/np.linalg.norm(dr);A=giro(dr,dd)@(np.eye(3)+(np.linalg.norm(dd)/np.linalg.norm(dr)-1)*np.outer(e,e));M[:3,:3]=A;M[:3,3]=D[n]-A@h
    if any(k in n for k in('hand','thumb','index','middle','ring','pinky')):l=n[-1];A=giro(H['hand_'+l]-H['lowerarm_'+l],D['hand_'+l]-D['lowerarm_'+l]);M[:3,:3]=A;M[:3,3]=D['hand_'+l]-A@H['hand_'+l]
    MB[n]=M
MA=np.array([MB[n] for n in GN]);WV=MQ['W']/MQ['W'].sum(1,keepdims=True);VM=MQ['V'];VD=np.einsum('vb,bij,vj->vi',WV,MA,np.c_[VM,np.ones(len(VM))])[:,:3]
dom=np.array(GN)[WV.argmax(1)];base=np.array([d.rpartition('_')[0] if d[-2:] in('_l','_r') else d for d in dom]);peso=lambda k:sum(WV[:,gi[n]] for n in GN if n.startswith(k))
CAN={'torso':np.isin(base,['pelvis','spine_01','spine_02','spine_03','clavicle','neck_01','upperarm','thigh'])&(peso('upperarm')<.6)&(peso('thigh')<.7)&(peso('lowerarm')+peso('hand')<.02),'brazo':np.isin(base,['upperarm','lowerarm','hand','clavicle']),'pierna':np.isin(base,['thigh','calf','foot','pelvis']),'bota':np.isin(base,['foot','ball','calf'])}
TR={k:(np.where(m)[0],cKDTree(VD[m])) for k,m in CAN.items()}
def pesos(P,cand,f,cerr):
    ix,t=TR[cand];d,j=t.query(P,k=8);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);W=np.einsum('pk,pkb->pb',w,WV[ix[j]]).reshape(f+(-1,))
    for _ in range(3):
        W[1:-1]=(W[:-2]+2*W[1:-1]+W[2:])/4;W[:,1:-1]=(W[:,:-2]+2*W[:,1:-1]+W[:,2:])/4
        if cerr:W[:,0]=W[:,-1]=(W[:,0]+W[:,-1]+W[:,1]+W[:,-2])/4
    return W.reshape(len(P),-1)
CR=[gi[n[:-1]+('l' if n[-1]=='r' else 'r')] if n[-2:] in('_l','_r') else gi[n] for n in GN];es1=np.array([-1,1,1])
out={k:[] for k in('D','N','U','W','F','T')};nv=0
for q in PZ:
    P=q['P'];h,w=P.shape[:2];N=normales(P,q['cerr']);sg=q.get('sg')
    if sg is None:c=P-(q['cen'] if 'cen' in q else P.mean(1,keepdims=True));sg=1 if (N*c)[2:-2].sum()>0 else -1
    N=N*sg;n=q['tex']
    if n!='cara':
        x0,y0=pos[n];tw,th=TAM[n]
        if not q.get('reusa'):d=denso(N,tw,th);d/=np.linalg.norm(d,axis=2)[...,None]+1e-9;tex[y0:y0+th,x0:x0+tw]=(q['pinta'] if 'pinta' in q else cuerpo)(n,denso(P,tw,th),d);lleno[y0:y0+th,x0:x0+tw]=255
        uu,vv=np.meshgrid(np.linspace(0,tw-1,w),np.linspace(0,th-1,h));U=np.c_[(x0+uu.ravel()+.5)/AT,(y0+vv.ravel()+.5)/AT]
    else:U=q['uv'].reshape(-1,2)
    ip=np.arange(h*w).reshape(h,w);fa=np.stack([ip[:-1,:-1],ip[:-1,1:],ip[1:,1:],ip[1:,:-1]],-1).reshape(-1,4)
    if sg<0:fa=fa[:,::-1]
    for es in((0,1) if q['esp'] else (0,)):
        l='l' if es else 'r';Pq=P.reshape(-1,3)*(es1 if es else 1);Nq=N.reshape(-1,3)*(es1 if es else 1)
        if q['hueso']:W=np.zeros((h*w,len(GN)));W[:,gi[q['hueso'] if q['hueso'] in gi else q['hueso']+'_'+l]]=1
        else:W=pesos(P.reshape(-1,3),q['cand'],(h,w),q['cerr']);W=W[:,CR] if es else W
        for k,v in zip('DNUWF',(Pq,Nq,U,W,(fa[:,::-1] if es else fa)+nv)):out[k].append(v)
        out['T']+=[q['n']]*(h*w);nv+=h*w
# manos del maniquí: guantes() las funde después en Blender
MH=pickle.load(open('manos_f.pkl','rb'));WH,VH=MH['W'],MH['V'];mx,my=AT-72,AT-72;g=np.linspace(0,1,64)[:,None,None];tex[my:my+64,mx:mx+64]=np.array([150,200,246.])*g+np.array([84,138,206.])*(1-g);lleno[my:my+64,mx:mx+64]=255
VN=np.zeros_like(VH)
for f in MH['F']:v=VH[list(f)];VN[list(f)]+=np.cross(v[1]-v[0],v[2]-v[0])
VN/=np.linalg.norm(VN,axis=1)[:,None]+1e-12;Dh=np.einsum('vb,bij,vj->vi',WH,MA,np.c_[VH,np.ones(len(VH))])[:,:3];Nh=np.einsum('vb,bij,vj->vi',WH,MA[:,:3,:3],VN)
for k,v in zip('DNUWF',(Dh,Nh,np.c_[np.full(len(VH),(mx+32)/AT),(my+4+56*np.clip(VN[:,2]*.9+.6,0,1))/AT],WH,np.array([f if len(f)==4 else (*f,f[-1]) for f in MH['F'] if len(f) in(3,4)])+nv)):out[k].append(v)
out['T']+=['mano']*len(VH)
D_,N,U,W,Fq=(np.concatenate(out[k]) for k in 'DNUWF');Ta=np.array(out['T'])
def top4(W):o=np.argsort(-W,1)[:,:4];k=np.zeros_like(W);np.put_along_axis(k,o,np.take_along_axis(W,o,1),1);return k/k.sum(1,keepdims=True)
W=top4(W);A=np.einsum('vb,bij->vij',W,MA);R0=np.einsum('vij,vj->vi',np.linalg.inv(A),np.c_[D_,np.ones(len(D_))])[:,:3];N0=np.einsum('vji,vj->vi',A[:,:3,:3],N);N0/=np.linalg.norm(N0,axis=1)[:,None]+1e-9
exec(open('ada_manga.py').read()) if __import__('os').path.exists('ada_manga.py') else None
_,l=cv2.distanceTransformWithLabels((lleno==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);a,b=np.where(lleno>0);lut=np.zeros((l.max()+1,2),int);lut[l[a,b]]=np.c_[a,b];q=lut[l];tex=tex[q[...,0],q[...,1]]
c4=D_[Fq];fn=np.cross(c4[:,1]-c4[:,0]+c4[:,2]-c4[:,3],c4[:,3]-c4[:,0]+c4[:,2]-c4[:,1]);mal=(fn*N[Fq].sum(1)).sum(1)<0;Fq[mal]=Fq[mal][:,::-1]
cv2.imwrite('ada3d_color.png',np.clip(tex,0,255).astype(np.uint8));np.savez('ada3d.npz',D=D_,R=R0,N=N0,ND=N,U=U,W=W,F=Fq,G=np.array(GN),T=Ta);print(len(D_),'vértices',len(Fq)*2,'triángulos')
