"""Genera las figuras SVG del informe de evaluacion (Tarea 3 - INF326).

Ejecutar:  python figuras.py
Salida:    fig1.svg, fig2.svg, fig3.svg en este mismo directorio.
"""

import os
from math import asin, cos, radians, sin, sqrt

AQUI = os.path.dirname(os.path.abspath(__file__))

TINTA = "#1a1a1a"
GRIS = "#6b7280"
SUAVE = "#f4f4f5"
RIESGO = "#b42318"
RIESGO_BG = "#fdeceb"
BIEN = "#1f6f43"
BIEN_BG = "#eaf4ee"

CSS = """
  .n  { fill:#fff; stroke:%(tinta)s; stroke-width:1.4 }
  .nt { font:bold 11.5px 'Segoe UI',sans-serif; fill:%(tinta)s }
  .c  { fill:%(suave)s; stroke:%(tinta)s; stroke-width:1 }
  .st { font:italic 9px 'Segoe UI',sans-serif; fill:%(gris)s }
  .cn { font:bold 10px 'Segoe UI',sans-serif; fill:%(tinta)s }
  .lb { font:9px 'Segoe UI',sans-serif; fill:%(gris)s }
  .lk { stroke:%(tinta)s; stroke-width:1.1; fill:none }
  .us { stroke:%(tinta)s; stroke-width:1.1; fill:none; stroke-dasharray:5 3 }
""" % {"tinta": TINTA, "gris": GRIS, "suave": SUAVE}


def cabecera(w, h, css_extra=""):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="100%%">\n'
        "<style>%s%s</style>\n"
        '<defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
        'markerHeight="7" orient="auto-start-reverse">'
        '<path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker>'
        '<marker id="fo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" '
        'markerHeight="8" orient="auto-start-reverse">'
        '<path d="M0,0 L10,5 L0,10" fill="none" stroke="%s" stroke-width="1.3"/></marker>'
        "</defs>\n" % (w, h, CSS, css_extra, TINTA, TINTA)
    )


