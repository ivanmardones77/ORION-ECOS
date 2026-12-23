# Torre del Coro: llegada, nudos, corte y caída
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a)
J("()=>{const S=__S;S.empieza(4,0);S.lib().B.dist=1239;S.lib().B.i=99;for(let i=0;i<230;i++)S.paso(1/60)}")
def f(n,k):J("k=>{const S=__S;for(let i=0;i<k;i++){S.lib().P.inv=9;S.paso(1/60);if(i>k-6)S.dibuja()}}",k);g.screenshot(path='/tmp/to%d.png'%n)
f(0,8);J("()=>{const B=__S.lib().B;for(const n of B.fr.n){n.hp=0;n.e&&(n.e.muerto=1);B.fr.G.remove(n.o)}}");f(1,70);J("__S.press('sable')");f(2,14);f(3,70);f(4,34);f(5,34)
b.close();p.stop()
