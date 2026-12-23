# cuánto tarda en cambiar de lado: giro.py <página>
import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page(viewport={"width":1280,"height":720});g.add_init_script("window.__manual=1");g.goto(sys.argv[1]);g.wait_for_function("window.__S&&__S.e.estado==='menu'")
    g.evaluate("window.tec=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c}))")
    for n,pre,sol in(('corriendo, soltando antes','',0),('corriendo, 8 fotogramas con las dos teclas','',8),('tras disparar','tiro',0),('tras un tajo','sable',0)):
        print(n,g.evaluate("""([pre,sol])=>{const S=__S;S.empieza(0,0);const P=S.lib().P;P.x=36;P.quieta=1;P.inv=99;for(const l of S.lib().latas)l.k=1;tec('KeyD',1);for(let i=0;i<40;i++)S.paso(1/60);if(pre==='tiro'){tec('KeyK',1);for(let i=0;i<12;i++)S.paso(1/60);tec('KeyK',0)}if(pre==='sable'){S.press('sable');for(let i=0;i<13;i++)S.paso(1/60)}
        if(!sol)tec('KeyD',0);tec('KeyA',1);let mira=-1,va=-1,lento=0,atras=0,quieto=0;for(let i=1;i<60;i++){if(i===sol)tec('KeyD',0);S.paso(1/60);const c=P.c.cur.L;if(mira<0&&P.dir<0)mira=i;if(va<0&&P.vx<-4)va=i;if(va<0||i<12){if(Math.abs(c.timeScale)<.45)lento++;if(c.timeScale<0)atras++;if(c.n==='Sword_Idle')quieto++;}}tec('KeyA',0);return{mira:mira,'va a 4 m/s':va,'piernas congeladas':lento,'corre hacia atrás':atras,'pose quieta':quieto}}""",[pre,sol]))
    b.close()
