import sys,time
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page(viewport={"width":1280,"height":720});g.on("pageerror",lambda e:print('PE',str(e.stack)[:500]));g.on("console",lambda m:print('C',m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text else None)
    g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/ecos.html");t=time.time()
    g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=120000);print('carga',round(time.time()-t,1))
    S=lambda n,dt=1/60:g.evaluate("a=>{for(let i=0;i<a[0];i++)__S.paso(a[1])}",[n,dt])
    def F(n):g.evaluate("__S.dibuja()");g.screenshot(path=f'/tmp/s_{n}.png',timeout=90000)
    S(30);F('menu');g.evaluate("__S.empieza()");S(60);F('ini');print(g.evaluate("__S.e"))
    g.evaluate("__S.K.KeyD=1");S(40);F('corre');S(60);g.evaluate("__S.K.KeyD=0");S(50);print(g.evaluate("__S.e"));F('ola1')
    b.close()
