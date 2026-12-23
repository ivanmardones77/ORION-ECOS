# peleas sueltas contra el jefe de una fase: jefe.py fase arena hab dif veces -> cuántas gana y qué le quita vida
import sys,collections,json
src=open('corre.py').read();exec(src[:src.index("fs=[int(a)")])
f,a,h,d,n=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);g.on("pageerror",lambda e:print('PE',str(e.stack)[:300]))
gana=0;seg=[];q=collections.Counter();vida=[]
for i in range(n):
    g.evaluate("([f,a,d])=>{delete window.__st;__S.pon({dif:d});__S.empieza(f,a);const H=__S.API;window.__q={}}",[f,a,d]);t=0;r=''
    while not r and t<150:
        r=g.evaluate("(o)=>{const S=__S;let h=S.lib().P.hp;for(let i=0;i<o.k;i++){const E=S.lib().E.filter(e=>e.st==='ataca'||e.st==='salta').map(e=>e.tipo+' '+(e.g?.n||e.st).replace('Sword_','')+(e.g?.slam?' golpe':'')+(e.g?.onda?' onda':''));const on=S.lib().ondas.length;const r=(%s)({n:1,hab:o.hab,f:o.f,max:1});const x=S.lib().P.hp;if(x<h){const k=E.join('+')||(on?'onda suelta':'otro');__q[k]=(__q[k]||0)+h-x}h=x;if(r)return r}return''}"%BOT,{"k":120,"hab":h,"f":f});t+=2
    ok='"ok"' in r;gana+=ok;seg.append(t);q.update({k:round(v) for k,v in g.evaluate("__q").items()})
    if not ok:vida.append(g.evaluate("()=>Math.max(0,...__S.lib().E.filter(e=>e.d.jefe).map(e=>Math.round(e.hp/e.d.hp*100)))"))
print(f'hab {h} dif {d}: gana {gana} de {n}, {sum(seg)/n:.0f} s, vida del jefe al perder {vida}');print('  ',q.most_common(7));b.close();p.stop()
