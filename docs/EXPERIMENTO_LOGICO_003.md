# Experimento lógico 003 — Distribución de la producción de novedades en XOR

**Responsable documental:** JMPR  
**Línea:** Campo informacional celular — prototipo experimental  
**Estado:** exploratorio; resultados computacionales reproducibles con el procedimiento descrito  
**Relación:** continuación conceptual del Experimento lógico 002  
**Motor matricial:** no utilizado ni modificado

## 1. Objetivo

Determinar si la permanencia de la población XOR observada en el Experimento lógico 002 depende de una producción de novedades ampliamente distribuida entre las células vivas o de un grupo reducido de células especialmente productivas.

Se distinguen dos escalas:
- **Población viva al final:** contribuciones acumuladas por las células que siguen presentes al terminar.
- **Historia completa:** contribuciones acumuladas por todas las células que existieron, incluidas las que desaparecieron.

Esta separación evita confundir diversidad histórica con diversidad presente.

## 2. Método

Se ejecutó una simulación XOR con vectores binarios de 16 posiciones.

Parámetros y reglas:
- 16 células iniciales aleatorias.
- 5.000 interacciones como máximo.
- En cada interacción se eligen al azar dos células distintas.
- Se calcula XOR bit a bit.
- Si el resultado no había aparecido antes, se incorpora una nueva célula con energía 5; cada progenitora gana 1,5 unidades de energía.
- Si el resultado ya había aparecido, no nace una célula; cada progenitora pierde 1 unidad.
- Todas las células presentes pierden 0,02 unidades de energía por paso.
- Las células con energía no positiva desaparecen.
- Capacidad máxima: 64 células. Si se supera, se conservan las de mayor energía; los empates se resuelven por mayor edad.
- Se registra para cada célula su número de interacciones, novedades en las que participó, repeticiones, edad, energía y momento de nacimiento/desaparición.
- Semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.

Cada novedad se atribuye a ambas progenitoras que participaron en su producción. Por tanto, las contribuciones son participaciones parentales, no un recuento de novedades únicas asignadas a una sola célula.

## 3. Resultados

### 3.1 Resumen de las diez semillas

| Semilla | Población final | Configuraciones históricas | Top 10 % de células vivas: cuota de novedades | Gini de producción viva | Distancia Hamming viva |
|---:|---:|---:|---:|---:|---:|
| 3 | 64 | 3.304 | 34,0 % | 0,491 | 0,499 |
| 7 | 64 | 3.261 | 38,0 % | 0,518 | 0,500 |
| 21 | 64 | 3.333 | 25,7 % | 0,373 | 0,500 |
| 42 | 64 | 3.278 | 32,3 % | 0,485 | 0,500 |
| 99 | 64 | 3.111 | 50,6 % | 0,669 | 0,503 |
| 2024 | 64 | 3.274 | 31,6 % | 0,480 | 0,500 |
| 11 | 64 | 3.339 | 27,8 % | 0,418 | 0,490 |
| 17 | 64 | 3.315 | 27,4 % | 0,420 | 0,497 |
| 31 | 64 | 3.289 | 37,4 % | 0,527 | 0,501 |
| 55 | 64 | 3.262 | 39,0 % | 0,580 | 0,503 |

Medias:
- Población final: 64 en las diez semillas.
- Configuraciones históricas: 3.276,6.
- Configuraciones vivas distintas: 64 en las diez semillas.
- Distancia de Hamming media entre células vivas: 0,499.
- Células vivas que habían participado en al menos una novedad: 59,3 de 64 de media (92,7 %).

### 3.2 Concentración entre las células vivas

El 10 % más productivo de las células que seguían vivas al final concentró, de media, el 34,4 % de sus contribuciones acumuladas a novedades. El coeficiente de Gini medio fue 0,496. La célula viva más productiva aportó, de media, el 6,7 % de las contribuciones vivas.

La producción entre supervivientes no está igualada, pero tampoco depende de una o dos células: en promedio, más de nueve de cada diez células vivas habían participado en la generación de novedades.

### 3.3 Concentración en la historia completa

A lo largo de cada simulación existieron unas 3.277 células de media. Solo unas 392 por simulación (12,0 %) llegaron a participar en al menos una novedad. Al considerar todas las células, vivas y desaparecidas, el 10 % más productivo concentró el 98,6 % de las participaciones parentales en novedades; el Gini medio fue 0,947.

Esto indica que la actividad histórica se concentra fuertemente en una fracción de las células que llegaron a existir. Muchas células creadas no llegaron a contribuir a nuevas configuraciones o lo hicieron muy poco.

## 4. Interpretación

El resultado no respalda una explicación simple basada exclusivamente en unos pocos productores permanentes.

La historia completa sí presenta una concentración muy alta: una minoría de células acumula la mayor parte de las participaciones productoras. Sin embargo, la población superviviente final muestra un patrón distinto: la producción pasada está distribuida entre la mayoría de sus integrantes.

La lectura provisional es que la dinámica combina:
1. **Filtrado histórico intenso:** muchas células no llegan a consolidar una contribución productiva.
2. **Supervivencia de una población activa:** entre las células que permanecen, la capacidad de haber participado en novedades está bastante extendida.
3. **Diversidad viva elevada:** las 64 células finales son configuraciones distintas y su distancia Hamming media ronda la mitad de las posiciones.

Por tanto, la persistencia observada parece compatible con una población superviviente amplia en la que muchas células han contribuido, aunque la generación histórica de novedades esté muy sesgada hacia una minoría de toda la población nacida.

## 5. Veredicto experimental

**Resultado:** producción histórica concentrada; producción acumulada entre supervivientes mucho más distribuida.

El experimento responde parcialmente a la pregunta planteada en el 002. No parece correcto describir el sistema como sostenido únicamente por un pequeño núcleo de células productoras que permanece intacto. Sí existe una selección histórica muy fuerte: una minoría de las células que nacen acumula casi toda la actividad productora, mientras que las supervivientes finales son, en su mayoría, células que han participado en novedades.

Esto es una propiedad del modelo XOR binario y de sus reglas actuales de selección, energía y capacidad. No demuestra un mecanismo natural ni una ley general de los campos informacionales.

## 6. Limitaciones

- La atribución de cada novedad se asigna a ambas progenitoras; no identifica cuál de ellas fue causalmente más importante.
- La producción se mide como participación en una interacción novedosa, no como calidad, complejidad o utilidad de la configuración resultante.
- La distancia Hamming mide diversidad binaria, no organización funcional.
- El límite de 64 células y la selección por energía/edad afectan a qué células sobreviven.
- No se ha intervenido todavía sobre los productores principales; por tanto, no se ha probado causalmente si su retirada afecta a la persistencia.
- Esta ejecución reproduce las reglas documentadas, pero no pretende ser una reproducción bit a bit de la ejecución anterior: la secuencia pseudoaleatoria y algunos detalles de implementación no quedaron archivados como script ejecutable en el informe resumido del experimento 002. Por ello, las comparaciones con aquel informe deben hacerse a nivel de patrón, no exigiendo coincidencia exacta de cada recuento por semilla.

## 7. Siguiente paso

Diseñar una intervención controlada: identificar las células más productivas durante una fase inicial y limitar o retirar su participación, comparando el resultado con una condición de control sin intervención. Mantener las mismas reglas y semillas emparejadas. La pregunta será si la población puede sostener la generación de novedades cuando pierde a sus principales productores históricos, o si la capacidad productora se redistribuye entre otras células.

No modificar el motor matricial ni introducir todavía localización espacial.

---
