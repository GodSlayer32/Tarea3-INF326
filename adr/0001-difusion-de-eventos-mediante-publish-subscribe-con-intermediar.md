# ADR-01. Difusión de eventos mediante publish/subscribe con intermediario

## Contexto

Un detector debe avisar simultáneamente a varios destinos regionales cuyo número y ubicación
pueden cambiar en el tiempo. Resolverlo con llamadas punto a punto obligaría al emisor a conocer
y mantener la lista de receptores y a tratar sus fallos uno por uno.

## Decisión

Interponer un componente *Messaging System* entre *Notificador Sismos* («publisher») y los cinco
suscriptores. El notificador publica una vez; el broker distribuye.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** El publisher desconoce a los suscriptores: agregar o retirar una región no lo
  modifica. Apoya C3 en su dimensión de escalabilidad del número de receptores.
- **(+)** El costo de publicación para el emisor es constante respecto del número de
  suscriptores.
- **(+)** Aísla temporalmente a emisor y receptores: un suscriptor lento no frena la
  publicación.
- **(−)** Concentra en un componente toda la difusión. Al existir una sola instancia (ADR-08),
  se convierte en punto único de fallo de la ruta crítica.
- **(o)** La semántica de entrega (*at-most-once* frente a *at-least-once*, con o sin
  persistencia) no está fijada por el diagrama; es un punto de sensibilidad abierto (SP-07).

## Veredicto de la evaluación

**buena.** El patrón es el adecuado para el problema. El riesgo aparece en su realización como
instancia única.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
