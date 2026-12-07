# ADR-15. Enrutamiento geográfico en el broker con verificación local y cobertura revisada

## Contexto

R-03 (regla replicada) y R-10 (zonas sin cobertura); TP-02.

## Decisión

El broker enruta por zona del epicentro; el suscriptor mantiene la verificación local con
criterio *fail-safe* (ante duda, alerta). El radio pasa a configuración centralizada y
versionada, y se agregan suscriptores en las zonas descubiertas.

## Status

Propuesta. Obsoleta ADR-03; conserva NR-03.

## Consecuencias

- **(+)** Doble barrera contra falsos negativos; cambiar el radio es un solo cambio auditable;
  cierra R-10.
- **(−)** El broker deja de ser genérico; aumentan los falsos positivos (el error preferible).

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
