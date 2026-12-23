# Azoteas con piloto automático: techo.py hab [f] [dif]
import sys
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a);er=[];g.on("pageerror",lambda e:er.append(str(e.stack)[:500]));foto=sys.argv[2:3]==['f'];dif=sys.argv[3] if len(sys.argv)>3 else '1'
BOT="""([n,h])=>{const S=__S,s=window.__v||(window.__v={sg:0,hp:100,g:0,m:{},bal:0});for(let i=0;i<n;i++){const L=S.lib(),B=L.B,P=L.P,I=S.I,K=S.K;if(S.e.estado!=='juego'||!B)return JSON.stringify({e:S.e.estado,...s});
 K.KeyW=K.KeyA=K.KeyS=K.KeyD=0;const c=Math.cos(.62),q=Math.sin(.62),ir=(x,y)=>{const u=x*c+y*q,v=-x*q+y*c;if(u>.3)K.KeyD=1;if(u<-.3)K.KeyA=1;if(v>.3)K.KeyW=1;if(v<-.3)K.KeyS=1;};
 const E=B.E.filter(e=>e.st!=='muerto'&&e.st!=='nace').sort((a,b)=>Math.hypot(a.x-P.x,a.y-P.y)-Math.hypot(b.x-P.x,b.y-P.y)),e=E[0];I.tk=0;I.raton=0;s.k=(s.k||0)+1;
 if(e){const dx=e.x-P.x,dy=e.y-P.y,d=Math.hypot(dx,dy)||1,ve=B.ve(P,e);if(ve&&Math.random()<h)I.tk=1;if(d<3.2&&Math.random()<.12*h)S.press('sable');
  const ba=B.T.find(b=>!b.m&&Math.hypot(b.x-P.x,b.y-P.y)<2.6);if((ba||e.st==='ataca'&&d<4)&&Math.random()<.16*h)S.press('rueda');if(P.nuc>=100&&ve)S.press('canon');
  if(!ve||d>9){const w=B.rumboBot?0:0;/* usa la rejilla al revés: baja hacia el enemigo */ir(dx,dy);if(s.x!==undefined&&Math.hypot(P.x-s.x,P.y-s.y)<.02)s.at=40;if(s.at>0){s.at--;K.KeyW=K.KeyA=K.KeyS=K.KeyD=0;ir(-dy*(s.la||1),dx*(s.la||1));if(!s.at)s.la=-(s.la||1);}}else{const l=Math.sin(s.k/70)>0?1:-1;ir(-dy*l-(d<4?dx:0),dx*l-(d<4?dy:0));}}
 else if(B.ar===0&&!B.on){if(P.x<25.9&&Math.abs(P.y-10)>1.2)ir(P.x>24.4?-.6:0,10-P.y);else ir(3,(10-P.y));if(s.x!==undefined&&Math.hypot(P.x-s.x,P.y-s.y)<.02)s.at=30;if(s.at>0){s.at--;K.KeyW=K.KeyA=K.KeyS=K.KeyD=0;ir(.5,s.la||1);if(!s.at)s.la=-(s.la||1);}}
 s.x=P.x;s.y=P.y;S.paso(1/60);s.sg+=1/60;if(P.hp<s.hp)s.g++;s.hp=P.hp;const M=B.ar+'/'+B.ol;if(!s.m[M])s.m[M]=[Math.round(s.sg),Math.round(P.hp)];if(!isFinite(P.x+P.y))return'NaN'}return''}"""
for h in [float(a) for a in sys.argv[1].split(',')]:
    J("d=>{delete window.__v;__S.pon({dif:d});__S.empieza(5,0)}",int(dif));r='';k=0
    while not r and k<260:
        r=J(BOT,[45 if foto else 300,h]);k+=1
        if foto and k%8==2:J("()=>{for(let i=0;i<7;i++){__S.paso(1/60);__S.dibuja()}}");g.screenshot(path=f'/tmp/t{k//8:02d}.png')
        if not foto and k>60:r='TIEMPO '+J("()=>JSON.stringify([__v,__S.lib().P.x,__S.lib().P.y,__S.lib().B.E.map(e=>[e.tipo,e.st,e.x|0,e.y|0])])")
    print('hab',h,r[:420])
print(er[:3]);b.close();p.stop()
