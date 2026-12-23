exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a)
J("()=>{__S.empieza(4,0);const L=__S.lib();for(let i=0;i<80;i++)__S.paso(1/60)}")
for n,c in [('a',''),('b',"S.K.KeyD=1"),('c',"S.press('sable')"),('d',"S.K.KeyD=0;S.lib().P.nuc=100;S.press('canon')"),('e',"S.K.KeyW=1;S.press('rueda')")]:
    J("()=>{const S=__S;"+c+";for(let i=0;i<%d;i++){S.paso(1/60)};for(let i=0;i<3;i++){S.paso(1/60);S.dibuja()}}"%(5 if n in'ce' else 36))
    q=J("()=>{const L=__S.lib(),v=L.P.c.raiz.position.clone();v.y+=1;v.project(L.cam||__S.cam);return [v.x,v.y]}") if J("()=>!!(__S.lib().cam||__S.cam)") else [0,0]
    g.screenshot(path='/tmp/p_%s.png'%n)
b.close();p.stop()
