# partida entera con un jugador automático: hab 0 = quieto, 1 = juega
import sys,time
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
BOT="""(o)=>{const S=__S;let n=0,f=0;const st=window.__st||(window.__st={tab:0,mov:{},dmg:0,h:100,log:[]});for(;n<o.n;n++){const {P,E}=S.lib();const v=E.filter(e=>e.st!=='muerto'&&e.st!=='nace').sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];S.K.KeyD=S.K.KeyA=0;S.I.tk=0;if(o.hab&&v){const d=v.x-P.x,a=Math.abs(d);const ame=E.some(e=>e.st==='prepara'&&e.t>e.pre-.14*o.hab&&Math.abs(e.x-P.x)<4.2);if(ame&&P.en>16&&Math.random()<.5*o.hab){S.press('rueda');S.K[d>0?'KeyD':'KeyA']=1}else if(a>7)S.I.tk=P.en>30?1:0,S.K[d>0?'KeyD':'KeyA']=1;else if(a>1.8+v.r)S.K[d>0?'KeyD':'KeyA']=1;else if(Math.random()<.16*o.hab)S.press('sable')}
 S.paso(1/60);if(P.hp<st.h)st.dmg+=st.h-P.hp;st.h=P.hp;st.mov[P.st]=(st.mov[P.st]||0)+1;if(!isFinite(P.x+P.y))return'NaN';const e=S.e;if(e.ola!==st.ola){st.ola=e.ola;st.log.push([e.ola,Math.round(e.t),Math.round(P.hp)])}if(e.estado==='fin'||e.estado==='cae'||e.estado==='muerto')break}return JSON.stringify({e:S.e,st})}"""
for h in [float(a) for a in sys.argv[1:]]:
    g.evaluate("()=>{delete window.__st;__S.empieza()}")
    for k in range(16):
        r=g.evaluate(BOT,{"n":600,"hab":h})
        if r=='NaN' or '"estado":"juego"' not in r:break
    print(h,r[:700],flush=True)
F('fin');print(g.evaluate("(()=>{const i=__S.info();return i})()") if g.evaluate("!!__S.info") else '');b.close();p.stop()
