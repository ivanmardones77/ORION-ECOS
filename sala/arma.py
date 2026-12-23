# el cañón en la mano del mecha, de cerca
exec(open('vuelo.py').read().split("for h in [float")[0])
J("()=>{delete window.__v;__S.pon({dif:1});__S.empieza(4,0)}");J(BOT,[150,1])
J("()=>{const c=__S.lib().P.c,k=__S.API?.kan;return 0}")
for n,ks in [(0,[]),(1,['KeyD']),(2,['KeyA']),(3,['KeyW']),(4,['KeyS']),(5,None)]:
    J("([ks,n])=>{const S=__S,P=S.lib().P;S.lib().P.y=4.5;S.I.tk=ks?1:0;for(const k of['KeyA','KeyD','KeyW','KeyS'])S.K[k]=0;for(const k of ks||[])S.K[k]=1;for(let i=0;i<22;i++){P.inv=9;S.paso(1/60);if(i>17)S.dibuja()}}",[ks,n])
    x,y=J("()=>{const L=__S.lib(),P=L.P,v=L.cam.position.clone().set(P.x,P.y+1.3,0).project(L.cam);return [(v.x+1)*640,(1-v.y)*360]}")
    x=max(180,min(1000,x+40));y=max(150,min(560,y));g.screenshot(path='/tmp/m%d.png'%n,clip=dict(x=x-180,y=y-130,width=400,height=260))
print(er);b.close();p.stop()