def nodo(x, y, w, h, titulo, prof=9):
    """Nodo UML (caja 3D) con su nombre arriba."""
    s = '<path class="n" d="M%d,%d L%d,%d L%d,%d L%d,%d Z"/>' % (
        x, y, x + prof, y - prof, x + w + prof, y - prof, x + w, y)
    s += '<path class="n" d="M%d,%d L%d,%d L%d,%d L%d,%d Z"/>' % (
        x + w, y, x + w + prof, y - prof, x + w + prof, y + h - prof, x + w, y + h)
    s += '<rect class="n" x="%d" y="%d" width="%d" height="%d"/>' % (x, y, w, h)
    s += '<text class="nt" x="%d" y="%d" text-anchor="middle">%s</text>' % (
        x + w // 2, y + 15, titulo)
    return s


def componente(x, y, w, h, nombre, esteros=(), fondo=None):
    """Componente UML con el icono de puertos y los estereotipos indicados."""
    relleno = ' fill="%s"' % fondo if fondo else ""
    s = '<rect class="c" x="%d" y="%d" width="%d" height="%d"%s/>' % (x, y, w, h, relleno)
    ix = x + w - 15
    s += '<rect x="%d" y="%d" width="11" height="12" fill="#fff" stroke="%s" stroke-width="1"/>' % (
        ix, y + 5, TINTA)
    for dy in (7, 13):
        s += '<rect x="%d" y="%d" width="5" height="3" fill="#fff" stroke="%s" stroke-width="0.9"/>' % (
            ix - 3, y + dy, TINTA)
    ty = y + 16
    for e in esteros:
        s += '<text class="st" x="%d" y="%d">&#171;%s&#187;</text>' % (x + 7, ty, e)
        ty += 11
    for i, linea in enumerate(nombre.split("|")):
        s += '<text class="cn" x="%d" y="%d">%s</text>' % (x + 7, ty + 2 + i * 11, linea)
    return s


# --------------------------------------------------------------------------
# Figura 1: arquitectura actualmente implementada
# --------------------------------------------------------------------------
REGIONES = ["Arica", "Coquimbo", "Valpara&#237;so", "Concepci&#243;n", "Punta Arenas"]


def fig1():
    W, H = 930, 560
    s = cabecera(W, H)
    # Warning Center (plano de publicacion)
    s += nodo(14, 215, 250, 130, "Warning Center")
    s += componente(28, 240, 108, 88, "Notificador|Sismos", ("component", "publisher"))
    s += componente(146, 240, 104, 88, "Messaging|System", ("component",))
    # Nodos regionales
    ys = [16, 116, 216, 316, 416]
    for nombre, y in zip(REGIONES, ys):
        s += nodo(385, y, 210, 86, "%s Regional Node" % nombre)
        s += componente(399, y + 24, 182, 50, nombre, ("component", "subscriber"))
    # Warning Center (datos)
    s += nodo(710, 215, 205, 130, "Warning Center")
    s += componente(724, 245, 177, 78, "Datos Sismos", ("component", "http_endpoint"))
    # Enlaces broker -> suscriptores
    for y in ys:
        s += '<path class="lk" d="M250,%d C320,%d 330,%d 385,%d"/>' % (284, 284, y + 43, y + 43)
    # Enlaces suscriptor -> servicio http
    for y in ys:
        s += '<path class="us" d="M595,%d C660,%d 670,%d 710,%d" marker-end="url(#fo)"/>' % (
            y + 43, y + 43, 280, 280)
    s += '<text class="lb" x="330" y="200" text-anchor="middle">publish / notify</text>'
    s += '<text class="lb" x="655" y="205" text-anchor="middle">&#171;use&#187; (GET detalle)</text>'
    s += "</svg>"
    return s


# --------------------------------------------------------------------------
# Figura 2: arquitectura propuesta
# --------------------------------------------------------------------------
def fig2():
    W, H = 930, 640
    extra = """
      .q { fill:none; stroke:%s; stroke-width:1.2; stroke-dasharray:4 4; rx:10 }
      .qt{ font:italic 9.5px 'Segoe UI',sans-serif; fill:%s }
      .sec{ font:bold 8.5px 'Segoe UI',sans-serif; fill:%s }
    """ % (BIEN, BIEN, BIEN)
    s = cabecera(W, H, extra)

    sitios = [
        (14, 40, "Warning Center A (zona centro)", True),
        (14, 250, "Warning Center B (zona sur)", True),
        (14, 460, "Sitio &#225;rbitro (tercera zona)", False),
    ]
    for x, y, titulo, completo in sitios:
        alto = 180 if completo else 120
        s += nodo(x, y, 330, alto, titulo)
        if completo:
            s += componente(x + 14, y + 26, 145, 64, "Notificador|Sismos (activo)",
                            ("component", "publisher"), BIEN_BG)
            s += componente(x + 171, y + 26, 145, 64, "Monitor /|Watchdog", ("component",), BIEN_BG)
            s += componente(x + 14, y + 100, 145, 64, "Nodo de|mensajer&#237;a", ("component",), BIEN_BG)
            s += componente(x + 171, y + 100, 145, 64, "Datos Sismos|(r&#233;plica)",
                            ("component", "http_endpoint"), BIEN_BG)
        else:
            s += componente(x + 14, y + 26, 145, 64, "Nodo de|mensajer&#237;a", ("component",), BIEN_BG)
            s += componente(x + 171, y + 26, 145, 64, "Registro de|auditor&#237;a", ("component",), BIEN_BG)

    # Contenedor logico del cluster de mensajeria
    s += '<rect class="q" x="4" y="130" width="188" height="430"/>'
    s += '<text class="qt" x="98" y="596" text-anchor="middle">Cl&#250;ster de mensajer&#237;a (qu&#243;rum,</text>'
    s += '<text class="qt" x="98" y="608" text-anchor="middle">colas replicadas y persistentes)</text>'

    # Nodo regional representativo
    s += nodo(470, 40, 440, 290, "Nodo Regional k  (uno por regi&#243;n, k = 1..N)")
    s += componente(490, 70, 195, 70, "Suscriptor k-A|(r&#233;plica activa)",
                    ("component", "subscriber"), BIEN_BG)
    s += componente(697, 70, 195, 70, "Suscriptor k-B|(r&#233;plica activa)",
                    ("component", "subscriber"), BIEN_BG)
    s += componente(490, 152, 195, 70, "Cach&#233; / r&#233;plica|local de sismos",
                    ("component", "http_endpoint"), BIEN_BG)
    s += componente(697, 152, 195, 70, "Agente de|monitoreo", ("component",), BIEN_BG)
    s += componente(490, 234, 402, 72,
                    "Deduplicaci&#243;n por id de sismo + verificaci&#243;n local del radio de inter&#233;s",
                    ("component",), BIEN_BG)

    # Enlaces
    s += '<path class="lk" d="M352,200 C410,200 410,120 470,120" marker-end="url(#fl)"/>'
    s += '<path class="lk" d="M352,330 C410,330 410,130 470,130" marker-end="url(#fl)"/>'
    s += '<text class="sec" x="378" y="172">mTLS +</text>'
    s += '<text class="sec" x="378" y="184">evento firmado</text>'
    s += '<path class="us" d="M352,300 C410,300 410,190 470,190" marker-end="url(#fo)"/>'
    s += '<text class="sec" x="372" y="232">replicaci&#243;n as&#237;ncrona</text>'
    s += '<text class="sec" x="372" y="244">del detalle (fuera de</text>'
    s += '<text class="sec" x="372" y="256">la ruta de alerta)</text>'
    s += '<path class="us" d="M352,490 C410,490 420,290 470,290" marker-end="url(#fo)"/>'
    s += '<text class="sec" x="372" y="330">heartbeat / ping-echo</text>'
    s += '<text class="sec" x="372" y="342">+ audit trail</text>'

    # Nota sobre el camino critico
    s += ('<rect x="470" y="530" width="440" height="78" fill="%s" stroke="%s" '
          'stroke-width="1" rx="4"/>' % (BIEN_BG, BIEN))
    s += ('<text class="qt" x="484" y="550">Ruta cr&#237;tica de alerta: publisher &#8594; cl&#250;ster '
          '&#8594; suscriptor.</text>')
    s += ('<text class="qt" x="484" y="566">El servicio de detalle sale de esa ruta: una ca&#237;da de '
          '&#171;Datos</text>')
    s += ('<text class="qt" x="484" y="582">Sismos&#187; degrada el enriquecimiento, no la emisi&#243;n '
          'de la alerta</text>')
    s += '<text class="qt" x="484" y="598">(degradaci&#243;n planificada).</text>'
    s += "</svg>"
    return s


# --------------------------------------------------------------------------
# Figura 3: cobertura geografica del radio de 500 km
# --------------------------------------------------------------------------
SUSCRIPTORES = [
    ("Arica", -18.4746, -70.29792),
    ("Coquimbo", -29.95332, -71.33947),
    ("Valpara&#237;so", -33.036, -71.62963),
    ("Concepci&#243;n", -36.82699, -73.04977),
    ("Punta Arenas", -53.16282, -70.90922),
]
DESCUBIERTAS = [
    ("Antofagasta", -23.6509, -70.3975),
    ("Puerto Montt", -41.4693, -72.9424),
    ("Castro", -42.4827, -73.7623),
    ("Coyhaique", -45.5712, -72.0685),
]


def haversine(a1, o1, a2, o2):
    la1, lo1, la2, lo2 = map(radians, (a1, o1, a2, o2))
    h = sin((la2 - la1) / 2) ** 2 + cos(la1) * cos(la2) * sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371.0088 * asin(sqrt(h))


def fig3():
    """Cobertura norte-sur. Se trabaja con 'australidad' s = -latitud (crece hacia el sur)."""
    W, H = 930, 320
    s_n, s_s = 14.0, 58.0          # limites del eje, en australidad
    x0, x1 = 120, 830

    def px(sv):
        return x0 + (sv - s_n) / (s_s - s_n) * (x1 - x0)

    grados = 500.0 / 111.32
    extra = """
      .cov { fill:%s; stroke:%s; stroke-width:1 }
      .gap { fill:%s; stroke:%s; stroke-width:1 }
      .ax  { stroke:%s; stroke-width:1 }
      .tk  { font:9px 'Segoe UI',sans-serif; fill:%s }
      .cy  { font:bold 9.5px 'Segoe UI',sans-serif; fill:%s }
      .bad { font:bold 9.5px 'Segoe UI',sans-serif; fill:%s }
      .gl  { font:bold 10.5px 'Segoe UI',sans-serif; fill:%s }
    """ % (BIEN_BG, BIEN, RIESGO_BG, RIESGO, GRIS, GRIS, TINTA, RIESGO, RIESGO)
    out = cabecera(W, H, extra)

    yb, hb = 128, 46
    out += '<rect x="%d" y="%d" width="%d" height="%d" fill="#fff" stroke="%s" stroke-width="1"/>' % (
        x0, yb, x1 - x0, hb, GRIS)

    # Bandas cubiertas, fusionadas
    bandas = sorted((max(-la - grados, s_n), min(-la + grados, s_s)) for _, la, _ in SUSCRIPTORES)
    unidas = []
    for a, b in bandas:
        if unidas and a <= unidas[-1][1]:
            unidas[-1][1] = max(unidas[-1][1], b)
        else:
            unidas.append([a, b])
    for a, b in unidas:
        out += '<rect class="cov" x="%.1f" y="%d" width="%.1f" height="%d"/>' % (
            px(a), yb, px(b) - px(a), hb)

    # Brechas entre bandas
    for i in range(len(unidas) - 1):
        a, b = unidas[i][1], unidas[i + 1][0]
        out += '<rect class="gap" x="%.1f" y="%d" width="%.1f" height="%d"/>' % (
            px(a), yb, px(b) - px(a), hb)
        km = (b - a) * 111.32
        cx = (px(a) + px(b)) / 2
        out += '<text class="gl" x="%.1f" y="%d" text-anchor="middle">~%d km</text>' % (
            cx, yb + 24, round(km))
        out += '<text class="tk" x="%.1f" y="%d" text-anchor="middle">sin cobertura</text>' % (
            cx, yb + 37)

    # Eje de latitud
    ye = yb + hb + 18
    out += '<line class="ax" x1="%d" y1="%d" x2="%d" y2="%d"/>' % (x0, ye, x1, ye)
    for sv in range(15, 59, 5):
        out += '<line class="ax" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (px(sv), ye, px(sv), ye + 5)
        out += '<text class="tk" x="%.1f" y="%d" text-anchor="middle">%d&#176;S</text>' % (
            px(sv), ye + 17, sv)
    out += '<text class="tk" x="%d" y="%d">latitud</text>' % (x1 + 12, ye + 4)

    # Suscriptores
    for nombre, la, _ in SUSCRIPTORES:
        x = px(-la)
        out += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="1.6"/>' % (
            x, yb - 10, x, yb + hb, TINTA)
        out += '<circle cx="%.1f" cy="%d" r="3.5" fill="%s"/>' % (x, yb - 10, TINTA)
        out += '<text class="cy" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (x, yb - 20, nombre)

    # Ciudades fuera de cobertura (etiquetas escalonadas para que no se solapen)
    niveles = [0, 0, 24, 48]
    for (nombre, la, lo), dy in zip(DESCUBIERTAS, niveles):
        x = px(-la)
        d = min(haversine(la, lo, s2[1], s2[2]) for s2 in SUSCRIPTORES)
        ytxt = ye + 38 + dy
        out += '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s" stroke-width="0.9" stroke-dasharray="2 2"/>' % (
            x, yb + hb + 2, x, ytxt - 9, RIESGO)
        out += '<circle cx="%.1f" cy="%d" r="3" fill="%s"/>' % (x, yb + hb + 2, RIESGO)
        out += '<text class="bad" x="%.1f" y="%d" text-anchor="middle">%s &#183; %d km</text>' % (
            x, ytxt, nombre, round(d))

    out += ('<text class="tk" x="%d" y="44">Bandas de cobertura del radio de inter&#233;s de 500 km '
            'proyectadas sobre el eje norte-sur.</text>' % x0)
    out += ('<text class="tk" x="%d" y="58">Las distancias indicadas para las localidades sin cobertura '
            'son geod&#233;sicas (haversine) al suscriptor m&#225;s cercano.</text>' % x0)
    out += "</svg>"
    return out


if __name__ == "__main__":
    for nombre, fn in (("fig1.svg", fig1), ("fig2.svg", fig2), ("fig3.svg", fig3)):
        destino = os.path.join(AQUI, nombre)
        with open(destino, "w", encoding="utf-8") as fh:
            fh.write(fn())
        print("escrito", destino)
