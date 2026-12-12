# Experimento de trazabilidad informacional 001

**Proyecto:** Campo informacional celular experimental  
**Responsable documental:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** exploratorio; resultados reproducibles mediante el script adjunto  
**Motor original:** no modificado

## 1. Objetivo

Seguir el recorrido de la información de origen a través de las interacciones entre células y comprobar si esa información permanece dentro de una agrupación espacial o alcanza varias agrupaciones.

La prueba no introduce nuevas reglas de comportamiento. Mantiene una población fija y añade instrumentación de procedencia informacional.

## 2. Diseño y método

- 40 células, población fija durante 600 pasos.
- Espacio bidimensional periódico.
- Configuración inicial de 16 bits por célula.
- Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- Movimiento espacial: atracción dentro de 0,15; repulsión dentro de 0,04; coeficiente de desplazamiento 0,004 y ruido 0,002.
- Interacción informacional cuando dos células están a menos de 0,13.
- Dos interacciones seleccionadas por paso. En cada interacción se calcula XOR y se sustituye la configuración de una de las dos células, elegida al azar. No hay nacimientos ni muertes.
- Los componentes espaciales se identifican con un radio de 0,04.

### Trazabilidad

Cada bit inicial recibe una etiqueta única asociada a su célula de origen y a su posición de bit. Cuando se aplica XOR, las etiquetas se combinan también mediante XOR, sobre aritmética de paridad (GF(2)). Así se puede seguir qué contribuciones iniciales continúan representadas en las configuraciones actuales.

Esta definición mide procedencia algebraica, no una copia literal de información ni una transmisión física. Una contribución puede cancelarse por paridad.

Script: [track_information_lineage.py](../experiments/field_cellular/track_information_lineage.py).

## 3. Resultados

### Interacciones

En las diez simulaciones se registraron 12.000 interacciones:

| Tipo | Número | Porcentaje |
|---|---:|---:|
| Entre células del mismo componente espacial | 5.312 | 44,27 % |
| Entre células de componentes distintos | 6.688 | 55,73 % |
| Total | 12.000 | 100 % |

La comunicación no queda confinada a los componentes espaciales. En el conjunto de la campaña, algo más de la mitad de las interacciones se produjo entre componentes distintos.

### Recorrido de las contribuciones de origen

Promedios entre las diez semillas:

| Paso | Componentes espaciales | Tamaño del mayor | Células de origen aún representadas | Células receptoras por origen | Componentes alcanzados por origen |
|---:|---:|---:|---:|---:|---:|
| 100 | 35,0 | 2,8 | 40,0 | 3,10 | 2,76 |
| 200 | 31,1 | 4,0 | 40,0 | 3,72 | 3,06 |
| 400 | 22,4 | 7,8 | 40,0 | 4,39 | 2,69 |
| 600 | 17,8 | 8,7 | 40,0 | 4,78 | 2,31 |

Al paso 600, cada origen inicial conserva al menos alguna contribución algebraica en el conjunto de células, y cada origen aparece representado, de media, en 4,78 células y 2,31 componentes espaciales.

La dispersión entre componentes alcanza su promedio más alto en el punto de observación del paso 200 y después disminuye. Esto coincide con la reducción del número de componentes espaciales, pero no demuestra que la agrupación cause la concentración de procedencias.

### Diferencia entre configuraciones

Distancia de Hamming media al paso 600:

- Entre células del mismo componente: 7,94 bits.
- Entre células de componentes diferentes: 8,03 bits.
- Referencia aproximada para configuraciones binarias aleatorias de 16 bits: 8 bits.

No aparece una semejanza informacional clara entre células del mismo componente. La procedencia compartida puede estar distribuida por varias células sin que sus configuraciones finales sean parecidas.

## 4. Interpretación

Se observan dos hechos compatibles:

1. La organización espacial progresa: disminuyen los componentes y aumenta el tamaño del mayor.
2. Las contribuciones informacionales iniciales se propagan a varias células y atraviesan límites entre componentes.

Por tanto, el campo permite circulación informacional que no coincide necesariamente con la pertenencia espacial. Una agrupación geométrica no constituye todavía una unidad informacional cerrada.

La trazabilidad muestra además que la información de origen puede persistir distribuida, aunque las configuraciones concretas de las células sean diferentes.

## 5. Límites y controles pendientes

- El resultado depende de la regla XOR y de sustituir el estado de una sola célula por interacción.
- La procedencia GF(2) registra paridad algebraica. Si una contribución entra dos veces en una expresión, puede cancelarse; por eso no equivale a contar todos los contactos históricos.
- La etiqueta de origen se asigna a cada bit inicial. La métrica agregada pregunta si alguna contribución de una célula inicial permanece en alguna célula actual.
- El umbral espacial de 0,04 define componentes geométricos; otros umbrales podrían cambiar su número y clasificación.
- La distancia de Hamming es una comparación de estados finales, no una medida completa de significado o función informacional.
- La prueba no establece causalidad entre movimiento, agrupación y propagación informacional.
- No se ha comparado todavía con controles de mezcla aleatoria, ausencia de movimiento o interacciones restringidas al mismo componente.

## 6. Veredicto experimental

**Resultado positivo, alcance limitado.** En esta configuración, las contribuciones informacionales iniciales pueden propagarse entre células y alcanzar varios componentes espaciales. La estructura espacial no actúa como barrera absoluta a la circulación.

No se observa, sin embargo, una identidad informacional compartida por las células de un mismo grupo.

## 7. Próximo paso

Realizar controles comparativos sin cambiar la regla informacional: (a) movimiento desactivado, (b) selección de interacciones restringida al mismo componente, y (c) selección de interacciones entre componentes cuando existan pares elegibles. Comparar alcance de procedencias, persistencia y organización espacial. Solo después valorar si la información debe influir en el movimiento o en la selección de interacciones.

**Conclusión provisional:** el campo ya permite estudiar el recorrido de la información como una historia distribuida entre células, no solo como el estado binario que cada célula presenta en un instante.
