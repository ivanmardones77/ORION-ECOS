# las doce caras de Ada puestas en el cuerpo, de cerca
import io
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image
g.add_style_tag(content="#num,#ban,#vs,#anu,#pis,.hud,#bp,#fps{display:none!important}");g.evaluate("__S.empieza(3,0)");S(300);w=Image.new('RGB',(4*400,3*400))
for i in range(12):
    g.evaluate("i=>{const L=__S.lib(),D=L.D;D.pau=9;D.e.sec=null;D.cara=()=>i;const v=D.vista.bind(D);D.vista=()=>({x:D.e.o.x-.15,y:1.45,z:3.2,an:0});for(let k=0;k<25;k++)__S.paso(1/60);L.cam0.tr=0;__S.paso(1e-4);__S.dibuja()}",i);w.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').crop((400,60,1000,660)).resize((400,400)),(i%4*400,i//4*400))
w.save('/tmp/caras.jpg',quality=92);b.close();p.stop()
