# ADR-05. Servicio de detalle como endpoint HTTP único y centralizado

## Contexto

El detalle del sismo debe estar disponible para los suscriptores que lo soliciten.

## Decisión

Exponer *Datos Sismos* como un único componente «http_endpoint» desplegado en el Warning Center,
consumido por los cinco suscriptores mediante relaciones «use».

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Una sola fuente de verdad: la consistencia es trivial y no hay que resolver conflictos
  de réplica.
- **(+)** Un único punto de administración, respaldo y actualización.
- **(−)** Punto único de fallo compartido por las cinco regiones y, por ADR-02, situado en la
  ruta crítica.
- **(−)** Concentra el *fan-in*. La geometría del territorio permite que hasta tres suscriptores
  consulten simultáneamente por un mismo evento, y ese número crece linealmente con *N* al
  escalar. Afecta a C3 y a E6.
- **(−)** Toda consulta atraviesa la WAN desde la región hasta el centro, en el peor momento
  posible.

## Veredicto de la evaluación

**debe reconsiderarse.** Origina R-01 y R-05.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
