# Petalo

**Pétalo** (petal, in Spanish).


Un tema de Obsidian para **leer y trabajar a gusto**, pensado para quien no viene de la informática.
Papel cálido, letra de libro y carpetas con color.

*A warm, book-like Obsidian theme with colour-coded folders, made for people who are not technical. Light and dark.*

![Pétalo](capturas/portada-petalo.png)

| Claro | Oscuro |
|---|---|
| ![Pétalo en claro](capturas/petalo-claro.png) | ![Pétalo en oscuro](capturas/petalo-oscuro.png) |

## Qué tiene

- **Lectura de libro.** Source Serif 4 a 19 px, líneas de unos 65 caracteres y mucho aire. Las fuentes van dentro del tema: se ve igual en Mac, Windows, Linux y móvil, sin instalar nada.
- **Títulos cuidados.** El de sección lleva una rayita de color encima; el subtítulo cambia a letra limpia para que no compita.
- **El nombre del archivo, como etiqueta.** Deja de ser un segundo título gigante encima del de verdad.
- **Carpetas con color.** Cada carpeta lleva un punto de color, y lo hereda todo lo que tiene dentro: la línea que une sus archivos y el fondo del documento abierto. Encontrar algo es cuestión de mirar el color.
- **Los mismos colores que tu grafo** (opcional, ver abajo).
- **Toda la interfaz, no solo la nota.** Menús, buscador rápido, ajustes, pestañas y tablas con letra legible, esquinas suaves y nada diminuto.
- **Tu color.** El rosa malva es el de fábrica. Si eliges otro en *Ajustes → Apariencia → Color acentuado*, títulos, enlaces y botones cambian con él.
- **Claro y oscuro.**

## Installation

**From Obsidian (recommended):** *Settings → Appearance → Themes → Manage*, search for **Petalo**, then *Install and use*.

**By hand:** download `theme.css` and `manifest.json` from the latest release, put them in `.obsidian/themes/Petalo/` inside your vault, and choose **Petalo** in *Settings → Appearance → Themes*.

No Style Settings plugin is needed. To customise it, see *Cambiar cosas / Customise* below.

## Instalar

Desde Obsidian: *Ajustes → Apariencia → Temas → Administrar*, busca **Petalo** e instálalo. O a mano:


1. Descarga `theme.css` y `manifest.json`.
2. En tu bóveda, crea la carpeta `.obsidian/themes/Petalo/` y pon dentro los dos archivos.
3. En Obsidian: *Ajustes → Apariencia → Temas* y elige **Petalo**.

Recomendado: *Ajustes → Editor → Vista predeterminada → Vista de lectura*.

## Colores de carpeta

Sin hacer nada, cada carpeta de primer nivel recibe uno de diez colores según cómo empieza su nombre
(`00_`, `01_`, `02_`… dan diez colores distintos; las letras se reparten por el alfabeto).

### Usar los colores de tu vista de grafo

Si has puesto grupos de color en el grafo (`path:carpeta`, `file:nota`), puedes llevar esos mismos colores a la barra lateral:

```bash
python3 herramientas/colores-del-grafo.py /ruta/a/tu/boveda
```

Después, en Obsidian: *Ajustes → Apariencia → Fragmentos de CSS* → activar **petalo-grafo**.
Vuelve a ejecutarlo cuando cambies los colores del grafo.

### Elegirlos a mano

En un fragmento de CSS propio:

```css
.nav-folder:has(> .nav-folder-title[data-path^="Recetas"]) { --petalo-c: #E07B2E; }
```

## Cambiar cosas / Customise

En un fragmento de CSS:

```css
body {
  --petalo-escala: 1.1875;   /* tamaño del texto de las notas: 1 = el de Obsidian */
  --file-line-width: 680px;  /* ancho de la columna de lectura */
}
```

## Construirlo

El tema se escribe en `src/petalo.css`. `python3 construir.py` incrusta las fuentes y genera `theme.css`;
con rutas de bóvedas detrás, además lo instala en ellas.

## Licencia

Código: MIT. Fuentes incluidas: [Source Serif 4](https://github.com/adobe-fonts/source-serif) (Adobe) y
[DM Sans](https://github.com/googlefonts/dm-fonts), las dos bajo SIL Open Font License 1.1 (carpeta `fonts/`).
