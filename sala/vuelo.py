# Brasa con piloto automático: vuelo.py hab [fotos]
import sys,json
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a);er=[];g.on("pageerror",lambda e:er.append(str(e.stack)[:400]));foto=sys.argv[2:3]==['f']
BOT="""([n,hab])=>{const S=__S,s=window.__v||(window.__v={sg:0,max:0,h:100,g:0,vm:0});for(let i=0;i<n;i++){const L=S.lib(),B=L.B,P=L.P;if(S.e.estado!=='juego'||!B)return JSON.stringify({e:S.e.estado,...s,x:B&&Math.round(B.dist)});const I=S.I,K=S.K,py=P.y+1;K.KeyD=K.KeyA=K.KeyW=K.KeyS=0;S.I.tk=0;
 const v=B.E.filter(e=>!e.muerto&&e.t>=0&&e.rx>B.rx+1&&e.rx<13).sort((a,b)=>a.rx-b.rx),c=v.find(e=>e.k!=='cartel')||v[0],ba=B.B.find(b=>!b.m&&Math.hypot(b.x-B.rx,b.y-py)<2.6);
 S.I.tk=1;if(P.nuc>=100&&(v.length>3||B.fr))S.press('sable');if(ba&&Math.random()<hab*.3){if(B.esq<-.3)S.press('rueda');}
 const cho=B.E.find(e=>!e.muerto&&e.t>=0&&Math.hypot(e.rx-B.rx,e.ry-py)<2.6);if(cho&&Math.random()<hab)K[cho.ry>py?'KeyS':'KeyW']=1;else if(c&&Math.random()<.4+hab*.6){if(Math.abs(c.ry-py)>.8)K[c.ry>py?'KeyW':'KeyS']=1;}
 if(B.rx<-6)K.KeyD=1;if(B.rx>-4)K.KeyA=1;if(B.fr&&B.fr.fase===1&&B.fr.t>.6)S.press('sable');
 S.paso(1/60);s.sg+=1/60;s.max=Math.max(s.max,B.cad);s.vm=Math.max(s.vm,B.V);if(P.hp<s.h){s.g++;s.nt=(s.nt||'')+Math.round(B.dist)+' ';}s.h=P.hp;if(!isFinite(P.x+P.y))return'NaN'}return''}"""
for h in [float(a) for a in sys.argv[1].split(',')]:
    J("()=>{delete window.__v;__S.pon({dif:"+(sys.argv[3] if len(sys.argv)>3 else '1')+"});__S.empieza(4,0)}");r='';k=0
    while not r and k<200:
        r=J(BOT,[45 if foto else 300,h]);k+=1
        if foto and k%8==1:J("()=>{for(let i=0;i<5;i++){__S.paso(1/60);__S.dibuja()}}");g.screenshot(path=f'/tmp/v{k//8:02d}.png')
    print('hab',h,r[:260],J("JSON.stringify([__S.lib().P.hp,__S.lib().P.nuc|0])"));
print(er[:3]);b.close();p.stop()
