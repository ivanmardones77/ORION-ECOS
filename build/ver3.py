import sys,base64,subprocess,time,json,io
from playwright.sync_api import sync_playwright
from PIL import Image
s=subprocess.Popen(['python3','-m','http.server','8812'],stdout=-3,stderr=-3);time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);g=b.new_page();g.on("pageerror",lambda e:print(e));g.goto("http://127.0.0.1:8812/ver3.html")
    r=g.evaluate("a=>go(a[0],a[1])",[sys.argv[1],[0,.7,1.5708,3.1416]]);I=[Image.open(io.BytesIO(base64.b64decode(x.split(',')[1]))) for x in r['o']];w=Image.new('RGB',(2800,900))
    for i,x in enumerate(I):w.paste(x,(i*700,0))
    w.save(sys.argv[2]);print(r['s'],r['min']);json.dump(r['N'],open('/tmp/cajas.json','w'));b.close()
s.kill()
