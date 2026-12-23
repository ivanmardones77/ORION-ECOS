# fichas de cerca: ficha2.py
import io
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image,ImageDraw
L=['ada','luz','sombra','reflejo','guardia','tirador','bruto','larva','eco','dron'];w=Image.new('RGB',(5*520,2*560));d=ImageDraw.Draw(w)
for i,t in enumerate(L):
    g.evaluate("""t=>{__S.empieza(3,0);const L=__S.lib();for(const e of L.E){e.c.quita(__S.sc());}L.E.length=0;L.P.x=8;__S.nace(t,26);const e=L.E[0];e.ia=()=>{};e.c.disuelve(0);e.dir=e.c.dir=1;e.c.yaw=Math.PI/2;if(t==='dron')e.c.raiz.position.set(26,1,0);else{e.c.raiz.position.set(26,0,0);e.c.pon('Sword_Idle',{f:.01});if(t==='larva')e.c.pon('Zombie_Idle_Loop',{f:.01});for(let k=0;k<50;k++)e.c.paso(1/60);for(const u of e.c.u){if(u.uEco.value<0)u.uEco.value=.0;}}}""",t);g.add_style_tag(content="#num,#ban,.hud,#bp,#fps,#jefe,#tac{display:none!important}")
    g.evaluate("t=>{const L=__S.lib(),c=L.cam0;L.P.x=8;for(let k=0;k<40;k++){__S.paso(1/60);L.P.x=8;L.P.vx=0}L.E[0].c.paso(1/60);c.x=26;c.tr=0;c.an=0;const b=t==='bruto';c.y=b?1.75:1;c.z=b?8.5:4.6;__S.paso(1e-6);c.x=26;c.y=b?1.75:1;c.z=b?8.5:4.6;__S.paso(1e-6);__S.dibuja()}",t)
    im=Image.open(io.BytesIO(g.screenshot())).convert('RGB').crop((340,60,940,706)).resize((520,560));w.paste(im,(i%5*520,i//5*560));d.text((i%5*520+6,i//5*560+4),t,fill=(255,255,0))
w.save('/tmp/fichas.jpg',quality=92);b.close();p.stop()
