# ADR-03. Filtrado del interés geográfico en el suscriptor

## Contexto

Un sismo interesa a una región sólo si el epicentro está a menos de 500 km. Alguien tiene que
evaluar esa condición: el broker al enrutar, o cada suscriptor al recibir.

## Decisión

Todos los suscriptores reciben todos los eventos y cada uno evalúa localmente la regla del radio
contra su propia coordenada.

## Status

Aceptada e implementada.

## Consecuencias

- **(+)** El broker no necesita conocer geografía: basta una difusión simple, lo que lo mantiene
  genérico y sustituible.
- **(+)** Autonomía regional. La región no depende del centro para decidir si le concierne, lo
  que la protege de un error de configuración central.
- **(−)** La regla de negocio queda replicada en cinco componentes. Una divergencia entre
  implementaciones produce un falso negativo silencioso: una región deja de alertarse y nadie se
  entera. Choca con C1.
- **(−)** Cada nodo recibe el 100 % del tráfico aunque descarte la mayor parte. El costo crece
  con *N* × *M* (suscriptores × eventos) y afecta a C3.
- **(−)** Cambiar el radio exige modificar y redesplegar cinco componentes, sin garantía de que
  queden sincronizados.

## Veredicto de la evaluación

**aceptable.** La ubicación del filtro es defendible y aporta autonomía. Lo cuestionable es que
sea la *única* barrera y que la regla esté incrustada en cinco lugares. Origina R-03.

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
