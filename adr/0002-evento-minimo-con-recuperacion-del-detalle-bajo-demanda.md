# ADR-02. Evento mínimo con recuperación del detalle bajo demanda

## Contexto

El evento debe llegar rápido a cinco regiones y, por la regla de los 500 km, la mayoría de los
suscriptores lo descartará. Transportar el detalle completo a todos sería trabajo desperdiciado.

## Decisión

Publicar únicamente la información mínima necesaria para decidir el interés. El suscriptor
interesado obtiene el detalle con una llamada al servicio HTTP *Datos Sismos*.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Mensajes pequeños y menor carga sobre el broker y los enlaces hacia las cinco
  regiones.
- **(+)** El detalle no se duplica en el bus y mantiene una sola fuente de verdad.
- **(−)** Introduce un segundo salto, sincrónico y remoto, en la ruta crítica de la alerta. La
  alerta útil pasa a depender de la disponibilidad y la latencia de *Datos Sismos*: si el
  servicio está caído, el suscriptor sabe que hubo un sismo cerca pero no puede completar su
  función. Incumple E8.
- **(−)** Convierte una difusión en un patrón *fan-in*: los suscriptores interesados consultan
  el mismo recurso en el mismo instante, justo cuando el sistema está bajo carga.
- **(−)** Suma la latencia de ida y vuelta de la WAN al tiempo de alerta, que es la magnitud que
  un sistema de alerta temprana debe minimizar.

## Veredicto de la evaluación

**debe reconsiderarse.** La optimización es correcta para un sistema de propósito general, pero
sitúa un componente prescindible dentro de la ruta crítica de un sistema *safety-critical*.
Origina R-01.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
