# Azoteas parada, sin interfaz: materiales y cabeza de cerca
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,a=None:g.evaluate(c,a)
J("()=>{const S=__S;S.empieza(5,0);S.lib().B.i=99;const st=document.createElement('style');st.textContent='body>*:not(canvas){visibility:hidden!important}canvas{visibility:visible!important}';document.head.append(st);for(let i=0;i<200;i++){S.lib().P.inv=9;S.paso(1/60)}}")
def cap(n,x,y,c=None):
    J("([x,y,c])=>{const S=__S,L=S.lib(),P=L.P;P.x=x;P.y=y;for(let i=0;i<90;i++){P.x=x;P.y=y;P.inv=9;L.B.fv=0;S.paso(1/60)}for(let i=0;i<14;i++){S.paso(1/600);if(c){const k=L.cam;k.position.set(x+c[0],y+c[1],c[2]);k.up.set(0,0,1);k.lookAt(x,y,1.55);k.updateMatrixWorld()}S.dibuja()}}",[x,y,c]);g.screenshot(path='/tmp/%s.png'%n)
cap('c0',21,13);cap('c1',12,16);cap('c2',55,18);cap('c3',18,4.5)
b.close();p.stop()
