# ADR-03. Filtrado del interés geográfico en el suscriptor

## Contexto

Alguien debe evaluar si el epicentro está a menos de 500 km.

## Decisión

Todos reciben todos los eventos y cada suscriptor aplica la regla con su coordenada.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** Broker genérico; la región decide de forma autónoma.
- **(−)** Regla replicada en cinco componentes: una divergencia produce un falso negativo
  silencioso (C1) y cambiar el radio exige cinco despliegues.
- **(−)** Cada nodo recibe el 100 % del tráfico; crece con *N* × eventos (C3).

## Veredicto de la evaluación

**aceptable.** Defendible, pero no debe ser la única barrera (R-03).

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
