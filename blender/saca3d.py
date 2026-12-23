# para el juego: a/orion3d.webp (color × oclusión) y a/orion3d.bin (posición, normal, uv, 4 huesos, 4 pesos, índices)
import cv2,sys,numpy as np,json
q='ada' if 'ada' in sys.argv else 'orion'
A=2048;c=cv2.imread(q+'3d_color.png').astype(np.float32);ao=cv2.medianBlur(cv2.imread('ao.png' if q=='orion' else 'ao_ada.png',0),7);ao=cv2.resize(ao,(A,A),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255;ao[ao<.02]=1;x,y,w,h=(1536,4,400,246) if q=='orion' else json.load(open('ada_manga.json'));ao[y:y+h,x:x+w]=1   # hombro: la manga se mete en el torso y ahí la oclusión no vale

k=np.clip((ao-.25)/.6,0,1)[...,None];c=c*(k+(1-k)*np.array([.62,.5,.42]));cv2.imwrite(f'../sala/a/{q}3d.webp',cv2.resize(np.clip(c,0,255).astype(np.uint8),(1536,1536),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,84])
Z=np.load(q+'3d.npz');F=Z['F'];C=Z['C'] if 'C' in Z else np.zeros(len(F),int);t=np.r_[F[:,[0,1,2]],F[:,[0,2,3]]];C=np.array([0,1,3,2])[np.r_[C,C]];k=np.argsort(C,kind='stable');t=t[k];C=C[k];k=(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2]);t=t[k];C=C[k];R=Z['R'];ar=np.linalg.norm(np.cross(R[t[:,1]]-R[t[:,0]],R[t[:,2]]-R[t[:,0]]),axis=1);C=C[ar>1e-10];t=t[ar>1e-10]
W=Z['W'];o=np.argsort(-W,1)[:,:4];w=np.take_along_axis(W,o,1);w=np.round(w/w.sum(1,keepdims=True)*255).astype(int);w[:,0]+=255-w.sum(1);n=len(R)
b=np.round(R*8000).astype('<i2').tobytes()+(b'' if n*3%2==0 else b'\0\0')+np.round(Z['N']*127).astype('i1').tobytes();b+=b'\0'*(-len(b)%4);U=np.round(Z['U']*65535).astype('<u2').tobytes();b+=U+o.astype('u1').tobytes()+w.astype('u1').tobytes()+t.astype('<u2').tobytes()
open(f'../sala/a/{q}3d.bin','wb').write(b);json.dump({'n':n,'t':len(t),**({'c':int((C==0).sum()),'f':int((C<2).sum()),'k':int((C<3).sum())} if C.any() else {}),'h':Z['G'].tolist()},open(f'../sala/a/{q}3d.json','w'));print(n,len(t),len(b))

if q=='ada':cv2.imwrite('../sala/a/ada_caras3d.webp',cv2.imread('ada_caras.png'),[cv2.IMWRITE_WEBP_QUALITY,86])
