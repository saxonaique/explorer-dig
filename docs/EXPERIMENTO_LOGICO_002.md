# Experimento lógico 002: permanencia condicionada por la interacción

**Autoría:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** simulación exploratoria ejecutada; reglas provisionales.  
**Relación con el motor:** simulación independiente. No modifica `field.py` ni el Explorer original.

## Pregunta

En el experimento lógico 001 se incorporaba siempre cada resultado, incluso si repetía una configuración existente. Eso garantizaba crecimiento del número de células. Aquí se prueba algo distinto: que la permanencia de las células dependa de lo que ocurre cuando participan en interacciones.

## Reglas de esta prueba

- Configuraciones binarias de 16 posiciones.
- 16 células iniciales generadas aleatoriamente.
- En cada paso se eligen dos células distintas al azar y se aplica OR, AND o XOR.
- Si el resultado es una configuración nunca vista, se incorpora una célula nueva; sus dos progenitoras reciben +1,5 unidades de vitalidad y la nueva célula empieza con 5.
- Si el resultado ya apareció antes, no se incorpora otra célula; las dos participantes pierden 1 unidad de vitalidad.
- Todas las células activas pagan un coste de mantenimiento de 0,02 por interacción.
- Las células cuya vitalidad llega a cero salen del campo.
- La población tiene un máximo de 64 células; si se supera, se descartan las de menor vitalidad.
- Se ejecutan hasta 5.000 interacciones. Se comparan diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.

La vitalidad y sus valores son un mecanismo experimental elegido para probar permanencia diferencial. No se interpretan como una magnitud física ni como una propiedad descubierta de la información.

## Resultados

### Semilla 42

| Indicador | OR | AND | XOR |
|---|---:|---:|---:|
| Interacciones completadas | 362 | 381 | 5.000 |
| Estado final | Extinción | Extinción | Población al límite |
| Células al final | 1 antes de detenerse | 1 antes de detenerse | 64 |
| Configuraciones distintas vistas históricamente | 101 | 106 | 3.601 |

OR y AND perdieron la capacidad de sostener una población de al menos dos células. XOR mantuvo la población activa durante las 5.000 interacciones y alcanzó el límite de 64 células.

### Repetición con diez semillas

| Operación | Resultado en diez semillas |
|---|---|
| OR | Extinción en las 10; entre 252 y 377 interacciones |
| AND | Extinción en las 10; entre 209 y 462 interacciones |
| XOR | Ninguna extinción; población de 64 en las 10 al llegar a 5.000 interacciones |

Configuraciones distintas vistas históricamente en las diez ejecuciones:
- OR: entre 69 y 107.
- AND: entre 58 y 133.
- XOR: entre 3.253 y 3.601.

## Interpretación

1. **La permanencia cambia radicalmente según la operación.** Con estas reglas, OR y AND no sostienen la población; XOR sí.
2. En OR y AND, los resultados nuevos se vuelven menos frecuentes conforme las configuraciones se saturan. Las interacciones repetidas consumen vitalidad y la población termina extinguiéndose.
3. En XOR, las interacciones siguen generando configuraciones nuevas con suficiente frecuencia para compensar el coste de mantenimiento y sostener la población.
4. Las células descendientes participan en interacciones posteriores; por tanto, el campo tiene una dinámica recursiva de constitución.
5. La población XOR alcanza el máximo impuesto de 64. Esto no demuestra que 64 sea un tamaño natural o estable: es un límite computacional de esta prueba.

## Veredicto

En este modelo, la novedad de los resultados tiene consecuencias para la permanencia de las células: producir configuraciones nuevas favorece la continuidad de las participantes, mientras que repetir resultados reduce su vitalidad. Bajo este mecanismo, XOR sostiene una población activa y OR/AND no lo hacen.

Es un resultado comparativo claro, pero condicionado por la regla de vitalidad que hemos introducido. No demuestra que la novedad deba ser premiada en un campo natural ni que XOR sea una regla fundamental. La regla de permanencia es provisional y podrá sustituirse o eliminarse.

## Límites

- No hay todavía localización espacial ni vecindad: la población es un conjunto de entidades.
- No hay fusión, división interna ni eliminación por interacción física; la salida ocurre por la regla de vitalidad.
- La selección de parejas es aleatoria y uniforme.
- El máximo de 64 células limita el crecimiento.
- «Configuraciones vistas históricamente» incluye células que pudieron desaparecer; no equivale a diversidad presente.
- No se ha explorado todavía la sensibilidad a otros valores de vitalidad, mantenimiento o tamaño de configuración.

## Siguiente paso

Antes de introducir clústeres, conviene estudiar si la actividad persistente de XOR depende de una diversidad realmente distribuida entre muchas células o si unas pocas configuraciones dominan las interacciones. Después podremos añadir localización espacial y permitir que las nuevas células ocupen el campo, sin imponer formas de organización.
