# renders de revisión de Ada: ver_ada.sh [cabeza]
python3 ada3d.py || exit 1; for p in D R; do /tmp/bv/bin/python ver_ada.py x $p $1 >/tmp/ver.log 2>&1; python3 -c "
from PIL import Image
import sys
if '$1':
    W=Image.new('RGB',(1680,1120))
    for i in range(6):W.paste(Image.open(f'/tmp/vv{i}.png').convert('RGB'),(i%3*560,i//3*560))
else:
    W=Image.new('RGB',(1720,900))
    for i in range(4):W.paste(Image.open(f'/tmp/vv{i}.png').convert('RGB'),(i*430,0))
W.save('/tmp/m$p.png')"; [ -n "$1" ] && break; done
