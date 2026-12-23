exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image
import io
g.evaluate("__S.empieza()");g.evaluate("__S.lib().P.quieta=1;__S.lib().P.x=6");g.add_style_tag(content="#num,#ban,.hud,#bp,#fps{display:none!important}");S(40)
w=Image.new('RGB',(2000,640));
for i,(y,js) in enumerate([(1.5708,''),(0,''),(3.1416,''),(.7,''),(1.5708,"__S.I.tk=1")]):
    if js:g.evaluate(js);S(16)
    g.evaluate("y=>{const L=__S.lib(),s=__S.sc();window.__l=window.__l||s.children.filter(o=>o.isHemisphereLight).map(o=>(o.intensity=1.6,o));L.cam0.x=L.P.x;L.cam0.y=1.0;L.cam0.z=5;L.cam0.tr=0;__S.paso(1e-6);L.P.c.raiz.rotation.y=y;s.traverse(o=>{if(o.isPointLight)o.intensity=0});__S.dibuja()}",y)
    im=Image.open(io.BytesIO(g.screenshot())).convert('RGB').crop((415,20,865,720)).resize((400,622));w.paste(im,(i*400,0))
w.save('/tmp/ficha.jpg',quality=92);b.close();p.stop()
