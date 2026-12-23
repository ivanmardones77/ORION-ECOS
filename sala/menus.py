exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c:g.evaluate(c)
S(10);J("document.querySelector('[data-n=\"1\"]').click()");S(20);print(J("__S.lib().niv.id"))
J("()=>{__S.empieza(1,2);__S.lib().P.x=__S.lib().niv.arenas[2].a+4;__S.lib().P.inv=99}");S(420);J("()=>{const L=__S.lib();L.P.inv=99;L.E[0].J.hp=1;L.E[0].J.dano(L.E[0],50,1,{})}")
for i in range(30):
    S(60)
    if J("__S.e.estado")=='fin':break
F('fin');print(J("__S.e.estado"),J("document.querySelector('#car').innerText"),J("localStorage.orion_ecos"));J("document.querySelector('#car .g').click()");S(5);print(J("__S.lib().niv.id+__S.e.estado"))
J("document.querySelector('#car .men').click()");S(5);print(J("__S.e.estado"),J("document.querySelector('#fas').innerText"))
for k in range(4):
    r=[]
    for n in(0,1,2,3,6):g.evaluate("n=>{const u=n===3?0:2;__S.empieza(n,u);__S.lib().P.x=__S.lib().niv.arenas[u].a+5}",n);S(200);J("__S.dibuja()");i=J("__S.info()");r.append((i['c'],i['g'],i['tx']))
    print(r)
b.close();p.stop()
