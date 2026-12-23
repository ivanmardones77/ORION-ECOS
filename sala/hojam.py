# tira del mecha en cada movimiento: hojam.py quien esc clip...
import sys,io
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image,ImageDraw
q=sys.argv[1];cl=sys.argv[2:];N=7
g.evaluate("__S.empieza(3,0)");g.evaluate("q=>{const L=__S.lib();L.P.quieta=1;L.P.x=26;const e=L.E[0];e.x=26;e.ia=()=>{};const c=e.c;c.disuelve(0);c.mecha=__S.API.mecha(c,q);c.mecha.monta(2);c.ocultaCuerpo();L.P.c.raiz.visible=false;L.P.c.cara.visible=false;c.hoja.visible=true}",q);g.add_style_tag(content="#num,#ban,.hud,#bp,#fps,#jefe{display:none!important}")
w=Image.new('RGB',(N*270,len(cl)*300));d=ImageDraw.Draw(w)
for r,c in enumerate(cl):
    dr=-1 if c[0]=='-' else 1;c=c.lstrip('-')
    for i in range(N):
        t=g.evaluate("a=>{const L=__S.lib(),e=L.E[0],c=e.c;c.raiz.position.set(26,0,0);c.dir=a[2];c.pon(a[0],{f:.001,una:1,v:0,de:1});const D=c.cur.L.getClip().duration,t=D*a[1];c.cur.L.time=t;c.cur.U.time=t;for(let k=0;k<30;k++)c.paso(1/60);L.cam0.x=26;L.cam0.y=1.05;L.cam0.z=5.4;L.cam0.tr=0;__S.paso(1e-6);__S.dibuja();return t}",[c,i/(N-1),dr])
        im=Image.open(io.BytesIO(g.screenshot())).convert('RGB').crop((310,0,970,690)).resize((270,282));w.paste(im,(i*270,r*300));d.text((i*270+4,r*300+284),f'{c} {t:.2f}',fill=(255,255,120))
w.save('/tmp/hojam.jpg',quality=92);b.close();p.stop()
