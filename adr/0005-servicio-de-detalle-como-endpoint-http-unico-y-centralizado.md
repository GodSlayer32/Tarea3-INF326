# ADR-05. Servicio de detalle como endpoint HTTP único y centralizado

## Contexto

El detalle del sismo debe estar disponible para los suscriptores.

## Decisión

Un único «http_endpoint» *Datos Sismos* en el Warning Center, usado por los cinco suscriptores.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Una sola fuente de verdad; consistencia trivial.
- **(−)** Punto único de fallo compartido y, por ADR-02, en la ruta crítica.
- **(−)** Concentra el *fan-in*, que crece con *N* (E6).

## Veredicto de la evaluación

**debe reconsiderarse.** Origina R-01 y R-05.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
