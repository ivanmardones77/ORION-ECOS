import sys,io
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image
g.evaluate("__S.empieza(3,0)");g.add_style_tag(content="#num,#ban,.hud,#bp,#fps,#jefe{display:none!important}")
S(20);w=Image.new('RGB',(2100,1400));i=0
g.evaluate("""()=>{const L=__S.lib();L.P.quieta=1;L.P.x=25;const e=L.E[0];e.x=26;e.ia=()=>{};L.P.st='x';for(const [c,q]of[[e.c,'ada'],[L.P.c,'orion']]){c.disuelve(0);c.mecha=__S.API.mecha(c,q);c.mecha.monta(2);c.ocultaCuerpo();c.hoja.visible=true}}""")
for q,cl,t,d in[(0,'Sword_Idle',.3,1),(0,'Walk_Loop',.3,1),(0,'Sword_Attack',.4,1),(1,'Sword_Idle',.3,-1),(1,'Sword_Block',.4,-1),(1,'Sword_Regular_A',.2,-1)]:
    g.evaluate("a=>{const L=__S.lib(),C=[L.P.c,L.E[0].c],c=C[a[0]],o=C[1-a[0]];o.raiz.position.set(-40,0,0);o.paso(1/60);c.raiz.position.set(26,0,0);c.dir=a[3];c.pon(a[1],{f:.001,una:1,v:0,de:1});c.cur.L.time=c.cur.U.time=a[2];for(let k=0;k<40;k++)c.paso(1/60);L.cam0.x=26;L.cam0.y=1.0;L.cam0.z=4.4;L.cam0.tr=0;const p=L.P.c.paso,q=L.E[0].c.paso;L.P.c.paso=L.E[0].c.paso=()=>{};const r=L.P.x;__S.paso(1e-6);c.raiz.position.set(26,0,0);L.P.c.paso=p;L.E[0].c.paso=q;c.paso(1e-6);__S.dibuja()}",[q,cl,t,d])
    im=Image.open(io.BytesIO(g.screenshot())).convert('RGB').crop((290,20,990,720));w.paste(im,(i%3*700,i//3*700));i+=1
w.save('/tmp/zoomm.jpg',quality=92);b.close();p.stop()
