# ADR-11. Plano central activo-activo en dos zonas geográficas distantes

## Contexto

R-06: un sitio único anula la independencia de toda redundancia (SP-03).

## Decisión

Dos sitios activos en zonas sísmicas distintas, con energía y red independientes; un tercer
sitio aloja el árbitro del clúster y la auditoría. Ambos notificadores usan el mismo
identificador de evento.

## Status

Propuesta. Obsoleta ADR-06.

## Consecuencias

- **(+)** β ≈ 0: habilita la ganancia de ADR-10 y ADR-14. Satisface E7.
- **(−)** Duplica el costo del plano central y puede publicar dos veces el mismo sismo.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
