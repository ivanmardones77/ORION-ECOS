# lámina Y54 de Ada sin bufanda, sable ni brazo delante: lo tapado se rehace con lo que hay al lado → ada_limpia.png
from comun3d import *
B=cv2.imread('../ref/orig/piezas/Y54_v02_ada_turnaround_bufanda_cuello.png').astype(np.float32);Y,X=np.mgrid[0:B.shape[0],0:B.shape[1]].astype(np.float32);O=B.copy()
GR,GS,GO=np.array([54,40,140.]),np.array([50,28,62.]),np.array([70,58,176.]);TE,TO,TI=np.array([92,86,14.]),np.array([46,38,8.]),np.array([24,14,10.]);LA=np.array([60,150,196.])
def pon(m,c,b=1.2):m=cv2.GaussianBlur(m.astype(np.float32),(0,0),b)[...,None];B[:]=B*(1-m)+c*m
def poli(p):m=np.zeros(B.shape[:2],np.uint8);cv2.fillPoly(m,[(np.array(p)*16).astype(np.int32)],255,lineType=cv2.LINE_AA,shift=4);return m/255.
def lin(p,g=2,c=TI):m=np.zeros(B.shape[:2],np.uint8);cv2.polylines(m,[(np.array(p)*16).astype(np.int32)],False,255,max(1,round(g)),cv2.LINE_AA,4);pon(m/255.,c,.5)
def re(m,x,y):pon(m,muestra(O,x,y))
# frente: hombros, solapas y jersey bajo la bufanda
esp=lambda p:[(915-x,y) for x,y in p]
for f in(lambda p:p,esp):
    pon(poli(f([(368,250),(396,232),(438,228),(438,294),(424,296),(398,284),(386,266)])),GR);pon(poli(f([(404,236),(420,232),(437,262),(437,290),(424,292),(396,278)])),GO*.9)
    lin(f([(404,236),(400,258),(394,277)]),2);lin(f([(420,230),(437,262),(436,286)]),2);lin(f([(372,250),(404,238)]),1.6)
pon(poli([(437,205),(478,205),(478,286),(437,286)]),TE*.8);pon(poli([(437,205),(478,205),(478,232),(437,232)]),TO);lin([(457,232),(457,288)],2,LA*.8)
# espalda: la mitad izquierda, en espejo
L=np.interp(Y,[213,440,500,560,600,640,720,1000],[1571,1581,1595,1604,1609,1617,1640,1720]);R=np.interp(Y,[213,300,440,500,600,700,1000],[1634,1642,1660,1668,1690,1724,1880]);m=(X>L)&(X<R)&(Y>205)&(Y<1010)
xs=np.where(X>1599,3198-X,X);re(m,np.minimum(xs,L-4),Y);m2=(X>1500)&(X<1700)&(Y>206)&(Y<256);re(m2,np.minimum(np.where(X>1599,3198-X,X),1566),266+(256-Y)*.4);lin([(1599,206),(1599,436)],1.6)
pon(poli([(441,590),(461,590),(463,668),(447,668)]),np.array([40,28,12.]));pon(poli([(1584,604),(1606,604),(1606,656),(1589,656)]),np.array([40,28,12.]))
# perfil: hombro, costado, cadera y muslo que tapan bufanda, brazo y sable
pon(poli([(1000,275),(1012,255),(1036,243),(1062,239),(1092,252),(1142,285),(1146,200),(1000,200)]),GR)
C=B.copy()   # el brazo se pinta con esta; el torso, con la que sigue
cad=(Y>446)&(Y<606)&(X>1018)&(X<1114);re(cad,1114+(1114-X)*.26,Y);mus=(Y>594)&(Y<756)&(X>1034)&(X<1190);re(mus,np.clip(X,1034,1096),758+(756-Y)*.3)
lado=(Y>238)&(Y<446)&(X>1014)&(X<1092);pon(lado,TE*np.interp(Y,[250,330,360,446],[1,.95,.6,.5])[...,None]);lin([(1016,250),(1012,320),(1020,444)],2);lin([(1092,262),(1094,330),(1088,444)],2)
cv2.imwrite('ada_limpia.png',np.clip(B,0,255));cv2.imwrite('ada_brazo.png',np.clip(C,0,255));cv2.imwrite('/tmp/z.png',cv2.resize(np.clip(np.hstack([B[180:760,280:640],B[180:760,980:1200],B[180:760,1430:1780]]),0,255).astype(np.uint8),None,fx=1.6,fy=1.6))
