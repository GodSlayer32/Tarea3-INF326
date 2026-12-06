# ADR-09. Ausencia de monitoreo, detección de fallos y auditoría (implícita)

## Contexto

El presupuesto de caída es de unos 95 segundos al año, y los stakeholders piden resistencia
frente a atacantes internos.

## Decisión

No se incorpora componente observador alguno: ni monitor, ni *heartbeat*, ni *ping/echo*, ni
*watchdog*, ni registro de auditoría.

## Status

Aceptada por omisión.

## Consecuencias

- **(−)** El MTTR queda determinado por la detección humana. Por §5.2 el MTTR admisible es de
  segundos; el primer incidente consume el presupuesto anual completo.
- **(−)** Un suscriptor caído falla *en silencio*. Nadie en el centro sabe que una región dejó
  de ser alertada, y el sistema aparenta funcionar con normalidad. Es el peor modo de fallo
  posible para un sistema *safety-critical*: la ausencia de alerta es indistinguible de la
  ausencia de sismo.
- **(−)** Sin *audit trail* no hay detección de intrusos, ni atribución, ni análisis posterior a
  un incidente.

## Veredicto de la evaluación

**debe reconsiderarse.** Origina R-09.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
