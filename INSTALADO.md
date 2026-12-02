# Tema Pétalo (ya instalado en esta bóveda)

Esta carpeta es el tema de Obsidian de este proyecto. Viene con el repositorio: al descargarlo (`git pull`) ya está puesto.

## Si Obsidian no lo muestra

1. Cierra Obsidian del todo y vuelve a abrirlo.
2. Si sigue con el aspecto de antes: *Ajustes → Apariencia → Temas* → elegir **Petalo**.
3. Para los colores de las carpetas: *Ajustes → Apariencia → Fragmentos de CSS* → activar **petalo-grafo**.

## Para Claude: instalarlo o repararlo

Con Obsidian cerrado, deja `.obsidian/appearance.json` con estas dos claves (sin borrar las demás):

```json
"cssTheme": "Petalo",
"enabledCssSnippets": ["petalo-grafo"]
```

Los archivos que tienen que existir:

- `.obsidian/themes/Petalo/theme.css` y `manifest.json` (el tema; las fuentes van dentro, no hay que instalar nada)
- `.obsidian/snippets/petalo-grafo.css` (los colores de las carpetas, iguales que los del grafo)

Si cambian los colores del grafo, se regenera el fragmento desde la raíz de la bóveda:

```
python .obsidian/themes/Petalo/colores-del-grafo.py .
```

No edites `theme.css` a mano: los ajustes propios van en otro fragmento de CSS.
