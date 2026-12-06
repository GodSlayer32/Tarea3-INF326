# ADR-17. Registro de auditoría inmutable y detección de anomalías

## Contexto

R-08: el *concern* C4 nombra explícitamente al atacante interno, y ninguna decisión vigente lo
atiende. La autenticación de ADR-16 detiene al externo, no al interno legítimo.

## Decisión

Registrar en un almacén de solo anexado, alojado en el sitio árbitro y bajo control
administrativo separado, toda publicación de evento, toda modificación del detalle, todo cambio
de configuración y todo acceso a datos sensibles, con identidad del actor, marca de tiempo y
resultado. Añadir detección de anomalías sobre ese flujo: eventos fuera de secuencia temporal,
tasas de publicación atípicas, consultas desde identidades inhabituales y límites de tasa por
identidad.

## Status

Propuesta. Complementa ADR-16; obsoleta la parte de auditoría de ADR-09.

## Consecuencias

- **(+)** Satisface E5 y cierra R-08. La separación administrativa es lo que impide que un
  interno con privilegios borre su propio rastro.
- **(+)** Habilita el no repudio y el análisis posterior a incidentes.
- **(−)** El registro acumula datos sensibles y se convierte él mismo en un activo que proteger.
- **(−)** La detección de anomalías genera falsos positivos que requieren atención operativa.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
