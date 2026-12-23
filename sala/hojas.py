# tira de fotogramas de cada movimiento: hojas.py clip...
import sys,io
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image,ImageDraw
g.evaluate("__S.empieza(0,0)");g.evaluate("()=>{const L=__S.lib();L.P.quieta=1;L.P.x=6;__S.nace('ada',6);L.E[0].ia=()=>{}}");g.add_style_tag(content="#num,#ban,.hud,#bp,#fps,#jefe{display:none!important}");S(20)
N=9;cl=sys.argv[1:];w=Image.new('RGB',(N*200,len(cl)*250));d=ImageDraw.Draw(w)
g.evaluate("()=>{const L=__S.lib(),e=L.E[0];e.c.disuelve(0);L.P.c.raiz.visible=false;L.P.c.cara.visible=false;__S.sc().children.filter(o=>o.isHemisphereLight).map(o=>o.intensity=1.3)}")
for r,c in enumerate(cl):
    for i in range(N):
        t=g.evaluate("a=>{const L=__S.lib(),e=L.E[0],c=e.c;c.raiz.position.set(6,0,0);c.dir=1;c.pon(a[0],{f:.001,una:1,v:0,de:1});const D=c.cur.L.getClip().duration;const t=D*a[1];c.cur.L.time=t;c.cur.U.time=t;for(let k=0;k<30;k++)c.paso(1/60);L.cam0.x=6;L.cam0.y=1.1;L.cam0.z=6;L.cam0.tr=0;const P=L.P;__S.sc();const cam=1;return t}",[c,i/(N-1)])
        g.evaluate("()=>{const L=__S.lib();L.E[0].x=6;L.cam0.x=6;L.cam0.y=1.1;L.cam0.z=6;__S.paso(1e-6);__S.dibuja()}")
        im=Image.open(io.BytesIO(g.screenshot())).convert('RGB').crop((330,0,950,720)).resize((200,232));w.paste(im,(i*200,r*250));d.text((i*200+4,r*250+234),f'{c} {t:.2f}',fill=(255,255,120))
w.save('/tmp/hojas.jpg',quality=90);b.close();p.stop()
