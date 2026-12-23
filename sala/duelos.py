# capturas del duelo
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a)
J("__S.empieza(3,0)");S(60);F('d0');J("__S.K.KeyD=1");S(120);F('d1');S(60);J("__S.K.KeyD=0");S(60);print(J("JSON.stringify(__S.e)"));F('d2')
def hasta(c,n=1200,pre=''):
    return J("a=>{for(let i=0;i<a[1];i++){const L=__S.lib(),D=L.D;if(!D)return 'fin'+i;L.P.hp=100;"+pre+"__S.paso(1/60);if(eval(a[0]))return i}return -1}",[c,n])
print(hasta("D.e.st==='ataque'&&D.e.k==='h1'&&D.e.t>D.e.g.w-.2"));F('d3')
print(hasta("D.e.k==='h1'&&D.e.hecho",60));F('d4')
print(hasta("D.e.st==='ataque'&&D.e.k==='v'&&D.e.t>D.e.g.w-.16"));F('d5');J("__S.press('salto')");S(12);F('d6')
PER="if(D.e.st==='ataque'&&D.e.g.t==='h'&&!D.e.hecho&&D.e.g.w-D.e.t<.1)__S.K.KeyL=1;else if(D.p.t>.3)__S.K.KeyL=0;"
print('desvío',hasta("D.e.st==='desviado'",3000,PER));S(8);F('d7');J("__S.K.KeyL=0;__S.press('sable')");print('contra',hasta("D.p.k==='co'&&D.p.hecho",90));S(5);F('d8')
J("()=>{const D=__S.lib().D;D.e.o.hp=605;D.p.st='libre';D.e.o.x=D.p.o.x+1.6*D.p.o.dir;D.e.st='roto';D.e.t=0;D.p.con=1;D.e.inv=0;__S.press('sable')}");print(hasta("D.as===1",60));S(150);F('d9');print(J("JSON.stringify(__S.e)"))
J("()=>{const D=__S.lib().D;D.as=2;D.pau=0;D.e.o.hp=20;D.p.st='libre';D.e.o.x=D.p.o.x+1.6*D.p.o.dir;D.e.st='roto';D.e.t=0;D.p.con=1;D.e.inv=0;__S.press('sable')}");S(22);F('d10');S(200);F('d11');S(260);print(J('JSON.stringify(__S.e)'));F('d12')
b.close();p.stop()
