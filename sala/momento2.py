# apagón y gravedad: jugadores propios. momento2.py apagon|gravedad [dif]
import sys
src=open('corre.py').read();exec(src[:src.index("BOT=")])
q=sys.argv[1];dif=sys.argv[2] if len(sys.argv)>2 else '1';F=2 if q=='apagon' else 6;er=[];g.on("pageerror",lambda e:er.append(str(e.stack)[:500]))
g.evaluate("([f,d])=>{__S.pon({dif:d});__S.empieza(f,1);const L=__S.lib(),P=L.P;P.x=77;P.y=0}",[F,int(dif)])
JA="""(n)=>{const S=__S,K=S.K;for(let i=0;i<n;i++){const L=S.lib(),{P,E,Mo}=L;K.KeyD=K.KeyA=0;S.I.tk=0;if(S.e.estado==='mejora')return 'pasa';if(S.e.estado!=='juego')return S.e.estado;if(!Mo){if(L.ar>1)return 'pasa';K.KeyD=1;S.paso(1/60);continue;}
 const vs=E.filter(e=>e.st!=='muerto'&&e.st!=='nace').sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x)),v=vs[0],d=v?v.x-P.x:99;
 if(v&&v.d.vuela&&!(Mo.hk>0)){P.dir=Math.sign(d)||1;S.I.tk=P.en>20?1:0;if(Math.abs(d)<4)K[d>0?'KeyA':'KeyD']=1;}else if(v&&Math.abs(d)<3&&!(Mo.hk>0&&Mo.cd<=0)){P.dir=Math.sign(d);if(Math.abs(d)>1.9)K[d>0?'KeyD':'KeyA']=1;if(Math.random()<.14)S.press('sable');}
 else if(Mo.C){const c=Mo.C.filter(c=>c.k<1).sort((a,b)=>Math.abs(a.x-P.x)-Math.abs(b.x-P.x))[0];if(c&&Math.abs(c.x-P.x)>.5)K[c.x>P.x?'KeyD':'KeyA']=1;}
 else if(Mo.K){const cx=Mo.kx-P.x;if(Mo.cd<=0&&(Mo.hk>0||Mo.te>3)){if(Math.abs(cx)>1)K[cx>0?'KeyD':'KeyA']=1;else if(P.suelo)S.press('salto');else if(P.y>1)S.press('sable');}else if(v&&Math.abs(d)<9)K[d>0?'KeyD':'KeyA']=1,S.I.tk=P.en>30?1:0;else if(v)K[d>0?'KeyD':'KeyA']=1;}
 S.paso(1/60);}return ''}"""
t=0;k=0
while t<(60 if q=='apagon' else 110):
    r=g.evaluate(JA,150);t+=2.5
    if g.evaluate('()=>__S.lib().ar>1'):r='pasa'
    if k<8 and t%5<2.5 or r:
        g.evaluate("()=>{for(let i=0;i<4;i++){__S.paso(1/60);__S.dibuja()}}");g.screenshot(path='/tmp/n%d.png'%min(k,8));k+=1
    if t%10<2.5 or r:print(t,r,g.evaluate("()=>{const L=__S.lib(),M=L.Mo;return [__S.e.estado,L.ar,L.act,+L.P.x.toFixed(1),+L.P.y.toFixed(1),L.P.hp|0,M&&(M.q??M.n),M&&M.inv,L.E.map(e=>e.tipo[0]+e.st[0]+e.y.toFixed(1)).join()]}"))
    if r:break
print(er);b.close();p.stop()
