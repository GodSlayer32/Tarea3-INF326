# ADR-07. Comunicación sobre HTTP sin mecanismos de seguridad (implícita)

## Contexto

El tráfico cruza desde cinco emplazamientos remotos hacia el centro. Los stakeholders declaran
preocupación por atacantes externos *e internos*.

## Decisión

Exponer el detalle sobre HTTP, según indica el estereotipo «http_endpoint». La arquitectura no
incorpora componentes de autenticación, autorización, cifrado, *gateway* ni cortafuegos, y los
enlaces no indican canal protegido.

## Status

Aceptada por omisión: no hay evidencia arquitectónica de decisión en contrario.

## Consecuencias

- **(−)** **Confidencialidad.** El tráfico entre regiones y centro es observable por cualquiera
  con acceso al camino de red.
- **(−)** **Integridad y autenticidad.** Nada impide publicar un evento sísmico falso en el bus
  ni alterar la respuesta de detalle. En un sistema de alerta, una alerta falsa inyectada
  produce evacuaciones injustificadas y erosiona la confianza que hace efectivas a las alertas
  verdaderas. Incumple E4 y, por esa vía, C1.
- **(−)** **Autorización.** Cualquier proceso que alcance la red puede suscribirse al bus y
  recibir el flujo completo de eventos.
- **(−)** **No repudio y *accountability*.** Sin identidad por componente ni registro de
  acciones, una acción interna indebida no es atribuible. El *concern* de atacante interno queda
  sin ninguna barrera. Incumple E5.

## Veredicto de la evaluación

**debe reconsiderarse.** C4 no está atendido por ninguna decisión arquitectónica. Origina R-07 y
R-08.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
