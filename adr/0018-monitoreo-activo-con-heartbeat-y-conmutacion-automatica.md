# ADR-18. Monitoreo activo con *heartbeat* y conmutación automática

## Contexto

R-09: el MTTR admisible es de 23,7 s (SP-02), por debajo de cualquier tiempo de reacción humana.
Sin monitoreo, un suscriptor caído falla en silencio.

## Decisión

Incorporar un componente monitor en cada sitio central y un agente en cada nodo regional. Cada
componente emite *heartbeat* periódico; el monitor complementa con *ping/echo* hacia los
servicios y verifica condiciones de operación mediante *sanity checks* sobre el flujo de
eventos. Ante ausencia de latido, la conmutación hacia la réplica es automática, sin
intervención humana, con objetivo de recuperación de diez segundos. La ausencia de eventos
durante una ventana prolongada se trata como sospecha de fallo y dispara una prueba sintética.

## Status

Propuesta. Obsoleta ADR-09.

## Consecuencias

- **(+)** Lleva el MTTR al rango de segundos, que es lo que §5.2 exige para C2. Sin esta
  decisión, ADR-10, ADR-11 y ADR-14 aportan réplicas que nadie activa a tiempo.
- **(+)** La prueba sintética elimina el fallo silencioso: convierte "no hay sismos" y "estoy
  caído" en estados distinguibles.
- **(−)** El monitor es un componente más que puede fallar y debe ser redundante; un monitor
  defectuoso puede provocar conmutaciones innecesarias.
- **(−)** La conmutación automática puede oscilar ante fallos intermitentes; requiere histéresis
  y límite de conmutaciones por ventana.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
