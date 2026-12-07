# ADR-17. Registro de auditoría inmutable y detección de anomalías

## Contexto

R-08: la autenticación detiene al externo, no al interno legítimo.

## Decisión

Registro de solo anexado, en el sitio árbitro y bajo administración separada, de toda
publicación, cambio de datos o configuración y acceso sensible; detección de anomalías y límites
de tasa por identidad.

## Status

Propuesta. Obsoleta la parte de auditoría de ADR-09.

## Consecuencias

- **(+)** Cierra R-08 (E5): un interno no puede borrar su rastro.
- **(−)** El registro es un activo sensible más y las alarmas tienen falsos positivos.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
