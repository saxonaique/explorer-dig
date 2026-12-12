# Experimento D-002 — ¿la retroacción debe depender del cambio informacional?

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** field-cellular-prototype-001  
**Estado:** validación independiente con 20 semillas nuevas.

## 1. Pregunta

D-001 mostró que CTX-LOCAL genera coherencia informacional, pero su retroacción basada en la cantidad de bits modificados era casi nula. ¿Se debe a que la información cambia poco, o basta con que ocurra una interacción para dejar una huella en el campo?

## 2. Diseño

- 20 semillas nuevas: 101–120.
- 40 células, 16 bits, población fija, 1.200 pasos.
- Transformación CTX-LOCAL en todas las condiciones.
- Ganancia de retroacción 1, disipación 0,95 y difusión 0,05.
- Se comparan cuatro condiciones:
  1. Sin retroacción, pulso proporcional a bits cambiados.
  2. Retroacción con pulso proporcional a bits cambiados: 0,02 × bits cambiados/16.
  3. Retroacción con pulso fijo 0,01 en la célula receptora de cada interacción.
  4. Retroacción con pulso fijo 0,01 en una célula aleatoria, independiente de las células que interactúan.

El cuarto caso es el control decisivo: conserva la cantidad de actividad inyectada, pero rompe su asociación espacial con la interacción informacional.

## 3. Resultados al paso 1.200

Medias de veinte semillas:

| Condición | Componentes | Jaccard de grupos | Hamming dentro | Hamming fuera | Actividad media | Interacciones internas acumuladas |
|---|---:|---:|---:|---:|---:|---:|
| Sin retroacción, pulso por cambio | 13,35 | 0,819 | 0,045 | 7,678 | 0,010 | 67,2 % |
| Retroacción, pulso por cambio | 13,30 | 0,822 | 0,107 | 7,652 | 0,010 | 67,5 % |
| Retroacción, pulso por interacción | 11,65 | 0,864 | 0,044 | 7,687 | 0,607 | 73,1 % |
| Retroacción, pulso aleatorio | 11,35 | 0,860 | 0,068 | 7,688 | 0,599 | 73,0 % |

Con el pulso por interacción:
- El número de componentes disminuye respecto al control en 17 de las 20 semillas; en las otras tres permanece igual.
- El Jaccard de grupos aumenta en las 20 semillas.
- La coherencia informacional local se conserva: Hamming dentro de grupos 0,044, frente a 7,687 entre grupos.

El pulso aleatorio produce resultados muy parecidos al pulso asociado a la interacción. No aparece una ventaja clara por depositar la señal precisamente en la célula receptora.

## 4. Interpretación

1. Una señal de actividad que no desaparece cuando la transformación cambia pocos bits permite que la retroacción espacial siga actuando.
2. La coherencia informacional de CTX-LOCAL se conserva mientras el campo desarrolla agrupaciones más persistentes.
3. Sin embargo, el control de pulsos aleatorios produce casi el mismo efecto espacial. Por tanto, esta campaña no demuestra que la retroacción esté utilizando información específica de la interacción. Demuestra que un campo de actividad local, incluso alimentado aleatoriamente, puede modificar la organización espacial.
4. La transformación CTX-LOCAL aporta la coherencia informacional; la variable de actividad aporta organización espacial. Todavía no hemos demostrado que ambas estén acopladas de una forma específicamente informacional.

## 5. Veredicto

**Resultado positivo para la coexistencia de coherencia local y persistencia espacial, pero negativo para la afirmación de que la retroacción ensayada sea específica de la información.**

La diferencia entre pulso por interacción y pulso aleatorio es pequeña. No debemos describir el resultado como una retroacción informacional demostrada. El mecanismo actual puede estar funcionando como una realimentación genérica de actividad espacial.

## 6. Próximo paso

La siguiente prueba debe sustituir el pulso genérico por una señal informacional más selectiva: por ejemplo, que el campo responda a la aparición de una configuración nueva en su vecindad, y no simplemente a cualquier interacción. Se comparará con un control de pulsos aleatorios de igual intensidad.

Así podremos comprobar si la novedad informacional, y no solo la actividad, puede modificar el campo y sostener configuraciones localizadas.

## 7. Artefactos

- Código reproducible: experiments/field_cellular/experiment_D_information_specific_feedback.py.
- Resultados por semilla y agregados: results/field-cellular/experiment_D_002.json.

**Integridad:** no se modificaron los motores originales de Explorer.
