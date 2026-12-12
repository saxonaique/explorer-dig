# Experimento D-003 — retroacción activada por novedad informacional

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** field-cellular-prototype-001  
**Estado:** prueba exploratoria con 20 semillas nuevas; la novedad binaria no genera una señal suficiente.

## 1. Pregunta

¿Puede la retroacción depender de la aparición de una configuración informacional nueva en el vecindario, en lugar de activarse por cualquier interacción?

## 2. Definición de novedad

Después de aplicar CTX-LOCAL a una pareja, el resultado se considera novedoso si no coincide exactamente con el estado de ninguna tercera célula situada a menos de 0,13 del punto medio de la interacción. Si es novedoso, se genera un pulso de 0,01.

Se comparan:
- Sin retroacción efectiva: el pulso se registra, pero no modifica el movimiento.
- Pulso genérico: cada interacción genera un pulso en la célula receptora.
- Pulso por novedad: solo una configuración localmente nueva genera pulso en la receptora.
- Pulso por novedad aleatorio: el mismo evento novedoso genera el pulso en una célula aleatoria.

## 3. Diseño

- 20 semillas nuevas: 201–220.
- 40 células, 16 bits, población fija.
- 1.200 pasos.
- CTX-LOCAL en todas las variantes.
- Retroacción de ganancia 1, disipación 0,95 y difusión 0,05.
- Se mantienen los mismos radios y reglas de movimiento e interacción.

## 4. Resultados al paso 1.200

Medias de veinte semillas:

| Condición | Componentes | Jaccard | Hamming dentro | Hamming fuera | Actividad media | Tasa de novedad |
|---|---:|---:|---:|---:|---:|---:|
| Sin retroacción efectiva | 12,05 | 0,805 | 0,150 | 7,692 | 0,048 | 7,9 % |
| Pulso genérico por interacción | 11,10 | 0,842 | 0,154 | 7,796 | 0,614 | 7,7 % |
| Pulso solo por novedad | 11,85 | 0,814 | 0,159 | 7,749 | 0,049 | 7,9 % |
| Pulso por novedad aleatorio | 12,00 | 0,813 | 0,149 | 7,734 | 0,047 | 7,8 % |

La tasa de novedad es baja: aproximadamente una de cada trece interacciones produce un estado que no está presente exactamente en las células vecinas según este criterio.

El pulso genérico por interacción mantiene una actividad de campo elevada y produce más agrupación y persistencia. El pulso por novedad apenas se separa de los controles.

## 5. Interpretación

1. La definición binaria de novedad es demasiado restrictiva o poco frecuente para sostener la retroacción con esta intensidad.
2. El resultado no demuestra que la novedad informacional sea irrelevante. Demuestra que este detector concreto no genera suficiente señal.
3. El pulso genérico sigue siendo eficaz, pero no identifica qué propiedad de la información debe retroactuar.
4. El control de pulsos aleatorios muestra que la mera existencia de una actividad local puede organizar el movimiento sin estar vinculada a la novedad.

## 6. Veredicto

**No se ha demostrado una retroacción específica basada en novedad informacional.** El mecanismo genérico de actividad organiza el espacio, pero el criterio binario de novedad no reproduce ese efecto.

La siguiente formulación debe medir novedad de forma continua: distancia respecto al repertorio local, rareza temporal y persistencia de una configuración, en lugar de preguntar solo si el estado exacto ya existe o no.

## 7. Artefactos

- Código reproducible: experiments/field-cellular/experiment_D_novelty_feedback.py.
- Resultados por semilla y snapshots: results/field-cellular/experiment_D_003.json.

**Integridad:** no se modificaron los motores originales de Explorer.
