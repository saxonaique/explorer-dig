# Experimento A-002 — robustez frente al radio del contexto

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** campaña exploratoria; diez semillas por radio.

## Objetivo

Comprobar si la coherencia informacional local observada en A-001 depende de un valor muy concreto del radio contextual o si persiste al cambiar la escala de influencia del campo local.

## Método

Se conserva la transformación CTX-LOCAL de A-001 y se modifica únicamente el radio usado para seleccionar las terceras células que forman el contexto. Se mantienen:
- 40 células, 16 bits, población fija.
- Las mismas diez semillas.
- 1.200 pasos.
- Movimiento, encuentros, selección de objetivo y regla de mayoría sin cambios.
- El Hamming de parejas próximas se mide siempre con el radio de interacción 0,13, independientemente del radio contextual.

Se exploran radios contextuales 0,04; 0,06; 0,10; 0,13; 0,18; 0,25; 0,35 y 0,50.

## Resultados

Medias de diez semillas:

| Radio contextual | Estados únicos | Hamming global | Hamming parejas próximas (<0,13) | Hamming parejas lejanas (≥0,13) | Entropía binaria media |
|---:|---:|---:|---:|---:|---:|
| 0,04 | 11,2 | 6,864 | 0,219 | 7,790 | 0,872 |
| 0,06 | 10,8 | 6,949 | 0,202 | 7,889 | 0,879 |
| 0,10 | 10,4 | 6,743 | 0,158 | 7,662 | 0,859 |
| 0,13 | 10,5 | 6,808 | 0,194 | 7,728 | 0,865 |
| 0,18 | 8,9 | 6,116 | 0,109 | 6,948 | 0,789 |
| 0,25 | 7,1 | 4,970 | 0,003 | 5,654 | 0,661 |
| 0,35 | 7,0 | 2,986 | 0,012 | 3,404 | 0,410 |
| 0,50 | 4,4 | 0,976 | 0,005 | 1,112 | 0,166 |

Para radios entre 0,04 y 0,18, la coherencia entre parejas próximas es muy alta, mientras que las parejas lejanas mantienen diferencias importantes. A partir de 0,25 se reduce también la diferencia entre células lejanas: el contexto empieza a comportarse como una influencia más global. Con radio 0,50, la población está casi completamente homogeneizada.

## Interpretación

1. El efecto de coherencia espacial no aparece solo en el radio 0,13 utilizado en A-001: se mantiene en un intervalo amplio de radios contextuales.
2. El radio controla el alcance de la organización informacional. Con contexto pequeño o intermedio se conserva una separación entre vecindad y distancia; con contexto amplio se extiende la homogeneización a toda la población.
3. No se observa un umbral crítico preciso en esta exploración. El cambio entre comportamiento local y global parece gradual.
4. La transformación contiene una regla de mayoría; por ello, el resultado es una propiedad de esta dinámica experimental, no evidencia de una ley física universal.

## Veredicto

**La señal de coherencia local de A-001 es robusta en un intervalo de radios.** El contexto espacial no solo cambia la intensidad de la convergencia: también determina si la coherencia queda localizada o se vuelve global.

A puede considerarse suficientemente caracterizada para pasar a estudiar fluctuaciones, conservando el radio 0,13 como referencia y el barrido como control de sensibilidad.

## Artefacto

Código: `experiments/field_cellular/experiment_A_context_radius_sweep.py`.

**Integridad:** no se modificaron los motores originales.
