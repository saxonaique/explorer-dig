# Informe de diseño — Campo informacional celular 001

**Autoría:** JMPR  
**Responsable de documentación:** ChatGPT  
**Fecha:** 2026-12-11  
**Estado:** diseño implementado en rama experimental; ejecución y resultados pendientes.

## 1. Objetivo

Crear un campo informacional experimental simple que permita estudiar la evolución conjunta de una matriz de celdas autónomas. Cada celda dispone de estado propio, memoria propia y una variable local provisional de entropía DIG. Las celdas se comunican e influyen mutuamente. El objetivo es observar la dinámica del campo completo y comprobar qué comportamientos aparecen sin introducir estructuras esperadas.

## 2. Relación con el trabajo anterior

El motor original DIG Explorer v1.0 y el Core v1.0 se mantienen intactos. El nuevo campo no los sustituye ni los modifica. Se reutiliza el aprendizaje metodológico de los experimentos previos —dinámica, memoria, perturbación, reproducibilidad y observación—, pero se plantea un objeto experimental diferente: una matriz cuyas celdas son unidades dinámicas con memoria local e interacción directa.

## 3. Método y formalización inicial

Se implementa una matriz bidimensional configurable. Cada celda i tiene tres variables:

- (s_i): estado informacional local.
- (m_i): memoria local.
- (e_i): variable local de entropía DIG provisional.

Cada paso combina:

1. Comunicación local: diferencia entre el estado de una celda y la media de sus ocho vecinas.
2. Influencia de la memoria propia.
3. Relajación del estado.
4. Perturbación estocástica modulada por la variable local (e_i).
5. Actualización de la memoria hacia el estado nuevo.
6. Actualización de (e_i) en función de la actividad local observada.

Las tasas, el acoplamiento, la perturbación, las dimensiones, la semilla y la condición de borde son parámetros modificables. El código registra observaciones globales en ventanas y permite guardar/restaurar instantáneas.

La definición operacional de (e_i) no equivale a la entropía de Shannon, von Neumann ni termodinámica. Su interpretación como Entropía DIG sigue abierta.

## 4. Demostraciones y resultados

**Demostraciones de diseño:** el código contempla celdas con estado, memoria y entropía locales; comunicación entre vecinas; evolución iterativa; parámetros ajustables; semillas reproducibles; ventanas de observación; métricas globales; y persistencia de instantáneas.

**Resultados empíricos:** todavía no disponibles. Los tests están escritos, pero no se afirma que hayan sido ejecutados ni superados en esta etapa. No se afirma emergencia de núcleos, partículas, atractores ni estructuras.

## 5. Veredicto de revisión

El prototipo satisface la definición mínima acordada para iniciar la exploración computacional. Es una implementación funcional propuesta, no una validación de la teoría DIG ni una demostración de comportamiento físico. La elección de vecindad de ocho celdas, los bordes periódicos por defecto, los límites numéricos y las ecuaciones de actualización son decisiones instrumentales provisionales.

## 6. Interpretación

La primera pregunta experimental pasa a ser qué regímenes dinámicos produce el campo completo al variar sus reglas: quietud, estabilización, actividad sostenida, propagación de perturbaciones, correlación colectiva o patrones persistentes. Ninguno de esos resultados se presupone.

## 7. Limitaciones

- La matriz y la vecindad son una representación elegida, no una conclusión física.
- La entropía local es una variable operacional provisional.
- Las ecuaciones son reglas iniciales ajustables, no derivaciones desde primeros principios.
- No hay todavía barridos de parámetros, análisis de sensibilidad ni reproducción independiente.
- La ventana de observación registra y resume; no resuelve por sí sola posibles escalas temporales múltiples.

## 8. Preguntas abiertas

- ¿Qué regla de comunicación produce dinámicas robustas sin imponer organización?
- ¿Cómo debe evolucionar la memoria de cada celda?
- ¿Qué interpretación operacional de Entropía DIG resulta útil y contrastable?
- ¿Qué regímenes son estables frente a cambios de semilla y parámetros?
- ¿Qué observables permiten distinguir actividad trivial de organización colectiva?

## 9. Estado

**Prototipo 0.1 implementado en rama `field-cellular-prototype-001`.** No integrado en la rama principal. Próximo paso: ejecutar los tests y una primera campaña controlada con semillas fijas; después, explorar parámetros uno por uno y conservar ventanas y snapshots para comparar trayectorias.


