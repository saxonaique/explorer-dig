# Observación prolongada del campo informacional celular — 002

**Proyecto:** campo informacional celular experimental  
**Responsable documental:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** observación exploratoria; resultados descriptivos.

## Objetivo

Comprobar si las diferencias observadas a 600 pasos se mantienen, cambian o desaparecen al prolongar la dinámica hasta 1.200 pasos, sin introducir reglas nuevas.

## Método

Se repitieron las cuatro variantes de la comparación 001:
- `base`: movimiento original e intercambio XOR completo.
- `move`: acoplamiento débil de semejanza informacional al movimiento.
- `partial`: intercambio parcial de bits.
- `combined`: acoplamiento al movimiento más intercambio parcial.

Condiciones:
- 40 células fijas; sin nacimientos ni muertes.
- 16 bits por célula.
- Espacio bidimensional periódico.
- Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- 1.200 pasos.
- Se calcularon métricas al paso 600 y al 1.200 ejecutando cada duración desde las mismas condiciones iniciales. La ejecución de 1.200 pasos no reinicia ni altera las reglas.
- Se optimizó únicamente el cálculo de distancia Hamming mediante una tabla de consulta; la regla matemática y las condiciones experimentales no cambian.

## Resultados

Medias de diez semillas:

| Variante | Paso | Componentes | Grupo mayor | Interacciones dentro | Interacciones entre | Receptoras por origen | Grupos alcanzados por origen | Hamming dentro | Hamming entre |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base | 600 | 17,8 | 8,7 | 531,2 | 668,8 | 4,777 | 2,313 | 7,939 | 8,030 |
| Base | 1.200 | 14,3 | 9,8 | 1.542,3 | 857,7 | 5,293 | 2,070 | 8,018 | 7,979 |
| Move | 600 | 15,7 | 9,2 | 613,4 | 586,6 | 4,400 | 1,833 | 8,000 | 8,031 |
| Move | 1.200 | 13,0 | 9,7 | 1.691,2 | 708,8 | 4,607 | 1,667 | 8,046 | 8,016 |
| Partial | 600 | 19,3 | 8,5 | 524,9 | 675,1 | 8,625 | 3,460 | 7,965 | 8,012 |
| Partial | 1.200 | 13,4 | 9,2 | 1.523,3 | 876,7 | 9,518 | 2,545 | 8,044 | 8,028 |
| Combined | 600 | 16,6 | 9,0 | 614,9 | 585,1 | 8,388 | 2,725 | 7,930 | 7,953 |
| Combined | 1.200 | 12,2 | 9,7 | 1.670,3 | 729,7 | 9,100 | 2,132 | 7,986 | 8,009 |

**Nota:** las interacciones dentro y entre componentes son recuentos acumulados por simulación, promediados entre las diez semillas. Las restantes métricas son medidas al final de cada duración.

## Lectura de los resultados

### 1. La organización espacial continúa

En las cuatro variantes disminuye el número medio de componentes entre 600 y 1.200 pasos. El grupo mayor también aumenta ligeramente. La dinámica espacial no se detiene al alcanzar 600 pasos.

La variante combinada termina con 12,2 componentes de media, frente a 16,6 a los 600 pasos. La variante base también evoluciona (17,8 a 14,3), por lo que la reorganización no depende exclusivamente del acoplamiento informacional.

### 2. Aumenta la proporción de interacciones internas

En las cuatro variantes, las interacciones internas pasan a ser más numerosas que las externas durante el segundo tramo acumulado. Esto es compatible con una mayor concentración espacial de los encuentros. No implica aislamiento completo: las interacciones entre componentes siguen existiendo.

### 3. La procedencia se sigue distribuyendo

El intercambio parcial mantiene más células receptoras por origen que el XOR completo. En la variante combinada la media pasa de 8,388 a 9,100 células receptoras por origen. Sin embargo, la media de componentes espaciales alcanzados por origen baja de 2,725 a 2,132.

Esto sugiere que las contribuciones de origen llegan a más células, pero se concentran progresivamente en menos componentes espaciales. No equivale a que las células compartan el mismo estado.

### 4. No aparece convergencia informacional clara

La distancia Hamming media dentro de los componentes sigue cerca de ocho bits, tanto a 600 como a 1.200 pasos. No se observa una aproximación sostenida entre los estados de las células que comparten componente espacial.

La organización geométrica y la semejanza informacional siguen siendo fenómenos distintos en este modelo.

## Veredicto provisional

El campo permanece dinámico durante el doble de tiempo y la reorganización espacial continúa. El mecanismo combinado conserva una circulación amplia de procedencias y una concentración espacial creciente. No hay evidencia de identidad informacional compartida ni de una estructura funcional persistente.

No se añaden reglas nuevas en esta etapa. La siguiente observación debería ampliar el horizonte temporal y comprobar si la reducción de componentes continúa, se estabiliza o revierte.

## Limitaciones

- Diez semillas; resultados descriptivos, no pruebas de significación.
- El grupo mayor y los componentes son definiciones geométricas basadas en radio 0,04.
- La procedencia se calcula mediante paridad XOR bit a bit; no representa por sí misma significado semántico.
- No se ha añadido memoria celular, reproducción, mortalidad ni respuesta causal de la actividad informacional a la dinámica, más allá de los dos acoplamientos explícitos de las variantes.
- No se ha demostrado persistencia de unidades funcionales.

**Integridad:** motor espacial original y Explorer permanecen intactos.
