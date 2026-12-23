import io
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image
g.add_style_tag(content="#ban,#pis,.hud,#fps,#bp{display:none!important}");w=Image.new('RGB',(8*230,3*300));J=g.evaluate
J("window.tec=(c,d)=>dispatchEvent(new KeyboardEvent(d?'keydown':'keyup',{code:c}))")
for r,(a,b,n) in enumerate((('KeyD','KeyA',40),('KeyA','KeyD',40),('','KeyA',0))):
    J("([a,n])=>{const S=__S;S.pon({cal:0});S.empieza(0,0);const P=S.lib().P;P.x=40;P.quieta=1;P.inv=0;if(a)tec(a,1);for(let i=0;i<n+20;i++)S.paso(1/60)}",[a,n])
    if a:J("a=>tec(a,0)",a)
    J("b=>tec(b,1)",b)
    for i in range(8):
        J("()=>{const S=__S;S.paso(1/60);S.paso(1/60);const L=S.lib(),c=L.cam,p=c.position.clone(),P=L.P;S.dibuja()}");x=J("(()=>{const L=__S.lib(),v=L.P.c.raiz.position.clone();v.y=1;v.project(L.cam);return (v.x+1)*640})()")
        im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');w.paste(im.crop((int(x)-85,390,int(x)+85,612)).resize((230,300)),(i*230,r*300))
    J("b=>tec(b,0)",b)
w.save('/tmp/giro.jpg',quality=92);b.close() if hasattr(b,'close') else None;p.stop()