## 10. Primera prueba — ejecución de referencia 001

**Configuración:** matriz 32 × 32 (1.024 celdas), 2.000 pasos, semilla 42, acoplamiento 0,18, tasa de memoria 0,035, influencia de memoria 0,025, tasa de entropía 0,04, entropía inicial 0,08, perturbación 0,06 y relajación 0,01. Bordes periódicos.

**Resultados observados al paso 2.000:**

- Media de Entropía DIG provisional: 0,002534.
- Actividad media en el último paso: 0,002561.
- Desviación típica del estado: 0,005568.
- Correlación espacial con la media de vecinas: 0,453584.
- La entropía y la actividad caen con rapidez durante los primeros ~200 pasos y después permanecen en un régimen bajo pero no nulo.
- La imagen de contraste muestra variaciones espaciales residuales en estado, memoria y entropía; la imagen con escala fija [-1,1] / [0,1] parecía casi uniforme y no era adecuada para inspección visual de amplitudes pequeñas.

**Comprobaciones reproducidas:** misma semilla produce los mismos estados; las variables permanecen dentro de sus límites; las dimensiones de las matrices coinciden; y el campo cambia respecto al estado inicial. Estas comprobaciones se ejecutaron sobre una reproducción directa de las reglas del prototipo en esta sesión; no equivalen a una ejecución de CI de GitHub.

**Interpretación provisional:** la primera parametrización se autoamortigua. La variable de entropía cae desde 0,08 hasta aproximadamente 0,0025, reduciendo la amplitud de perturbación. El acoplamiento conserva correlación espacial apreciable, pero no se observa en esta prueba una emergencia inequívoca de núcleos o estructuras diferenciadas. No se concluye que el modelo sea incapaz de producirlas: el resultado corresponde únicamente a esta configuración y duración.

**Siguiente cuestión experimental:** determinar si la caída de actividad es una propiedad robusta de estas reglas o consecuencia de la relación entre actualización de entropía y amplitud de perturbación. Cambiar una sola regla o parámetro por campaña, manteniendo una ejecución de referencia intacta para comparar.


## 11. Segunda prueba — reducción de la entropía inicial

**Cambio único:** se reduce la entropía inicial de 0,08 a 0,04 (50 %). Se mantienen sin cambios la matriz 32 × 32, la semilla 42, los 2.000 pasos y todos los demás parámetros y reglas. El cambio queda aplicado como valor predeterminado en `experiments/field_cellular/field.py`. La prueba 001 permanece documentada como referencia histórica.

**Resultados de la reproducción de las reglas:**

| Paso | Entropía media | Actividad media |
|---:|---:|---:|
| 1 | 0,038822 | 0,010543 |
| 10 | 0,029805 | 0,008821 |
| 100 | 0,004975 | 0,003571 |
| 500 | 0,002557 | 0,002646 |
| 1.000 | 0,002528 | 0,002466 |
| 1.500 | 0,002563 | 0,002618 |
| 2.000 | 0,002534 | 0,002561 |

**Comparación e interpretación:** reducir a la mitad la entropía inicial reduce la actividad y la entropía durante la fase inicial. Sin embargo, a partir de aproximadamente 500 pasos la trayectoria converge prácticamente al mismo régimen de actividad baja observado en la prueba 001. Al paso 2.000, las medias coinciden con la referencia dentro de la precisión numérica mostrada.

El resultado indica que el valor inicial modifica principalmente el transitorio, pero no elimina la autoamortiguación ni cambia apreciablemente el régimen final. Esto refuerza la hipótesis de que el comportamiento está determinado por la regla dinámica que hace evolucionar la entropía hacia la actividad, y no simplemente por el valor inicial elegido.

**Limitación:** ejecución reproducida directamente a partir del algoritmo en esta sesión; no equivale a una ejecución de CI de GitHub. No se ha modificado ninguna otra regla ni se han añadido fluctuaciones o variables.

**Veredicto provisional:** bajar la entropía inicial a la mitad no resuelve la ralentización. La siguiente investigación debe centrarse en la ley de actualización de la entropía y su acoplamiento con la perturbación, sin cambiarla hasta que se decida el siguiente experimento.
