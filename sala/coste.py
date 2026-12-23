# coste por nivel: llamadas, pasadas de pantalla completa y tiempo del trabajo de CPU que añade la imagen
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);g=b.new_page(viewport={"width":1280,"height":720});g.add_init_script("window.__manual=1");g.goto("http://127.0.0.1:8802/ecos.html");g.wait_for_function("window.__S&&__S.e.estado==='menu'")
    for c in(0,1,2):
        print(c,g.evaluate("""c=>{const S=__S;S.pon({cal:c});S.empieza(0,1);const L=S.lib();L.P.x=80;L.cam0.x=82;for(const [k,x]of[['guardia',84],['guardia',86],['eco',77],['escudo',88]])S.nace(k,x);for(let i=0;i<80;i++)S.paso(1/60);for(let i=0;i<3;i++){S.paso(1/60);S.dibuja()}const R=L.R,gl=R.getContext(),px=new Uint8Array(4),fin=()=>gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);fin();const i=S.info();let t=performance.now();for(let k=0;k<6;k++){S.paso(1/60);S.dibuja();fin()}const tot=(performance.now()-t)/6;let mu=0;if(c){const P=L.post,o=P.mueve.bind(P);const r=R.render;t=performance.now();R.render=()=>{};for(let k=0;k<50;k++){P.n++;o(L.sc,L.cam)}R.render=r;mu=(performance.now()-t)/50}return{llamadas:i.c,triangulos:i.t,texturas:i.tx,programas:i.pr,ms_sin_grafica:Math.round(tot),cpu_velocidad_ms:+mu.toFixed(2)}}""",c))
    b.close()
