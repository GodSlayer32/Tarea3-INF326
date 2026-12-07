# ADR-18. Monitoreo activo con *heartbeat* y conmutación automática

## Contexto

R-09: el MTTR admisible (SP-02) está por debajo de cualquier reacción humana.

## Decisión

Monitor redundante con *heartbeat* y *ping/echo*; conmutación automática a la réplica en < 10 s;
pruebas sintéticas periódicas para distinguir "sin sismos" de "caído".

## Status

Propuesta. Obsoleta ADR-09.

## Consecuencias

- **(+)** MTTR en segundos; sin esta decisión las réplicas no se activan a tiempo.
- **(−)** Riesgo de conmutaciones oscilantes: requiere histéresis.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
