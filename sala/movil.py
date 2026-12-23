from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    er=[];cx=b.new_context(**p.devices['Pixel 7 landscape']);g=cx.new_page();g.on("pageerror",lambda e:er.append(str(e.stack)[:300]))
    g.add_init_script("window.__manual=1;window.__gp={axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0}))};navigator.getGamepads=()=>[__gp]");g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'")
    S=lambda n:g.evaluate("n=>{for(let i=0;i<n;i++)__S.paso(1/60)}",n);S(20);g.evaluate("__S.dibuja()");g.screenshot(path='/tmp/s_m1.png')
    g.evaluate("__S.empieza(3,0)");g.evaluate("__S.lib().P.x=18");S(200);D=lambda a,t:g.evaluate("a=>{const b=document.querySelector('[data-a='+a[0]+']');b.setPointerCapture=()=>{};b.dispatchEvent(new PointerEvent(a[1],{pointerId:6,pointerType:'touch',bubbles:true,cancelable:true}))}",[a,t]);st=lambda:g.evaluate("__S.lib().D?.p.st+' '+__S.lib().D?.p.k")
    def lim():g.evaluate("()=>{const D=__S.lib().D;D.pau=0;D.e.esp=9;D.e.sec=null;D.e.o.x=35;D.e.st='libre'}");S(90)
    for a in('rueda','sable','salto','tiro'):
        lim();D(a,'pointerdown');S(6);print('táctil',a,st());
        if a=='rueda':g.evaluate("__S.dibuja()");g.screenshot(path='/tmp/s_m2.png');g.evaluate('()=>{const D=__S.lib().D;D.e.o.x=D.p.o.x+2;D.e.esp=0;D.e.sec=["h1"]}');S(70);g.evaluate('__S.dibuja()');g.screenshot(path='/tmp/s_m4.png')
        D(a,'pointerup')
    for i,n in((1,'B'),(2,'X'),(0,'A'),(3,'Y')):
        lim();g.evaluate("i=>{__gp.buttons[i]={pressed:true,value:1}}",i);S(6);print('mando',n,st());g.evaluate("i=>{__gp.buttons[i]={pressed:false,value:0}}",i)
    print(g.evaluate("[...document.querySelectorAll('#tac button')].map(b=>b.textContent).join()"));g.evaluate("document.querySelector('#pau .men').click()");print(g.evaluate("[...document.querySelectorAll('#tac button')].map(b=>b.textContent).join()+__S.e.estado+document.body.className"),er);b.close()
