# Wireframes · Lina Cuadrado Casa Creativa (V2, según el brief)

Blanco y negro, sin diseño visual. Sirven para aprobar con la clienta la estructura: qué páginas tiene el sitio, qué secciones tiene cada página y qué información va en cada una.

## Contenido

| Carpeta | Qué es |
|---|---|
| `svg/00-portada.svg` | Portada: arquitectura de marca, mapa del sitio, leyenda, lista de páginas y pautas de diseño |
| `svg/anotado/` | Cada página con sus secciones numeradas y una nota al lado (qué es y qué información lleva) |
| `svg/completo/` | La misma página con las secciones pegadas, sin notas: así se vería al navegarla |
| `index.html` | Índice para ver las páginas en el navegador (también en celular) |
| `portada.html`, `anotado/`, `completo/` | Las mismas páginas en HTML |

Páginas: 01 Home · 02 La Casa · 03 Experiencias · 04 Experiencia individual (Maternidad) · 05 Flujo de reserva · 06 Atelier · 07 Página de curso/mentoría · 08 Maison · 09 Producto Maison · 10 Concierge · 11 Journal · 12 Mi universo.

## Cómo pasarlo a Figma

**Opción 1 — SVG (recomendada):** arrastra los archivos `.svg` al lienzo de Figma (o ábrelos, copia el contenido y pégalo con Ctrl/Cmd + V). Los textos llegan como texto editable en Inter y los bloques como rectángulos.

**Opción 2 — HTML con el plugin html.to.design:** abre el archivo HTML en Chrome y captúralo con la extensión de html.to.design, o súbelo con el plugin. Llega con auto layout.

## Regenerar

```
python3 tools/build_wireframes.py   # genera los HTML
node tools/html_to_svg.js           # convierte a SVG (requiere Playwright y la fuente Inter)
```

## Versión limpia 1920 (para montar en Figma)

`svg/limpio/` (y `limpio/` en HTML): cada página completa, sin notas ni numeración,
en un frame de **1920 px** de ancho. Todo el contenido (texto, botones, imágenes)
está dentro de un **área segura de 1140 px centrada** (390 px de margen a cada lado);
solo los fondos de sección (hero, footer, bandas) ocupan los 1920 px.
En Figma: arrastra el SVG, queda a 1920 px; agrega un layout grid de 12 columnas
centrado de 1140 px para verificar.

## Versión reducida V3 (4 páginas + pop-ups) — la vigente

`svg/v3/` (HTML en `v3/`), frames de 1920 con área segura de 1140:
1. Inicio · 2. La Casa + Concierge · 3. Experiencias · 4. Atelier & Maison · 5. Hoja de pop-ups
(detalle de experiencia, reserva en 3 pasos + confirmación, recomendador, vista de producto/curso, carrito).
Journal y Mi universo quedan para una fase posterior. Regenerar: `python3 tools/build_v3.py && node tools/html_to_svg.js`.
