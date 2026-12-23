# manga de Ada en reposo: nace de la chaqueta, envuelve el hombro (guía: el maniquí) y sigue por el brazo; mismo método que la de Orion
j=H['upperarm_l'][0];co=H['lowerarm_l'][0];ib=np.where(Ta=='manga')[0];nb=len(ib)//2;NA=25;NR=nb//NA;viejo=R0[ib[:nb]].reshape(NR,NA,3)
TM=tri(MQ['F']);c_=VM[TM].mean(1);TM=TM[(c_[:,0]<-.03)&(c_[:,0]>-.36)&(c_[:,2]>1.15)&(c_[:,2]<1.6)];it=np.where(Ta=='chaqueta')[0];TT=tri(Fq[np.isin(Fq[:,0],it)]);TT=TT[R0[TT].mean(1)[:,0]<.02]
an=np.linspace(0,2*np.pi,NA);NH=12;axi=np.array([-j-.012,.05,1.372]);G_=np.zeros((NR,NA,3));xv=-viejo[:,:,0].mean(1);x1=j+.062
def seccion(x,g):k=np.clip(np.interp(x,xv,np.arange(NR)),0,NR-1);a=int(min(k,NR-2));q=viejo[a]*(1-k+a)+viejo[a+1]*(k-a);c=q[:-1].mean(0);q=c+(q-c)*np.array([1,1+g*.5,1+g]);q[:,0]=-x;return q
fin=seccion(x1,.12);cf=fin[:-1].mean(0);rf=np.linalg.norm((fin-cf)[:,1:],axis=1)
for k in range(NH):
    t=k/(NH-1);th=np.radians(33*(1-t)**.9);piv=axi+np.array([-.05*t,0,0]);up=np.array([np.sin(th),0,np.cos(th)]);cen=piv+up*.054;dr=np.cos(an)[:,None]*np.array([0,-1.,0])-np.sin(an)[:,None]*up
    rm=rayos(np.repeat(cen[None],NA,0),dr,VM,TM);rt=rayos(np.repeat(cen[None],NA,0),dr,R0,TT)
    rh=rf+(np.where(rm>0,rm,rf)-rf).clip(-.01,.06)*.25+.002;b=np.where(rt>0,rt-.004+.007*min(1,t*4),rh);u=sm(np.clip(t/.45,0,1));v=sm(np.clip((t-.45)/.55,0,1));r=(b*(1-u)+np.maximum(rh,b*(t<.6))*u)*(1-v)+rf*v;c=cen*(1-v)+np.array([-x1,cf[1],cf[2]])*v
    if k==0:r=r*.55;c=c+[.03,0,-.012]
    r[-1]=r[0]
    for _ in range(3):r[:-1]=(np.roll(r[:-1],1)+2*r[:-1]+np.roll(r[:-1],-1))/4
    r[-1]=r[0];G_[k]=c+dr*r[:,None]
for k,x in enumerate(np.linspace(x1,xv[-1],NR-NH+1)[1:]):G_[NH+k]=seccion(x,np.interp(x,[x1,x1+.1,co,xv[-1]],[.12,.08,.06,.02]))
z=G_[:NH,:,2];m=z>1.452;z[m]=1.452+(z[m]-1.452)*np.repeat(np.linspace(.35,.95,NH)[:,None]**.8,NA,1)[m]
for _ in range(2):G_[2:-2]=(G_[1:-3]+2*G_[2:-2]+G_[3:-1])/4
d,i=cKDTree(VM).query(G_.reshape(-1,3),k=8);w=1/(d+.004)**2;w/=w.sum(1,keepdims=True);w=np.einsum('pk,pkb->pb',w,WV[i]).reshape(NR,NA,-1)
q=G_[:NH].reshape(-1,3);d,i=cKDTree(R0[it]).query(q,k=6);z=1/(d+.004)**2;z/=z.sum(1,keepdims=True);z=np.einsum('pk,pkb->pb',z,W[it[i]]).reshape(NH,NA,-1);u=sm(np.clip((-G_[:NH,:,0]-j+.037)/.115,0,1))[...,None]*sm(np.clip(np.arange(NH)/3,0,1))[:,None,None];w[:NH]=z*(1-u)+w[:NH]*u
for _ in range(4):w[1:-1]=(w[:-2]+2*w[1:-1]+w[2:])/4;w[:,:-1]=(np.roll(w[:,:-1],1,1)+2*w[:,:-1]+np.roll(w[:,:-1],-1,1))/4;w[:,-1]=w[:,0]
ua,la=gi['upperarm_r'],gi['lowerarm_r'];k=(-G_[...,0]>co-.09)&(-G_[...,0]<co+.13);z=sm(np.clip((-G_[...,0][k]-co+.05)/.1,0,1));w[k]=0;w[k,ua]=1-z;w[k,la]=z
w=top4(w.reshape(nb,-1));Dm=np.einsum('vb,bij,vj->vi',w,MA,np.c_[G_.reshape(-1,3),np.ones(nb)])[:,:3].reshape(NR,NA,3)
def nor(p):n=normales(p,True);return n if (n*(p-p[:,:-1].mean(1,keepdims=True))).sum()>0 else -n
nR,nD=nor(G_),nor(Dm)
for a,q in((ib[:nb],(G_,Dm,nR,nD,w)),(ib[nb:],(G_*es1,Dm*es1,nR*es1,nD*es1,w[:,CR]))):R0[a],D_[a],N0[a],N[a]=(v.reshape(-1,3) for v in q[:4]);W[a]=q[4]
x0,y0=pos['manga'];tw,th=TAM['manga'];d=denso(nD,tw,th);d/=np.linalg.norm(d,axis=2)[...,None]+1e-9;tex[y0:y0+th,x0:x0+tw]=cuerpo('manga',denso(Dm,tw,th),d)
import json;json.dump([x0,y0,tw,int(th*.42)],open('ada_manga.json','w'))
