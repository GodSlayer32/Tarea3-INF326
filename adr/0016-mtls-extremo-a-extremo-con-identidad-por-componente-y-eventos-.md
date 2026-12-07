# ADR-16. mTLS extremo a extremo con identidad por componente y eventos firmados

## Contexto

R-07: cualquiera con acceso de red puede inyectar o leer eventos (SP-08).

## Decisión

mTLS en todos los enlaces, identidad por componente, autorización de mínimo privilegio (solo el
notificador publica) y firma de cada evento en origen, verificada por el suscriptor.

## Status

Propuesta. Obsoleta ADR-07.

## Consecuencias

- **(+)** Cierra R-07 (E4), incluso con el broker comprometido; habilita el no repudio.
- **(−)** Milisegundos de latencia y riesgo de certificados expirados (rotación automática).

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
