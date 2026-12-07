# ADR-12. Evento autocontenido para la alerta y detalle solo para enriquecimiento

## Contexto

R-01: un componente accesorio bloquea la alerta (SP-04).

## Decisión

El evento incluye id, latitud, longitud, profundidad, magnitud, hora y versión de esquema. La
consulta del detalle pasa a ser opcional y posterior a la alerta.

## Status

Propuesta. Obsoleta ADR-02; conserva NR-04.

## Consecuencias

- **(+)** La cadena crítica baja de cuatro a tres etapas; se elimina un viaje WAN y el *fan-in*.
  Satisface E8.
- **(−)** Mensajes algo mayores y acoplamiento al esquema, acotado por su versión.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
