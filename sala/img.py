# compara imagen: img.py <página> <prefijo> [cal]
import sys,time
from playwright.sync_api import sync_playwright
pag,pre=sys.argv[1],sys.argv[2];cal=sys.argv[3] if len(sys.argv)>3 else None
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page(viewport={"width":1280,"height":720});er=[]
    g.on("pageerror",lambda e:er.append(str(e)[:400]));g.on("console",lambda m:er.append(m.text[:900]) if m.type in('error','warning') else None);g.add_init_script("window.__manual=1;Math.random=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(7)")
    t=time.time();g.goto(pag);g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=120000);print('carga',round(time.time()-t,1))
    if cal:g.evaluate("c=>__S.pon({cal:c})",int(cal))
    g.add_style_tag(content="#ban,#pis,#num,#fps{display:none!important}")
    for i,(f,x,e) in enumerate(((0,33,'guardia'),(1,10,'escudo'),(2,40,'eco'),(6,44,'tirador'))):
        g.evaluate("""a=>{const S=__S;S.empieza(a[0],0);const L=S.lib();L.P.x=a[1];L.cam0.x=a[1]+2;L.P.quieta=1;for(let i=0;i<20;i++)S.paso(1/60);const e=S.nace(a[2],a[1]+3.5);for(let i=0;i<60;i++)S.paso(1/60);L.P.inv=9;e.cd=99;S.press('sable');for(let i=0;i<9;i++)S.paso(1/60);for(let i=0;i<10;i++){S.paso(1/400);S.dibuja()}}""",[f,x,e]);g.screenshot(path=f'/tmp/{pre}{i}.png')
    g.evaluate("()=>{__S.empieza(3,0);for(let i=0;i<270;i++)__S.paso(1/60);for(let i=0;i<10;i++){__S.paso(1/400);__S.dibuja()}}");g.screenshot(path=f'/tmp/{pre}4.png')
    print(list(dict.fromkeys(er))[:6]);b.close()
