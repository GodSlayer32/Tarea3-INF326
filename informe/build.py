"""Construye el informe PDF de la Tarea 3 (INF326).

Pasos:
  1. Regenera las figuras SVG (figuras.py).
  2. Incrusta las SVG en plantilla.html -> informe.html.
  3. Imprime informe.html a PDF con Edge, Chrome o Chromium en modo headless.

El navegador se busca en las rutas habituales de Windows, macOS y Linux. Para usar
otro, defina la variable de entorno NAVEGADOR con la ruta al ejecutable.

Uso:  python build.py
"""

import os
import shutil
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
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]

# Ejecutables que se buscan en el PATH (Linux, principalmente).
NAVEGADORES_PATH = [
    "google-chrome",
    "google-chrome-stable",
    "chromium",
    "chromium-browser",
    "microsoft-edge",
    "microsoft-edge-stable",
]


def buscar_navegador():
    elegido = os.environ.get("NAVEGADOR")
    if elegido:
        if os.path.exists(elegido) or shutil.which(elegido):
            return elegido
        sys.exit("NAVEGADOR=%s no existe." % elegido)
    for ruta in NAVEGADORES:
        if os.path.exists(ruta):
            return ruta
    for nombre in NAVEGADORES_PATH:
        ruta = shutil.which(nombre)
        if ruta:
            return ruta
    sys.exit(
        "No se encontro Edge, Chrome ni Chromium para generar el PDF.\n"
        "Instale uno o indique la ruta con la variable de entorno NAVEGADOR."
    )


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
