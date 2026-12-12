# Experimento B-003 — validación independiente de la modulación periódica

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** field-cellular-prototype-001  
**Estado:** validación independiente ejecutada; no confirma una frecuencia resonante estable.

## 1. Objetivo

Comprobar si la señal observada en B-002 alrededor de los periodos 40–80 se reproduce con semillas que no participaron en el descubrimiento y si el máximo se mantiene al variar la amplitud de la modulación.

## 2. Diseño

- 20 semillas nuevas: 101–120.
- 40 células, 16 bits, población fija.
- 400 pasos previos con movimiento original y XOR completo.
- Perturbación de dos bits en una célula del grupo espacial mayor.
- 1.280 pasos posteriores.
- Control e intervención comparten exactamente la agenda espacial de encuentros, receptores y números aleatorios por bit.
- Ganancia constante de referencia: 0,35.
- Amplitudes periódicas: 0,15; 0,30; 0,45.
- Periodos: 30, 40, 50, 60, 70, 80, 90, 100 y 120 pasos.

La métrica principal es el número total de bits distintos entre la simulación intervenida y su control al final de la campaña.

## 3. Resultados

La ganancia constante 0,35 produjo una media de **9,25 bits diferentes** al final (rango 6–15) en las 20 semillas nuevas.

Mejores periodos por amplitud:

| Amplitud | Periodo con mayor respuesta | Diferencias medias finales | Otras respuestas cercanas |
|---:|---:|---:|---|
| 0,15 | 60 | 9,80 | T=120: 9,60; T=100: 9,55 |
| 0,30 | 120 | 9,75 | T=100: 9,70; T=90: 9,55 |
| 0,45 | 120 | 10,05 | T=60: 9,95; T=80: 9,45 |

La respuesta no selecciona una frecuencia única. El máximo se desplaza al cambiar la amplitud. Para amplitud 0,30, el periodo 80 produjo 8,90 bits, por debajo de la referencia constante (9,25); para amplitud 0,45, T=60 y T=120 quedaron ligeramente por encima.

## 4. Evolución temporal de la referencia constante

La diferencia media bajo ganancia constante 0,35 fue:
- Paso 100: 7,50 bits.
- Paso 200: 8,40 bits.
- Paso 400: 8,50 bits.
- Paso 800: 8,60 bits.
- Paso 1.280: 9,25 bits.

La dispersión entre semillas sigue siendo apreciable. Además, la referencia constante de esta campaña nueva (9,25) es mayor que la referencia de la campaña de descubrimiento B-002 (7,70). Esto demuestra que las cifras de una campaña pequeña dependen sensiblemente de las semillas.

## 5. Veredicto

**La señal preliminar de B-002 no se reproduce como una banda resonante estable.**

La modulación periódica puede alterar modestamente la respuesta a la perturbación, pero:
1. no aparece un periodo óptimo común a todas las amplitudes;
2. el máximo se desplaza al variar la amplitud;
3. las diferencias frente a la ganancia constante son pequeñas;
4. la referencia constante cambia entre campañas.

Por tanto, no hay base para afirmar resonancia paramétrica. B queda como resultado negativo respecto a la hipótesis fuerte de una frecuencia resonante estable, aunque se conserva la observación de que la modulación puede modificar la persistencia y propagación de diferencias.

## 6. Decisión de investigación

No seguiremos ajustando periodos para perseguir un máximo. Eso correría el riesgo de optimizar el resultado a posteriori. Se cierra esta línea de resonancia en su formulación actual.

El siguiente paso será C: introducir retroacción informacional sobre una variable dinámica del campo, con control emparejado, y comprobar si la historia de las interacciones modifica causalmente encuentros futuros.

## 7. Artefactos

- Código reproducible: experiments/field_cellular/experiment_B_validation_fresh_seeds.py.
- Resultados por semilla y condición: results/field_cellular/experiment_B_003.json.

**Integridad:** no se modificaron los motores originales ni la dinámica espacial de referencia.
