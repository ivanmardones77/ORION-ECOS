exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
g.add_style_tag(content="#ban{display:none}")
for x,a,nm in((12,0,'g0'),(31,1,'g1'),(59,1,'g2')):
    g.evaluate("a=>{__S.empieza(1,a[1]);const L=__S.lib(),P=L.P;P.x=a[0];L.cam0.x=a[0]+1.3;P.quieta=1;for(let i=0;i<30;i++){P.x=a[0];P.inv=9;P.vy=0;P.hp=100;P.st='libre';P.fl=0;__S.paso(1/60)}P.inv=0;__S.paso(1e-4)}",[x,a]);F(nm)
g.evaluate("()=>{__S.empieza(1,2);const L=__S.lib();L.P.x=L.niv.arenas[2].a+8;L.cam0.x=L.P.x;}")
for k,n in((230,'g3'),(125,'g4'),(18,'g5')):
    g.evaluate("n=>{for(let i=0;i<n;i++){__S.lib().P.hp=100;__S.paso(1/60)}}",k);F(n)
b.close();p.stop()
