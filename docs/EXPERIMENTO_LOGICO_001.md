# Experimento lógico 001: interacción y constitución de nuevas células

**Autoría:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** prueba exploratoria ejecutada; reglas provisionales.  
**Relación con el motor:** simulación independiente de la matriz `field.py`. No modifica el motor original ni su dinámica.

## Objetivo

Comparar tres operaciones lógicas sencillas —OR, AND y XOR— como reglas experimentales de interacción entre configuraciones informacionales. La pregunta no es cuál representa la naturaleza, sino qué comportamientos distintos permite producir cada regla cuando el resultado se incorpora al propio campo y puede intervenir en interacciones posteriores.

## Modelo de prueba

- Cada célula contiene una configuración binaria de 16 posiciones.
- Se inicia con 16 células cuyas configuraciones se generan aleatoriamente.
- En cada interacción se seleccionan al azar dos células distintas entre todas las existentes, incluidas las producidas en interacciones anteriores.
- Se aplica una única operación a sus configuraciones: OR, AND o XOR bit a bit.
- El resultado se incorpora como una célula adicional. Las dos células progenitoras permanecen.
- La nueva célula puede ser seleccionada en interacciones posteriores.
- Para esta primera prueba, también se incorporan resultados repetidos: aumenta el número de entidades aunque la configuración ya exista. Se distingue, por tanto, entre número de células y número de configuraciones distintas.
- Se realizan 1.000 interacciones por ejecución. Semilla principal: 42.
- Se repite la comparación con diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- Las tres operaciones parten de las mismas condiciones iniciales y usan el mismo esquema de selección aleatoria.

## Resultados principales — semilla 42

| Indicador tras 1.000 interacciones | OR | AND | XOR |
|---|---:|---:|---:|
| Células totales | 1.016 | 1.016 | 1.016 |
| Configuraciones distintas | 38 | 37 | 928 |
| Configuraciones nuevas respecto al inicio | 22 | 21 | 912 |
| Resultados repetidos | 978 | 979 | 88 |
| Densidad media de bits activos en todas las células | 0,984 | 0,014 | 0,498 |
| Profundidad máxima de descendencia | 22 | 22 | 22 |

La primera configuración nueva apareció en la primera interacción en los tres casos.

### Evolución de configuraciones distintas

| Interacciones | OR | AND | XOR |
|---:|---:|---:|---:|
| 10 | 23 | 23 | 23 |
| 50 | 33 | 30 | 57 |
| 100 | 36 | 34 | 101 |
| 250 | 38 | 36 | 226 |
| 500 | 38 | 37 | 456 |
| 1.000 | 38 | 37 | 928 |

## Repetición con diez semillas

Número de configuraciones distintas al finalizar 1.000 interacciones:

- OR: media 44,9; valores entre 32 y 55.
- AND: media 43,1; valores entre 35 y 58.
- XOR: media 943,9; valores entre 908 y 972.

La diferencia entre XOR y las otras dos operaciones se mantiene en las diez semillas probadas.

## Lectura del resultado

1. **Las operaciones no son intercambiables.** Con las mismas condiciones de partida, producen dinámicas informacionales muy diferentes.
2. **OR tiende a saturar las configuraciones.** Los bits activos se acumulan rápidamente y muchas interacciones posteriores producen resultados ya presentes.
3. **AND tiende a vaciar las configuraciones.** La mayoría de los bits se apagan y también aparecen muchas repeticiones.
4. **XOR conserva una diversidad mucho mayor en esta prueba.** Genera configuraciones distintas con mucha más frecuencia y mantiene una densidad media de bits cercana a la mitad.
5. Las células descendientes sí participan en interacciones posteriores: la profundidad máxima de descendencia llega a 22. Esto confirma que el resultado no se limita a una generación aislada.

## Veredicto experimental

En este modelo mínimo, XOR es la operación que más diversidad de configuraciones produce y mantiene durante las 1.000 interacciones. OR y AND muestran tendencias de saturación opuestas: acumulación y vaciado de bits, respectivamente.

El resultado es interesante porque demuestra que una regla de interacción sencilla puede cambiar radicalmente la evolución del campo. No demuestra que XOR sea una regla natural ni que la diversidad obtenida constituya por sí sola organización, estabilidad o emergencia física.

## Limitaciones importantes

- No hay todavía localización espacial: las células están en una población de entidades, no en posiciones de una matriz.
- No hay eliminación, transformación ni fusión de células; cada interacción añade una entidad.
- La incorporación de resultados repetidos está permitida, por lo que el crecimiento del número total de células es impuesto por el diseño de esta prueba.
- Las configuraciones son cadenas binarias de longitud fija; no se ha probado información de longitud variable.
- No se ha medido todavía si las configuraciones nuevas persisten por su capacidad de interacción o si simplemente permanecen almacenadas.
- Los resultados dependen del espacio de configuraciones y de la regla de selección de parejas.

## Siguiente paso experimental

Conservar OR, AND y XOR como reglas comparables, sin declarar ninguna como definitiva. La siguiente prueba debería introducir una forma de actividad o selección interna que permita observar no solo cuántas configuraciones aparecen, sino cuáles continúan participando y qué efectos producen en el campo. Después se podrá estudiar la incorporación espacial y la aparición o desaparición de organizaciones, sin imponerlas de antemano.
