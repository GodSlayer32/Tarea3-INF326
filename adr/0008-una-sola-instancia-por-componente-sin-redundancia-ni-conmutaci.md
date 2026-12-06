# ADR-08. Una sola instancia por componente, sin redundancia ni conmutación (implícita)

## Contexto

El objetivo de disponibilidad es 99,9997 % y se declara expectativa de tolerancia a fallos.

## Decisión

El diagrama representa exactamente una instancia de cada componente y un nodo por emplazamiento.
No se representan réplicas, repuestos (*hot*, *warm* o *cold spares*) ni mecanismos de
conmutación.

## Status

Aceptada por omisión.

## Consecuencias

- **(−)** La cadena de alerta es una serie de puntos únicos de fallo. Por §5.2 el objetivo C2
  exige MTBF del orden de décadas por componente: es inalcanzable.
- **(−)** No hay tolerancia a fallos en ningún sentido operativo: la caída de cualquier elemento
  detiene su parte del servicio. Incumple E2 y C3.
- **(−)** Tampoco hay margen para mantenimiento no disruptivo. Aunque el enunciado excluye el
  mantenimiento del cómputo de *uptime*, cada ventana es un intervalo en que el país queda sin
  alerta temprana, lo que es inaceptable bajo C1.

## Veredicto de la evaluación

**debe reconsiderarse.** Origina R-02, el riesgo que bloquea aritméticamente el cumplimiento de
C2.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
