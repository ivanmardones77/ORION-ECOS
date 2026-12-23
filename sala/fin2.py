exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
g.evaluate("()=>{__S.empieza(0,2);const L=__S.lib();L.P.x=L.niv.arenas[2].a+6;L.P.inv=99}");S(260);g.evaluate("()=>{const L=__S.lib();L.P.inv=99;L.P.hp=100;for(const e of L.E)e.hp=1;L.P.x=L.E[0].x-1.8;L.P.dir=1;__S.press('sable')}")
for i in range(40):
    S(30);g.evaluate("()=>{const L=__S.lib();L.P.inv=99;const e=L.E.find(e=>e.st!=='muerto');if(e&&i()){L.P.x=e.x-1.8;__S.press('sable')}function i(){return 1}}")
    if g.evaluate("__S.e.estado")=='fin':break
F('fa');g.evaluate("document.querySelector('#car .men').click()");S(5);F('fb');print(g.evaluate("localStorage.orion_ecos_r"));b.close();p.stop()
