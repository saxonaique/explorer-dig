# Índice documental — Génesis DIG

**Repositorio:** `saxonaique/explorer-dig`  
**Responsable documental:** ChatGPT  
**Dirección científica:** JMPR

Este índice describe la organización actual del repositorio. No implica que todos los experimentos estén reproducidos o validados.

## Código fundacional

- [DIG_Explorer_v1/](../DIG_Explorer_v1/README.md): paquete original del Explorer v1.0.
- [dig_core_v1.py](../DIG_Explorer_v1/dig_core_v1.py): motor Core fundacional.
- [dig_explorer.py](../DIG_Explorer_v1/dig_explorer.py): motor Explorer fundacional.

Estos motores se conservan como originales. Las campañas comparativas deben identificar expresamente cuál de ellos utilizan y no confundirlos con versiones experimentales posteriores.

## Nueva línea experimental — Campo informacional celular

- [Prototipo 0.1](../experiments/field_cellular/README.md): matriz de celdas autónomas con estado, memoria, entropía DIG provisional e interacción local.
- [Motor del campo](../experiments/field_cellular/field.py): implementación ajustable con ventanas de observación y snapshots.
- [Tests iniciales](../experiments/field_cellular/test_field.py): pruebas de dimensiones, reproducibilidad, evolución y límites numéricos.
- [Informe de diseño 001](CAMPO_INFORMACIONAL_CELULAR_001.md): objetivo, método, decisiones provisionales, límites y estado.
- [Experimento lógico 001](EXPERIMENTO_LOGICO_001.md): comparación de OR, AND y XOR en constitución recursiva de nuevas células.
- [Experimento lógico 002](EXPERIMENTO_LOGICO_002.md): permanencia condicionada por la novedad de los resultados; comparación de supervivencia de poblaciones OR, AND y XOR.
- [Experimento lógico 003](EXPERIMENTO_LOGICO_003.md): distribución de la producción de novedades entre células vivas y a lo largo de toda la historia de una población XOR.
- [Experimento lógico 004](EXPERIMENTO_LOGICO_004.md): intervención mediante retirada aleatoria o selectiva de productores para evaluar la resiliencia de la población XOR.
- [Campo espacial 001](EXPERIMENTO_CAMPO_ESPACIAL_001.md): integración experimental de movilidad, atracción, repulsión, interacción local y constitución espacial de nuevas células.
- [Auditoría del campo espacial 001](AUDITORIA_CAMPO_ESPACIAL_001.md): reproducción de diez semillas, ejecución de los cinco tests y controles para aislar el efecto de atracción y repulsión.
- [Observación de evolución temporal 002](OBSERVACION_EVOLUCION_CAMPO_ESPACIAL_002.md): seguimiento paso a paso de diez semillas; crecimiento, consolidación espacial, actividad tras alcanzar el límite y novedades XOR que el motor actual descarta.
- [Motor espacial 0.1](../experiments/field_cellular/spatial_field.py): variante móvil e independiente del motor matricial original.
- [Tests del motor espacial](../experiments/field_cellular/test_spatial_field.py): pruebas de reproducibilidad, límites espaciales, coherencia de población y componentes.
- [Experimento lógico 005](EXPERIMENTO_LOGICO_005.md): retirada repetida del 10 %, 25 % y 50 % de productores, comparada con retiradas aleatorias, para medir resiliencia bajo presión creciente.\n- [Trazabilidad informacional 001](EXPERIMENTO_TRAZABILIDAD_INFORMACIONAL_001.md): seguimiento de contribuciones informacionales de origen a través de interacciones XOR y componentes espaciales en una población fija.\n- [Script de trazabilidad](../experiments/field_cellular/track_information_lineage.py): ejecución reproducible de la campaña de población fija y seguimiento de procedencias.\n- [Comparación de mecanismos informacionales 001](COMPARACION_MECANISMOS_INFORMACIONALES_001.md): comparación de referencia entre intercambio XOR completo, intercambio parcial y acoplamiento informacional al movimiento.\n- [Script comparativo](../experiments/field_cellular/compare_fixed_field_variants.py): implementación reproducible de las cuatro variantes de población fija.\n- [Observación prolongada 002](OBSERVACION_PROLONGADA_CAMPO_002.md): seguimiento comparativo hasta 1.200 pasos con las mismas diez semillas, sin modificar las reglas.

Esta línea no modifica ni sustituye los motores fundacionales del Explorer. Los experimentos lógicos 001 y 002 son simulaciones exploratorias independientes del motor matricial; sus reglas son provisionales y no constituyen principios DIG.

## Protocolos y gestión

