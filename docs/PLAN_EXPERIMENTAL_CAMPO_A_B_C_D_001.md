# Programa experimental A–D para el campo informacional

**Proyecto:** campo informacional celular experimental  
**Responsable:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** plan de trabajo; las hipótesis no se consideran resultados.

## Pregunta central

¿Puede un campo informacional generar espontáneamente configuraciones localizadas que persistan, interactúen, se transformen y produzcan otras configuraciones?

No se pretende reproducir la ontología ni las ecuaciones de la física actual. Se investigarán mecanismos dinámicos mínimos que puedan hacer posible la aparición de configuraciones con propiedades de objeto.

## Principios de diseño

1. No programar formas, partículas, clústeres ni resultados esperados.
2. Mantener el motor original y XOR como referencia inalterada.
3. Construir variantes aisladas y comparables.
4. Separar observaciones, hipótesis e interpretaciones.
5. Conservar resultados negativos.
6. Usar semillas emparejadas y controles reproducibles.
7. No confundir analogías con resonancia, retroacción o fragmentación física con demostraciones de esos fenómenos.
8. Empezar con reglas simples y añadir complejidad solo cuando un resultado justifique hacerlo.

## Etapa A — Segunda transformación informacional

### Objetivo
Construir una transformación no equivalente a XOR que dependa de la información de las células que interactúan y de un resumen del estado local del campo.

### Hipótesis
Una transformación no lineal y dependiente del contexto puede producir una evolución informacional diferente del intercambio XOR, sin imponer de antemano estructuras espaciales.

### Diseño inicial propuesto
- Mantener 40 células, 16 bits, población fija y la geometría del campo de referencia.
- Mantener la regla de movimiento separada y constante en la primera comparación.
- En cada encuentro, calcular un contexto local a partir de las células situadas dentro del radio de interacción. El contexto será un resumen bit a bit de la mayoría local; los empates se resolverán mediante una regla determinista documentada.
- Comparar XOR completo con una transformación contextual no lineal: para cada bit, el resultado será la mayoría de los tres valores correspondientes (estado de la primera célula, estado de la segunda y contexto local).
- Actualizar una célula objetivo, elegida con el mismo protocolo aleatorio emparejado entre variantes.
- No introducir aún memoria histórica ni amplificación explícita. Así se podrá atribuir cualquier diferencia al contexto local y a la no linealidad de la transformación.
- Registrar diversidad de estados, tasas de cambio por célula, persistencia de configuraciones, correlación espacial, actividad y distribución de interacciones.

### Controles
- XOR de referencia.
- Transformación contextual.
- Contexto local aleatorizado manteniendo distribución y frecuencia de bits.
- Contexto local congelado durante una campaña, como control de dependencia dinámica.

### Criterio de evaluación
La nueva transformación debe producir diferencias reproducibles frente a XOR en varias semillas. No se considerará mejor por producir más agrupaciones o más homogeneidad: se evaluará la dinámica completa y se conservarán resultados negativos.

## Etapa B — Amplificación de fluctuaciones

### Objetivo
Comprobar si pequeñas fluctuaciones iniciales pueden crecer selectivamente según el estado dinámico local del campo.

### Hipótesis
La respuesta a una perturbación no es uniforme: ciertas configuraciones o condiciones locales pueden amplificarla, mientras otras la amortiguan.

### Diseño
- Partir de snapshots idénticos del campo.
- Crear una réplica de control y otra con una perturbación mínima.
- Medir la distancia entre ambas trayectorias a lo largo del tiempo.
- Repetir con perturbaciones en distintas células y estados locales.
- Comparar la transformación XOR con la transformación contextual de A.
- Introducir después una modulación periódica suave de un parámetro de transformación para comprobar si existen bandas de amplificación dependientes de la frecuencia. Esta última prueba será necesaria para hablar de resonancia paramétrica en sentido operacional.

### Mediciones
Crecimiento o amortiguación de la diferencia, selectividad por frecuencia o estado, duración, localización, propagación y dependencia de la semilla.

## Etapa C — Retroacción

### Objetivo
Comprobar si los resultados de las interacciones modifican las condiciones que gobiernan interacciones posteriores.

### Hipótesis
La actividad informacional acumulada puede modificar el comportamiento futuro del campo, generando una retroacción no reducible a una respuesta instantánea.

### Diseño gradual
1. Registrar una variable local de actividad o historia sin que afecte al campo.
2. Validar que la instrumentación no altera la dinámica.
3. Permitir que esa variable module débilmente una propiedad de la transformación.
4. Comparar con un control donde la misma señal histórica se reproduce fuera de fase o se permuta entre regiones.
5. Evaluar estabilidad, ciclos, amplificación, amortiguación y cambios de organización.

La retroacción no se dará por demostrada por el mero hecho de que una variable cambie después de una interacción: debe existir un efecto causal sobre la dinámica posterior.

## Etapa D — Aparición de configuraciones localizadas

### Objetivo
Buscar configuraciones que aparezcan sin definir previamente su forma y que mantengan propiedades reconocibles mientras evolucionan.

### Criterios operacionales iniciales
Una configuración candidata deberá:
- estar localizada respecto al entorno;
- persistir durante una ventana temporal definida;
- mostrar continuidad de identidad dinámica aunque cambien sus células o bits;
- responder de forma reproducible a interacciones;
- poder transformarse, dividirse, fusionarse o desaparecer bajo condiciones observables.

### Controles
- Comparación con el campo sin la transformación candidata.
- Comparación con configuraciones aleatorias de igual tamaño.
- Seguimiento de identidad temporal mediante solapamiento de células, estado y propiedades dinámicas.
- Interacciones entre dos configuraciones candidatas, sin imponer el resultado.

### Resultado buscado
No se busca que aparezcan partículas por decreto. Se busca identificar si el campo genera configuraciones localizadas persistentes que merezcan ser estudiadas como unidades dinámicas.

## Orden de ejecución

A → B → C → D, con retroalimentación entre etapas si los resultados lo justifican. A se implementa primero. B no debe mezclar amplificación con retroacción. C incorpora historia causal después de caracterizar la transformación. D estudia configuraciones emergentes sin imponer su forma.

## Registro obligatorio de cada campaña

- Pregunta e hipótesis.
- Código y hash/commit exactos.
- Parámetros, semillas y condiciones iniciales.
- Controles y variables medidas.
- Resultados por semilla y agregados.
- Pruebas de reproducibilidad.
- Observaciones, inferencias y límites separados.
- Veredicto: apoyada, no apoyada o inconclusa.
- Próximo experimento derivado.

**Regla de interpretación:** una analogía física sirve para formular una pregunta experimental; no valida por sí misma la equivalencia del mecanismo.
