# ADR-01. Difusión de eventos mediante publish/subscribe con intermediario

## Contexto

Un detector debe avisar a varias regiones cuyo número puede cambiar.

## Decisión

El *Notificador Sismos* publica una vez en el *Messaging System*, que distribuye a los cinco
suscriptores.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** El publisher no conoce a los suscriptores: agregar regiones no lo modifica (C3).
- **(−)** El broker, de instancia única, es punto único de fallo (C2).
- **(o)** La semántica de entrega no está definida (SP-07).

## Veredicto de la evaluación

**buena.** El patrón es correcto; el riesgo está en su realización como instancia única.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
