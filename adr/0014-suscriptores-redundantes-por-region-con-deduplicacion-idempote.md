# ADR-14. Suscriptores redundantes por región con deduplicación idempotente

## Contexto

R-04: cada región es un punto único de fallo para su población. Además, ADR-10 y ADR-11
introducen duplicados que alguien debe absorber (TP-04).

## Decisión

Desplegar al menos dos instancias activas del suscriptor en cada nodo regional, sobre hardware y
alimentación independientes. Toda alerta se emite a través de un paso de deduplicación por
identificador de sismo, de modo que el procesamiento sea idempotente y un evento recibido *n*
veces produzca exactamente una alerta.

## Status

Propuesta. Obsoleta la cardinalidad de ADR-04; preserva NR-02.

## Consecuencias

- **(+)** *U* de la etapa regional baja a 10^−6. Junto con ADR-10 y ADR-11, cierra R-02 y R-04 y
  satisface E2.
- **(+)** La idempotencia hace seguras las tácticas de reintento y *at-least-once*, y resuelve
  TP-04 sin sacrificar disponibilidad.
- **(−)** Duplica el costo por región y exige coordinación entre réplicas para la emisión.
- **(o)** El estado de deduplicación requiere una ventana temporal acotada, no un almacenamiento
  permanente.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
