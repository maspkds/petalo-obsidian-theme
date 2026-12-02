#!/usr/bin/env python3
"""Pone en la barra lateral los mismos colores que tienes en la vista de grafo.

Lee los grupos de color del grafo de una bóveda (.obsidian/graph.json) y
escribe un fragmento de CSS (.obsidian/snippets/petalo-grafo.css) para el tema
Pétalo. Vuelve a ejecutarlo cuando cambies los colores del grafo.

Uso:
    python3 colores-del-grafo.py RUTA_DE_LA_BOVEDA [otra bóveda…]

Después, en Obsidian: Ajustes → Apariencia → Fragmentos de CSS → activar
«petalo-grafo».

Entiende los grupos hechos con `path:` y `file:` (y varios unidos con OR).
Los demás (etiquetas, texto, exclusiones) se saltan y se avisa.
"""
import json
import re
import sys
from pathlib import Path

NOMBRE = "petalo-grafo"


def terminos(consulta):
    """«path:a OR file:b» → [("path","a"), ("file","b")]. None si no se entiende."""
    salida = []
    for trozo in re.split(r"\s+OR\s+", consulta.strip()):
        m = re.fullmatch(r'(path|file):\s*"?([^"]+?)"?', trozo.strip())
        if not m:
            return None
        salida.append((m.group(1), m.group(2)))
    return salida


def css_valor(texto):
    return texto.replace("\\", "\\\\").replace('"', '\\"')


def reglas_de(grupo):
    color = "#%06X" % grupo["color"]["rgb"]
    ts = terminos(grupo["query"])
    if ts is None:
        return None
    carpetas, dentro, sueltos = [], [], []
    for tipo, valor in ts:
        v = css_valor(valor)
        if tipo == "path":
            for ruta in (f'[data-path="{v}"]', f'[data-path^="{v}/"]'):
                carpetas.append(f".nav-folder-title{ruta}")
                carpetas.append(f".nav-folder-title{ruta} + .nav-folder-children")
            dentro.append(f'.nav-file-title[data-path^="{v}/"]')
        else:
            sueltos.append(f'.nav-file-title[data-path="{v}.md"]')
            sueltos.append(f'.nav-file-title[data-path$="/{v}.md"]')
            sueltos.append(f'.nav-file-title[data-path="{v}"]')
    trozos = [f"/* {grupo['query']} */"]
    if carpetas:
        trozos.append(",\n".join(carpetas + dentro) + f" {{ --petalo-c: {color}; }}")
    if sueltos:
        # un archivo con color propio en el grafo lleva su punto en la lista
        trozos.append(
            ",\n".join(sueltos)
            + f" {{ --petalo-c: {color}; --petalo-punto-archivo: inline-block; }}"
        )
    return "\n".join(trozos)


def generar(boveda):
    obs = Path(boveda).expanduser() / ".obsidian"
    grafo = obs / "graph.json"
    if not grafo.exists():
        print(f"{boveda}: no hay .obsidian/graph.json")
        return
    grupos = json.loads(grafo.read_text(encoding="utf-8")).get("colorGroups", [])
    bloques, saltados = [], []
    # En el grafo gana el primer grupo que coincide; en CSS gana la última
    # regla. Por eso se escriben al revés.
    for g in reversed(grupos):
        r = reglas_de(g)
        if r is None:
            saltados.append(g["query"])
        else:
            bloques.append(r)
    cabecera = (
        "/* Colores de carpeta tomados de la vista de grafo.\n"
        "   Generado por herramientas/colores-del-grafo.py del tema Pétalo.\n"
        "   No lo edites a mano: cambia los colores en el grafo y vuelve a generarlo. */\n\n"
    )
    carpeta = obs / "snippets"
    carpeta.mkdir(exist_ok=True)
    (carpeta / f"{NOMBRE}.css").write_text(cabecera + "\n\n".join(bloques) + "\n", encoding="utf-8")
    print(f"{boveda}: {len(bloques)} grupos → .obsidian/snippets/{NOMBRE}.css")
    for s in saltados:
        print(f"   saltado (no es path: ni file:): {s}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for b in sys.argv[1:]:
        generar(b)
