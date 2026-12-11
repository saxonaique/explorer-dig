# Auditoría inicial del campo espacial 001

**Autoría:** JMPR  
**Auditoría y ejecución:** ChatGPT  
**Rama:** `field-cellular-prototype-001`  
**Motor auditado:** `experiments/field_cellular/spatial_field.py`  
**SHA del archivo auditado:** `a196f33ca0fc7c0df149262124004272a6c0e637`  
**Estado:** auditoría ejecutada sobre el código recuperado del repositorio; no se modificó el motor.

## Objetivo

Conocer el comportamiento real del campo móvil antes de incorporar memoria, nuevas variables o reglas adicionales. Separar, en la medida posible, los efectos de la movilidad, la atracción, la repulsión, la interacción y la constitución de células nuevas.

## Método

1. Recuperación del motor, sus cinco tests y el informe espacial 001 desde la rama indicada.
2. Ejecución local del código recuperado, sin modificarlo.
3. Reproducción de diez semillas del protocolo inicial: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55; 40 células iniciales, capacidad 128 y 600 pasos.
4. Ejecución de los cinco tests existentes.
5. Prueba de control del movimiento con 20 semillas, 40 células, capacidad fijada en 40 y radio de interacción prácticamente nulo para impedir nacimientos por interacción. Se comparó el movimiento normal con atracción desactivada, repulsión desactivada y ruido desactivado. Se midieron componentes espaciales con radio diagnóstico 0.04.

## Resultados reproducidos

### 1. Tests del motor

Los cinco tests existentes pasan:

- reproducibilidad con la misma semilla;
- posiciones dentro del dominio periódico;
- correspondencia entre posiciones, estados y energía;
- suma de componentes espaciales igual a la población;
- rechazo de una capacidad máxima inferior a la población inicial.

Esto valida esas propiedades concretas, no la adecuación científica de las reglas.

### 2. Reproducción de las diez semillas

Las diez simulaciones alcanzan la capacidad máxima de 128 células. En todas se registran 88 nacimientos, no se registran muertes y el número de configuraciones únicas llega a 128. Las interacciones finales oscilan entre 2.344 y 2.363.

La distribución espacial final varía entre semillas. El mayor componente detectado con radio 0.04 contiene entre 36 y 98 células. Por tanto, el campo no produce una única distribución espacial fija, aunque sí tiende a generar componentes grandes bajo estos parámetros.

### 3. ¿La atracción produce agrupación?

En el control de movimiento sin nacimientos, con 20 semillas:

| Condición | Tamaño medio del componente mayor | Componentes medios | Distancia media al vecino más cercano |
|---|---:|---:|---:|
| Movimiento normal | 8,15 | 17,90 | 0,039 |
| Sin atracción | 2,15 | 36,70 | 0,080 |
| Sin repulsión | 8,00 | 15,65 | 0,032 |
| Sin ruido de movimiento | 8,05 | 13,50 | 0,040 |

La señal más clara es la atracción: al desactivarla, los componentes grandes prácticamente desaparecen y aumenta la separación entre vecinos cercanos. En este control, la atracción sí contribuye a la agrupación.

La repulsión no parece necesaria para que aparezcan agrupaciones a esta escala, pero modifica las distancias cortas: sin ella, las células llegan a aproximarse más. El ruido no es imprescindible para obtener agrupación en esta prueba.

Estos resultados dependen del radio diagnóstico elegido y de los parámetros ensayados; no establecen un régimen universal.

## Hallazgos sobre el funcionamiento general

1. **El crecimiento es muy rápido.** En la semilla 42, la población pasa de 40 a 109 células en los primeros 50 pasos y alcanza el máximo de 128 en el paso 100.
2. **La constitución está dominada por la novedad XOR.** Con estados aleatorios de 16 bits, los resultados XOR nuevos son frecuentes al principio. La población llega pronto al límite artificial de 128.
3. **El límite máximo detiene el crecimiento.** No se ha demostrado autorregulación poblacional: el techo de 128 impide seguir creciendo.
4. **La mortalidad no está operativa en esta campaña.** Las diez ejecuciones terminan sin muertes. En la semilla 42, la energía mínima sigue siendo aproximadamente 7,294 tras 600 pasos, muy por encima del umbral cero.
5. **La agrupación tiene al menos dos posibles contribuciones.** La atracción espacial produce agrupación en el control sin nacimientos; además, las células nuevas nacen cerca del punto medio de sus progenitoras, lo que puede reforzar agrupaciones en la ejecución completa.
6. **La medida de clúster es solo geométrica.** El algoritmo calcula componentes conectados según un radio elegido. No identifica por sí mismo una organización funcional ni una nueva identidad colectiva.

## Veredicto

**El campo móvil funciona como entorno espacial exploratorio y la atracción tiene un efecto observable sobre la agrupación.** Los tests existentes pasan y la campaña inicial de diez semillas se reproduce.

Sin embargo, el comportamiento actual está fuertemente condicionado por tres decisiones artificiales: XOR como regla de constitución, un máximo de 128 células y una energía cuyo desgaste es demasiado lento para producir muertes en la escala ensayada. No debemos interpretar la ausencia de extinción como estabilidad emergente.

La repulsión sí modifica el acercamiento a distancias cortas, pero en estas pruebas no es la responsable principal de que aparezcan agrupaciones.

## Limitaciones

- Solo se han auditado las reglas implementadas; no se han comparado otras reglas de constitución.
- El control de movimiento aisló atracción y repulsión suprimiendo nacimientos, pero no separa todavía cuantitativamente el efecto de la posición de nacimiento en la campaña completa.
- No se ha explorado sistemáticamente el espacio de parámetros.
- La variable energía no produce todavía un ciclo apreciable de nacimiento, desgaste y muerte.
- Los componentes espaciales dependen del radio de observación.
- El motor no incorpora todavía memoria ni la variable de entropía del campo matricial.

## Siguiente paso recomendado

No añadir todavía memoria ni más complejidad. Hacer una segunda observación del mismo motor, sin cambiarlo, centrada en la evolución temporal de la población y del espacio: cuándo aparecen las primeras agrupaciones, si se fusionan o se separan, cómo se distribuyen las células nuevas y qué ocurre una vez alcanzado el límite de población.

Después de esa observación podremos decidir qué capacidades del motor matricial conviene adaptar al campo móvil, sin copiar sus reglas de forma automática.
