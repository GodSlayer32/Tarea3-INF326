# ADR-13. Réplica local de solo lectura del detalle en cada nodo regional

## Contexto

Aun fuera de la ruta crítica, el enriquecimiento sigue dependiendo de un endpoint remoto único
(R-01, R-05, TP-05).

## Decisión

Replicar *Datos Sismos* en cada nodo regional como copia de solo lectura, alimentada por
replicación asíncrona desde los sitios centrales. El suscriptor consulta siempre su réplica
local; las llamadas remotas quedan protegidas por *circuit breaker*, reintentos con retroceso
exponencial y límite de intentos.

## Status

Propuesta. Obsoleta ADR-05.

## Consecuencias

- **(+)** Elimina la dependencia de la WAN en el enriquecimiento y el cuello de botella de *fan-
  in*. El sistema escala en *N* sin degradar E6.
- **(+)** Una partición de red degrada la frescura del detalle, no su disponibilidad.
- **(−)** Consistencia eventual: una revisión de magnitud puede tardar en propagarse. Aceptable
  porque el registro de un sismo es inmutable salvo revisión, sin escrituras concurrentes ni
  conflictos.
- **(−)** Multiplica por *N* el almacenamiento del detalle.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
