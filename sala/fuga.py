exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
Q="()=>{let m=0,sk=0,vis=0;__S.sc().traverse(n=>{if(n.isMesh){m++;if(n.isSkinnedMesh)sk++}});return [__S.sc().children.length,m,sk,JSON.stringify(__S.info())]}"
g.evaluate("__S.empieza()");S(60);print('vacia',g.evaluate(Q))
for k in range(3):
    g.evaluate("__S.empieza()");S(170);print('4 larvas',g.evaluate(Q));
g.evaluate("()=>{for(const e of __S.lib().E)e.st='muerto',e.t=9}");S(3);print('limpias',g.evaluate(Q));b.close();p.stop()
