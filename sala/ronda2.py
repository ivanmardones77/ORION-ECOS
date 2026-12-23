# corte ascendente, aire, remate, escudo, recuerdos y rango
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a);er=[];g.on("pageerror",lambda e:er.append(str(e)[:200]));g.add_style_tag(content="#ban{display:none!important}")
PREP="""o=>{__S.empieza(o.f,0);const L=__S.lib(),P=L.P;P.x=L.niv.arenas[0].a+6;L.cam0.x=P.x+2;P.quieta=1;for(const [k,d]of o.e)__S.nace(k,P.x+d);for(let i=0;i<50;i++)__S.paso(1/60);for(const e of L.E)e.cd=99;for(const l of L.latas){l.k=1;l.o.visible=false}P.inv=99}"""
J(PREP,{"f":0,"e":[["guardia",1.5]]});J("__S.press('salto')");S(2);J("__S.press('sable')");S(9);F('r0');h=[]
for i in range(7):
    J("__S.press('sable')");S(11);h.append(J("(()=>{const L=__S.lib(),e=L.E[0];return[+L.P.y.toFixed(1),e?+e.y.toFixed(1):0,e?Math.round(e.hp):0,L.cmb]})()"))
    if i==1:F('r1')
print('aire',h)
J(PREP,{"f":0,"e":[["escudo",1.7]]});F('r2')
def st():return J("(()=>{const e=__S.lib().E[0];return e?[e.st,Math.round(e.hp),Math.round(e.esA)]:0})()")
J("__S.press('sable')");S(14);print('frente',st());F('r3');S(40);J("__S.K.KeyS=1");S(4);J("()=>{const L=__S.lib();L.P.x=L.E[0].x-1.6;__S.press('sable')}");S(16);print('barrido',st());J("__S.K.KeyS=0");S(60)
J(PREP,{"f":0,"e":[["escudo",1.5]]})
for i in range(5):J("()=>{const L=__S.lib();L.P.x=L.E[0].x-1.6;__S.press('sable')}");S(30)
print('insistir',st())
J(PREP,{"f":0,"e":[["guardia",1.6]]});J("()=>{const e=__S.lib().E[0];e.st='herido';e.t=-.55;e.rem=1}");S(4);J("__S.press('sable')");S(13);F('r4');print('remate',st())
for f in(0,1,2,6):
    r=J("""f=>{localStorage.removeItem('orion_ecos_r');__S.empieza(f,0);const L=__S.lib(),o=[];for(const r of L.recs){/* ¿se alcanza desde el apoyo más alto cercano? */let a=0;for(const [x,y,w]of L.niv.plat)if(Math.abs(x-r.x)<w/2+2.2&&y<r.y)a=Math.max(a,y);for(const [x,h,w]of L.niv.bloq||[])if(Math.abs(x-r.x)<w/2+1.5&&h<r.y)a=Math.max(a,h);for(const m of L.niv.movil)if(Math.abs(m.x-r.x)<3)a=Math.max(a,m.y);for(const m of L.niv.fan||[])if(Math.abs(m[0]-r.x)<2.5)a=Math.max(a,m[1]);for(const m of L.niv.pel)if(m.t==='chorro'&&r.x>=m.a&&r.x<=m.b)a=Math.max(a,m.h-1.2);o.push(+(r.y-1.25-a).toFixed(1))}return o}""",f);print('recuerdos: altura de salto que pide',f,r)
J("()=>{__S.empieza(0,0);const L=__S.lib();L.P.x=15;L.P.y=3;L.cam0.x=16}");S(20);F('r5');J("()=>{const L=__S.lib();L.P.x=17;L.P.y=3.3}");S(3);print(J("localStorage.orion_ecos_r"));print('objetos',J("__S.sc().children.length"));print(er);b.close();p.stop()
