exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image
g.evaluate("__S.empieza(0,1)");g.add_style_tag(content="#num,#ban,.hud,#bp,#fps,#jefe{display:none!important}")
g.evaluate("()=>{const L=__S.lib();L.P.x=54}");S(100)
g.evaluate("()=>{const L=__S.lib();for(const e of L.E){e.x=70;e.ia=()=>{}}}")
for i,(d,cl,tt) in enumerate(((3.2,'Sword_Idle',.3),(5,'Sword_Regular_A',.25),(-3,'Sword_Idle',.3))):
    g.evaluate("""a=>{const L=__S.lib();L.P.inv=0;L.P.dir=1;L.P.x=56;L.P.quieta=1;L.E.length=0;__S.nace('eco',56+a[0]);const e=L.E[0];for(let k=0;k<90;k++){if(k>=60)e.st='x';e.x=56+a[0];e.y=0;e.dir=a[0]>0?-1:1;if(k===66)e.c.pon(a[1],{una:1});__S.paso(1/60);}L.cam0.x=56+a[0]*.4;L.cam0.y=1.7;L.cam0.z=6.5;__S.paso(1e-5);__S.dibuja()}""",[d,cl]);g.screenshot(path=f'/tmp/eco{i}.png')
b.close();p.stop()
