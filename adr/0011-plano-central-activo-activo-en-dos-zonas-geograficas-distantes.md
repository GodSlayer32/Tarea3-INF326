# ADR-11. Plano central activo-activo en dos zonas geográficas distantes

## Contexto

R-06 es el riesgo crítico: el sitio único concentra el fallo y anula la independencia de
cualquier redundancia (SP-03).

## Decisión

Desplegar el plano central en dos emplazamientos activos situados en zonas sísmicas distintas y
con suministro eléctrico y proveedores de red independientes. Ambos notificadores operan en modo
activo, con el mismo identificador de evento para que las publicaciones duplicadas sean
deduplicables. Un tercer sitio aloja únicamente el nodo árbitro del clúster y el registro de
auditoría.

## Status

Propuesta. Obsoleta ADR-06.

## Consecuencias

- **(+)** Reduce β a un valor próximo a cero y habilita las ganancias calculadas en §5.4. Sin
  esta decisión, ADR-10 y ADR-14 no rinden lo que prometen.
- **(+)** Satisface E7: la pérdida de un emplazamiento degrada la capacidad, no el servicio.
- **(−)** Duplica el costo de operación del plano central y exige coordinación entre sitios.
- **(−)** La operación activo-activo del notificador puede emitir el mismo sismo dos veces; se
  resuelve con el identificador compartido y ADR-14.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
