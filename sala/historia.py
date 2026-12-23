# historia: escenas, radio, cartel final, recuerdos y variantes por la partida de ORION
import sys,json
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
J=lambda c,*a:g.evaluate(c,*a);mov=len(sys.argv)>1;V=lambda n:g.screenshot(path=f'/tmp/h_{n}.png',timeout=90000)
if mov:
    g.close();cx=b.new_context(**p.devices['Pixel 7 landscape']);g=cx.new_page();g.on("pageerror",lambda e:print('PE',str(e.stack)[:500]));g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'",timeout=120000)
def F(n):J("__S.dibuja()");V(n)
S(5);F('menu')
g.click('#fas [data-n="0"]');assert J("__S.e.estado")=='escena';V('pro1')
T=[]
while J("document.querySelectorAll('#esc button').length")==2:T.append(J("document.querySelector('#esc .ra').innerText"));g.keyboard.press('Enter')
T.append(J("document.querySelector('#esc .ra').innerText"));V('pro5');print(T);g.keyboard.press('Enter');assert J("__S.e.estado")=='juego'
S(190);F('radio');print(J("document.querySelector('#rad').innerText"),J("document.querySelector('#rad').className"))
J("()=>{const L=__S.lib(),r=L.recs[0];L.P.inv=99;L.P.x=r.x;L.P.y=r.y-1}");S(60);F('recuerdo');print(J("document.querySelector('#rad').innerText"))
# cartel de cada fase (sin jugarla): se mata al jefe
J("()=>{__S.empieza(0,3);__S.lib().P.inv=1e6;__S.lib().P.x=__S.lib().niv.arenas[3].a+6}");S(330);F('jefe');J("()=>{for(const e of __S.lib().E)if(e.d.jefe)__S.API.dana(e,9e4,1,{})}")
for i in range(20):
    S(60)
    if J("__S.e.estado")=='fin':break
F('cartel');print(J("document.querySelector('#car').innerText"));g.click('#car .g');print(J("__S.lib().niv.id+' '+__S.e.estado"))
# final
J("()=>{__S.empieza(6,2);__S.lib().P.inv=1e6;__S.lib().P.x=__S.lib().niv.arenas[2].a+6}");S(330);J("()=>{const e=__S.lib().E.find(e=>e.d.jefe);__S.API.dana(e,900,1,{})}");S(400);F('eco');print(J("document.querySelector('#rad').innerText"));J("()=>{for(const e of __S.lib().E)__S.API.dana(e,9e4,1,{})}")
for i in range(20):
    S(60)
    if J("__S.e.estado")=='fin':break
F('cartel7');g.click('#car .g');T=[]
while J("document.querySelectorAll('#esc .men').length"):T.append(J("document.querySelector('#esc .ra').innerText"));g.keyboard.press('Enter')
V('decide');print(T);g.keyboard.press('ArrowRight');print(J("document.activeElement.innerText"));g.keyboard.press('Space');T=[]
while J("document.querySelectorAll('#esc .men').length"):T.append(J("document.querySelector('#esc .ra').innerText"));g.keyboard.press('Enter')
V('finb');print(T);g.keyboard.press('Enter');V('cred');g.keyboard.press('Enter');print(J("__S.e.estado"),J("localStorage.orion_ecos_fin"))
# partida de ORION: todo al revés
J("""()=>localStorage.setItem('cosmicSquadronV72SaveV1',JSON.stringify({rpg:{historia:{mara:'acusar'},mission07:{fate:'finish'},mission04:{lastChoice:'sabotage'},mission06:{lastChoice:'command'}}}))""")
g.click('#pro');g.click('#esc .men');print(J("document.querySelector('#esc .ra').innerText"));g.click('#esc .g');print(J("__S.e.estado"))
J("__S.empieza(2,0)");S(200);print(J("document.querySelector('#rad').innerText"));J("__S.empieza(4,0)");J("__S.API.radio('mo')");S(700);print(J("document.querySelector('#rad').innerText"))
b.close();p.stop()
