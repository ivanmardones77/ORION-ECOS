# capturas: cada fase al empezar, a mitad de recorrido y con su jefe
import sys
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a)
F('f_menu')
for n in [int(a) for a in sys.argv[1:]] or range(4):
    J("n=>{__S.empieza(n,0);const L=__S.lib();L.P.inv=9e9;L.P.fl=0;}",n);J("__S.K.KeyD=1");S(70);J("__S.K.KeyD=0");S(110);F(f'f{n}a')
    J("n=>{__S.empieza(n,1);const L=__S.lib();L.P.inv=9e9}",n);S(50);F(f'f{n}b')
    J("n=>{__S.empieza(n,2);const L=__S.lib();L.P.inv=9e9;L.P.x=L.niv.arenas[2].a+6;L.cam0.x=L.P.x}",n);S(330);F(f'f{n}c');print(n,J("JSON.stringify(__S.e)")[:300],J("JSON.stringify(__S.info())"),flush=True)
b.close();p.stop()
