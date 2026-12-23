exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a)
J("__S.empieza(3,0)");J("__S.lib().P.x=18");S(200)
def corte(as_):J("a=>{const D=__S.lib().D;D.pau=0;D.e.o.hp=[605,305][a];D.p.st='libre';D.e.o.x=D.p.o.x+1.6*D.p.o.dir;D.e.st='roto';D.e.t=0;D.p.con=1;D.e.inv=0;__S.press('sable')}",as_)
corte(0)
for i in range(400):
    S(1)
    if J("__S.lib().D.p.st==='llama'"):break
print('llama',i);S(45)
for k in range(5):F(f'q{k}');S(26)
F('q5');S(110);F('q6');
corte(1)
for i in range(400):
    S(1)
    if J("__S.lib().D.e.st==='llama'"):break
print('llama ada',i);S(95);F('q7');S(200);F('q8')
def hasta(c,n=1500,pre=''):return J("a=>{for(let i=0;i<a[1];i++){const L=__S.lib(),D=L.D;if(!D)return 'fin'+i;L.P.hp=100;"+pre+"__S.paso(1/60);if(eval(a[0]))return i}return -1}",[c,n])
PER="if(D.e.st==='ataque'&&D.e.g.t==='h'&&!D.e.hecho&&D.e.g.w-D.e.t<.1)__S.K.KeyL=1;else if(D.p.t>.3)__S.K.KeyL=0;"
print(hasta("D.e.k==='v'&&D.e.st==='ataque'&&D.e.t>D.e.g.w-.2"));F('q9');print(hasta("D.e.st==='desviado'",3000,PER));S(8);F('q10');J("__S.K.KeyL=0;__S.press('sable')");print(hasta("D.p.k==='co'&&D.p.hecho",90));S(5);F('q11')
print(J("JSON.stringify(__S.info())"));b.close();p.stop()
