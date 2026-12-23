# torso de Ada de cerca en varias posturas; con 'm' pinta cada pieza de un color
import io,sys
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image
g.add_style_tag(content="#jefe,#num,#ban,#vs,#anu,#pis,.hud,#bp,#fps{display:none!important}");w=Image.new('RGB',(4*450,2*520))
L=[('Idle_FoldArms_Loop',-1),('Sword_Idle',-1),('Sword_Idle',1),('Sword_Regular_A',-1),('Sword_Regular_B',-1),('Sword_Block',-1),('Hit_Chest',-1),('Sword_Regular_C',1)]
for i,(n,d) in enumerate(L):
    g.evaluate("""([n,d])=>{__S.empieza(3,0);const L=__S.lib();for(const e of L.E)e.c.quita(__S.sc());L.E.length=0;L.P.x=8;__S.nace('ada',26);const e=L.E[0];e.ia=()=>{};const c=e.c;c.disuelve(0);c.dir=d;c.yaw=d*Math.PI/2;c.raiz.position.set(26,0,0);c.pon(n,{f:.01});for(let k=0;k<22;k++)c.paso(1/60);L.P.quieta=1;L.ch=0;for(let k=0;k<90;k++){__S.API.ch.paso(.05)}const m=L.cam0;for(let k=0;k<3;k++){__S.paso(1e-6);m.x=26;m.y=1.12;m.z=3.1;m.tr=0;m.an=0;L.P.x=8}__S.paso(1e-6);__S.dibuja()}""",[n,d])
    w.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB').crop((340,20,940,713)).resize((450,520)),(i%4*450,i//4*520))
w.save('/tmp/torso.jpg',quality=93);b.close();p.stop()
