# ADR-09. Ausencia de monitoreo, detección de fallos y auditoría (implícita)

## Contexto

El presupuesto de caída es ≈ 95 s/año y se teme al atacante interno.

## Decisión

No hay monitor, *heartbeat*, *watchdog* ni registro de auditoría.

## Status

Aceptada por omisión.

## Consecuencias

- **(−)** El MTTR depende de la detección humana (minutos u horas, frente a segundos
  admisibles).
- **(−)** Un suscriptor caído falla en silencio: la falta de alerta es indistinguible de la
  falta de sismo.
- **(−)** Sin trazabilidad no hay detección de intrusos ni atribución.

## Veredicto de la evaluación

**debe reconsiderarse.** Origina R-09.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