- [Protocolo de documentación de Génesis DIG](PROTOCOLO_DOCUMENTACION_GENESIS_DIG.md): estados de evidencia, conservación de versiones y flujo documental.
- [Plantilla experimental maestra](PLANTILLA_EXPERIMENTAL_GENESIS_DIG.md): estructura común para diseñar y documentar experimentos.

## Comparativa 001 — Core vs Explorer

- [Auditoría preliminar GDIG-101/102](AUDITORIA_PRELIMINAR_GDIG101_102.md): hallazgos, límites de evidencia y próximos pasos de reproducción.
- [Correspondencia óptima GDIG-102 — transcripción comunicada (JSON)](GDIG102_distancia_correspondencia_optima_comunicado.json): diez pares por motor con distancias directas, óptimas y permutaciones comunicadas.
- [Resultados estructurados GDIG-101/102 (JSON)](GDIG101_102_reproduccion_resultados.json): diez registros GDIG-101 con matrices de slots de ambos motores y resumen comunicado de GDIG-102.
- [Resumen tabular GDIG-101/102 (CSV)](GDIG101_102_reproduccion_resultados.csv): métricas resumidas por condición y semilla.

**Estado documental:** los archivos JSON y CSV de la Comparativa 001 están presentes en el repositorio. Las señales originales CSV de GDIG-101 todavía no constan en el árbol inspeccionado. Las medias de distancias directas y óptimas del análisis de correspondencia GDIG-102 se han comprobado aritméticamente desde la transcripción del contenido comunicado por JMPR; esta transcripción no sustituye al JSON original. La fórmula, el script y la optimalidad global de las permutaciones siguen pendientes de auditoría independiente. No debe confundirse una comprobación aritmética con una reproducción experimental.

## Organización prevista para nuevos materiales

- `docs/`: protocolos, índices, auditorías e informes.
- `experiments/`: scripts y definiciones de campañas cuando se incorporen.
- `results/`: resultados derivados, tablas y figuras cuando se incorporen.
- `data/`: entradas y datasets, con procedencia y licencias documentadas.
- `archive/`: materiales históricos que deban conservarse sin mezclarlos con versiones activas.

Las carpetas previstas no se crean vacías ni se mueven archivos por anticipado. Cada incorporación debe responder a una campaña concreta y mantener trazabilidad.

---

**Regla de integridad:** no mover ni sobrescribir motores originales, preregistros o resultados históricos sin una razón documentada. Los datos no se modifican para ajustarlos a la teoría.

## Cierre de construcción y programa experimental A–D

- [Archivo consolidado de la fase de construcción](ARCHIVO_CONSOLIDADO_CAMPO_INFORMACIONAL_001.md): reúne motores, campañas, resultados comunicados, conclusiones y límites; distingue resultados reproducibles de antecedentes provisionales.
- [Registro crítico de perturbaciones](REGISTRO_CRITICO_PERTURBACION_001.md): conserva las pruebas preliminares y documenta por qué sus cifras no se consideran validadas.
- [Programa experimental A–D](PLAN_EXPERIMENTAL_CAMPO_A_B_C_D_001.md): segunda transformación informacional, amplificación de fluctuaciones, retroacción y aparición de configuraciones localizadas persistentes.

**Estado:** fase de construcción básica cerrada operativamente. Comienza la fase de experimentos dirigidos. XOR permanece como referencia; los motores originales no se modifican.

## Etapa A — segunda transformación informacional

- [Experimento A-001: transformación contextual](EXPERIMENTO_A_001_TRANSFORMACION_CONTEXTUAL.md): comparación de XOR con mayoría contextual local, contexto aleatorio y contexto local congelado; diez semillas, 1.200 pasos.
- [Código reproducible](../experiments/field_cellular/experiment_A_context_transform.py): implementación de las cuatro reglas y controles emparejados.
- [Resultados por semilla y agregados](../results/field_cellular/experiment_A_001.json): métricas de diversidad, distancias Hamming, entropía binaria por bit y controles de trayectorias espaciales.

## Etapa B — respuesta de fluctuaciones

- [Experimento B-001: perturbación y modulación periódica](EXPERIMENTO_B_001_RESPUESTA_FLUCTUACIONES.md): comparación de propagación/amortiguación de una perturbación de dos bits bajo XOR y CTX-LOCAL, más barrido de periodos para una mezcla modulada entre transformaciones.
- [Código reproducible](../experiments/field_cellular/experiment_B_fluctuation_response.py): clonación de ramas control/intervención y controles de trayectorias espaciales idénticas.

