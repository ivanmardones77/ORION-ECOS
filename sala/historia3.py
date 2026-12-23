# captura cada fondo de las escenas y las doce viñetas: historia3.py [m]
import sys
from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
g=b.new_context(**(p.devices['Pixel 7 landscape'] if len(sys.argv)>1 else {"viewport":{"width":1280,"height":720}})).new_page();g.on("pageerror",lambda e:print('PE',str(e.stack)[:500]))
g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=120000);J=g.evaluate;S=lambda n:J("n=>{for(let i=0;i<n;i++)__S.paso(1/60)}",n);k=0
def pasa(q):
    global k
    while 1:
        g.wait_for_timeout(600);g.screenshot(path=f'/tmp/e{k:02}.png');k+=1
        if not J("document.querySelectorAll('#esc .men').length"):break
        g.click('#esc .g')
g.click('#pro');pasa('pro');g.click('#esc .g')
for i in(0,1):
    J("()=>{__S.empieza(6,2);const L=__S.lib();L.P.inv=1e6;for(let i=0;i<60;i++)__S.paso(1/60);__S.API.gana();for(let i=0;i<90;i++)__S.paso(1/60)}");g.click('#car .g')
    if i:
        while J("document.querySelectorAll('#esc .men').length"):g.click('#esc .g')
    else:pasa('')
    g.click(f'#esc .ops button:nth-child({i+1})');pasa('');g.click('#esc .g');g.click('#esc .g')
for f in(0,2):
    J("f=>__S.empieza(f,0)",f);S(5);J("()=>{const L=__S.lib(),r=L.recs[2];L.P.inv=99;L.P.x=r.x;L.P.y=r.y-1}");S(30);J("__S.dibuja()");g.wait_for_timeout(300);g.screenshot(path=f'/tmp/e{k:02}.png');k+=1
print(k);b.close();p.stop()
