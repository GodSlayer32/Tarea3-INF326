# ADR-06. Co-localización del plano central en el emplazamiento Warning Center

## Contexto

Los tres componentes no regionales deben desplegarse en algún lugar físico. El diagrama los
sitúa en nodos rotulados *Warning Center*.

## Decisión

Concentrar *Notificador Sismos*, *Messaging System* y *Datos Sismos* en el emplazamiento Warning
Center.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Latencia mínima entre componentes centrales y operación sencilla: un solo sitio que
  administrar, asegurar y respaldar.
- **(−)** Fallo de causa común. Un corte eléctrico, un incendio, un fallo de red o un sismo en
  ese emplazamiento dejan sin servicio a todo el sistema, incluidas las cinco regiones intactas.
- **(−)** En un sistema de alerta sísmica el modo de fallo está correlacionado con el fenómeno
  que el sistema debe anunciar. Incumple E7 de manera directa.
- **(−)** Invalida la hipótesis de independencia de §5.4: cualquier redundancia que se agregue
  dentro de este sitio rinde muy por debajo de lo que el cálculo ingenuo sugiere.

## Veredicto de la evaluación

**debe reconsiderarse.** Es el riesgo de mayor severidad de la evaluación (R-06), porque bloquea
simultáneamente C1, C2 y C3.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
