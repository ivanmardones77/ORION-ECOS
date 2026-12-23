# Brasa en móvil simulado: palanca vertical y botones
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    er=[];cx=b.new_context(**p.devices['Pixel 7 landscape']);g=cx.new_page();g.on("pageerror",lambda e:er.append(str(e.stack)[:300]))
    g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'")
    g.evaluate("()=>{__S.empieza(4,0);for(let i=0;i<70;i++)__S.paso(1/60)}")
    y=lambda:g.evaluate("()=>{const L=__S.lib();return [+L.B.rx.toFixed(1),+L.P.y.toFixed(1),L.B.st]}")
    c=cx.new_cdp_session(g);T=lambda t,pt:c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':pt})
    for n,dx,dy in(('arriba',0,-50),('abajo',0,50),('atrás',-50,0)):
        a=y();T('touchStart',[{'x':120,'y':260}]);T('touchMove',[{'x':120+dx,'y':260+dy}]);g.evaluate("()=>{for(let i=0;i<20;i++)__S.paso(1/60)}");T('touchEnd',[]);print(n,a,'->',y())
    for a in('sable','rueda'):
        r=g.evaluate("a=>{const q=document.querySelector('[data-a='+a+']').getBoundingClientRect();return [q.x+q.width/2,q.y+q.height/2]}",a);T('touchStart',[{'x':r[0],'y':r[1]}]);g.evaluate("()=>{for(let i=0;i<2;i++)__S.paso(1/60)}");print(a,y(),g.evaluate("__S.lib().B.esq>0"));T('touchEnd',[]);g.evaluate("()=>{for(let i=0;i<40;i++)__S.paso(1/60)}")
    print('salto visible',g.evaluate("getComputedStyle(document.querySelector('#tac [data-a=salto]')).display"));g.evaluate("()=>{for(let i=0;i<100;i++){if(i%7==0)__S.press('sable');__S.paso(1/60)};for(let i=0;i<4;i++){__S.paso(1/60);__S.dibuja()}}");g.screenshot(path='/tmp/mov.png');
    for k in('KeyW','KeyS'):g.evaluate("k=>{__S.empieza(4,0);for(let i=0;i<110;i++){__S.K[k]=1;__S.paso(1/60)};for(let i=0;i<4;i++){__S.paso(1/60);__S.dibuja()};__S.K[k]=0}",k);g.screenshot(path='/tmp/m_'+k+'.png')
    print(er);b.close()
