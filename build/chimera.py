import sys,base64,subprocess,time,json
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8814'],stdout=-3,stderr=-3);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on("pageerror",lambda e:print(e));g.goto("http://127.0.0.1:8814/chimera.html");r=g.evaluate("r=>go(r)",float(sys.argv[1]));b.close()
s.kill();d=base64.b64decode(r['b']);open('../sala/a/gemela.bin','wb').write(d);json.dump(r['head'],open('../sala/a/gemela.json','w'));print(len(d),r['info'],len(r['head']))
