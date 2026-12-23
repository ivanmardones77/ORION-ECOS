set -e
cd ../blender; python3 monta3d.py; cp orion3d.npz orion3d_base.npz
/tmp/bv/bin/python hornea.py >/tmp/h.log 2>&1
/tmp/bv/bin/python -c "
import bpy;bpy.ops.wm.open_mainfile(filepath='../blender/orion.blend');exec(open('retoque.py').read());bpy.ops.wm.save_as_mainfile(filepath='../blender/orion_v2.blend',compress=True)" 2>&1 | grep guantes
/tmp/bv/bin/python trae.py orion_v2.blend 2>&1 | tail -1; python3 saca3d.py; cd ../sala; bash haz.sh
pgrep -f "http.server 8802" >/dev/null || (nohup python3 -m http.server 8802 >/dev/null 2>&1 &); sleep 1
timeout 280 python3 orion3d.py /tmp/despues.png
python3 -c "
from PIL import Image
a=Image.open('/tmp/despues.png');W=Image.new('RGB',(2000,1000))
B=[(70,120,420,400),(550,120,900,400),(1040,120,1390,400),(1520,120,1870,400),(130,1300,480,1580),(570,1300,920,1580),(1090,1260,1440,1540),(1510,1270,1860,1550)]
for i,b in enumerate(B):W.paste(a.crop(b).resize((500,400),3),(i%4*500,i//4*500))
W.save('/tmp/z.png')"
