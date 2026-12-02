#!/usr/bin/env python3
"""Construye theme.css a partir de src/petalo.css.

- Incrusta las fuentes (carpeta fonts/) dentro del CSS, para que el tema sea un
  solo archivo y se vea igual en Mac, Windows, Linux y móvil.
- Genera las reglas de color por defecto de las carpetas.

Uso:
    python3 construir.py                 # escribe theme.css
    python3 construir.py RUTA_BOVEDA...  # además lo instala en esas bóvedas
"""
import base64
import json
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).parent

FUENTES = [
    # familia, archivo, estilo, pesos
    ("Petalo Serif", "SourceSerif4-Roman.woff2", "normal", "200 900"),
    ("Petalo Serif", "SourceSerif4-Italic.woff2", "italic", "200 900"),
    ("Petalo Sans", "DMSans-Roman.woff2", "normal", "100 1000"),
    ("Petalo Sans", "DMSans-Italic.woff2", "italic", "100 1000"),
]


def fuentes_css():
    trozos = []
    for familia, archivo, estilo, pesos in FUENTES:
        datos = base64.b64encode((AQUI / "fonts" / archivo).read_bytes()).decode()
        trozos.append(
            "@font-face {\n"
            f'  font-family: "{familia}";\n'
            f"  font-style: {estilo};\n"
            f"  font-weight: {pesos};\n"
            "  font-display: swap;\n"
            f'  src: url("data:font/woff2;base64,{datos}") format("woff2");\n'
            "}"
        )
    return "\n".join(trozos)


def selector(prefijos):
    """El título de la carpeta, su contenido y cada archivo de dentro llevan
    el color. Sin :has, que en bóvedas grandes hace lento el explorador."""
    trozos = []
    for p in prefijos:
        t = f'.nav-folder-title[data-path^="{p}" i]'
        trozos += [t, f"{t} + .nav-folder-children", f'.nav-file-title[data-path^="{p}" i]']
    return ",\n".join(trozos)


def carpetas_css():
    """Diez colores. Las letras se reparten por el alfabeto; los números, por
    su última cifra (00_, 01_, 02_… dan diez colores distintos)."""
    reglas = []
    letras = "abcdefghijklmnopqrstuvwxyz"
    for c in range(10):
        pref = [l for i, l in enumerate(letras) if i % 10 == c]
        reglas.append(f"{selector(pref)} {{ --petalo-c: var(--petalo-c{c}); }}")
    # un solo dígito al principio («1 Proyectos», «2. Áreas»)
    for c in range(10):
        reglas.append(f"{selector([str(c)])} {{ --petalo-c: var(--petalo-c{c}); }}")
    # dos dígitos («03_evidencia»): manda la segunda cifra
    for c in range(10):
        pref = [f"{d}{c}" for d in range(10)]
        reglas.append(f"{selector(pref)} {{ --petalo-c: var(--petalo-c{c}); }}")
    return "\n".join(reglas)


def construir():
    css = (AQUI / "src" / "petalo.css").read_text(encoding="utf-8")
    css = css.replace("/*@FUENTES@*/", fuentes_css())
    css = css.replace("/*@CARPETAS@*/", carpetas_css())
    (AQUI / "theme.css").write_text(css, encoding="utf-8")
    print(f"theme.css: {len(css) // 1024} KB")


def instalar(boveda):
    destino = Path(boveda).expanduser() / ".obsidian" / "themes" / "Petalo"
    destino.mkdir(parents=True, exist_ok=True)
    shutil.copy(AQUI / "theme.css", destino / "theme.css")
    shutil.copy(AQUI / "manifest.json", destino / "manifest.json")
    shutil.copy(AQUI / "INSTALADO.md", destino / "LEEME.md")
    shutil.copy(AQUI / "herramientas" / "colores-del-grafo.py", destino / "colores-del-grafo.py")
    print(f"instalado en {destino}")


if __name__ == "__main__":
    construir()
    for boveda in sys.argv[1:]:
        instalar(boveda)