- [Experimento A-002: robustez del contexto](EXPERIMENTO_A_002_ROBUSTEZ_CONTEXTO.md): barrido de ocho radios contextuales para comprobar la estabilidad de la coherencia local.
- [Código del barrido de radios](../experiments/field_cellular/experiment_A_context_radius_sweep.py): extensión reproducible del experimento A-001.

## Etapa B — ganancia continua y modulación periódica

- [Experimento B-002: ganancia continua](EXPERIMENTO_B_002_GANANCIA_CONTINUA.md): respuesta de una perturbación de dos bits bajo ganancia constante y periódica, con diez semillas y ramas control/intervención emparejadas.
- [Código reproducible](../experiments/field_cellular/experiment_B_continuous_gain.py): agenda espacial compartida y modulación de la probabilidad de actualización de cada bit.
- [Resultados por semilla y agregados](../results/field_cellular/experiment_B_002.json): evolución temporal, diferencias finales y separación entre grupo intervenido y exterior.

- [Experimento B-003: validación independiente](EXPERIMENTO_B_003_VALIDACION_INDEPENDIENTE.md): 20 semillas nuevas, tres amplitudes y nueve periodos; no confirma una frecuencia resonante estable.
- [Código reproducible B-003](../experiments/field_cellular/experiment_B_validation_fresh_seeds.py) y [resultados completos](../results/field-cellular/experiment_B_003.json).

## Cierre de B y comienzo de C

- [Experimento B-003: validación independiente](EXPERIMENTO_B_003_VALIDACION_INDEPENDIENTE.md): 20 semillas nuevas, nueve periodos y tres amplitudes; la banda resonante no se reproduce de forma estable.
- [Código B-003](../experiments/field_cellular/experiment_B_validation_fresh_seeds.py) y [resultados completos](../results/field-cellular/experiment_B_003.json).
- [Experimento C-001: retroacción local](EXPERIMENTO_C_001_RETROACCION_LOCAL.md): la actividad informacional deja una huella local que modula la atracción y reorganiza los encuentros posteriores.
- [Código C-001](../experiments/field_cellular/experiment_C_local_backreaction.py) y [resultados agregados](../results/field-cellular/experiment_C_001.json).

## Etapa D — configuraciones localizadas

- [Experimento D-001: configuraciones localizadas](EXPERIMENTO_D_001_CONFIGURACIONES_LOCALIZADAS.md): comparación de XOR y CTX-LOCAL, con y sin retroacción, para evaluar coherencia informacional, persistencia espacial y acoplamiento entre mecanismos.
- [Código reproducible D-001](../experiments/field_cellular/experiment_D_localized_configurations.py) y [resultados agregados por tiempo](../results/field-cellular/experiment_D_001.json).

- [Experimento D-002: retroacción específica frente a pulsos aleatorios](EXPERIMENTO_D_002_RETROACCION_ESPECIFICA.md): validación con 20 semillas nuevas; muestra que la señal genérica de actividad organiza el espacio, pero aún no se demuestra una retroacción específica de la información.
- [Código D-002](../experiments/field_cellular/experiment_D_information_specific_feedback.py) y [resultados agregados](../results/field-cellular/experiment_D_002.json).

- [Experimento D-003: retroacción por novedad](EXPERIMENTO_D_003_NOVEDAD_INFORMACIONAL.md): 20 semillas nuevas; el criterio binario de novedad no activa suficiente retroacción y no supera al control de pulsos aleatorios.
- [Código D-003](../experiments/field_cellular/experiment_D_novelty_feedback.py) y [resultados agregados](../results/field-cellular/experiment_D_003.json).

## Estado consolidado del programa A–D

- [Estado del programa A–D y decisiones de investigación](ESTADO_CAMPO_INFORMACIONAL_A_B_C_D_001.md): resumen de resultados, límites, decisiones y siguiente etapa D-004.

- [Experimento D-004: candidatos a proto-objetos](EXPERIMENTO_D_004_PROTOOBJETOS.md): 8 de 10 semillas producen configuraciones informacionalmente coherentes, diferenciadas del exterior y persistentes durante al menos 400 pasos.
- [Código reproducible D-004](../experiments/field_cellular/experiment_D_object_candidates.py) y [resultados](../results/field-cellular/experiment_D_004.json).


## Auditoría y continuidad posterior a D-004

- [Registro de estado y auditoría crítica del campo 001](REGISTRO_ESTADO_Y_AUDITORIA_CAMPO_001.md): revisión estática de D-004, discrepancia en la duración mínima, análisis del sesgo de consenso de CTX-LOCAL, controles críticos y estado de verificación de D-005 a D-010. No presenta como reproducidos resultados que aún carecen de scripts y datos archivados.
