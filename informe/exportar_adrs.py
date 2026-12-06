"""Exporta los ADR del informe a archivos Markdown individuales en ../adr/.

El informe (informe.html) es la unica fuente de verdad: este script lee sus
bloques <div class="adr"> y los escribe como Markdown, de modo que las dos
representaciones no puedan divergir.

Uso:  python exportar_adrs.py   (requiere haber ejecutado antes build.py)
"""

import html as html_mod
import os
import re
import textwrap
import unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
DESTINO = os.path.join(os.path.dirname(AQUI), "adr")

VEREDICTO_CLASE = {
    "ok": "buena",
    "medio": "aceptable",
    "riesgo": "debe reconsiderarse",
    "nueva": "propuesta",
}


CORTE = "\x00"


def a_texto(fragmento, ancho=96):
    """Convierte un fragmento HTML del informe a Markdown plano, reajustando el ancho.

    El HTML trae saltos de linea en mitad de las frases. Aqui se marcan primero los
    unicos cortes reales (los <li>), se aplastan los demas saltos y se vuelve a
    envolver cada parrafo, para que el Markdown no herede los cortes del HTML.
    """
    t = fragmento
    t = re.sub(r"<ul>|</ul>", CORTE, t)
    t = re.sub(r"<li>", CORTE + "- ", t)
    t = re.sub(r"</li>", "", t)
    t = re.sub(r'<span class="pos">\+</span>', "**(+)**", t)
    t = re.sub(r'<span class="neg">−</span>', "**(−)**", t)
    t = re.sub(r'<span class="neu">○</span>', "**(o)**", t)
    t = re.sub(r'<span class="veredicto[^"]*">([^<]*)</span>', r"**\1.**", t)
    t = re.sub(r'<span class="nota">([^<]*)</span>', r"\1", t)
    t = re.sub(r"<strong>(.*?)</strong>", r"**\1**", t, flags=re.S)
    t = re.sub(r"<em>(.*?)</em>", r"*\1*", t, flags=re.S)
    t = re.sub(r"<sup>(.*?)</sup>", r"^\1", t, flags=re.S)
    t = re.sub(r"<sub>(.*?)</sub>", r"_\1", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    t = html_mod.unescape(t)

    bloques = []
    for bruto in t.split(CORTE):
        texto = re.sub(r"\s+", " ", bruto).strip()
        if not texto:
            continue
        if texto.startswith("- "):
            bloques.append(textwrap.fill(texto, width=ancho, subsequent_indent="  "))
        else:
            bloques.append(textwrap.fill(texto, width=ancho))
    return "\n".join(bloques)


def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
    return re.sub(r"-{2,}", "-", t)[:62]


def main():
    with open(os.path.join(AQUI, "informe.html"), encoding="utf-8") as fh:
        doc = fh.read()

    bloques = re.findall(r'<div class="adr ([a-z]+)">(.*?)\n</div>', doc, flags=re.S)
    if not bloques:
        raise SystemExit("No se encontraron bloques ADR en informe.html")

    os.makedirs(DESTINO, exist_ok=True)
    indice = []

    for clase, cuerpo in bloques:
        m = re.search(r'<h3><span class="id">([^<]+)</span>(.*?)</h3>', cuerpo, flags=re.S)
        ident = m.group(1).strip()
        titulo = a_texto(m.group(2)).strip()
        numero = int(ident.split("-")[1])

        pares = re.findall(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", cuerpo, flags=re.S)
        secciones = [(a_texto(k).strip(), a_texto(v).strip()) for k, v in pares]
        mapa = dict(secciones)

        nombre = "%04d-%s.md" % (numero, slug(titulo))
        lineas = ["# %s. %s" % (ident, titulo), ""]
        for clave in ("Contexto", "Decisión", "Status", "Consecuencias"):
            if clave in mapa:
                lineas += ["## %s" % clave, "", mapa[clave], ""]
        if "Veredicto" in mapa:
            lineas += ["## Veredicto de la evaluación", "", mapa["Veredicto"], ""]
        else:
            lineas += ["## Veredicto de la evaluación", "",
                       "**%s**" % VEREDICTO_CLASE.get(clase, clase), ""]
        lineas += ["---", "",
                   "Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). "
                   "Ver `../Informe-Tarea3-INF326.pdf`.", ""]

        with open(os.path.join(DESTINO, nombre), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lineas))

        veredicto = mapa.get("Veredicto", VEREDICTO_CLASE.get(clase, clase))
        etiqueta = veredicto.split("**")[1] if "**" in veredicto else veredicto
        indice.append((ident, titulo, etiqueta, nombre))
        print("escrito", nombre)

    # indice
    vigentes = [x for x in indice if int(x[0].split("-")[1]) <= 9]
    propuestas = [x for x in indice if int(x[0].split("-")[1]) > 9]
    idx = ["# Registro de decisiones de arquitectura (ADR)", "",
           "Sistema de alerta temprana de sismos. INF326, Tarea 3.", "",
           "Las decisiones ADR-01 a ADR-09 son las vigentes, levantadas a partir del diagrama",
           "de despliegue del enunciado. Las ADR-10 a ADR-18 son las que propone la evaluación",
           "e indican, en su status, qué decisión vigente obsoletan.", "",
           "## Decisiones vigentes", "",
           "| ADR | Decisión | Veredicto |", "| --- | --- | --- |"]
    for ident, titulo, veredicto, nombre in vigentes:
        idx.append("| [%s](%s) | %s | %s |" % (ident, nombre, titulo, veredicto))
    idx += ["", "## Decisiones propuestas", "",
            "| ADR | Decisión | Status |", "| --- | --- | --- |"]
    for ident, titulo, veredicto, nombre in propuestas:
        idx.append("| [%s](%s) | %s | %s |" % (ident, nombre, titulo, veredicto))
    idx.append("")
    with open(os.path.join(DESTINO, "README.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(idx))
    print("escrito README.md del indice (%d ADRs)" % len(indice))


if __name__ == "__main__":
    main()
