exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
g.add_style_tag(content="#ban{display:none}")
for x,y,a,nm in((3,0,0,'n0'),(13,1,0,'n1'),(22,5.2,0,'n2'),(40,0,0,'n3'),(66,3,1,'n4'),(104,0,2,'n5')):
    g.evaluate("a=>{__S.empieza(6,a[2]);const L=__S.lib(),P=L.P;P.x=a[0];P.y=a[1];L.cam0.x=a[0]+1.3;P.quieta=1;for(let i=0;i<30;i++){P.x=a[0];P.y=Math.max(P.y,a[1]);P.vy=0;P.inv=0;P.hp=100;P.st='libre';__S.paso(1/60)}}",[x,y,a]);F(nm)
g.evaluate("()=>{__S.empieza(6,2);const L=__S.lib();L.P.x=L.niv.arenas[2].a+9;L.cam0.x=L.P.x;}");S(150);F('n6');S(60);F('n7')
b.close();p.stop()
