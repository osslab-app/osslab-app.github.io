# Sprints de la app de alumno

La app de alumno está partida en **4 piezas**, una por sección. Cada sprint trabaja solo en su pieza y se prueba en su propio laboratorio. Al terminar el sprint, el PR se integra en `main` y la pieza vuelve a formar parte de la app completa automáticamente (no hay que «volver a unir» nada: el build junta las piezas en cada compilación).

| Sprint | Archivos que toca | Laboratorio (vista previa) | Tests del sprint (se crean en el sprint) |
|---|---|---|---|
| Hoy | `source/alumno/hoy.js` · `hoy.css` | https://osslab-app.github.io/lab/hoy/ | `tests/test_sprint_hoy.py` |
| Técnicas | `source/alumno/tecnicas.js` · `tecnicas.css` | https://osslab-app.github.io/lab/tecnicas/ | `tests/test_sprint_tecnicas.py` |
| Academia | `source/alumno/academia.js` · `academia.css` | https://osslab-app.github.io/lab/academia/ | `tests/test_sprint_academia.py` |
| Yo | `source/alumno/yo.js` · `yo.css` | https://osslab-app.github.io/lab/yo/ | `tests/test_sprint_yo.py` |

Índice de laboratorios: https://osslab-app.github.io/lab/

## Piezas comunes (no se tocan en un sprint de sección)
- `source/alumno/shell.js` · `shell.css`: navegación (barra inferior y lateral), filas de técnica, estados y el modo laboratorio.
- `source/index.src.html`: el resto de la app (academia, datos, onboarding). Las piezas se insertan en las marcas `/*@@ALUMNO_JS@@*/` y `<!--@@ALUMNO_CSS@@-->`.
- `build/build.py` · `build/build_base.py`: juntan las piezas y generan `index.html`, `demo/index.html` y `lab/*/index.html`.

## Cómo es un sprint
1. Rama `sprint/<seccion>` desde `main`.
2. Cambios solo en los archivos de esa sección (si hace falta tocar `shell`, va en un PR aparte).
3. `cd build && python3 build.py` y revisar en `lab/<seccion>/`.
4. Tests de la sección (hoy la base está en `tests/test_alumno_simple.py` y `tests/test_laboratorios.py`) + suite completa (`python3 -m pytest tests -q`).
5. PR → merge. La app completa (`/demo/?como=alumno`) ya incluye el cambio.

Mientras dure la fase de sprints, todo esto solo se ve en la demo y los laboratorios. La app real (`/`) no cambia hasta que se decida pasarlo.
