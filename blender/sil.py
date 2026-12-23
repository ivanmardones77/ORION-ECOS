import cv2,numpy as np
im=cv2.imread('../ref/alta/01_protagonista_nilo/01_protagonista_nilo/ECOS_PROTA_01_turnaround_nilo.png')
S=4;b=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
bg=np.median(im[5:200,5:200].reshape(-1,3),0);d=np.abs(b.astype(int)-bg).max(2)
wall=(d>26).astype(np.uint8);wall=cv2.morphologyEx(wall,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
f=wall.copy();m=np.zeros((f.shape[0]+2,f.shape[1]+2),np.uint8)
cv2.floodFill(f,m,(2,2),2)
for x,y in((181,1000),(181,1200),(700,1000),(700,1200),(94,720),(268,720),(610,760),(790,760),(1000,1100),(900,1200),(300,1000)):
    if f[y*S,x*S]==0:cv2.floodFill(f,m,(x*S,y*S),2)
k=(f!=2).astype(np.uint8)*255;k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));cv2.imwrite('mask4.png',k)
o=b.copy();o[k==0]=(120,200,90)
for i,(x0,x1,y0,y1) in enumerate(((0,370,260,860),(350,560,260,860),(540,870,260,860),(0,370,840,1400),(350,560,840,1400),(540,870,840,1400))):
    c=o[y0*S:y1*S,x0*S:x1*S].copy();
    for x in range((x0+19)//20*20,x1,20):cv2.line(c,((x-x0)*S,0),((x-x0)*S,c.shape[0]),(200,0,200),1);cv2.putText(c,str(x),((x-x0)*S+2,12),0,.42,(0,0,255),1)
    for y in range((y0+19)//20*20,y1,20):cv2.line(c,(0,(y-y0)*S),(c.shape[1],(y-y0)*S),(200,0,200),1);cv2.putText(c,str(y),(2,(y-y0)*S-2),0,.42,(0,0,255),1)
    cv2.imwrite(f'/tmp/g{i}.png',c)
