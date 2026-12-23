# duelo entero con jugadores automáticos: esgrima.py modo:hab ...   modos: juega, machaca, tapa, quieto
import sys,json
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
BOT="""a=>{const S=__S,K=S.K,I=S.I,h=a.hab,st=window.__b||(window.__b={c:{},n:0,dec:null,as:{}});for(let i=0;i<a.n;i++){const L=S.lib(),D=L.D;st.n++;K.KeyL=0;K.KeyD=K.KeyA=0;I.tk=0;
 if(S.e.estado!=='juego')return JSON.stringify({f:S.e.estado,hp:S.e.hp,st});
 if(!D)K.KeyD=1;else{const p=D.p,e=D.e,d=Math.abs(p.o.x-e.o.x),ha=p.o.dir>0?'KeyD':'KeyA';if(D.as+1!==st.a){st.a=D.as+1;st.as[st.a]=[Math.round(st.n/60),Math.round(p.o.hp)];}
  const k=e.st+(e.st==='ataque'?e.k:'')+'|';if(k!==st.u){st.u=k;st.c[k]=(st.c[k]||0)+1;}const q='yo '+p.st+(p.st==='ataque'?p.k:'');if(q!==st.v){st.v=q;st.c[q]=(st.c[q]||0)+1;}
  if(a.modo==='machaca'){if(d>1.9)K[ha]=1;if(Math.random()<.3)S.press('sable');}
  else if(a.modo==='tapa'){K.KeyL=1;if(e.st!=='ataque'&&d<2&&Math.random()<.02)K.KeyL=0,S.press('sable');}
  else if(a.modo==='juega'){if(e.st==='ataque'&&!e.hecho&&d<3.4){if(st.g!==e.g){st.g=e.g;st.dec=Math.random()<h?'bien':Math.random()<.5?'tarde':'nada';}const f=e.g.w-e.t;if(st.dec==='bien'){if(e.g.t==='v'){if(f<.25)S.press('salto');}else if(f<.15)K.KeyL=1;}else if(st.dec==='tarde')K.KeyL=1;}
   else if(p.st==='guardia'&&p.blo>0)K.KeyL=1;else if(p.con>0){if(Math.random()<.12*(h+.3))S.press('sable');}
   else if(D.pau<=0){if(d>2)K[ha]=Math.random()<.5?1:0;else if(Math.random()<.025*(.5+h)){if(e.st==='guardia'||Math.random()<.2)I.tk=1;else S.press('sable');}else if(p.st==='ataque'&&p.hecho&&Math.random()<.1)S.press('sable');}}}
 S.paso(1/60);}return''}"""
for m in sys.argv[1:]:
    mo,h=m.split(':');g.evaluate("()=>{delete window.__b;__S.empieza(3,0)}");r=''
    for k in range(40):
        r=g.evaluate(BOT,{"n":600,"hab":float(h),"modo":mo})
        if r:break
    if not r:print(m,'TIEMPO',g.evaluate("JSON.stringify([__S.e,__b])")[:600]);continue
    d=json.loads(r);print(m,d['f'],'vida',round(d['hp']),'seg',d['st']['n']//60,'asaltos',d['st']['as']);
    if len(sys.argv)<6:print('  ',d['st']['c'],flush=True)
b.close();p.stop()
