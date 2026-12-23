# lámina E03 -> traje del eco con las mismas piezas y medidas que a/orion.json (comparte geometría con Orion)
import cv2,numpy as np,json
from PIL import Image
S=cv2.imread('../ref/alta/03_enemigos_trampas/03_enemigos_trampas/ECOS_ENEMIGO_E03_eco_turnaround_estados_nilo.png');J=json.load(open('a/orion.json'))
e=lambda x,y:(x/1.367+180,y/1.367+10);v=lambda x,y:(x*1.3653,y*1.3653)
# pieza: filas de la lámina (y, borde izquierdo, borde derecho)
Z={'muslo':(e,[(380,182,250),(450,162,243),(520,151,225),(590,150,206)]),'musloF':(e,[(385,258,325),(450,266,343),(520,285,354),(590,300,355)]),
'pelvis':(e,[(360,826,903),(400,834,906),(450,842,905),(520,848,890)]),'torso':(e,[(135,805,866),(200,850,893),(260,838,908),(310,826,903),(352,824,903)]),
'frente':(e,[(150,215,292),(200,168,333),(260,175,333),(320,186,318),(375,188,320)]),'espalda':(v,[(85,886,924),(115,864,946),(150,868,944),(185,874,938),(210,872,940)]),
'brazo':(e,[(168,768,832),(220,761,840),(300,768,818)]),'ante':(e,[(305,765,815),(360,765,812),(445,770,812)]),'mano':(e,[(450,780,816),(512,784,812)]),
'brazoF':(e,[(170,340,383),(260,346,391),(330,362,405),(430,378,413),(520,370,408)]),'tibia':(e,[(640,304,360),(690,303,374),(740,320,375),(790,328,370)]),'bota':(e,[(795,775,842),(840,770,850),(858,766,872),(872,766,890),(895,766,893)])}
at=np.zeros((1152,1024,3),np.uint8)
for n,(f,F) in Z.items():
    P=J[n];w,h=P['w'],P['h'];y=np.arange(h);t=y/(h-1)*(F[-1][0]-F[0][0])+F[0][0];ys=[r[0] for r in F];L=np.interp(t,ys,[r[1] for r in F]);R=np.interp(t,ys,[r[2] for r in F])
    if n in('frente','espalda'):a,b=np.zeros(h),np.full(h,w-1.)
    else:
        k=(np.arange(32)+.5)/32*h;q=np.array(P['f'],float);a=np.interp(y,k,q[:,0]);b=np.interp(y,k,q[:,1])
    X=np.arange(w)[None];u=np.clip((X-a[:,None])/np.maximum(4,(b-a)[:,None]),.02,.98);sx=L[:,None]+u*(R-L)[:,None];sy=np.repeat(t[:,None],w,1);mx,my=f(sx,sy)
    at[P['y']:P['y']+h,P['x']:P['x']+w]=cv2.remap(S,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
at=(255*(at/255.)**.78).astype('uint8');Image.fromarray(at[...,::-1]).save('a/eco.webp',quality=88,method=6);cv2.imwrite('/tmp/ea.png',at)
