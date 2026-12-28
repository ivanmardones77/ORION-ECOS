# ORION: Ecos

Juego de acción en Three.js, pensado como DLC de ORION. Siete fases y una arena sin fin.

**Jugar:** https://ivanmardones77.github.io/ORION-ECOS/

Con `#historia` sigue por la primera fase sin superar y con `#fase-0` … `#fase-7` abre esa fase (así entra la portada de ORION).

## Construir

```bash
npm install
npm run build
```

Genera `index.html`, el juego entero en un solo archivo. Es la página publicada: se sube con cada cambio. También deja una copia en `sala/ecos.html` para las pruebas, que no se sube.

## Qué hay

| Archivo | Contenido |
|---|---|
| `sala/juego.js` | Control, combate, enemigos, interfaz y bucle |
| `sala/niveles.js` | Las fases como datos: huecos, plataformas, trampas, salas |
| `sala/sala.js` | Escenarios de las fases a pie |
| `sala/momentos.js` | Carguero, montacargas, apagón, gravedad invertida y El horizonte |
| `sala/duelo.js` | Duelo a sable con Ada |
| `sala/brasa.js`, `ciudad.js`, `naves.js` | Neo Alba, el vuelo |
| `sala/azotea.js` | Azoteas, vista desde arriba |
| `sala/cuerpo.js`, `mecha.js`, `jefes.js` | Personajes y animación |
| `sala/mecha3d.js` | El mecha de Orion en 3D, en el duelo |
| `sala/imagen.js`, `fx.js` | Imagen y efectos |
| `sala/a/` | Arte, modelos y sonido que usa el juego |
| `sala/*.py` | Pruebas con jugador automático y recorte de láminas |
| `build/` | Conversión de los modelos 3D |
| `blender/` | Orion y Ada en 3D: sus archivos .blend, cómo se generan (`todo.sh`, `todo_ada.sh`) y `trae.py`, que lleva un .blend retocado al juego |

## Probar

Con Python, Playwright y Chromium:

```bash
cd sala && python3 -m http.server 8802
python3 corre.py 0,1,2,6 .6     # fases a pie; .6 es la habilidad
python3 sinfin.py .6            # arena sin fin
```

Los guiones `recorta_*.py`, `pinta_*.py` y los de `build/` parten de las láminas y modelos originales, que no están aquí por su tamaño. Hay que ajustar sus rutas. No hacen falta para construir el juego.

## Créditos

- Armadura de las gemelas y de los soldados del Coro: a partir de [Modural Robot Mecha Chimera Dyan](https://sketchfab.com/3d-models/modural-robot-mecha-chimera-dyan-high-poly-mesh-becc5efade0048f2bcd6f9daf934ccd7), de ChamberSu1996, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), modificada.
- Cuerpos y animaciones: Universal Animation Library 1 y 2, de Quaternius, CC0.
- Andares del mecha de Orion: hechos con gait-motion, licencia MIT (`licencias/gait-motion-LICENSE.txt`).
- Efectos de sonido nuevos: hechos en Estudio con [MOSS-SoundEffect v2.0](https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0), licencia Apache 2.0.
- [Three.js](https://threejs.org/), licencia MIT.
