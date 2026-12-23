# momentos: memoria, ratón con la gravedad invertida, morir y reintentar dentro
exec(open('corre.py').read().split("BOT=")[0]);J=lambda c,a=None:g.evaluate(c,a);er=[];g.on("pageerror",lambda e:er.append(str(e.stack)[:500]))
IR="([f,a,x])=>{__S.empieza(f,a);const P=__S.lib().P;P.x=x;for(let i=0;i<50;i++)__S.paso(1/60);return __S.lib().Mo?.constructor.name}"
print('invertida',J(IR,[6,1,82]));J("()=>{__S.lib().Mo.vuelca();for(let i=0;i<60;i++){__S.lib().P.inv=9;__S.paso(1/60)}__S.dibuja()}")
s=J("()=>{const L=__S.lib(),v=L.cam.position.clone().set(L.Mo.kx,3.85,0).project(L.cam);return [(v.x+1)*640,(1+v.y)*360,L.P.x,L.P.y]}")
g.mouse.move(s[0],s[1]);J("()=>{__S.I.tk=1;__S.I.raton=3;for(let i=0;i<14;i++){__S.I.raton=3;__S.lib().P.inv=9;__S.paso(1/60)}}")
a=J("()=>[__S.lib().P.a,Math.atan2(3.85-__S.lib().P.y-1.35,__S.lib().Mo.kx-__S.lib().P.x),__S.lib().Mo.inv]");print('apunta al cristal',a);J("()=>{for(let i=0;i<50;i++){__S.I.raton=3;__S.lib().P.inv=9;__S.paso(1/60)}__S.I.tk=0}");print('los tiros la vuelven a volcar: inv',J("()=>__S.lib().Mo.inv"))
J("()=>{const L=__S.lib();if(!L.Mo.inv)L.Mo.vuelca();L.P.inv=0;__S.pon({hp:1});__S.API.hiere(50,1);for(let i=0;i<30;i++)__S.paso(1/60)}");g.wait_for_timeout(1900);print('muere',J("()=>__S.e.estado"));J("()=>document.querySelector('#car .g').click()");print('reintenta',J("()=>[__S.e.estado,__S.lib().ar,__S.lib().Mo,__S.lib().post.fin.uniforms.inv.value,__S.lib().P.x]"))
m=[]
for i in range(3):
    for f,a,x in[(0,2,99.5),(1,1,75),(2,1,81),(6,1,81)]:n=J(IR,[f,a,x]);J("()=>{for(let i=0;i<200;i++){__S.lib().P.inv=9;__S.paso(1/60)}__S.dibuja()}")
    J("()=>{__S.empieza(0,0);__S.paso(1/60);__S.dibuja()}");m.append(J("()=>{const i=__S.lib().R.info;return [i.memory.geometries,i.memory.textures]}"))
print('memoria',m,er);b.close();p.stop()
