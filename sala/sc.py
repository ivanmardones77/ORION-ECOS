# momentos del duelo: presentación, asalto, sables trabados, remate, a la contra
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a)
def F(n):J("__S.dibuja()");g.wait_for_timeout(260);g.screenshot(path=f'/tmp/s_{n}.png')
J("__S.empieza(3,0)");S(55);F('k0');S(75);F('k1');S(62);F('k2');S(76);F('k3')
J("()=>{const D=__S.lib().D;D.tre=0;D.pau=0;D.p.o.x=26;D.e.o.x=27.8;D.p.st=D.e.st='libre';D.traba(26.9,1.25)}");S(30);F('k4')
J("()=>{for(let i=0;i<60&&__S.lib().D.p.st==='traba';i++){if(i%6===0)__S.press('sable');__S.paso(1/60)}}");print('traba',J("(()=>{const D=__S.lib().D;return[D.p.st,D.e.st,D.p.con,D.alma]})()"));S(70);F('k5')
J("()=>{const D=__S.lib().D;D.alma=100;D.p.st='libre';D.e.st='desviado';D.e.t=0;D.p.con=1;D.pau=0;__S.I.bt.tiro=1}");S(3);J("__S.I.bt.tiro=0");print('super',J("__S.lib().D.p.st"));S(38);F('k6')
i=0
for w in(16,14,12,34):S(w);F('k7'+str(i));i+=1
S(110);print('fin',J("(()=>{const D=__S.lib().D;return[D.p.st,D.e.st,D.e.o.hp,D.oscu,D.alma,D.as]})()"));F('k8')
J("()=>{const D=__S.lib().D;D.orb=.3;D.e.o.hp=605;D.p.st='libre';D.p.con=0;D.e.st='roto';D.e.t=0;D.e.o.x=D.p.o.x+1.6*D.p.o.dir;__S.press('sable')}");S(45);F('k9');S(110);F('k10');S(300);F('k11')
print(J("(()=>{const D=__S.lib().D;return[D.as,D.p.o.hp,D.p.st]})()"));b.close();p.stop()
