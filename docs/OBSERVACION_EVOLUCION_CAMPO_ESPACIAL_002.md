# Evolución temporal del campo espacial 001 — observación 002

**Autoría:** JMPR  
**Ejecución y análisis:** ChatGPT  
**Rama:** `field-cellular-prototype-001`  
**Motor:** `experiments/field_cellular/spatial_field.py`  
**SHA auditado:** `a196f33ca0fc7c0df149262124004272a6c0e637`  
**Estado:** observación reproducida; motor sin modificaciones.

## Objetivo

Observar cómo evoluciona el campo móvil desde su estado inicial hasta después de alcanzar el límite de población. No se añaden reglas. Se registran crecimiento, actividad espacial, interacciones, energía y componentes geométricos a lo largo del tiempo.

Una segunda finalidad es comprobar si, al llegar al máximo de células, el campo se detiene o continúa evolucionando.

## Método

- Código recuperado directamente de la rama experimental, sin modificarlo.
- Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- Parámetros originales: 40 células iniciales, máximo 128, 600 pasos y valores espaciales del prototipo 0.1.
- Registro en cada paso, no solo cada 100 pasos.
- Componentes espaciales calculados con el radio diagnóstico original de 0.04.
- Se midieron población, nacimientos, muertes, interacciones, número y tamaño de componentes, distancia al vecino más cercano, vecinos dentro del radio de interacción, desplazamiento medio por paso y energía.
- Se ejecutaron de nuevo las cinco comprobaciones existentes: las cinco pasan.
- Se añadió instrumentación externa de observación para contar resultados XOR nuevos que aparecen después de alcanzar la capacidad máxima. Esta instrumentación no altera las reglas ni el estado aleatorio del motor.

## Resultados

### 1. Crecimiento y llegada al límite

Las diez simulaciones alcanzan 128 células entre los pasos 39 y 82; la media es el paso 55,8.

Todas registran 88 nacimientos, que corresponden exactamente al crecimiento de 40 a 128. No se producen muertes durante los 600 pasos.

| Semilla | Paso en que alcanza 128 |
|---:|---:|
| 3 | 82 |
| 7 | 53 |
| 21 | 43 |
| 42 | 64 |
| 99 | 39 |
| 2024 | 53 |
| 11 | 76 |
| 17 | 39 |
| 31 | 54 |
| 55 | 55 |

La velocidad de crecimiento depende de la distribución inicial y de las interacciones locales, pero todas las ejecuciones alcanzan el techo.

### 2. Evolución espacial

Promedios de las diez semillas:

| Paso | Componentes con radio 0.04 | Fracción media de población en el mayor componente | Distancia media al vecino más cercano |
|---:|---:|---:|---:|
| 10 | 38,5 | 14,3 % | 0,0571 |
| 20 | 36,5 | 26,1 % | 0,0448 |
| 50 | 29,4 | 51,9 % | 0,0245 |
| 100 | 25,4 | 54,3 % | 0,0195 |
| 200 | 21,0 | 55,8 % | 0,0172 |
| 400 | 17,7 | 56,2 % | 0,0153 |
| 600 | 15,8 | 56,7 % | 0,0139 |

La tendencia general es clara: disminuye el número de componentes geométricos, aumenta la fracción de células del componente mayor y se reduce la distancia al vecino más cercano.

Al paso 600, el componente mayor representa entre el 28,1 % y el 76,6 % de la población, según la semilla. Persisten entre 13 y 19 componentes. Por tanto, no aparece una única configuración espacial idéntica en todas las ejecuciones.

Esto demuestra consolidación espacial a la escala del diagnóstico, pero no permite afirmar que sigamos la identidad de grupos concretos fusionándose: el análisis actual no conserva la genealogía de cada agrupación.

### 3. El campo no se congela al alcanzar 128 células

Después de alcanzar el máximo, la población permanece en 128, pero las posiciones siguen cambiando.

En el paso 600, el desplazamiento medio por paso de las células ya existentes se mantiene aproximadamente en 0,0025 unidades espaciales. La distancia al vecino más cercano sigue reduciéndose y el número medio de vecinos dentro del radio de interacción aumenta hasta aproximadamente 49.

El campo, por tanto, mantiene actividad espacial después de detenerse el crecimiento poblacional.

### 4. La energía no produce mortalidad en esta escala

La energía media final entre las diez semillas es aproximadamente 7,762, partiendo de 8. La energía mínima observada al final permanece por encima de 7,28.

El desgaste implementado es demasiado lento para producir muertes en 600 pasos bajo estas condiciones. No hay evidencia de un equilibrio dinámico entre nacimientos y muertes: solo se observa crecimiento hasta el límite artificial y después una población constante.

### 5. Hallazgo importante: la novedad informacional posterior al límite se descarta

El código solo registra un resultado XOR en `seen` cuando puede crear una célula nueva. Si el resultado es nuevo pero ya se alcanzó la capacidad de 128, no lo registra ni lo conserva: se aplica la penalización energética prevista para el caso alternativo.

La instrumentación externa permitió contar esos resultados sin cambiar el comportamiento del motor:

- Resultados XOR nuevos generados después de alcanzar el máximo: entre 342 y 1.863 eventos por semilla.
- Estados distintos nuevos entre esos resultados: entre 123 y 756 por semilla.
- Esos estados no se incorporan a la población ni al registro histórico `seen`.

La instrumentación se contrastó con el motor original en las diez semillas: posiciones, estados vivos, energías, nacimientos e interacciones finales fueron idénticos en todos los casos.

Este hallazgo es importante: **el límite de 128 no solo detiene la constitución de células; también hace que el motor descarte una parte considerable de la novedad que sigue produciendo la interacción**. Por tanto, el campo puede continuar generando resultados informacionales nuevos aunque ya no pueda convertirlos en células.

## Veredicto

**El campo presenta dos fases observables bajo las reglas actuales:**

1. Una fase inicial de crecimiento rápido, acompañada por una consolidación espacial marcada.
2. Una fase posterior con población constante, movimiento persistente e interacciones continuas, pero sin incorporar nuevas células.

La segunda fase no es inactividad: hay movimiento y se siguen generando resultados XOR nuevos. Sin embargo, la capacidad máxima impide que esos resultados se conviertan en nuevas células y el código tampoco los conserva como historia informacional.

Las diez semillas muestran tendencias comunes, aunque con diferencias apreciables en la distribución espacial final.

## Interpretación y límites

- La consolidación espacial está observada mediante componentes geométricos; no equivale todavía a demostrar organizaciones funcionales o identidades colectivas.
- El campo conserva actividad después de alcanzar su límite.
- La regla actual mezcla dos cuestiones distintas: producir una configuración informacional nueva y tener capacidad para constituir una célula que la porte.
- El máximo poblacional impide estudiar qué ocurriría si el campo pudiera conservar novedades sin aumentar inmediatamente el número de células.
- La energía no está calibrada para generar mortalidad apreciable en esta escala.
- No se ha modificado el motor ni se ha probado una nueva regla.

## Siguiente paso recomendado

Antes de incorporar memoria o complejidad adicional, conviene separar experimentalmente tres cosas que ahora están unidas:

1. que una interacción produzca un resultado nuevo;
2. que ese resultado quede registrado en el campo;
3. que el resultado constituya una célula adicional.

No es necesario que cada novedad produzca una célula. El propio experimento muestra que hay mucha novedad después del límite de población. La siguiente versión podría conservar esa información sin aumentar automáticamente la población, pero debe diseñarse como una modificación aislada y compararse con este motor de referencia.

Por ahora, el motor espacial 0.1 permanece intacto.
