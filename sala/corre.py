# campaña entera con un jugador automático: corre.py fase habilidad
import sys,json
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
BOT="""(o)=>{const S=__S,st=window.__st||(window.__st={log:[],mu:0,dmg:0,h:100,atasco:0,px:0,mx:0,fr:0,sig:''}),hab=o.hab;for(let n=0;n<o.n;n++){const L=S.lib(),{P,E,W,niv,LIM}=L,K=S.K,corre=!L.act||L.Mo&&L.Mo.abre&&!L.Mo.fin;st.fr++;K.KeyD=K.KeyA=0;S.I.tk=0;K.KeyS=!L.act&&W.pel.some(p=>p.t==='rasante'&&Math.abs(P.x-p.x)<p.w/2+.7)?1:0;
 const sg=L.ar+'/'+L.act+'/'+S.e.ola;if(sg!==st.sig){st.sig=sg;st.log.push([sg,Math.round(st.fr/60),Math.round(P.hp),Math.round(P.x)]);}
 if(S.e.estado==='mejora'){S.elige(Math.random()*3|0);continue;}
 if(S.e.estado==='juego'){
 if(P.nuc>=100&&P.st==='libre'&&E.some(e=>e.st!=='muerto'&&e.st!=='nace'&&Math.abs(e.x-P.x)<9)){S.press('canon');st.can=(st.can||0)+1;}
 if(L.ondas.some(o=>(P.x-o.x)*o.dir>0&&(P.x-o.x)*o.dir<2.6)&&P.suelo&&Math.random()<hab*.4)S.press('salto');const ba=E.some(e=>e.st==='prepara'&&e.g.alto&&Math.abs(e.x-P.x)<4.5&&e.t>e.pre-.3||e.st==='ataca'&&e.g.alto&&e.t<.25||e.st==='canon'&&e.t>.7);if(ba)st.ba=st.ba===undefined?Math.random()<hab:st.ba;else st.ba=undefined;if(ba&&st.ba){K.KeyS=1;S.paso(1/60);st.fr++;st.h=S.lib().P.hp;continue;}
 const vs=E.filter(e=>e.st!=='muerto'&&e.st!=='nace'),J=vs.find(e=>e.J);let v=vs.sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];
 if(J){const C=J.J,m=C.man.find(m=>m.st==='suelo'),cae=C.man.find(m=>m.st==='sigue'||m.st==='alto'||m.st==='cae'),bar=C.man.find(m=>m.st==='corre');v=null;
  if(C.e==='rayo'&&C.t>1){const q=(C.t-1.1)/2.1,x=C.rd>0?C.a.a+1+(C.a.b-C.a.a-2)*q:C.a.b-1-(C.a.b-C.a.a-2)*q;if(Math.abs(x-P.x)<2.2&&Math.random()<hab*.6)S.press('rueda'),K[x>P.x?'KeyD':'KeyA']=1;}
  else if(bar&&Math.abs(bar.x-P.x)<4.5){if(P.suelo)S.press('salto');else if(P.vy<3)S.press('salto');}
  else if(cae&&Math.abs(cae.x-P.x)<3.4&&(cae.st!=='sigue'||cae.t>.7)&&Math.random()<hab){K[P.x<cae.x&&P.x>LIM.x0+3||P.x>LIM.x1-3?'KeyA':'KeyD']=1;if(cae.st==='cae')S.press('rueda');}
  else if(m){const d=m.x-P.x;if(Math.abs(d)>2)K[d>0?'KeyD':'KeyA']=1;else{P.dir=Math.sign(d)||1;if(Math.random()<.16*hab)S.press('sable');}}
  else S.I.tk=P.en>30?1:0;}
 if(v){const d=v.x-P.x,a=Math.abs(d),ame=vs.some(e=>e.st==='prepara'&&e.t>e.pre-.14*hab&&Math.abs(e.x-P.x)<4.2)||L.tiros.some(b=>Math.abs(b.x-P.x)<2.4&&(b.x-P.x)*b.vx<0);if(ame&&P.en>16&&Math.random()<.5*hab){S.press('rueda');K[d>0?'KeyD':'KeyA']=1}else if(v.d.vuela||a>7)S.I.tk=P.en>30?1:0,K[d>0?'KeyD':'KeyA']=a>5?1:0;else if(a>1.8+v.r)K[d>0?'KeyD':'KeyA']=1;else if(Math.random()<.16*hab){if(v.pl&&hab>.5&&v.st!=='herido')K.KeyS=1;else if(Math.random()<.25*hab&&P.suelo)S.press('salto');S.press('sable')}}
 if(L.act&&L.Mo&&L.Mo.C&&!L.Mo.fin&&(!v||Math.abs(v.x-P.x)>3)){const c=L.Mo.C.filter(c=>c.k<1).sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];K.KeyA=K.KeyD=0;if(c&&Math.abs(c.x-P.x)>.5)K[c.x>P.x?'KeyD':'KeyA']=1;}
 if(corre){/* recorrido: va de apoyo en apoyo; espera trampas y suelos que se apagan */
  const pe=W.pel.find(p=>p.t!=='cinta'&&p.t!=='rasante'&&p.t!=='chorro'&&p.t!=='agua'&&p.x+(p.w||0)/2>P.x-.3&&p.x-(p.w||0)/2-P.x<1.5),en=pe&&Math.abs(P.x-pe.x)<(pe.t==='laser'?.5:pe.w/2+.3),va=!pe||en||pe.libre();
  const T=[];let a0=-20;for(const [a,b]of[...niv.huecos,[niv.largo+20,0]]){T.push({a:a0,b:a,y:0,f:1});a0=b;}for(const q of W.plat)if(q.sol||niv.huecos.some(([a,b])=>q[0]>a-1&&q[0]<b+1))T.push({a:q[0]-q[2]/2,b:q[0]+q[2]/2,y:q.fan&&q[1]<0?niv.fan.find(f=>f[0]===q[0])[1]:q[1],q});for(const p of W.pel)if(p.t==='chorro')T.push({a:p.a,b:p.b,y:p.h-1.2,ch:1});
  const ag=W.pel.find(p=>p.t==='agua'&&P.x>p.a-3&&P.x<p.b+.5);
  const cu=P.pl?T.find(c=>c.q===P.pl):P.suelo?T.find(c=>c.f&&P.x>=c.a-.3&&P.x<=c.b+.3):null,ch=T.find(c=>c.ch&&P.x>c.a&&P.x<c.b);
  if(cu&&P.vy<=.1&&!(S.I.salto>0)){st.aim=null;let sg=T.filter(c=>c!==cu&&c.a>P.x+(c.q&&(c.q.vx||c.q.vy)?-1.2:-.2)&&(c.a+c.b)/2>P.x+.8&&c.y-cu.y<3.3&&!(c.q&&c.q.or&&cu.q&&cu.q.or&&c.q.or.x===cu.q.or.x)).sort((x,y)=>x.a-y.a)[0];const llano=!niv.huecos.some(([a,b])=>cu.b+.5>a&&cu.b+.5<b);const bor=Math.min(ag&&cu.f&&P.x<ag.a+.2&&sg&&sg.q?ag.a+.1:1e9,cu.b,sg&&sg.q&&sg.q.sol&&sg.a<cu.b?sg.a-.5:1e9);
   if(ag&&cu.q&&(!sg||sg.a-cu.b>4)){K.KeyD=1;if(P.x>cu.b-.4){S.press('salto');st.aim=T.find(c=>c.f&&c.b>P.x);}}else if(!sg||llano&&!ag&&cu.q&&sg.a-cu.b>2.6||sg.a-P.x>7&&P.x<cu.b-1.5||cu.f&&P.x<bor-1.2)K.KeyD=va||ag&&!0?1:0;
   else{const d=sg.a-P.x,li=!sg.q||!sg.q.fan||(sg.q.k<.3||sg.q.k>.93),mv=sg.q&&(sg.q.vx||sg.q.vy),ce=d<(mv?3.2:sg.y-cu.y>1.6?3.6:4.8)&&(!mv||sg.y-cu.y<2.1)&&!(sg.q&&sg.q.or&&(sg.q[0]>sg.q.or.x-.3||sg.q.vy>0)),bo=P.x>bor-.55;
    if(sg.f&&!cu.f&&sg.a-cu.b<.3){K.KeyD=va?1:0;}else if(li&&ce&&va&&(bo||cu.q&&d<3)&&(!ag||ag.libre()||cu.q)){S.press('salto');K.KeyD=1;st.aim=sg;}else if(P.x<bor-.45)K.KeyD=va?1:0;else if(P.x>bor-.25)K.KeyA=1;}}
  else if(P.pl&&!cu)K.KeyD=1;/* plataforma de arena: baja andando */
  else if(ch&&P.y<ch.y){const c=(ch.a+ch.b)/2;K[P.x<c?'KeyD':'KeyA']=Math.abs(P.x-c)>.25?1:0;st.aim=null;}
  else if(!P.suelo||S.I.salto>0){let g=st.aim;if(g&&g.ch&&P.x>g.a&&P.y>g.y)g=null;if(!g)g=T.filter(c=>(c.a+c.b)/2>P.x+(ch?.8:-.6)&&c.y<P.y+2.6&&!(c.q&&c.q[1]<-9)&&c!==ch&&!(c.ch&&c.b<P.x)).sort((x,y)=>x.a-y.a)[0];if(g){const x=g.q?g.q[0]:g.ch?(g.a+g.b)/2:Math.max(g.a+1,Math.min(g.b-1,P.x+2));if(Math.abs(x-P.x)>.2)K[x>P.x?'KeyD':'KeyA']=1;const fu=Math.max(0,g.a-P.x,P.x-g.b);if(P.sal<1&&P.vy<1.5&&(P.y<(g.q&&g.q[1]>-9?g.q[1]:g.y)+.05||fu>(P.y-g.y)*.8+.8))S.press('salto');st.aim=g;}else K.KeyD=1;}
 }
 }else if(S.e.estado==='muerto'||S.e.estado==='cae'){st.mu++;st.log.push('MUERE '+sg+' '+JSON.stringify(S.e.E));if(st.mu>=o.max)return JSON.stringify({fin:'muerto',st});S.empieza(o.f,L.ar);st.h=100;continue;}
 else if(S.e.estado==='fin')return JSON.stringify({fin:'ok',st});
 S.paso(1/60);st.cx=Math.max(st.cx||0,S.lib().cmb);const q=S.lib().P;if(q.hp<st.h){st.dmg+=st.h-q.hp;if(!L.act)(st.tr=st.tr||[]).push([Math.round(q.x),+q.y.toFixed(1),Math.round(st.h-q.hp)]);}st.h=q.hp;if(!isFinite(q.x+q.y))return'NaN';if(!L.act||L.Mo&&L.Mo.abre&&!L.Mo.fin){if(Math.abs(q.x-st.px)<.02)st.atasco++;else st.atasco=0;st.px=q.x;if(st.atasco>900)return JSON.stringify({fin:'atasco',x:q.x,y:q.y,st});}}return''}"""
fs=[int(a) for a in sys.argv[1].split(',')]
for f in fs:
  for h in [float(a) for a in sys.argv[2].split(',')]:
    g.evaluate("f=>{delete window.__st;__S.pon({dif:"+(sys.argv[4] if len(sys.argv)>4 else "1")+"});__S.empieza(f,0)}",f);r=''
    for k in range(60):
        r=g.evaluate(BOT,{"n":600,"hab":h,"f":f,"max":int(sys.argv[3]) if len(sys.argv)>3 else 6})
        if r:break
    if not r:r=g.evaluate("JSON.stringify({fin:'tiempo',st:__st,e:__S.e})")
    d=json.loads(r) if r!='NaN' else r;print('FASE',f,'hab',h,d if r=='NaN' else (d['fin'],'muertes',d['st']['mu'],'cañón',d['st'].get('can',0),'daño',round(d['st']['dmg']),'combo',d['st'].get('cx',0),'seg',d['st']['fr']//60,d.get('x'),d.get('y')));print('   ',d['st']['log'] if r!='NaN' else '',d.get('e',''),'RUTA',d['st'].get('tr'),flush=True)
b.close();p.stop()
