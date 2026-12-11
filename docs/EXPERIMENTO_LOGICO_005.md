# Experimento lógico 005 — Retirada repetida de productores bajo presión creciente

**Autoría:** JMPR  
**Línea:** Campo informacional celular — prototipo experimental  
**Rama:** `field-cellular-prototype-001`  
**Estado:** simulación exploratoria ejecutada; reglas provisionales.  
**Relación con el motor:** simulación independiente. No modifica `field.py` ni el Explorer original.

## 1. Pregunta

El Experimento lógico 004 mostró que una retirada selectiva única de productores principales no provocaba un colapso apreciable. El 005 aumenta la presión: retirar repetidamente a las células que más novedades han contribuido a producir, con intensidades del 10 %, 25 % y 50 % de la población.

La comparación con retiradas aleatorias equivalentes permite separar el efecto de eliminar productores concretos del efecto general de reducir la población.

## 2. Diseño experimental

Se ejecutaron 70 simulaciones:
- 10 semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- Una condición de control sin retiradas (10 ejecuciones).
- Tres intensidades de retirada selectiva (10 ejecuciones por intensidad).
- Tres intensidades de retirada aleatoria (10 ejecuciones por intensidad).
- 5.000 interacciones por ejecución, salvo extinción.

Cada campo comienza con 16 configuraciones binarias distintas de 16 posiciones. En cada interacción se eligen dos células distintas y se calcula XOR bit a bit.

Reglas de permanencia:
- Si el resultado no había aparecido históricamente, nace una célula con energía 5 y cada progenitora gana 1,5 unidades.
- Si el resultado ya había aparecido, no nace una célula y cada progenitora pierde 1 unidad.
- Todas las células activas pagan 0,02 unidades de mantenimiento por interacción.
- Las células con energía no positiva desaparecen.
- La población máxima es 64; si se supera, se conservan las células de mayor energía y, en caso de empate, mayor edad.

## 3. Intervenciones

Las retiradas se realizan después de las interacciones 1.000, 2.500 y 4.000. En cada intervención se elimina la misma fracción de la población que siga viva:
- 10 %: 7 células cuando la población es 64.
- 25 %: 16 células.
- 50 %: 32 células.

En la condición selectiva se retiran las células con mayor número de participaciones en novedades durante la fase transcurrida desde la intervención anterior (o desde el inicio, para la primera). Cada novedad se contabiliza para ambas progenitoras. Tras cada intervención se reinicia el contador de fase de las supervivientes.

En la condición aleatoria se retira el mismo número de células elegidas al azar mediante un generador independiente, para no alterar la secuencia pseudoaleatoria usada para seleccionar parejas e interacciones.

Las diez semillas se usan emparejadas entre condiciones. La comparación principal se realiza dentro de esta implementación y campaña; no se exige coincidencia numérica exacta con las ejecuciones anteriores, cuyos detalles de generador y secuencia no quedaron archivados como script reproducible.

## 4. Resultados

Las 70 simulaciones completaron las 5.000 interacciones. No hubo extinciones.

| Condición | Población final media (rango) | Configuraciones históricas medias | Novedades en las últimas 1.000 interacciones |
|---|---:|---:|---:|
| Control | 64,0 (64–64) | 3.189,4 | 582,6 |
| Selectiva 10 % | 63,2 (56–64) | 3.227,5 | 594,7 |
| Aleatoria 10 % | 63,7 (61–64) | 3.223,6 | 597,8 |
| Selectiva 25 % | 64,0 (64–64) | 3.219,3 | 586,4 |
| Aleatoria 25 % | 64,0 (64–64) | 3.246,8 | 602,6 |
| Selectiva 50 % | 62,0 (44–64) | 3.265,1 | 602,7 |
| Aleatoria 50 % | 63,7 (61–64) | 3.292,0 | 616,9 |

Las novedades generadas después de la primera intervención (interacciones 1.001–5.000) fueron:

| Condición | Novedades medias posteriores a la primera intervención |
|---|---:|
| Control | 2.451,2 |
| Selectiva 10 % | 2.489,3 |
| Aleatoria 10 % | 2.485,4 |
| Selectiva 25 % | 2.481,1 |
| Aleatoria 25 % | 2.508,6 |
| Selectiva 50 % | 2.526,9 |
| Aleatoria 50 % | 2.553,8 |

La retirada se repitió tres veces en cada ejecución. En la intensidad del 50 %, por ejemplo, se eliminaron 32 células en cada fase y quedaron 32 inmediatamente después de cada intervención. A pesar de ello, las poblaciones se mantuvieron activas y volvieron a crecer.

La diversidad viva final media coincidió con la población final media en todas las condiciones: las células supervivientes tenían configuraciones distintas.

## 5. Interpretación

1. **No aparece colapso por retirada repetida.** Ni siquiera retirar la mitad de la población en tres fases provocó extinción en estas diez semillas.
2. **La retirada selectiva no fue peor que la aleatoria.** En las últimas 1.000 interacciones, la producción media de novedades fue 602,7 con retirada selectiva del 50 %, frente a 616,9 con retirada aleatoria del 50 % y 582,6 en el control.
3. **La población se recupera.** Incluso tras reducirla a 32 células en cada intervención, el sistema volvió a aproximarse al límite de 64.
4. **No se observa una dependencia crítica de los productores principales identificados en cada fase.** El sistema conserva la capacidad de generar novedades después de retirarlos.

El resultado es compatible con una capacidad productora que puede redistribuirse entre las células restantes y las que nacen posteriormente. Sin embargo, este experimento no identifica directamente el mecanismo de esa redistribución.

## 6. Veredicto experimental

**Resultado principal:** resiliencia alta frente a retiradas repetidas, incluso cuando se elimina el 50 % de las células más productivas en tres fases.

En las condiciones probadas, los productores principales no constituyen un núcleo irreemplazable. La población mantiene la producción de novedades y vuelve a crecer después de cada intervención. La retirada selectiva tampoco muestra un perjuicio claro frente a la retirada aleatoria.

Esto describe el comportamiento de esta dinámica XOR con reglas concretas de energía, novedad y capacidad. No demuestra una propiedad general de los campos informacionales ni un mecanismo natural.

## 7. Limitaciones

- Solo se han probado diez semillas por condición.
- El espacio de configuraciones es binario y tiene 16 posiciones.
- La novedad se define como una configuración no vista anteriormente; no se mide su complejidad, utilidad o función.
- Cada novedad se atribuye a ambas progenitoras; no se separa su contribución causal.
- La selección de productores usa participaciones acumuladas dentro de cada fase, no una medida de influencia estructural.
- El límite de 64 células y la regla de energía condicionan la recuperación.
- No se ha estudiado todavía la localización espacial, la interacción local ni la organización funcional.
- La campaña se implementó como simulación independiente con generador pseudoaleatorio de Python. Las comparaciones cuantitativas válidas son las internas a esta campaña; no debe interpretarse una diferencia frente a los promedios del Experimento 004 como un efecto experimental aislado.

## 8. Siguiente paso

El siguiente experimento debería dejar de preguntar únicamente si la población sobrevive. Conviene estudiar **qué hacen las células restantes después de cada retirada**: si aumenta su tasa individual de participación en novedades, si aparecen nuevas células que asumen esa actividad, o si cambia la distribución de interacciones.

La siguiente prueba deberá registrar tasas por célula y por fase, linajes y reemplazo de productores, manteniendo el Explorer original intacto. No introducir todavía formas o clústeres predeterminados.
