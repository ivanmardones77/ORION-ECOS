# láminas en alta de Iván -> cabezas de Ada y las gemelas y cuerpo de ORION-03, sin fondo
import cv2,numpy as np,json
from PIL import Image
A='../ref/alta/02_jefes/02_jefes/ECOS_JEFE_'
def gc(im,poly,k=2,borde=5,it=6):
    im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);p=(np.array(poly)*k).astype(np.int32);m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8);f=np.zeros_like(m);cv2.fillPoly(f,[p],1);e=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*borde*k+1,)*2);m[cv2.dilate(f,e)>0]=cv2.GC_PR_FGD;m[cv2.erode(f,e)>0]=cv2.GC_FGD
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK);f=((m==1)|(m==3)).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((3,3)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+np.argmax(s[1:,4])).astype(np.uint8);f=cv2.erode(f,np.ones((3,3)));al=cv2.GaussianBlur(f*255.,(0,0),1.1)
    o=np.dstack([im[...,::-1],al]).astype('uint8');o=Image.fromarray(o);return o.crop(Image.fromarray(f*255).getbbox())
J=cv2.imread(A+'J04_ada_duelo_mecha_tu_eco_turnaround.png');c=J[160:490,290:620]
P={'ada':gc(c,np.array([(148,195),(158,262),(205,285),(172,300),(168,325),(215,332),(300,395),(385,432),(432,440),(440,392),(415,335),(440,322),(500,318),(488,255),(530,280),(503,215),(490,130),(450,80),(380,58),(300,60),(240,88),(192,140)])/2.5,2,3)}
G=cv2.imread(A+'J03_gemelas_turnaround_despiece_zoom.png');
z=lambda x0:G[80:500,x0:x0+200]
pol=np.array([(38,130),(45,85),(80,50),(140,36),(200,42),(240,75),(258,130),(270,220),(262,330),(215,300),(150,330),(128,248),(100,250),(85,232),(75,205),(62,188)])/2
P['luz']=gc(z(330),pol,3,4).transpose(Image.FLIP_LEFT_RIGHT)
P['sombra']=gc(z(1312),np.array([(30,130),(45,85),(80,48),(140,36),(200,42),(238,85),(262,150),(285,250),(300,340),(235,310),(150,300),(140,262),(125,250),(92,252),(76,232),(80,215),(62,205),(70,180)])/2,3,4).transpose(Image.FLIP_LEFT_RIGHT)
E='../ref/alta/03_enemigos_trampas/03_enemigos_trampas/ECOS_ENEMIGO_'
def claro(f,b,flip,k=3,corta=None):
    im=cv2.imread(E+f)[b[1]:b[3],b[0]:b[2]];im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);bg=np.median(im[:12].reshape(-1,3),0);d=np.abs(im.astype(int)-bg).max(2);n,l,s,_=cv2.connectedComponentsWithStats((d<26).astype(np.uint8));bor=set(np.r_[l[0],l[:,0],l[:,-1]]);f=(~np.isin(l,[i for i in bor if s[i,4]>300 and d[l==i].mean()<26])).astype(np.uint8)
    if corta:q=np.zeros_like(f);cv2.fillPoly(q,[(np.array(corta)*k).astype(np.int32)],1);f&=q
    f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((3,3),np.uint8));n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+np.argmax(s[1:,4])).astype(np.uint8);f=cv2.erode(f,np.ones((3,3)));o=Image.fromarray(np.dstack([im[...,::-1],cv2.GaussianBlur(f*255.,(0,0),1)]).astype('uint8')).crop(Image.fromarray(f*255).getbbox());return o.transpose(Image.FLIP_LEFT_RIGHT) if flip else o
