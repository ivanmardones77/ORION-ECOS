# Neo Alba parada, sin rótulos, para mirar materiales: cal 2
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a)
J("()=>{const S=__S;S.empieza(4,0);const B=S.lib().B;B.i=99;for(let i=0;i<330;i++){S.lib().P.inv=9;S.paso(1/60)}for(let i=0;i<14;i++){B.V=0;S.paso(1/600);S.dibuja()}}")
g.screenshot(path='/tmp/ce.png');b.close();p.stop()
