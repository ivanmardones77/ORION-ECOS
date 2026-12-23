# El horizonte (arena sin fin): sinfin.py hab [dif] [ronda inicial] [fotos]
import sys
src=open('corre.py').read();exec(src[:src.index("fs=[int(a)")])
h=float(sys.argv[1]);dif=int(sys.argv[2]) if len(sys.argv)>2 else 1;r0=int(sys.argv[3]) if len(sys.argv)>3 else 1;foto=len(sys.argv)>4
er=[];g.on("pageerror",lambda e:er.append(str(e.stack)[:500]))
g.evaluate("([d,r])=>{delete window.__st;__S.pon({dif:d});__S.empieza(7,0);for(let i=0;i<30;i++)__S.paso(1/60);__S.lib().Mo.r=r-1}",[dif,r0]);seg=0;ult=0;k=0
while seg<900:
    r=g.evaluate(BOT,{"n":60,"hab":h,"f":7,"max":1});seg+=1
    e=g.evaluate("()=>{const L=__S.lib();return [L.Mo?.r||0,Math.round(L.P.hp),__S.e.estado,L.E.map(e=>e.tipo).join(),L.Mo?.sub?.constructor.name||'']}")
    if e[0]!=ult:ult=e[0];print('ronda',e,'seg',seg,flush=True);k=0
    k+=1
    if foto and k in(3,8):g.evaluate("()=>{for(let i=0;i<4;i++){__S.paso(1/60);__S.dibuja()}}");g.screenshot(path='/tmp/r%02d_%d.png'%(ult,k))
    if r:break
print('fin ronda',ult,'seg',seg,g.evaluate("()=>JSON.stringify(__S.bu())"),r[:120],er);b.close();p.stop()
