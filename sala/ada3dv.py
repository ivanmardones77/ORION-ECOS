# Ada de cerca en el juego: ada3dv.py cuerpo.png caras.png [html]
import io,sys
from PIL import Image
from playwright.sync_api import sync_playwright
html=sys.argv[3] if len(sys.argv)>3 else 'ecos.html'
p=sync_playwright().start();b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
g=b.new_page(viewport={"width":720,"height":720});g.on("pageerror",lambda e:print('PE',str(e.stack)[:900]));g.on("console",lambda m:print('C',m.text[:300]) if m.type=='error' else None)
g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/"+html);g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=120000);J=g.evaluate
J("()=>{const st=document.createElement('style');st.textContent='body>*:not(canvas){visibility:hidden!important}canvas{visibility:visible!important}';document.head.append(st);__S.pon({cal:'alta'});__S.empieza(3,0);for(let i=0;i<300;i++)__S.paso(1/60)}")
def cap(anim,t,yaw,dist,alto,look,cara=0):
    J("""([n,t,yaw,d,h,lk,ca])=>{const S=__S,L=S.lib(),D=L.D,e=L.E?L.E[0]:D.e.o,c=e.c;D.pau=9;D.cara=()=>ca;L.P.c.raiz.visible=false;for(let i=0;i<14;i++){S.paso(1e-6);if(i===0){c.pon(n,{f:.001});for(let k=0;k<Math.max(2,t*60);k++)c.paso(1/60);}c.gesto&&c.gesto(ca);c.dir=yaw>0?1:-1;c.yaw=yaw;c.raiz.rotation.y=yaw;c.raiz.updateMatrixWorld(true);c.paso(1e-6);c.yaw=yaw;c.raiz.rotation.y=yaw;c.raiz.updateMatrixWorld(true);const k=L.cam,q=c.raiz.position;k.position.set(q.x,q.y+h,q.z+d);k.fov=26;k.lookAt(q.x,q.y+lk,q.z);k.updateProjectionMatrix();k.updateMatrixWorld();S.dibuja();}}""",[anim,t,yaw,dist,alto,look,cara]);return Image.open(io.BytesIO(g.screenshot())).convert('RGB')
H=-1.5708;T=[]
for y in(H,H*.6,0,H*1.6):T.append(cap('Sword_Idle',.4,y,4.7,1.1,.92))
for y in(H,H*.6,0,-H,-H*.6):T.append(cap('Sword_Idle',.4,y,1.9,1.5,1.4))
for a,t in(('Walk_Loop',.3),('Sword_Regular_A',.3),('Sword_Regular_C',.5),):T.append(cap(a,t,H*.9,4.4,1.1,.95))
W=Image.new('RGB',(1920,1440))
for i,im in enumerate(T):W.paste(im.resize((480,480),3),(i%4*480,i//4*480))
W.save(sys.argv[1]);W=Image.new('RGB',(1920,1440))
for i in range(12):W.paste(cap('Walk_Loop',.3,H*.93,1.3,1.6,1.58,i).resize((480,480),3),(i%4*480,i//4*480))
W.save(sys.argv[2]);b.close();p.stop()
