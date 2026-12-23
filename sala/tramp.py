exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
for n,x,nm in((1,45,'t1'),(0,47,'t0'),(2,34,'t2'),(4,38.6,'t3')):
    g.evaluate("a=>{__S.empieza(a[0],0);const L=__S.lib();L.LIM.x0=-3;L.P.x=a[1];L.P.quieta=1;L.P.inv=0;L.P.hp=9e9;L.cam0.x=a[1]+1}",[n,x]);S(33 if n==1 else 20);g.evaluate("x=>{const L=__S.lib();L.P.x=x;L.cam0.x=x+1}",x);S(8);F(nm)
b.close();p.stop()
