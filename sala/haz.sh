#!/bin/bash
# construye el juego en un solo archivo: sala/ecos.html (para las pruebas) e index.html (la página)
set -e; cd "$(dirname "$0")"
NODE_PATH=../node_modules ../node_modules/.bin/esbuild juego.js --bundle --minify --format=iife --loader:.glb=binary --loader:.mp3=binary --loader:.webp=binary --loader:.bin=binary --outfile=/tmp/sala.js --log-level=error
python3 - <<'P'
s=open('pag.html').read();j=open('/tmp/sala.js').read().replace('</script','<\\/script');t=s.replace('/*JS*/',j);open('ecos.html','w').write(t);open('../index.html','w').write(t);print(len(t))
P
