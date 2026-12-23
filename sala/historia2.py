# mando en la escena, final «Recordar» con los doce recuerdos y radio en vuelo y azoteas
from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
g=b.new_page(viewport={"width":1280,"height":720});g.on("pageerror",lambda e:print('PE',str(e.stack)[:500]))
g.add_init_script("window.__manual=1;localStorage.setItem('orion_ecos_r',JSON.stringify({muelle:{f:[0,1,2]},forja:{f:[0,1,2]},sueno:{f:[0,1,2]},cuna:{f:[0,1,2]}}));window.__gp={axes:[0,0,0,0],buttons:Array.from({length:17},()=>({pressed:false,value:0})),mapping:'standard'};navigator.getGamepads=()=>[__gp]")
g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=120000);J=g.evaluate;S=lambda n:J("n=>{for(let i=0;i<n;i++)__S.paso(1/60)}",n)
def pul(i):
    for v in(1,0):J("a=>{__gp.buttons[a[0]]={pressed:!!a[1],value:a[1]}}",[i,v]);S(3)
S(3);R=lambda:J("document.querySelector('#esc .ra')?.innerText.replace(/\\n+/,': ')")
pul(0);n=0
while J("__S.e.estado")=='escena' and n<9:print(' ',R());pul(0);n+=1
print('mando',n,J("__S.e.estado"))
J("()=>{__S.empieza(6,2);const L=__S.lib();L.P.inv=1e6;for(let i=0;i<60;i++)__S.paso(1/60);__S.API.gana();for(let i=0;i<90;i++)__S.paso(1/60)}");print(J("__S.e.estado"));pul(0);T=[]
while J("document.querySelectorAll('#esc .men').length"):T.append(R());pul(0)
print(T[-1],'|',R());pul(0)
while J("document.querySelectorAll('#esc .men').length"):print(' ',R());pul(0)
print(' ',R());pul(0);pul(0);print(J("__S.e.estado"),J("localStorage.orion_ecos_fin"))
for f,n in((4,'vuelo'),(5,'azotea')):
    J("f=>__S.empieza(f,0)",f);J("()=>{__S.lib().P.inv=1e6}");vis=set()
    for i in range(150):
        S(20);J("()=>{const L=__S.lib();L.P.inv=1e6;L.P.hp=100;const B=L.B;if(B&&B.dist!==undefined&&!B.fr)B.dist+=12}")
        if J("document.querySelector('#rad').classList.contains('on')"):
            t=J("document.querySelector('#rad').innerText")
            if t not in vis:vis.add(t);J("__S.dibuja()");g.screenshot(path=f'/tmp/r_{n}{len(vis)}.png')
    print(n,vis)
J("__S.empieza(1,0)");S(60);J("__S.ofrece()");J("__S.dibuja()");g.screenshot(path='/tmp/r_mej.png')
b.close();p.stop()
