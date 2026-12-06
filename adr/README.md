# Registro de decisiones de arquitectura (ADR)

Sistema de alerta temprana de sismos. INF326, Tarea 3.

Las decisiones ADR-01 a ADR-09 son las vigentes, levantadas a partir del diagrama
de despliegue del enunciado. Las ADR-10 a ADR-18 son las que propone la evaluación
e indican, en su status, qué decisión vigente obsoletan.

## Decisiones vigentes

| ADR | Decisión | Veredicto |
| --- | --- | --- |
| [ADR-01](0001-difusion-de-eventos-mediante-publish-subscribe-con-intermediar.md) | Difusión de eventos mediante publish/subscribe con intermediario | buena. |
| [ADR-02](0002-evento-minimo-con-recuperacion-del-detalle-bajo-demanda.md) | Evento mínimo con recuperación del detalle bajo demanda | debe reconsiderarse. |
| [ADR-03](0003-filtrado-del-interes-geografico-en-el-suscriptor.md) | Filtrado del interés geográfico en el suscriptor | aceptable. |
| [ADR-04](0004-un-suscriptor-por-nodo-regional-con-una-instancia-por-region.md) | Un suscriptor por nodo regional, con una instancia por región | aceptable. |
| [ADR-05](0005-servicio-de-detalle-como-endpoint-http-unico-y-centralizado.md) | Servicio de detalle como endpoint HTTP único y centralizado | debe reconsiderarse. |
| [ADR-06](0006-co-localizacion-del-plano-central-en-el-emplazamiento-warning-.md) | Co-localización del plano central en el emplazamiento Warning Center | debe reconsiderarse. |
| [ADR-07](0007-comunicacion-sobre-http-sin-mecanismos-de-seguridad-implicita.md) | Comunicación sobre HTTP sin mecanismos de seguridad (implícita) | debe reconsiderarse. |
| [ADR-08](0008-una-sola-instancia-por-componente-sin-redundancia-ni-conmutaci.md) | Una sola instancia por componente, sin redundancia ni conmutación (implícita) | debe reconsiderarse. |
| [ADR-09](0009-ausencia-de-monitoreo-deteccion-de-fallos-y-auditoria-implicit.md) | Ausencia de monitoreo, detección de fallos y auditoría (implícita) | debe reconsiderarse. |

## Decisiones propuestas

| ADR | Decisión | Status |
| --- | --- | --- |
| [ADR-10](0010-cluster-de-mensajeria-replicado-con-quorum-sobre-tres-emplazam.md) | Clúster de mensajería replicado con quórum sobre tres emplazamientos | propuesta |
| [ADR-11](0011-plano-central-activo-activo-en-dos-zonas-geograficas-distantes.md) | Plano central activo-activo en dos zonas geográficas distantes | propuesta |
| [ADR-12](0012-evento-autocontenido-para-la-alerta-y-detalle-solo-para-enriqu.md) | Evento autocontenido para la alerta y detalle sólo para enriquecimiento | propuesta |
| [ADR-13](0013-replica-local-de-solo-lectura-del-detalle-en-cada-nodo-regiona.md) | Réplica local de solo lectura del detalle en cada nodo regional | propuesta |
| [ADR-14](0014-suscriptores-redundantes-por-region-con-deduplicacion-idempote.md) | Suscriptores redundantes por región con deduplicación idempotente | propuesta |
| [ADR-15](0015-enrutamiento-geografico-en-el-broker-con-verificacion-local-y-.md) | Enrutamiento geográfico en el broker con verificación local y cobertura revisada | propuesta |
| [ADR-16](0016-mtls-extremo-a-extremo-con-identidad-por-componente-y-eventos-.md) | mTLS extremo a extremo con identidad por componente y eventos firmados | propuesta |
| [ADR-17](0017-registro-de-auditoria-inmutable-y-deteccion-de-anomalias.md) | Registro de auditoría inmutable y detección de anomalías | propuesta |
| [ADR-18](0018-monitoreo-activo-con-heartbeat-y-conmutacion-automatica.md) | Monitoreo activo con *heartbeat* y conmutación automática | propuesta |
