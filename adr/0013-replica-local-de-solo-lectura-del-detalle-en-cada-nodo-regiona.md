# ADR-13. Réplica local de solo lectura del detalle en cada nodo regional

## Contexto

El enriquecimiento sigue dependiendo de un endpoint remoto único (R-05, TP-05).

## Decisión

Copia de solo lectura de *Datos Sismos* en cada región, con replicación asíncrona; las llamadas
remotas usan *circuit breaker* y reintentos con retroceso.

## Status

Propuesta. Obsoleta ADR-05.

## Consecuencias

- **(+)** Sin dependencia de la WAN ni cuello de botella; escala con *N* (E6).
- **(−)** Consistencia eventual y almacenamiento multiplicado por *N*.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
