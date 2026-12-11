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
