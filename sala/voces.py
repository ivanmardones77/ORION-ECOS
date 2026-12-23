# junta los retratos de ORION en una lámina de 5x2 celdas de 176 px: a/voces.webp
from PIL import Image
V='/home/claude/v2plx/assets/'
L=['v91_assets/nilo','v70_assets/pilot','v91_assets/mara','v91_assets/ilya','v91_assets/sora','v91_assets/kant','v151/cut-kael','m08/vela','m08/vera']
W=Image.new('RGBA',(880,352))
for i,f in enumerate(L):
    im=Image.open(V+f+'.webp').convert('RGBA');w,h=im.size
    if 'kael' in f:im=im.crop((520,0,1206,686))
    elif w!=h:im=im.crop((0,0,min(w,h),min(w,h)))
    W.paste(im.resize((176,176),3),(i%5*176,i//5*176))
W.save('a/voces.webp',quality=82,method=6)
