# ADR-04. Un suscriptor por nodo regional, con una instancia por región

## Contexto

Cada ciudad necesita reaccionar localmente ante un sismo cercano, incluso con la conectividad
hacia el centro degradada.

## Decisión

Desplegar un componente suscriptor en cada uno de los cinco nodos regionales físicos, uno por
ciudad.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Aísla fallos: la caída de un nodo regional no afecta a las demás regiones. Es la
  táctica de *barreras* aplicada a la topología, y apoya C3.
- **(+)** Sitúa la decisión donde se ejecuta la acción, reduciendo el camino entre detección y
  respuesta.
- **(−)** Cada región es un punto único de fallo *para su propia población*. Sin réplica, la
  caída del suscriptor deja a esa región sin alerta, y sin monitoreo (ADR-09) el centro no lo
  detecta.
- **(−)** La cobertura del sistema queda determinada por cinco puntos fijos, lo que produce las
  brechas de §6.

## Veredicto de la evaluación

**aceptable.** La estructura distribuida es acertada; lo que falla es la cardinalidad. Origina
R-04 y R-10.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
