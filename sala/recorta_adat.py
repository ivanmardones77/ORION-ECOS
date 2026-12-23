# lámina Y54 v02 -> ropa de Ada con las mismas piezas y medidas que a/orion.json
import cv2,numpy as np,json
from PIL import Image
S=cv2.imread('../ref/orig/piezas/Y54_v02_ada_turnaround_bufanda_cuello.png');J=json.load(open('a/orion.json'))
e=lambda x,y:((x-1036)*2,(y-4)*2)
Z={'muslo':(e,[(245,1205,1264),(300,1213,1263),(350,1220,1261),(415,1225,1257)]),'musloF':(e,[(245,1272,1334),(300,1277,1329),(350,1281,1321),(415,1284,1315)]),
'pelvis':(e,[(238,1212,1328),(270,1206,1334),(300,1207,1332),(400,1224,1318)]),'torso':(e,[(126,1288,1332),(160,1286,1316),(200,1286,1312),(226,1284,1308),(246,1284,1308)]),
'frente':(e,[(116,1232,1308),(150,1216,1320),(200,1223,1311),(226,1224,1309),(246,1222,1312)]),'espalda':(e,[(112,1800,1874),(150,1786,1890),(200,1796,1884),(226,1798,1880),(246,1796,1880)]),
'brazo':(e,[(138,1318,1340),(180,1322,1346),(210,1325,1346)]),'ante':(e,[(210,1324,1346),(250,1319,1342),(296,1313,1338)]),'mano':(e,[(304,1319,1336),(338,1321,1334)]),
'brazoF':(e,[(138,1318,1340),(200,1324,1347),(292,1314,1339),(338,1321,1334)]),'tibia':(e,[(415,1225,1257),(458,1228,1261),(490,1227,1257),(520,1231,1253)]),'bota':(e,[(500,1552,1580),(530,1551,1579),(545,1546,1589),(558,1542,1606),(572,1542,1608)])}
at=np.zeros((1152,1024,3),np.uint8)
for n,(f,F) in Z.items():
    P=J[n];w,h=P['w'],P['h'];y=np.arange(h);t=y/(h-1)*(F[-1][0]-F[0][0])+F[0][0];ys=[r[0] for r in F];L=np.interp(t,ys,[r[1] for r in F]);R=np.interp(t,ys,[r[2] for r in F])
    if n in('frente','espalda'):a,b=np.zeros(h),np.full(h,w-1.)
    else:
        k=(np.arange(32)+.5)/32*h;q=np.array(P['f'],float);a=np.interp(y,k,q[:,0]);b=np.interp(y,k,q[:,1])
    X=np.arange(w)[None];u=np.clip((X-a[:,None])/np.maximum(4,(b-a)[:,None]),.02,.98);sx=L[:,None]+u*(R-L)[:,None];sy=np.repeat(t[:,None],w,1);mx,my=f(sx,sy)
    c=cv2.remap(S,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if n not in('frente','espalda','mano'):# fuera el papel crema
        m=((c.min(2)>105)&(c[...,2]>195)).astype(np.uint8);m=cv2.dilate(m,np.ones((7,7)));c=cv2.inpaint(c,m,5,cv2.INPAINT_TELEA)
    if n in('muslo','musloF','pelvis'):# el pantalón es azul: fuera la manga y la mano que se cuelan
        m=((c[...,2].astype(int)>c[...,0]-4)&(c.max(2)>45)).astype(np.uint8);m=cv2.dilate(m,np.ones((9,9)))>0
        for r in range(h):
            v=c[r][~m[r]]
            if len(v)>8:c[r][m[r]]=v[np.arange(m[r].sum())%len(v)]
            elif r:c[r]=c[r-1]
    # sin bufanda: la espalda se cierra con el paño de la izquierda y las vueltas del cuello pasan a ser tela granate
    if n=='espalda':
        for i in range(125):c[:,70+i]=c[:,int(70-i*.5)]
    if n in('frente','espalda'):
        q=np.zeros((h,w),np.uint8);cv2.fillPoly(q,[np.array([(0,0),(w,0),(w,42),(0,42)] if n=='espalda' else [(0,0),(w,0),(w,24),(205,38),(150,64),(120,78),(85,67),(45,44),(0,18)])],1);g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY)/255.
        c=np.where(q[...,None]>0,np.clip(g[...,None]*np.array([72,48,165])+4,0,255),c).astype(np.uint8)
    at[P['y']:P['y']+h,P['x']:P['x']+w]=c
at=(255*(at/255.)**.92).astype('uint8');Image.fromarray(at[...,::-1]).save('a/adat.webp',quality=88,method=6);cv2.imwrite('/tmp/ad.png',at)
