# rehace a Ada entera: lámina → modelo → oclusión → guantes → archivos del juego
set -e
cd ../blender; python3 ada_lamina.py 2>/dev/null; python3 ada3d.py; cp ada3d.npz ada3d_base.npz
/tmp/bv/bin/python hornea.py ada >/tmp/h.log 2>&1
/tmp/bv/bin/python -c "
import bpy;bpy.ops.wm.open_mainfile(filepath='../blender/ada.blend');exec(open('retoque.py').read());bpy.ops.wm.save_as_mainfile(filepath='../blender/ada_v2.blend',compress=True)" 2>&1 | grep -E "guantes|Error"
/tmp/bv/bin/python trae.py ada_v2.blend 2>&1 | tail -1; python3 saca3d.py ada
