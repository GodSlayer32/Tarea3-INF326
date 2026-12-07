# ADR-08. Una sola instancia por componente, sin redundancia ni conmutación (implícita)

## Contexto

Se exige 99,9997 % de disponibilidad y tolerancia a fallos.

## Decisión

Una instancia por componente y un nodo por sitio; sin réplicas ni *failover*.

## Status

Aceptada por omisión.

## Consecuencias

- **(−)** Cadena de puntos únicos de fallo en serie: C2 es inalcanzable (§2).
- **(−)** Sin tolerancia a fallos ni mantenimiento sin corte (E2, C3).

## Veredicto de la evaluación

**debe reconsiderarse.** Bloquea aritméticamente C2 (R-02).

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
