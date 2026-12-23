# serie H (ref/hist): fondos de escena, seis caras de Nilo y doce viñetas de recuerdos; pinta el nombre en la avioneta
import cv2,numpy as np
R='../ref/hist/';A=R+'ORION_ECOS_SERIE_H_parte1_H01-H04/piezas/';B=R+'ORION_ECOS_SERIE_H_parte2_H05-H07/piezas/'
def sal(n,im,q=80):cv2.imwrite('a/'+n+'.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])
G=lambda im:cv2.resize(im,(1600,900),interpolation=cv2.INTER_AREA)
for n,f in(('h01',A+'H01_la_llamada'),('h02',R+'ORION_ECOS_H02_V02/H02_primer_vuelo_v02'),('h03',A+'H03_final_recordar'),('h04',A+'H04_final_nilo')):sal(n,G(cv2.imread(f+'.png')))
im=cv2.imread(A+'H02_primer_vuelo.png');sal('h02c',G(im))
# NILO a brocha: trazos de niño sobre un lienzo plano, llevados a la chapa
L=np.zeros((520,1200),np.uint8);rng=np.random.default_rng(4)
T=[[(110,420),(122,110)],[(122,110),(300,408)],[(300,408),(318,92)],[(452,120),(440,415)],[(590,95),(585,405)],[(585,405),(760,392)]]
T.append([(975+118*np.cos(a),252+158*np.sin(a)) for a in np.linspace(-1.75,4.7,40)])
for t in T:
    t=np.array(t,float);p=np.concatenate([np.linspace(t[i],t[i+1],30) for i in range(len(t)-1)])
    for i,(x,y) in enumerate(p):cv2.circle(L,(int(x+5*np.sin(i*.21)),int(y+4*np.sin(i*.17+1))),int(27+4*np.sin(i*.4)),255,-1,cv2.LINE_AA)
cv2.line(L,(318,110),(321,150),255,14,cv2.LINE_AA);cv2.line(L,(672,400),(674,462),255,13,cv2.LINE_AA)
L=cv2.GaussianBlur(L,(0,0),2).astype(np.float32)/255
br=cv2.GaussianBlur(rng.random((520,1200)).astype(np.float32),(0,0),sigmaX=26,sigmaY=1.6);L*=np.clip(.62+(br-br.mean())/br.std()*.09+.25,.45,1)
M=cv2.getPerspectiveTransform(np.float32([[60,40],[1140,40],[1140,480],[60,480]]),np.float32([[1462,598],[1728,622],[1706,760],[1454,772]]))
m=cv2.warpPerspective(L,M,(2048,1152),flags=cv2.INTER_AREA)[...,None]
lu=im.astype(np.float32).mean(2,keepdims=True)/205;tin=np.array([128,70,14],np.float32)*lu
sal('h02n',G((im*(1-m*.93)+tin*m*.93).clip(0,255).astype(np.uint8)),84)
# caras de Nilo: fondo negro puro a transparente
im=cv2.imread(B+'H05_nilo_expresiones.png');a=cv2.erode((im.max(2)*8.).clip(0,255).astype(np.uint8),np.ones((3,3),np.uint8));im=np.dstack([im,a]);sal('nilo',cv2.resize(im,(672,448),interpolation=cv2.INTER_AREA),84)
sal('recus',cv2.resize(np.vstack([cv2.imread(B+'H06_recuerdos_a.png'),cv2.imread(B+'H07_recuerdos_b.png')]),(900,1200),interpolation=cv2.INTER_AREA),80)
