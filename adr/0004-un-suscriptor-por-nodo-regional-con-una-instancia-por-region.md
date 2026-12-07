# ADR-04. Un suscriptor por nodo regional, con una instancia por región

## Contexto

Cada ciudad debe reaccionar localmente ante un sismo cercano.

## Decisión

Un componente suscriptor en cada uno de los cinco nodos regionales.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Aísla fallos entre regiones (táctica de barreras, C3).
- **(−)** Cada región es punto único de fallo para su población.
- **(−)** Cinco puntos fijos con radio de 500 km dejan zonas sin cobertura.

## Veredicto de la evaluación

**aceptable.** La distribución es acertada; fallan la cardinalidad y la cobertura (R-04, R-10).

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
