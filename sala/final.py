from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    def ab(**k):
        cx=b.new_context(**k);g=cx.new_page();g.er=[];g.on("pageerror",lambda e:g.er.append(str(e.stack)[:300]));g.on("console",lambda m:g.er.append(m.text[:300]) if m.type=='error' else None);return g
    # móvil táctil, a pasos
    g=ab(**p.devices['Pixel 7 landscape']);g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'");S=lambda n:g.evaluate("n=>{for(let i=0;i<n;i++)__S.paso(1/60)}",n)
    S(20);g.evaluate("__S.dibuja()");g.screenshot(path='/tmp/s_m1.png');g.tap('#ini button');S(150)
    g.evaluate("()=>{const c=document.querySelector('#c'),o=(t,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:5,pointerType:'touch',clientX:x,clientY:y,bubbles:true}));c.setPointerCapture=()=>{};o('pointerdown',150,280);o('pointermove',196,280)}");S(50);x=g.evaluate("__S.e.x")
    g.evaluate("()=>{const b=document.querySelector('[data-a=sable]');b.setPointerCapture=()=>{};b.dispatchEvent(new PointerEvent('pointerdown',{pointerId:6,pointerType:'touch',bubbles:true,cancelable:true}))}");S(9);print('movil x',x,g.evaluate("__S.e.st"));g.evaluate("__S.dibuja()");g.screenshot(path='/tmp/s_m2.png');print(g.er)
    # mando + pausa + muerte + reinicio
    g=ab(viewport={"width":1280,"height":720});g.add_init_script("window.__manual=1;window.__gp={axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0})),mapping:'standard'};navigator.getGamepads=()=>[__gp]")
    g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'")
    B=lambda i,v:g.evaluate("a=>{__gp.buttons[a[0]]={pressed:!!a[1],value:a[1]}}",[i,v])
    def pul(i):B(i,1);S(3);B(i,0);S(3)
    pul(0);print('A empieza',g.evaluate("__S.e.estado"));S(100);g.evaluate("__gp.axes[0]=.5");S(40);v=g.evaluate("__S.lib().P.vx");g.evaluate("__gp.axes[0]=0");print('analógico vx',round(v,2));pul(2);print('X',g.evaluate("__S.e.st"));S(60);pul(1);print('B',g.evaluate("__S.e.st"));S(60);pul(9);print('Start',g.evaluate("__S.e.estado"));g.evaluate("__S.dibuja()");g.screenshot(path='/tmp/s_p.png');g.evaluate("()=>{__S.paso(.016)}");pul(9);print('Start',g.evaluate("__S.e.estado"))
    g.evaluate("()=>{const P=__S.lib().P;P.hp=1;P.x=__S.lib().niv.arenas[0].a+5}");S(1500);g.wait_for_timeout(1900);print('muerte',g.evaluate("__S.e.estado"));S(10);g.evaluate("__S.dibuja()");g.screenshot(path='/tmp/s_d.png');pul(0);print("reinicia",g.evaluate("__S.e"),g.er)
    # bucle real, ratón y teclado
    g=ab(viewport={"width":640,"height":360});g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=90000);g.click('#ini button');g.keyboard.down('KeyD');g.wait_for_timeout(6000);g.keyboard.up('KeyD');g.mouse.move(500,150);g.mouse.down(button='right');g.wait_for_timeout(2500);g.mouse.up(button='right');print('real',g.evaluate("__S.e"),g.inner_text('#fps'),g.er);b.close()
