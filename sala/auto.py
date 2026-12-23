# calidad automática: con un tope ajeno a la gráfica (aquí, de 5 imágenes por segundo para que quepa sin tarjeta) debe devolver la calidad; si la gráfica no llega, debe quedarse abajo
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    for n,w,h,rAF in(('tope ajeno',64,36,"window.requestAnimationFrame=f=>setTimeout(()=>f(performance.now()),200-performance.now()%200)"),('gráfica lenta',960,540,"")):
        g=b.new_page(viewport={'width':w,'height':h});g.add_init_script(rAF);g.goto('http://127.0.0.1:8802/ecos.html');g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=120000)
        g.evaluate("()=>{__S.empieza(0,0);window.__v=[];setInterval(()=>{__S.lib().P.inv=9;__v.push(__S.lib().cal+'/'+__S.e.q.toFixed(2))},1000)}");g.wait_for_timeout(32000);print(n,g.evaluate("__v.join(' ')"));g.close()
    b.close()
