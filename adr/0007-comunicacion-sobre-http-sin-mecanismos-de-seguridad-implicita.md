# ADR-07. Comunicación sobre HTTP sin mecanismos de seguridad (implícita)

## Contexto

El tráfico cruza la WAN y se teme a atacantes externos e internos.

## Decisión

Detalle expuesto sobre HTTP; el diagrama no muestra autenticación, autorización, cifrado ni
*gateway*.

## Status

Aceptada por omisión.

## Consecuencias

- **(−)** Cualquiera con acceso de red puede inyectar un sismo falso (evacuación injustificada)
  o leer el flujo de eventos (E4).
- **(−)** Sin identidad por componente no hay no repudio: el atacante interno no tiene barreras
  (E5).

## Veredicto de la evaluación

**debe reconsiderarse.** C4 no está atendido (R-07, R-08).

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
