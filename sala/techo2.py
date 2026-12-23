# Azoteas: ratón y teclado reales, muerte y punto de control, cambio de fase, memoria; y momentos sueltos
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a);er=[];g.on("pageerror",lambda e:er.append(str(e.stack)[:400]))
S=lambda n:J("n=>{for(let i=0;i<n;i++)__S.paso(1/60)}",n);D=lambda n,k:(J("()=>{for(let i=0;i<6;i++){__S.paso(1/60);__S.dibuja()}}"),g.screenshot(path='/tmp/a%s.png'%n))
q=lambda:J("()=>{const L=__S.lib(),B=L.B;return [+L.P.x.toFixed(1),+L.P.y.toFixed(1),+B.ang.toFixed(2),B.st,B.T.filter(b=>b.m).length]}")
J("()=>__S.empieza(5,0)");S(30);D(0,0)
for k in['KeyW','KeyS','KeyD','KeyA']:
    a=q();g.keyboard.down(k);S(20);g.keyboard.up(k);S(6);print(k,a[:2],'->',q()[:2])
for x,y in((1000,360),(640,100),(300,360),(640,650)):g.mouse.move(x,y);S(20);print('ratón esperado',J("([x,y])=>{const L=__S.lib(),B=L.B;const v=[x/innerWidth*2-1,1-y/innerHeight*2];return 'pantalla'+v.map(a=>a.toFixed(2))}",[x,y]),'ratón',x,y,'ang',q()[2])
g.mouse.move(1000,300);S(10);g.mouse.down();S(20);print('clic',q());g.mouse.up();S(20);g.mouse.down(button='right');S(3);print('derecho',q()[3]);g.mouse.up(button='right');S(40);g.keyboard.press('Space');S(3);print('espacio',q()[3])
# sable de cerca y cañón
J("()=>{const S=__S,B=S.lib().B,P=S.lib().P;P.inv=9;P.x=12;P.y=10;for(const e of B.E){e.x=14+Math.random();e.y=10+Math.random()*2;e.cd=9}S.I.raton=0;for(let i=0;i<20;i++)S.paso(1/60);S.press('sable');for(let i=0;i<4;i++)S.paso(1/60)}");D(1,0)
J("()=>{const S=__S,B=S.lib().B,P=S.lib().P;for(let i=0;i<50;i++)S.paso(1/60);P.nuc=100;for(const e of B.E){e.hp=300;e.x=19;e.cd=9}S.press('canon');for(let i=0;i<34;i++)S.paso(1/60)}");D(2,0)
# nave
J("()=>{const S=__S,B=S.lib().B,P=S.lib().P;B.ar=1;B.ol=1;B.to=-1;B.E.forEach(e=>e.hp=0);B.E.forEach(e=>{e.st='muerto';e.t=9});P.x=47;P.y=8;P.inv=99;for(let i=0;i<100;i++)S.paso(1/60)}");D(3,0);S(60);D(4,0);S(120);D(5,0);S(110);D(6,0);S(60)
J("()=>{const S=__S,B=S.lib().B;const e=B.E.find(e=>e.tipo==='pesado');B.dana(e,9999,0,{})}");S(100);D(7,0);S(70);D(8,0)
for i in range(12):S(60)
print('final',J("__S.e.estado"))
print('control',J("()=>{const S=__S;S.empieza(5,0);S.lib().B.pc=1;S.lib().P.hp=1;S.lib().B.hiere(50,0);return S.e.estado}"));g.wait_for_timeout(400);S(60);g.wait_for_timeout(2200);print(J("__S.e.estado"));g.keyboard.press('Enter');S(60);print('sigue',J("()=>[__S.e.estado,__S.lib().B.ar,__S.lib().P.x,__S.lib().P.hp]"))
print('otra',J("()=>{const S=__S;S.empieza(0,0);for(let i=0;i<120;i++)S.paso(1/60);S.dibuja();const L=S.lib();return [!!L.B,L.P.st,L.P.c.cara.visible,L.P.y]}"));g.screenshot(path='/tmp/a9.png')
print('fugas',J("()=>{const S=__S,o=[];for(let k=0;k<4;k++){S.empieza(5,0);for(let i=0;i<500;i++){S.paso(1/60);if(i%160==0)S.dibuja()}const i=S.info();o.push([i.g,i.tx,i.c,i.t])}return o}"))
print(er[:3]);b.close();p.stop()
