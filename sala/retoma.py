# morir en el asalto 2 o 3 retoma ahí; volver a entrar desde el menú empieza de cero
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a);E=lambda:J("(()=>{const L=__S.lib(),D=L.D;return D?[D.as,D.e.o.hp,!!D.p.c.mecha,!!D.e.c.mecha,D.p.esc,D.e.esc,D.p.o.hp]:null})()")
for a in(1,2):
    J("__S.empieza(3,0)");J("__S.lib().P.x=18");S(200);J("a=>{const D=__S.lib().D;D.as=a;D.pau=0}",a);S(2);J("()=>{const P=__S.lib().P;P.hp=1;}")
    for i in range(80):
        S(60)
        if J("__S.e.estado")!='juego':break
    g.wait_for_timeout(1900);J("document.querySelector('#car .g').click()");J("__S.lib().P.x=18");S(160);r=E();print('retoma',a,r);assert r[0]==a and r[2] and not r[3]
    F(f'r{a}')
J("document.querySelector('#pau .men').click()");n=J("__S.sc().children.length");J("__S.empieza(3,0)");J("__S.lib().P.x=18");S(200);r=E();print('desde el menú',r);assert r[0]==0 and not r[2]
for k in range(3):J("__S.empieza(3,0)");J("document.querySelector('#pau .men').click()")
print('objetos',n,J("__S.sc().children.length"));b.close();p.stop()
