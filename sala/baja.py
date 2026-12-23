# agacharse (parado, andando, tiro, barrido, haz y disparos) y cabeza de Ada
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
import subprocess
J=lambda c,a=None:g.evaluate(c,a);er=[];g.on("pageerror",lambda e:er.append(str(e)[:200]));g.add_style_tag(content="#ban{display:none!important}")
def Z(n,x=640,y=430,w=640,h=440):F(n);subprocess.run(['convert',f'/tmp/s_{n}.png','-crop',f'{w}x{h}+{x-w//2}+{y-h//2}','+repage',f'/tmp/s_{n}.png'])
J("()=>{__S.empieza(0,0);const P=__S.lib().P;P.x=3.6;__S.K.KeyS=1}");S(40);Z('b0');J("__S.K.KeyD=1");S(22);Z('b1');S(150);print('bajo el haz',J("[__S.e.x,__S.e.hp]"));J("__S.K.KeyD=0;__S.I.bt.tiro=1");S(24);Z('b2');J("__S.I.bt.tiro=0");S(40);J("__S.press('sable')");S(9);Z('b3');S(50)
J("__S.K.KeyS=0;__S.lib().P.x=6");S(5);print('de pie',J("__S.e.hp"))
for q in(1,0):
    J("q=>{__S.empieza(0,0);const L=__S.lib(),P=L.P;P.x=34;P.quieta=1;__S.K.KeyS=q;for(let i=0;i<20;i++)__S.paso(1/60);__S.nace('tirador',42)}",q);S(170);print('tirador, agachado' if q else 'tirador, de pie',J("__S.e.hp"))
J("__S.K.KeyS=0");J("__S.empieza(3,0)");k=0
for n in(55,75,62,90):S(n);F('a%d'%k);k+=1
D="()=>{const D=__S.lib().D;D.pau=0;D.tre=9;D.p.o.x=25;D.e.o.x=27.4;__S.paso(1/60)}"
for st in("h1","v"):
    J(D);J("s=>{const D=__S.lib().D;D.e.st='libre';D.ataca(D.e,s)}",st)
    for n in(16,14):S(n);F('a%d'%k);k+=1
J(D);J("()=>{const D=__S.lib().D;D.p.st='libre';D.e.st='roto';D.e.t=0;__S.press('sable')}");S(20);F('a%d'%k);k+=1;S(120);F('a%d'%k)
print(k,er);b.close();p.stop()
