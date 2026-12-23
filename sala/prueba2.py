import sys
exec(open('prueba.py').read().split("    S(30);F('menu')")[0].replace("with sync_playwright() as p:","p=sync_playwright().start()\nif 1:"))
S(30);F('menu');g.evaluate("__S.empieza()");S(70)
g.evaluate("__S.K.KeyD=1");S(45);F('corre');S(20);g.evaluate("__S.K.KeyD=0");S(40);F('larvas')
g.evaluate("__S.lib().P.inv=99");g.evaluate("__S.press('sable')")
S(9);F('tajo1');S(4);F('tajo2');S(10);g.evaluate("__S.press('sable')");S(14);g.evaluate("__S.press('sable')");S(16);F('tajo3');S(6);F('tajo4');S(40)
g.evaluate("__S.I.tk=1");S(26);F('tiro');S(30);g.evaluate("__S.I.tk=0");print(g.evaluate("__S.e"));b.close();p.stop()
