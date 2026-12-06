"""Construye el informe PDF de la Tarea 3 (INF326).

Pasos:
  1. Regenera las figuras SVG (figuras.py).
  2. Incrusta las SVG en plantilla.html -> informe.html.
  3. Imprime informe.html a PDF con Microsoft Edge en modo headless.

Uso:  python build.py
"""

import os
import subprocess
import sys

import figuras

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
SALIDA_PDF = os.path.join(RAIZ, "Informe-Tarea3-INF326.pdf")

NAVEGADORES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]


def buscar_navegador():
    for ruta in NAVEGADORES:
        if os.path.exists(ruta):
            return ruta
    sys.exit("No se encontro Microsoft Edge ni Google Chrome para generar el PDF.")


def main():
    # 1. figuras
    svgs = {}
    for clave, fn in (("FIG1", figuras.fig1), ("FIG2", figuras.fig2), ("FIG3", figuras.fig3)):
        contenido = fn()
        with open(os.path.join(AQUI, "%s.svg" % clave.lower()), "w", encoding="utf-8") as fh:
            fh.write(contenido)
        svgs[clave] = contenido

    # 2. html
    with open(os.path.join(AQUI, "plantilla.html"), encoding="utf-8") as fh:
        html = fh.read()
    for clave, contenido in svgs.items():
        marca = "{{%s}}" % clave
        if marca not in html:
            sys.exit("La plantilla no contiene el marcador %s" % marca)
        html = html.replace(marca, contenido)
    destino_html = os.path.join(AQUI, "informe.html")
    with open(destino_html, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("HTML generado:", destino_html)

    # 3. pdf
    navegador = buscar_navegador()
    cmd = [
        navegador,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--print-to-pdf-no-header",
        "--print-to-pdf=%s" % SALIDA_PDF,
        destino_html.replace("\\", "/"),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if not os.path.exists(SALIDA_PDF):
        print(res.stdout, res.stderr)
        sys.exit("No se pudo generar el PDF.")
    print("PDF generado:", SALIDA_PDF, "(%.1f KB)" % (os.path.getsize(SALIDA_PDF) / 1024))


if __name__ == "__main__":
    main()
