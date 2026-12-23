# tanda 2 (oblicua): endereza la caseta y el parapeto en texturas planas; antenas, a hoja de recortes
import cv2,numpy as np,json
A='/home/claude/dlc/ref/azotea2/piezas/';L=lambda n:cv2.imread(A+n)
W=lambda n,i,q=84:cv2.imwrite('a/'+n+'.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q])
def rec(i,p,w,h):return cv2.warpPerspective(i,cv2.getPerspectiveTransform(np.float32(p),np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_AREA)
c=L('09_caseta_ascensor_escalera_2048.png')
# hoja 1024x1024: tapa arriba izq. (512), puerta arriba der., lateral abajo izq.
o=np.zeros((1024,1024,3),np.uint8)
o[:512,:512]=rec(c,[(1020,322),(1732,702),(1012,1160),(306,764)],512,512)
o[:512,512:]=rec(c,[(306,790),(1008,1178),(1008,1660),(306,1262)],512,512)
o[512:,:512]=rec(c,[(1020,1178),(1730,730),(1730,1212),(1020,1660)],512,512)
V='/home/claude/dlc/ref/azotea2v2/';b=cv2.imread(V+'08_parapeto_recto_tileable_2048_v02.png')
# parapeto recto V2: 8 paneles de cara y 4 tapas, de junta a junta (repite sin fundido)
q=lambda p:[(x/.78125,400+y/.78) for x,y in p]
mu=np.zeros((256,1024,3),np.uint8);mu[:160]=rec(b,q([(103,122),(1497,122),(1465,222),(133,222)]),1024,160);mu[160:168]=mu[159];mu[168:]=rec(b,q([(122,36),(1480,36),(1504,94),(101,94)]),1024,88)
W('azo_muro',mu,86);W('azo_caseta',o,86);cv2.imwrite('/tmp/z4.png',o);cv2.imwrite('/tmp/z6.png',np.hstack([mu,mu])[:,300:1700])
J=[];at=np.zeros((512,1024,4),np.uint8);x=y=al=0
def pon(n,idx,alto):
    global x,y,al
    t=cv2.imread(V+n).astype(int);t=t if t.shape[1]==2048 else t;B,G,R=t[...,0],t[...,1],t[...,2]
    # fuera el magenta y la sombra pintada (magenta oscurecido): domina rojo y azul sobre verde con el rojo alto
    f=((np.minimum(R,B)-G>45)&(R>B*.72)).astype(np.uint8);m=1-f;m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)))
    k,_,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((25,25))));S=[s for s in st[1:] if s[4]>9000];hh=t.shape[0]/2;S.sort(key=lambda s:(s[1]+s[3]/2>hh,s[0]));print(n,len(S))
    m=cv2.erode(m,np.ones((3,3)))
    for i in idx:
        X,Y,w,h=[int(v) for v in S[i][:4]];q=m[Y:Y+h,X:X+w];ys,xs=np.where(q);X+=xs.min();Y+=ys.min();w=xs.max()-xs.min()+1;h=ys.max()-ys.min()+1
        p=t[Y:Y+h,X:X+w].astype(np.uint8).copy();q=m[Y:Y+h,X:X+w]
        ex=p.astype(int);ma=np.minimum(ex[...,2],ex[...,0])-ex[...,1]>30;ma&=ex[...,2]>ex[...,0]*.62;p[ma]=(p[ma]*.0+np.stack([ex[ma][:,1]*1.35]*3,1)).clip(0,255).astype(np.uint8)
        d,lab=cv2.distanceTransformWithLabels(1-q,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);I=np.zeros(lab.max()+1,int);yy,xx=np.where(q);I[lab[yy,xx]]=yy*w+xx;p=p.reshape(-1,3)[I[lab]].reshape(h,w,3)
        s=alto/h;c4=cv2.resize(np.dstack([p,q*255]),(max(1,int(w*s)),alto),interpolation=cv2.INTER_AREA)
        if x+c4.shape[1]+4>1024:x=0;y+=al+4;al=0
        at[y:y+alto,x:x+c4.shape[1]]=c4;J.append([x/1024,y/512,c4.shape[1]/1024,alto/512]);x+=c4.shape[1]+4;al=max(al,alto)
pon('10_antenas_parabolica_mastiles_4x2_magenta_v02.png',[0,1,2,3,4,5,7],210)
W('azo_piezas',at,88);j=json.load(open('a/azo.json'));j['piezas']=J;json.dump(j,open('a/azo.json','w'))
z=at[...,:3]*(at[...,3:]/255.)+np.array([60,120,60])*(1-at[...,3:]/255.);cv2.imwrite('/tmp/z5.png',z.astype(np.uint8))
