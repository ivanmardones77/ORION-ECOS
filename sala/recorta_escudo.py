# escudo de la lámina PROTA_06, para el guardia con escudo
exec(open('recorta_mecha.py').read().split("N=['cabeza'")[0])
o=liso(A.crop((1*420+6,1450,1*420+416,1840)));o.save('a/escudo.webp',quality=88);print(o.size)
v=Image.new('RGB',o.size,(120,20,130));v.paste(o,(0,0),o);v.save('/tmp/es.png')
