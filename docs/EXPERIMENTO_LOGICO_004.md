# Experimento lógico 004 — Retirada de productores y resiliencia de la población XOR

**Responsable documental:** JMPR  
**Línea:** Campo informacional celular — prototipo experimental  
**Estado:** exploratorio; intervención computacional comparativa  
**Continuidad:** Experimentos lógicos 002 y 003  
**Motor matricial:** no utilizado ni modificado

## 1. Pregunta

¿La persistencia de la población XOR depende de unas pocas células históricamente muy productivas, o la capacidad de generar novedades puede mantenerse después de retirar esas células?

El Experimento 003 mostró concentración histórica de participaciones productoras, pero una distribución más amplia entre las células vivas finales. Este experimento introduce una intervención para comprobar si retirar productores principales afecta a la dinámica posterior.

## 2. Diseño

Se comparan tres condiciones por cada una de diez semillas (3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55):

1. **Control:** no se retira ninguna célula.
2. **Retirada aleatoria:** en el paso 1.001 se retiran siete células vivas seleccionadas al azar.
3. **Retirada selectiva:** en el paso 1.001 se retiran las siete células vivas con mayor número acumulado de participaciones en novedades durante los primeros 1.000 pasos.

Las tres condiciones comparten la misma trayectoria aleatoria hasta el momento de intervención. La selección aleatoria de células usa un generador independiente para no alterar la secuencia usada para seleccionar parejas.

Reglas comunes:
- 16 células iniciales, cada una con una configuración binaria de 16 posiciones.
- En cada paso se eligen dos células distintas y se aplica XOR bit a bit.
- Si el resultado no había aparecido antes, se incorpora como nueva célula con energía 5; las dos progenitoras ganan 1,5 unidades de energía.
- Si el resultado ya apareció, las progenitoras pierden 1 unidad de energía y no nace una célula.
- Todas las células pierden 0,02 unidades de energía por paso.
- Las células con energía no positiva desaparecen.
- Capacidad máxima de 64 células; si se supera, se conservan las de mayor energía y, en empate, las de mayor edad.
- Se continúa hasta 5.000 interacciones.

La intervención retira siete células (aproximadamente el 10,9 % de la población de 64 en el punto de intervención). El control no recibe una retirada equivalente; la condición aleatoria sirve para estimar el efecto general de eliminar células frente al efecto específico de eliminar productores.

## 3. Resultados

### 3.1 Resumen agregado

| Indicador | Control | Retirada aleatoria | Retirada selectiva |
|---|---:|---:|---:|
| Simulaciones completadas | 10/10 | 10/10 | 10/10 |
| Población final media | 64 | 64 | 64 |
| Extinciones | 0 | 0 | 0 |
| Novedades entre pasos 1.001 y 5.000 (media) | 2.743,7 | 2.742,3 | 2.747,0 |
| Novedades en los últimos 1.000 pasos (media) | 662,7 | 659,3 | 658,2 |
| Configuraciones históricas distintas (media) | 3.514,2 | 3.512,8 | 3.517,5 |
| Configuraciones vivas distintas al final (media) | 64 | 64 | 64 |
| Células vivas finales que habían participado en novedades (media) | 58,8 | 58,8 | 58,6 |

La producción media de novedades en los últimos 1.000 pasos fue un 0,7 % inferior en la retirada selectiva respecto al control y un 0,5 % inferior en la retirada aleatoria. Las diferencias son pequeñas y no muestran un perjuicio específico atribuible a la retirada de productores.

### 3.2 Comparación por semilla: novedades en los últimos 1.000 pasos

| Semilla | Control | Aleatoria | Selectiva |
|---:|---:|---:|---:|
| 3 | 690 | 682 | 679 |
| 7 | 649 | 672 | 646 |
| 21 | 708 | 719 | 720 |
| 42 | 650 | 642 | 649 |
| 99 | 580 | 541 | 550 |
| 2024 | 647 | 648 | 651 |
| 11 | 707 | 684 | 697 |
| 17 | 681 | 688 | 692 |
| 31 | 656 | 661 | 647 |
| 55 | 659 | 656 | 651 |

La condición selectiva no queda por debajo del control en todas las semillas: en algunas produce más novedades y en otras menos. No aparece un patrón uniforme de colapso o deterioro.

### 3.3 Evolución temporal después de la intervención

Media de novedades por bloques de 500 pasos:

| Intervalo | Control | Aleatoria | Selectiva |
|---|---:|---:|---:|
| 1.001–1.500 | 356,7 | 363,3 | 366,3 |
| 1.501–2.000 | 350,8 | 350,7 | 350,1 |
| 2.001–2.500 | 349,0 | 350,1 | 346,5 |
| 2.501–3.000 | 343,6 | 340,6 | 344,6 |
| 3.001–3.500 | 343,6 | 343,5 | 340,8 |
| 3.501–4.000 | 337,3 | 334,8 | 340,5 |
| 4.001–4.500 | 332,9 | 328,6 | 329,0 |
| 4.501–5.000 | 329,8 | 330,7 | 329,2 |

La producción disminuye gradualmente en las tres condiciones, pero la retirada selectiva no introduce una caída abrupta ni una separación sostenida respecto al control.

## 4. Interpretación

Bajo estas reglas, retirar a las siete células vivas más productivas en la fase inicial no impide que la población:
- llegue al final de las 5.000 interacciones;
- recupere y mantenga el límite de 64 células;
- conserve 64 configuraciones distintas en la población final;
- continúe generando novedades a un ritmo próximo al control.

La retirada aleatoria produce un resultado muy parecido. Por tanto, en esta prueba no se observa un efecto específico importante por eliminar a los productores principales. Una interpretación compatible con los datos es que la capacidad de generar novedades puede mantenerse o redistribuirse entre las células restantes y las que nacen posteriormente.

No se demuestra todavía el mecanismo exacto de esa compensación. Tampoco se demuestra que no existan productores esenciales bajo otras reglas, en otros momentos o con intervenciones más intensas.

## 5. Veredicto experimental

**No se observa dependencia crítica de los siete productores iniciales más activos.**

La población XOR muestra resiliencia frente a la retirada del 10,9 % de sus células vivas, incluso cuando se seleccionan por su productividad histórica. La diferencia respecto a una retirada aleatoria es pequeña.

El resultado favorece provisionalmente la hipótesis de que la capacidad productora no está fijada en un núcleo inmutable de individuos: puede continuar en la población restante. Esta conclusión se limita estrictamente a la dinámica simulada.

## 6. Limitaciones

- Solo se interviene una vez, en el paso 1.001.
- Se retira el 10,9 % de la población, no una fracción mayor ni todos los productores.
- La selección se basa en participaciones acumuladas en novedades; no mide una función causal exclusiva de cada progenitora.
- La capacidad máxima de 64 células y la selección por energía/edad condicionan la recuperación.
- La producción se mide como número de resultados novedosos, no por complejidad, utilidad o estabilidad de las configuraciones.
- Las diez semillas permiten observar variabilidad entre ejecuciones, pero no constituyen una prueba de universalidad.
- El experimento es una simulación independiente del motor matricial y no representa por sí mismo un proceso biológico o físico.

## 7. Próximo paso

La siguiente prueba debe aumentar gradualmente la intensidad de la intervención y hacerla dinámica: identificar productores durante una ventana móvil y retirar o limitar sucesivamente a los más activos, comparando con controles de retirada aleatoria del mismo tamaño. También conviene medir el tiempo que tarda la población en recuperar su producción y si aparecen nuevos productores.

No modificar el motor matricial ni introducir todavía localización espacial.

---
