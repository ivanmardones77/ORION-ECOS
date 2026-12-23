# momentos de fase en imágenes: momento.py fase arena seg,seg,... [hab]  (jugador automático de corre.py)
import sys
src=open('corre.py').read();exec(src[:src.index("fs=[int(a)")])
f,a=int(sys.argv[1]),int(sys.argv[2]);T=[float(x) for x in sys.argv[3].split(',')];h=float(sys.argv[4]) if len(sys.argv)>4 else 1
er=[];g.on("pageerror",lambda e:er.append(str(e.stack)[:500]))
g.evaluate("([f,a])=>{delete window.__st;__S.pon({dif:1});__S.empieza(f,a)}",[f,a]);t=0
for i,x in enumerate(T):
    r=g.evaluate(BOT,{"n":int((x-t)*60),"hab":h,"f":f,"max":9});t=x
    g.evaluate("()=>{for(let i=0;i<4;i++){__S.paso(1/60);__S.dibuja()}}");g.screenshot(path='/tmp/n%d.png'%i)
    print(x,g.evaluate("()=>{const L=__S.lib();return [__S.e.estado,L.ar,L.act,+L.P.x.toFixed(1),+L.P.y.toFixed(1),L.P.hp|0,L.Mo&&L.Mo.e,L.Mo&&+(L.Mo.x||0).toFixed(1),L.E.length]}"),r[:200])
print(er);b.close();p.stop()
