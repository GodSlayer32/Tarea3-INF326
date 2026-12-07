# ADR-02. Evento mínimo con recuperación del detalle bajo demanda

## Contexto

La mayoría de los suscriptores descartará el evento por la regla de 500 km.

## Decisión

Publicar solo la información mínima; el suscriptor interesado pide el detalle a *Datos Sismos*
por HTTP.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Mensajes pequeños, menor carga en broker y enlaces.
- **(−)** Agrega un salto remoto sincrónico a la ruta crítica: si *Datos Sismos* cae, no hay
  alerta útil (incumple E8) y se suma latencia WAN.
- **(−)** Provoca *fan-in* simultáneo sobre el servicio justo después del sismo.

## Veredicto de la evaluación

**debe reconsiderarse.** Pone un componente accesorio en la ruta crítica (R-01).

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
