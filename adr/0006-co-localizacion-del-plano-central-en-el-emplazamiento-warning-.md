# ADR-06. Co-localización del plano central en el emplazamiento Warning Center

## Contexto

Los componentes centrales deben desplegarse en algún sitio físico.

## Decisión

Notificador, mensajería y *Datos Sismos* en un mismo emplazamiento.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Baja latencia interna y operación simple.
- **(−)** Fallo de causa común: un corte, incendio o *sismo* en el sitio deja sin servicio a
  todo el país, justo cuando se necesita (incumple E7).
- **(−)** Anula la independencia que cualquier redundancia requiere.

## Veredicto de la evaluación

**debe reconsiderarse.** Riesgo de mayor severidad (R-06): bloquea C1, C2 y C3.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
