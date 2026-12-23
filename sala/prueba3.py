import sys
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
g.evaluate("__S.empieza()");g.evaluate("__S.lib().P.inv=9e9;__S.lib().P.fl=0")
J=lambda c:g.evaluate(c)
def limpia(o):J("()=>{for(const e of __S.lib().E)e.hp=0,e.st='muerto',e.t=9}");S(4);J("o=>__S.pon({ola:o})",o) if 0 else g.evaluate("o=>__S.pon({ola:o})",o)
S(10);J("__S.K.KeyD=1");S(75);J("__S.K.KeyD=0");S(20);F('a1')
limpia(1);S(150);F('a2');J("__S.press('sable')");S(10);J("__S.press('sable')");S(16);F('a3');S(20)
limpia(2);S(150);S(60);F('a4');J("__S.press('sable')");S(12);J("__S.press('sable')");S(14);F('a5')
limpia(4);S(170);F('a6');S(110);F('a7');S(60);J("__S.press('salto')");S(12);J("__S.I.tk=1");S(14);F('a8');print(J("__S.e"));b.close();p.stop()
