# ADR-14. Suscriptores redundantes por región con deduplicación idempotente

## Contexto

R-04, y los duplicados que introducen ADR-10 y ADR-11 (TP-04).

## Decisión

Al menos dos suscriptores activos por región, en hardware independiente, con deduplicación por
id de sismo: un evento recibido *n* veces produce una sola alerta.

## Status

Propuesta. Obsoleta la cardinalidad de ADR-04; conserva NR-02.

## Consecuencias

- **(+)** *U* regional ≈ 10^−6; cierra R-02 y R-04 (E2).
- **(−)** Duplica el costo por región.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
