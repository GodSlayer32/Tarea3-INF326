# ADR-15. Enrutamiento geográfico en el broker con verificación local y cobertura revisada

## Contexto

R-03 (regla replicada cinco veces) y R-10 (brechas de cobertura de §6), junto con el *trade-off*
TP-02.

## Decisión

Tres medidas complementarias. Primera, el broker enruta por zona geográfica (por ejemplo
mediante *geohash* del epicentro), de modo que cada suscriptor reciba sólo lo plausible.
Segunda, el suscriptor mantiene su verificación local como segunda barrera, con criterio *fail-
safe*: ante duda o metadato ausente, procesa el evento en lugar de descartarlo. Tercera, el
radio de interés deja de estar incrustado en el código y pasa a ser configuración versionada y
distribuida desde una fuente única, previa revisión explícita de la cobertura territorial, que
debe incorporar suscriptores en las zonas identificadas en la tabla 7.

## Status

Propuesta. Obsoleta ADR-03; preserva NR-03.

## Consecuencias

- **(+)** Defensa en profundidad: un fallo del enrutamiento no produce falso negativo porque la
  verificación local lo respalda, y viceversa. Cierra R-03.
- **(+)** Cambiar el radio pasa a ser una operación de configuración auditable y atómica, en vez
  de cinco despliegues coordinados.
- **(+)** La revisión de cobertura cierra R-10, que ninguna otra decisión aborda.
- **(−)** El broker deja de ser genérico: incorpora conocimiento del dominio y se vuelve más
  difícil de sustituir.
- **(−)** El criterio *fail-safe* aumenta los falsos positivos, que son el error preferible en
  un sistema *safety-critical*.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
