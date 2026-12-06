# Tarea 3 INF326 — Evaluación de arquitectura

Evaluación de la arquitectura implementada del sistema de alerta temprana de sismos presentado
en la Tarea 1: qué decisiones se tomaron, cuáles sostienen los *concerns* de los stakeholders,
cuáles los ponen en riesgo, y qué conviene cambiar.

## Integrantes

| Nombre | Rol |
|--------|-----|
| Catalina Yañez | 202273010-2 |
| Eduardo Pacheco | 202273014-5 |
| Fernanda Ojeda | 202273025-0 |

## Entregable

[Informe-Tarea3-INF326.pdf](Informe-Tarea3-INF326.pdf), de 27 páginas. Es el archivo que se
sube a Aula.

## Resumen de la evaluación

Se documentan nueve decisiones de la arquitectura actual y nueve decisiones
de mejora. La evaluación identifica decisiones adecuadas y riesgosas,
puntos de sensibilidad y compromisos entre atributos de calidad.

Los principales riesgos analizados se relacionan con la concentración de
componentes en el Warning Center, la dependencia del servicio HTTP para
obtener información detallada y la falta de mecanismos explícitos de
seguridad, redundancia y monitoreo en la descripción arquitectónica.

Las propuestas incluyen distribución geográfica, redundancia, eventos
autocontenidos, controles de seguridad y monitoreo. Su justificación y
sus limitaciones se desarrollan en el informe.

## Contenido del repositorio

```
.
├── Informe-Tarea3-INF326.pdf      <- entregable
├── adr/                           <- los 18 ADR en Markdown, versionables
│   ├── README.md                  <- índice con el veredicto de cada decisión
│   ├── 0001..0009-*.md            <- decisiones vigentes (levantadas del diagrama)
│   └── 0010..0018-*.md            <- decisiones propuestas
└── informe/                       <- fuentes del informe
    ├── plantilla.html             <- texto del informe
    ├── figuras.py                 <- genera las tres figuras SVG
    ├── exportar_adrs.py           <- deriva adr/*.md desde el informe
    └── build.py                   <- arma el HTML e imprime el PDF
```

Los archivos de `adr/` se generan desde el informe con `exportar_adrs.py`, así que no conviene
editarlos a mano: los cambios van en `informe/plantilla.html`.

## Reconstruir el PDF

Requiere Python 3 y Microsoft Edge, Google Chrome o Chromium instalado (se usa su modo
*headless* para imprimir). Funciona en Windows, macOS y Linux. No hay dependencias que instalar.
Si el navegador está en una ruta no habitual, indíquela con la variable `NAVEGADOR`
(por ejemplo `NAVEGADOR=/opt/chromium/chrome python build.py`).

```bash
cd informe
python build.py            # regenera figuras, informe.html y el PDF en la raíz
python exportar_adrs.py    # regenera adr/*.md a partir del informe
```

## Método

Enfoque decision-centric siguiendo DCAR (van Heesch et al., 2014), con el paso 6 de ATAM para
clasificar los hallazgos en riesgos, no-riesgos, puntos de sensibilidad y puntos de
*trade-off*. Los ADR siguen la plantilla de Nygard (título, contexto, decisión, status,
consecuencias) y cierran con el veredicto de la escala DCAR: *buena*, *aceptable* o *debe
reconsiderarse*.

Por indicación del enunciado no se hacen supuestos más allá del diagrama de despliegue. Cuando
el diagrama no representa un mecanismo, el informe no asume que exista ni que esté prohibido:
registra que no hay evidencia arquitectónica de él y lo levanta como *decisión implícita*
(ADR-07, ADR-08 y ADR-09). La regla está explicada en la sección 1.2 del informe.
