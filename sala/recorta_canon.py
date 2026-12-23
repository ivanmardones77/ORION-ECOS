# cañón de ORION (PROTA_06), sin fondo, para el golpe especial
exec(open('recorta_mecha.py').read().split("N=['cabeza'")[0])
o=liso(A.crop((3*420+6,1000,3*420+416,1384)));
from PIL import ImageDraw
a=o.getchannel('A');d=ImageDraw.Draw(a)
for h in([(78,43),(114,42),(118,46),(112,65),(84,55)],[(128,56),(134,58),(140,48),(158,56),(150,70),(138,80),(122,78)]):d.polygon(h,fill=0)
o.putalpha(a);o.save('a/canon.webp',quality=90);print(o.size)
v=Image.new('RGB',o.size,(120,20,130));v.paste(o,(0,0),o);v.resize((o.width*2,o.height*2)).save('/tmp/cn.png')
