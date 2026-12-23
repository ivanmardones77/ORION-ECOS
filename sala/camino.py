# capturas del recorrido de cada fase: camino.py
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
g.add_style_tag(content="#ban{display:none}")
for n,x,y,a,nm in((0,13,1.5,0,'c0a'),(0,58,1.6,1,'c0b'),(0,97,0,2,'c0c'),(1,34,0,1,'c1a'),(1,59,0,1,'c1b'),(1,103.2,0,2,'c1c'),(2,17.5,1.6,0,'c2a'),(2,63.2,1.9,1,'c2b'),(2,103,0,2,'c2c'),(4,13,1,0,'c4a'),(4,22,5.2,0,'c4b'),(4,66,3,1,'c4c')):
    g.evaluate("a=>{__S.empieza(a[0],a[3]);const L=__S.lib(),P=L.P;P.x=a[1];P.y=a[2];L.cam0.x=a[1]+1.3;P.quieta=1;for(let i=0;i<30;i++){P.x=a[1];P.y=Math.max(P.y,a[2]);P.vy=0;P.inv=0;P.hp=100;P.st='libre';__S.paso(1/60)}}",[n,x,y,a]);F(nm)
b.close();p.stop()
