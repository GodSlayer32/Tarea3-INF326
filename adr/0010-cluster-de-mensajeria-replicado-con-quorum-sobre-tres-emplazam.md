# ADR-10. Clúster de mensajería replicado con quórum sobre tres emplazamientos

## Contexto

El broker es un punto único de fallo en serie (R-02) y SP-01 muestra que cada réplica mejora su
indisponibilidad en tres órdenes de magnitud.

## Decisión

Desplegar el *Messaging System* como un clúster de tres nodos repartidos en tres emplazamientos
distintos, con colas replicadas y persistentes, y escritura confirmada por quórum (2 de 3).
Fijar explícitamente la semántica de entrega en *at-least-once*, que SP-07 señalaba como
indefinida.

## Status

Propuesta. Obsoleta la realización de instancia única de ADR-01; ADR-01 se mantiene vigente en
cuanto al patrón.

## Consecuencias

- **(+)** *U*_etapa = 10^−9 con réplicas al 99,9 %, dentro del presupuesto con holgura. Cierra
  parcialmente R-02.
- **(+)** La persistencia elimina la pérdida silenciosa de alertas en un reinicio, y resuelve
  SP-07 en favor de C1.
- **(−)** *At-least-once* introduce duplicados, que obligan a idempotencia en el consumidor
  (resuelto por ADR-14).
- **(−)** La confirmación por quórum agrega latencia de red entre sitios y triplica el costo de
  infraestructura del bus.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
