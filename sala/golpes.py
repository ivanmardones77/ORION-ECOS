# capturas del cañón, el picado, los ecos al atacar y el menú
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a);er=[];g.on("pageerror",lambda e:er.append(str(e)[:200]))
S(20);F('h0')
PREP="""o=>{__S.empieza(o.f,0);const L=__S.lib(),P=L.P;P.x=L.niv.arenas[0].a+6;L.cam0.x=P.x+2;P.hp=100;P.inv=9;P.quieta=1;for(const [k,d]of o.e)__S.nace(k,P.x+d);for(let i=0;i<50;i++)__S.paso(1/60);P.inv=9}"""
J(PREP,{"f":0,"e":[["guardia",4],["larva",6],["guardia",8]]});J("__S.pon({nuc:100})");S(1);J("__S.press('canon')");S(17);F('h1');S(16);F('h2');r=J("[__S.e.st,__S.e.E]");S(60);print(r,J("[__S.e.st,__S.lib().P.nuc,__S.e.E]"))
J("()=>{const P=__S.lib().P;P.dir=-1;__S.empieza(6,0);__S.lib().P.x=33;__S.lib().cam0.x=32;__S.pon({nuc:100});__S.K.KeyA=1;__S.lib().P.quieta=1;}");S(30);J("__S.press('canon')");S(35);F('h3');J("__S.K.KeyA=0")
J(PREP,{"f":1,"e":[["guardia",1.4],["larva",-1.6]]});J("__S.press('salto')");S(20);J("__S.K.KeyS=1;__S.press('sable')");S(8);F('h4')
for i in range(40):
    S(1)
    if J("__S.lib().P.suelo"):break
S(4);F('h5');print('picado',i,J("__S.e.E"));J("__S.K.KeyS=0");S(60);print(J("__S.e.st"))
J(PREP,{"f":2,"e":[["eco",-5],["eco",-3]]});J("()=>{__S.pon({osc:.75});const L=__S.lib();L.E.forEach((e,i)=>{e.cd=i?0:99})}")
for i in range(200):
    S(1)
    if J("__S.lib().E.some(e=>e.st==='prepara'&&e.t>.2)"):break
F('h6');S(1);J("()=>{__S.empieza(0,0)}");S(20);J("__S.lib().P.x=18");S(12);F('h7');print(J("document.querySelector('#pis').textContent"),er);b.close()
b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_context(**p.devices['Pixel 7 landscape']).new_page();g.on("pageerror",lambda e:er.append(str(e)[:200]));g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'");S(20);F('h8')
g.tap('#dif [data-d="0"]');print('dif',J("localStorage.orion_ecos_dif+document.querySelector('#dif [aria-pressed=true]').textContent"));J("__S.empieza(0,0)");S(30);J("__S.pon({nuc:100})");S(200);F('h9')
J("()=>{const b=document.querySelector('[data-a=canon]');b.setPointerCapture=()=>{};b.dispatchEvent(new PointerEvent('pointerdown',{pointerId:6,pointerType:'touch',bubbles:true,cancelable:true}))}");S(5);print('táctil',J("__S.e.st"));J("__S.empieza(3,0)");S(200);print('en duelo',J("getComputedStyle(document.querySelector('[data-a=canon]')).display"),er);b.close();p.stop()
