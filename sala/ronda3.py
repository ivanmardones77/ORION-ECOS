# ataques altos, ondas, cañón de Tu eco, mejoras, corte ascendente en los dos órdenes, fuga de geometrías
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a);er=[];g.on("pageerror",lambda e:er.append(str(e)[:300]));g.add_style_tag(content="#ban{display:none!important}")
# o: fase, enemigo, distancia, filtro del golpe, qué hace el jugador
RUN="""o=>{localStorage.removeItem('orion_ecos_r');__S.empieza(o.f,0);const S=__S,L=S.lib(),P=L.P;P.x=L.niv.arenas[0].a+7;L.cam0.x=P.x+2;P.quieta=1;for(const l of L.latas){l.k=1;l.o.visible=false}const e=S.nace(o.k,P.x+o.d);for(let i=0;i<60;i++)S.paso(1/60);e.cd=99;P.hp=100;P.inv=0;e.f1=1;e.x=P.x+o.d;e.dir=-1;S.K.KeyS=0;
 if(o.canon){e.st='canon';e.t=0;e.zc=0}else{e.g=o.g;e.st='prepara';e.t=0;e.pre=.7;e.av=0;e.c.pon(o.g.n,{f:.1,una:1,at:o.g.a,v:.4,de:1})}
 window.__fo=0;let m=100,vio=0;for(let i=0;i<150;i++){if(o.h==='baja')S.K.KeyS=1;const on=S.lib().ondas[0];if(on)vio=1;if(o.h==='salta'&&on&&Math.abs(on.x-P.x)<2.1&&P.suelo&&!S.I.salto)S.press('salto');S.paso(1/60);m=Math.min(m,P.hp);if(o.foto===i)break;}S.K.KeyS=0;return[m,vio]}"""
ALTO={"n":"Sword_Regular_A","a":0,"p":.24,"f":.6,"alto":1};ONDA={"n":"Sword_Regular_C","a":.3,"p":.63,"f":1.1,"cerca":1,"onda":1}
for n,o in(('Verdugo alto',{"f":0,"k":"bruto","d":2.6,"g":ALTO}),('Sombra alto',{"f":2,"k":"sombra","d":1.7,"g":{**ALTO,"n":"Sword_Regular_B"}}),('Luz onda',{"f":2,"k":"luz","d":5,"g":ONDA}),('Eco canon',{"f":6,"k":"reflejo","d":7,"canon":1})):
    print(n,{h:J(RUN,{**o,"h":h}) for h in('quieto','baja','salta')})
J(RUN,{"f":6,"k":"reflejo","d":7,"canon":1,"h":"baja","foto":74});F('t0');J(RUN,{"f":2,"k":"luz","d":5,"g":ONDA,"h":"quieto","foto":62});F('t1');J(RUN,{"f":0,"k":"bruto","d":2.6,"g":ALTO,"h":"baja","foto":36});F('t2')
# corte ascendente: salto-sable y sable-salto con separación en fotogramas
r={}
for q in('js','sj'):
    for n in(0,3,6,9,12):
        r[q+str(n)]=J("""o=>{const S=__S;S.empieza(0,0);const L=S.lib(),P=L.P;P.x=36;P.quieta=1;for(const l of L.latas)l.k=1;const e=S.nace('guardia',37.5);for(let i=0;i<50;i++)S.paso(1/60);e.cd=99;P.inv=99;const [a,b]=o.q==='js'?['salto','sable']:['sable','salto'];S.press(a);for(let i=0;i<o.n;i++)S.paso(1/60);S.press(b);let m=0;for(let i=0;i<40;i++){S.paso(1/60);m=Math.max(m,e.y)}return+m.toFixed(1)}""",{"q":q,"n":n})
print('altura del enemigo',r)
J("()=>{localStorage.setItem('orion_ecos_r',JSON.stringify({muelle:{r:'A',f:[0,1,2]},forja:{r:'B',f:[0,1,2]}}))}")
g.reload();g.wait_for_function("window.__S&&__S.e.estado==='menu'");S(10);F('t3');print(J("document.querySelector('#mej').textContent"))
G=[]
for k in range(4):
    for f in range(5):J("f=>{__S.empieza(f,0);for(let i=0;i<30;i++)__S.paso(1/60)}",f)
    J("__S.dibuja()");G.append(J("__S.info().g"))
print('geometrías',G,er);b.close();p.stop()
