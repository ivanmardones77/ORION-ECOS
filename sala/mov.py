# corriendo, con tajo y sin él, a tamaño real; y mapas intermedios
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page(viewport={"width":1280,"height":720});er=[];g.on("pageerror",lambda e:er.append(str(e)[:300]));g.on("console",lambda m:er.append(m.text[:300]) if m.type=='error' else None)
    g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'");g.add_style_tag(content="#ban,#pis,#num,#fps{display:none!important}");g.evaluate("__S.pon({cal:2})")
    J=g.evaluate
    J("()=>{__S.empieza(0,0);const P=__S.lib().P;P.x=26;P.quieta=1;__S.lib().cam0.x=28;__S.K.KeyD=1;for(let i=0;i<40;i++){__S.paso(1/60);if(i>25)__S.dibuja()}}");g.screenshot(path='/tmp/m0.png')
    J("()=>{__S.K.KeyD=0;for(let i=0;i<30;i++)__S.paso(1/60);__S.press('sable');for(let i=0;i<8;i++){__S.paso(1/60);__S.dibuja()}}");g.screenshot(path='/tmp/m1.png')
    J("()=>{for(let i=0;i<40;i++)__S.paso(1/60);for(let i=0;i<16;i++){__S.paso(1/2000);__S.dibuja()}}");g.screenshot(path='/tmp/m2.png')
    J("()=>{__S.empieza(3,0);for(let i=0;i<290;i++)__S.paso(1/60);const D=__S.lib().D;D.pau=0;D.e.esp=9;for(let i=0;i<16;i++){__S.paso(1/2000);__S.dibuja()}}");g.screenshot(path='/tmp/m3.png');print(er);b.close()
