import base64,subprocess,time
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8811'],stdout=-3,stderr=-3);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on("pageerror",lambda e:print(e));g.goto("http://127.0.0.1:8811/pack2.html")
    for f,n in((False,'/tmp/m.glb'),(True,'/tmp/f.glb')):
        r=g.evaluate("f=>go(f)",f);d=base64.b64decode(r['b']);open(n,'wb').write(d);print(n,len(d));print(r['h'][:900]);
        if not f:print({k:r['info'][k] for k in('Sword_Block','Walk_Loop','Sword_Attack','Idle_Shield_Break','Shield_OneShot')})
    b.close()
s.kill()