_e=[(830,22),(870,22),(905,45),(918,75),(917,112),(900,152),(885,156),(852,134),(805,120),(788,92),(790,60),(805,35)];C=cv2.imread(E+'E03_eco_turnaround_estados_nilo.png')[0:140,740:870];P['eco']=gc(C,[(x/1.367+180-740,y/1.367+10) for x,y in _e],3,2)
P['guardia']=claro('E01_guardia_tirador_turnaround.png',(735,0,925,135),1,3,[(0,0),(190,0),(190,40),(150,78),(128,96),(112,114),(50,120),(20,100),(0,80)])
P['tirador']=claro('E01_guardia_tirador_turnaround.png',(675,655,805,770),1,3,[(0,0),(130,0),(130,50),(98,84),(60,98),(20,86),(0,70)])
P['larva']=claro('E02_dron_larva_turnaround.png',(850,555,960,705),0,3,[(6,20),(50,0),(110,5),(110,140),(70,140),(30,112),(4,96)])
V=cv2.imread(A+'J01_verdugo_turnaround_despiece_zoom.png')[15:215,700:880];P['bruto']=gc(V,np.array([(290,15),(225,40),(170,95),(140,170),(135,230),(165,275),(110,300),(97,350),(105,410),(130,425),(110,475),(115,512),(145,518),(195,490),(240,460),(300,385),(380,355),(495,335),(498,300),(465,250),(400,218),(320,208),(240,230),(210,200),(210,130),(240,75)])/3,3,1).transpose(Image.FLIP_LEFT_RIGHT)
cv2.imwrite('/tmp/v0.png',cv2.resize(V,None,fx=3,fy=3))
O=cv2.imread(A+'J02_orion03_turnaround_despiece_zoom.png')[30:800,20:500]
def cuerpo(im):
    k=2;b=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4);h,w=b.shape[:2];m=np.full((h,w),cv2.GC_PR_BGD,np.uint8);l=b.max(2);m[l>75]=cv2.GC_PR_FGD;poly=(np.array([(135,20),(180,120),(150,190),(95,185),(60,245),(40,330),(75,420),(110,560),(75,560),(35,680),(110,700),(240,725),(370,710),(460,680),(410,555),(370,560),(400,430),(450,340),(425,240),(390,180),(330,190),(310,130),(355,20),(320,100),(270,60),(220,60),(170,100)])*k).astype(np.int32);q=np.zeros((h,w),np.uint8);cv2.fillPoly(q,[poly],1);m[cv2.dilate(q,np.ones((25,25)))==0]=cv2.GC_BGD;m[(cv2.erode(q,np.ones((41,41)))>0)]=cv2.GC_FGD
    for h2 in([(131,18),(143,18),(186,120),(163,122)],[(343,18),(357,20),(334,122),(308,116)]):cv2.fillPoly(m,[(np.array(h2)*k).astype(np.int32)],cv2.GC_FGD)
    g=cv2.GaussianBlur(b,(0,0),1.2).astype(int);fo=np.array([33,26,20]);fo=np.median(b[int(h*.05):int(h*.2),:60].reshape(-1,3),0);des=cv2.blur(np.abs(g-cv2.GaussianBlur(b,(0,0),5)).sum(2).astype(np.float32),(13,13));pl=((np.abs(g-fo).sum(2)<34)&(des<9)).astype(np.uint8);n,l2,s2,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(pl,cv2.MORPH_OPEN,np.ones((9,9))));pl=np.isin(l2,[i for i in range(1,n) if s2[i,4]>500]);m[pl]=cv2.GC_BGD
    cv2.grabCut(b,m,None,np.zeros((1,65)),np.zeros((1,65)),7,cv2.GC_INIT_WITH_MASK);f=((m==1)|(m==3)).astype(np.uint8);f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((5,5)));n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+np.argmax(s[1:,4])).astype(np.uint8);f[cv2.dilate(pl.astype(np.uint8),np.ones((7,7)))>0]=0;mi=np.zeros_like(f);c=488;n2=min(c,w-c);mi[:,c-n2:c+n2]=f[:,c-n2:c+n2][:,::-1];f=f|mi;f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((9,1),np.uint8));n,l,s3,_=cv2.connectedComponentsWithStats(1-f);f[np.isin(l,[i for i in range(1,n) if s3[i,4]<5200])]=1;n,l,s,_=cv2.connectedComponentsWithStats(f);f=(l==1+np.argmax(s[1:,4])).astype(np.uint8);f=cv2.erode(f,np.ones((3,3)));return Image.fromarray(np.dstack([b[...,::-1],cv2.GaussianBlur(f*255.,(0,0),1.1)]).astype('uint8'))
P['o3']=cuerpo(O)

o=P.pop('o3');o=o.crop(o.getchannel('A').point(lambda v:255*(v>90)).getbbox());o=o.resize((round(o.width*.78),round(o.height*.78)),Image.LANCZOS)
W=1240;x=y=4;J={};at=Image.new('RGBA',(W,1200))
for n,c in P.items():
    c=c.resize((round(c.width*440/c.height),440),Image.LANCZOS) if c.height>440 else c;
    if c.height>360 and n not in('luz','sombra'):c=c.resize((round(c.width*360/c.height),360),Image.LANCZOS)
    if x+c.width>W:x=4;y=452 if y==4 else y+370
    at.paste(c,(x,y));J[n]=[x,y,c.width,c.height];x+=c.width+10
J['_']=[W,1200];at.save('a/caras.webp',quality=90);o.save('a/orion03.webp',quality=86)
al=(np.asarray(o.getchannel('A'))>128).astype(np.uint8);d=cv2.distanceTransform(al,cv2.DIST_L2,5);L=np.asarray(o.convert('L'))/255.;h=np.sqrt(np.minimum(d,110)/110)*55;h=cv2.GaussianBlur(h,(0,0),6)+cv2.GaussianBlur(L*al,(0,0),1.4)*4;gy,gx=np.gradient(h);q=np.sqrt(gx**2+gy**2+1);Image.fromarray(((np.dstack([-gx/q,gy/q,1/q])*.5+.5)*255).astype('uint8')).resize((o.width//2,o.height//2)).save('a/orion03_n.webp',quality=82)
z=cv2.resize(cv2.GaussianBlur(np.sqrt(np.minimum(d,150)/150),(0,0),9).astype(np.float32),(25,37),interpolation=cv2.INTER_AREA);J['o3']=[o.width,o.height,[round(float(v),2) for v in z.ravel()]];json.dump(J,open('a/caras.json','w'));print(o.size,J['ada'],J['luz'],J['sombra'])
v=Image.new('RGB',(W+o.width,max(1200,o.height)),(200,90,40));v.paste(at,(0,0),at);v.paste(o,(W,0),o);v.save('/tmp/r.jpg')
