# ADR-16. mTLS extremo a extremo con identidad por componente y eventos firmados

## Contexto

R-07: cualquier actor con acceso de red puede inyectar un sismo falso o escuchar el tráfico.
SP-08 marca este parámetro como binario.

## Decisión

Cifrar y autenticar mutuamente todos los enlaces mediante TLS con certificados de cliente
(mTLS), asignando una identidad de servicio propia a cada componente. Autorizar por identidad
con privilegio mínimo: sólo el notificador publica, sólo los suscriptores consumen, sólo las
réplicas leen el detalle. Firmar criptográficamente cada evento en origen y verificar la firma
en el suscriptor antes de emitir la alerta. Validar y canonicalizar toda entrada.

## Status

Propuesta. Obsoleta ADR-07.

## Consecuencias

- **(+)** Cierra R-07 y satisface E4. La firma protege además frente a un broker comprometido,
  porque la verificación ocurre en el extremo.
- **(+)** La identidad por componente es el prerrequisito del no repudio que ADR-17 necesita.
- **(−)** Añade *handshake* y verificación de firma a la ruta crítica, del orden de milisegundos
  (TP-03).
- **(−)** Introduce un modo de fallo nuevo y conocido: un certificado expirado detiene el
  sistema. Exige rotación automatizada y alarma con antelación suficiente.

## Veredicto de la evaluación

**propuesta**

---

Levantado en la evaluación de arquitectura de la Tarea 3 (INF326). Ver `../Informe-Tarea3-INF326.pdf`.
