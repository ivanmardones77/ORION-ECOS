# Orion de cerca a cuatro ángulos y en varias posturas: orion3d.py salida.png [html] [clave=valor en window]
import io,sys
from PIL import Image
from playwright.sync_api import sync_playwright
out=sys.argv[1];html=sys.argv[2] if len(sys.argv)>2 else 'ecos.html'
p=sync_playwright().start();b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
g=b.new_page(viewport={"width":720,"height":900});g.on("pageerror",lambda e:print('PE',str(e.stack)[:900]));g.on("console",lambda m:print('C',m.text[:300]) if m.type=='error' else None)
g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/"+html);g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=120000);J=g.evaluate
J("()=>{const st=document.createElement('style');st.textContent='body>*:not(canvas){visibility:hidden!important}canvas{visibility:visible!important}';document.head.append(st);__S.pon({cal:'alta'});__S.empieza(0,0);for(let i=0;i<30;i++)__S.paso(1/60)}")
def cap(anim,t,yaw,dist,alto,look):
    J("""([n,t,yaw,d,h,lk])=>{const S=__S,L=S.lib(),P=L.P,c=P.c;P.inv=99;P.quieta=1;for(let i=0;i<16;i++){S.paso(1e-6);if(i===0){c.pon(n,{f:.001});for(let k=0;k<Math.max(2,t*60);k++)c.paso(1/60);}c.yaw=yaw;c.raiz.rotation.y=yaw;c.raiz.updateMatrixWorld(true);c.paso(1e-6);c.yaw=yaw;c.raiz.rotation.y=yaw;c.raiz.updateMatrixWorld(true);const k=L.cam,x=P.x,y=P.y;k.position.set(x,y+h,d);k.fov=26;k.lookAt(x,y+lk,0);k.updateProjectionMatrix();k.updateMatrixWorld();S.dibuja();}}""",[anim,t,yaw,dist,alto,look]);return Image.open(io.BytesIO(g.screenshot())).convert('RGB')
H=1.5708;T=[]
for y in(H,H*.55,0,3.1416+.5):T.append(cap('Sword_Idle',.4,y,4.7,1.1,.98))
for y in(H,H*.6,0,-H*.6):T.append(cap('Sword_Idle',.4,y,1.75,1.55,1.5))
for a,t in(('Sprint_Loop',.25),('Sword_Regular_A',.3),('Pistol_Aim_Neutral',.4),('Jump_Loop',.3)):T.append(cap(a,t,H,4.9,1.1,.95))
W=Image.new('RGB',(4*480,3*600))
for i,im in enumerate(T):W.paste(im.resize((480,600),3),(i%4*480,i//4*600))
W.save(out);b.close();p.stop()
