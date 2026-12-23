# tira de fotogramas del disparo: quieto, corriendo, atrás, salto, arriba; a los dos lados
import sys
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
from PIL import Image,ImageDraw
import io
g.evaluate("__S.empieza()");g.evaluate("()=>{const L=__S.lib();L.P.x=8;}")
g.add_style_tag(content="#num,#ban,.hud,#bp,#fps{display:none!important}")
def limpia():g.evaluate("()=>{for(const e of __S.lib().E)e.st='muerto',e.t=9;__S.pon({ola:0});__S.lib().P.prep=0;__S.lib().P.quieta=1}")
def foto():
    g.evaluate("()=>{const L=__S.lib();L.cam0.x=L.P.x;L.cam0.y=L.P.y+1.1;L.cam0.z=6;L.cam0.tr=0;__S.paso(1e-6);L.cam0.x=L.P.x;__S.dibuja()}")
    im=Image.open(io.BytesIO(g.screenshot())).convert('RGB');return im.crop((330,0,950,720)).resize((230,267))
def fila(n,ini,cada=3,k=8):
    limpia();S(40);g.evaluate("()=>{const S=__S,I=S.I;I.tk=0;I.raton=0;for(const k in S.K)S.K[k]=0;S.lib().P.x=8;S.lib().P.dir=1}");S(20)
    r=[]
    for f,js in ini:
        if f:S(f)
        g.evaluate(js)
    for i in range(k):r.append(foto());S(3)
    w=Image.new('RGB',(230*k,267))
    for i,im in enumerate(r):w.paste(im,(i*230,0))
    ImageDraw.Draw(w).text((6,4),n,fill='yellow',font_size=20);return w
M=lambda x,y:f"()=>{{__S.I.mx={x};__S.I.my={y};__S.I.raton=9e9}}"
R=[fila('quieto',[(0,"__S.I.tk=1")]),fila('corre y dispara',[(0,"__S.K.KeyD=1"),(40,"__S.I.tk=1")]),fila('atras: corre izq, apunta der',[(0,M(.95,.6)),(0,"__S.K.KeyA=1"),(30,"__S.I.tk=1")]),fila('salto',[(0,"__S.press('salto')"),(8,"__S.I.tk=1")]),fila('arriba',[(0,M(.7,.05)),(0,"__S.I.tk=1")]),fila('izquierda corriendo',[(0,M(.05,.6)),(0,"__S.K.KeyA=1"),(40,"__S.I.tk=1")]),fila('suelta y corre',[(0,"__S.K.KeyD=1"),(0,"__S.I.tk=1"),(30,"__S.I.tk=0")],5)]
w=Image.new('RGB',(R[0].width,267*len(R)))
for i,r in enumerate(R):w.paste(r,(0,i*267))
w.save('/tmp/tira.jpg',quality=88);b.close();p.stop()
