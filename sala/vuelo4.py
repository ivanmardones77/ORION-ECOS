# Neo Alba: disparo y tajo cargado en imágenes, con ratón real
exec(open('vuelo.py').read().split("for h in [float")[0])
J("()=>{delete window.__v;__S.pon({dif:1});__S.empieza(4,0)}")
D=lambda n:(J("()=>{for(let i=0;i<4;i++){__S.paso(1/60);__S.dibuja()}}"),g.screenshot(path='/tmp/w%s.png'%n))
J(BOT,[190,1]);D(0);J(BOT,[260,1]);D(1)
J("()=>{const S=__S,P=S.lib().P;let i=0;S.I.tk=0;while(S.lib().B.E.filter(e=>e.rx<11&&e.rx>0&&e.t>=0).length<4&&i++<900){P.inv=9;S.paso(1/60)}P.nuc=100;P.y=4.3}")
J("()=>{const L=__S.lib();for(let i=0;i<5;i++){L.B.B.push({x:4+i,y:4+i*.6,vx:-6,vy:0,l:3})}}")
g.mouse.move(700,300);g.mouse.down(button='right');g.mouse.up(button='right')
for n,k in [(2,12),(3,9),(4,7),(5,10)]:J("k=>{for(let i=0;i<k;i++)__S.paso(1/60)}",k);D(n);print(n,J("()=>[__S.lib().B.st,__S.lib().B.ts,__S.lib().P.nuc,__S.lib().B.E.length]"))
g.mouse.down();print('clic dispara',J("()=>{__S.paso(1/60);return __S.I.tiro}"));g.mouse.up();print(J("()=>{__S.paso(1/60);return __S.I.tiro}"))
r='';
while not r:
    r=J(BOT,[60,1])
    if J("()=>!!(__S.lib().B&&__S.lib().B.fr&&__S.lib().B.fr.fase===0&&__S.lib().B.fr.t>4)"):D(6);break
for i in range(60):
    r=J(BOT,[20,1])
    if r or J("()=>__S.lib().B.fr.fase>1&&__S.lib().B.fr.t>1.2"):break
D(7);print(r[:80],er);b.close();p.stop()
