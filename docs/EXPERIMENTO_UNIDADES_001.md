# Experimento de diagnóstico — tendencia a formar Unidades 001

**Autoría:** JMPR  
**Responsable de documentación:** ChatGPT  
**Fecha:** 2026-12-11  
**Rama:** `field-cellular-prototype-001`  
**Estado:** diagnóstico exploratorio reproducido; no modifica el motor.

## 1. Pregunta

¿Las reglas actuales del campo celular generan por sí mismas regiones que puedan identificarse como Unidades espaciales persistentes?

La hipótesis de trabajo del proyecto exige que el campo permita la formación espontánea de organizaciones. No se presupone que cualquier regla lo consiga.

## 2. Método

Se leyó la implementación vigente de `experiments/field_cellular/field.py` (prototipo 0.1; entropía inicial 0,04). Se reprodujo directamente su algoritmo en Python, sin cambiar el código del repositorio.

Se realizaron dos comprobaciones:

1. Barrido exploratorio de 12 configuraciones: acoplamiento = 0,18; 0,40; 0,70; 1,00 y tasa de actualización de entropía = 0,04; 0,01; 0,002. Se mantuvieron los demás parámetros, semilla 42 y 2.000 pasos.
2. Repetición con diez semillas (3, 7, 21, 42, 99, 2024, 11, 17, 31, 55) usando la configuración actual y 2.000 pasos. Se inspeccionaron dispersión final, regiones contiguas de signo igual y persistencia temporal del signo entre snapshots de los pasos 500, 1.000, 1.500 y 2.000.

La segmentación por signo se utilizó únicamente como diagnóstico muy simple, no como definición definitiva de Unidad.

## 3. Resultados

### 3.1 Barrido de parámetros

- En las 12 configuraciones, la desviación típica final del estado quedó aproximadamente entre 0,0044 y 0,0079.
- La correlación con la media de las vecinas quedó aproximadamente entre 0,305 y 0,489.
- Reducir la tasa de actualización de entropía mantuvo algo más de dispersión durante la trayectoria, pero no produjo un cambio cualitativo evidente hacia dominios organizados.
- Aumentar el acoplamiento no produjo una mejora monotónica de la correlación: con acoplamiento 1,00 la correlación final descendió a aproximadamente 0,31.

### 3.2 Repetición con diez semillas

- La desviación típica final estuvo aproximadamente entre 0,0054 y 0,0059.
- La coincidencia del signo de cada célula entre snapshots consecutivos rondó el 50 %, es decir, no mostró persistencia temporal significativa en este indicador.
- El número y tamaño de regiones conectadas por signo variaron mucho entre semillas. Como el estado final está muy cerca de cero, estas regiones dependen de pequeñas fluctuaciones y no constituyen evidencia de Unidades.

## 4. Interpretación

**Resultado respaldado:** con las reglas actuales, el campo se amortigua y conserva correlación espacial moderada, pero este diagnóstico no encuentra evidencia sólida de Unidades diferenciadas y persistentes.

La regla de comunicación actual es esencialmente difusiva: cada célula se desplaza hacia la media de sus vecinas. Ese mecanismo suaviza diferencias. La memoria actual tira de cada célula hacia su propio pasado, pero no introduce una realimentación colectiva que mantenga una organización local. La perturbación, a su vez, pierde intensidad cuando cae la variable de entropía.

Por tanto, el modelo actual contiene mecanismos de comunicación y suavizado, pero no un mecanismo explícito de constitución o mantenimiento de Unidades colectivas. Esto es una limitación de esta parametrización y de estas reglas, no una demostración de que un campo informacional no pueda producir Unidades.

## 5. Veredicto

**No demostrado:** tendencia espontánea a formar Unidades bajo las reglas actuales.

**Diagnóstico provisional:** el campo está sesgado hacia la homogeneización y la amortiguación. La correlación vecinal observada en la prueba de referencia no debe confundirse con organización.

## 6. Siguiente experimento propuesto

Crear una variante aislada del motor, sin alterar el prototipo 0.1, para probar una única familia de regla local de realimentación colectiva. La regla deberá permitir que la interacción entre células refuerce una configuración compartida cuando exista coherencia local, pero sin insertar grupos, núcleos, etiquetas ni geometrías prefijadas.

Comparar control y variante con las mismas semillas y parámetros. Medir:

- aparición de dominios a partir de condiciones iniciales desordenadas;
- persistencia temporal de esos dominios;
- diferenciación entre interior y frontera;
- respuesta a perturbaciones;
- dependencia de semilla y parámetros.

Antes de interpretar una región como Unidad, exigir conjuntamente coherencia interna, persistencia y comportamiento distinguible del entorno. No basta con agrupar celdas por signo o por proximidad.

## 7. Limitaciones

- Reproducción directa del algoritmo leído desde GitHub; no equivale a ejecutar los tests o CI del repositorio.
- Barrido pequeño y no exhaustivo.
- La segmentación por signo es un indicador débil y no define ontológicamente una Unidad.
- No se ha modificado ni comprometido el motor original.
