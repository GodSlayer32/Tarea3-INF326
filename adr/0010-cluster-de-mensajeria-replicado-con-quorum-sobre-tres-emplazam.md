# ADR-10. Clúster de mensajería replicado con quórum sobre tres emplazamientos

## Contexto

Broker de instancia única (R-02, SP-01) y entrega indefinida (SP-07).

## Decisión

Clúster de tres nodos en tres sitios, colas persistentes y replicadas, escritura por quórum (2
de 3) y entrega *at-least-once*.

## Status

Propuesta. Reemplaza la realización de instancia única de ADR-01 (el patrón se mantiene).

## Consecuencias

- **(+)** *U* de la etapa ≈ 10^−9; no se pierden alertas en un reinicio.
- **(−)** Duplicados (resueltos por ADR-14), latencia entre sitios y triple costo.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
