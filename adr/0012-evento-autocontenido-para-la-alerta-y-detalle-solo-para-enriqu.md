# ADR-12. Evento autocontenido para la alerta y detalle sólo para enriquecimiento

## Contexto

R-01: un componente accesorio bloquea la función esencial. SP-04 identifica la frontera
evento/consulta como el punto de mayor apalancamiento del diseño.

## Decisión

Redefinir el evento publicado para que contenga todo lo necesario para emitir una alerta:
identificador, latitud, longitud, profundidad, magnitud, instante de origen y versión del
esquema. La consulta a *Datos Sismos* se conserva, pero pasa a ser posterior a la alerta y
opcional, destinada a enriquecer la información (referencia geográfica, intensidades estimadas,
revisiones del cálculo).

## Status

Propuesta. Obsoleta ADR-02; preserva NR-04.

## Consecuencias

- **(+)** Saca a *Datos Sismos* de la ruta crítica. La cadena de alerta pasa de cuatro a tres
  elementos en serie, lo que relaja el presupuesto por etapa en un 33 %. Satisface E8 mediante
  degradación planificada.
- **(+)** Elimina un viaje de ida y vuelta por la WAN del tiempo de alerta, que es la magnitud
  crítica de un sistema de alerta temprana.
- **(+)** Suprime el *fan-in* sincrónico del instante posterior al sismo y cierra R-05.
- **(−)** Aumenta el tamaño del mensaje en unas pocas decenas de bytes y acopla ligeramente a
  publisher y suscriptores mediante el esquema del evento; el campo de versión acota ese
  acoplamiento.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
