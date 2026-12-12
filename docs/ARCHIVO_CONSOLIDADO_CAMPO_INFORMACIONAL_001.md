# Archivo consolidado de la fase de construcción del campo informacional celular

**Proyecto:** campo informacional celular experimental  
**Responsable documental:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** archivo histórico consolidado; reúne resultados previos y distingue los reproducidos de los provisionales.  
**Alcance:** esta línea es independiente de Génesis DIG y de DIG v3.0.

## 1. Propósito de esta fase

Antes de poner el campo a prueba con preguntas más ambiciosas, se construyó un entorno experimental pequeño para comprobar que podía mantener actividad, movimiento, interacción y evolución informacional. Las reglas utilizadas fueron provisionales: se introdujeron para explorar el comportamiento del sistema, no como postulados de la naturaleza ni como principios DIG.

La fase queda cerrada como etapa de construcción básica. Esto no significa que el campo sea una representación física validada; significa que ya dispone de dinámica suficiente para iniciar experimentos dirigidos sobre amplificación, retroacción y aparición de configuraciones persistentes.

## 2. Motores y variantes conservados

### 2.1 Campo matricial inicial

- `experiments/field_cellular/field.py`
- Matriz 32×32; estado continuo, memoria y variable operacional denominada entropía.
- Acoplamiento a la media de vecinas, atracción a memoria, relajación y perturbación.
- El campo tendía a perder actividad y aproximarse a un régimen de baja actividad. La entropía inicial modificaba el transitorio, pero no evitaba la convergencia.
- La variable de entropía es operacional y provisional; no equivale automáticamente a entropía de Shannon, von Neumann o termodinámica.

### 2.2 Campo espacial con constitución celular

- `experiments/field_cellular/spatial_field.py`
- Variante aislada, no sustituye al motor matricial.
- Población inicial 40, máximo 128; estados de 16 bits; espacio toroidal 2D.
- Movimiento con atracción y repulsión; interacciones XOR; energía, nacimientos y mortalidad potencial.
- En diez semillas, el motor alcanzó 128 células en una media de 55,8 pasos, con 88 nacimientos por ejecución y ninguna muerte en 600 pasos.
- Después de alcanzar el límite, el campo seguía moviéndose e interactuando. Se detectaron resultados XOR nuevos que no se conservaban por haber alcanzado la capacidad máxima.
- La energía no generaba mortalidad apreciable en la escala temporal probada.
- La agrupación espacial era geométrica; no se demostró que los grupos fueran unidades funcionales.

### 2.3 Campo espacial de población fija

Para aislar la dinámica sin que la reproducción dominara los resultados, se desarrolló una campaña independiente con 40 células fijas, sin nacimientos ni muertes, estados de 16 bits y diez semillas (3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55).

Reglas de referencia:
- Espacio toroidal 2D.
- Atracción dentro de radio 0,15 y repulsión dentro de 0,04.
- Escala de desplazamiento 0,004 y ruido 0,002.
- Interacciones dentro de radio 0,13; hasta dos parejas por paso.
- XOR completo o intercambio parcial de bits, según variante.

## 3. Experimentos previos y resultados conservados

### 3.1 Lógica OR, AND y XOR

Los experimentos lógicos 001–005 exploraron reglas de combinación y constitución de células en simulaciones separadas:
- XOR produjo mayor diversidad que OR y AND en la configuración ensayada.
- Las reglas OR y AND tendieron a saturación o extinción en los diseños posteriores; XOR mantuvo la población en determinadas condiciones.
- Se realizaron pruebas de distribución de novedades y retirada de productores.
- Los recuentos de nacimientos comunicados en una versión del experimento lógico 005 tuvieron inconsistencias. No deben reutilizarse como cifras verificadas sin reproducir el código y los datos originales.
- Estos ensayos sirvieron como exploración de reglas, no como explicación de la dinámica del campo actual.

### 3.2 Trazabilidad informacional 001

Informe y código:
- [Informe de trazabilidad](EXPERIMENTO_TRAZABILIDAD_INFORMACIONAL_001.md)
- [Script](../experiments/field_cellular/track_information_lineage.py)

Diseño: 40 células, 16 bits, población fija, 600 pasos, diez semillas. La procedencia de cada bit se siguió mediante etiquetas algebraicas GF(2), propagadas por XOR.

Resultados comunicados:
- 12.000 interacciones agregadas en la campaña.
- 5.312 dentro del mismo componente espacial (44,27 %) y 6.688 entre componentes (55,73 %).
- En el paso 600, media de 4,78 células receptoras por origen y 2,31 componentes alcanzados por origen.
- Hamming medio: 7,94 dentro de componentes y 8,03 entre componentes; no aparece semejanza informacional interna clara.
- Los 40 orígenes iniciales seguían representados.

Interpretación: las contribuciones de origen pueden circular por varias células y cruzar componentes espaciales, sin producir por ello estados semejantes. La procedencia GF(2) mide paridad algebraica y no es una medida semántica de información.

### 3.3 Comparación de mecanismos informacionales 001

Informe y código:
- [Comparación](COMPARACION_MECANISMOS_INFORMACIONALES_001.md)
- [Script comparativo](../experiments/field_cellular/compare_fixed_field_variants.py)

Se compararon cuatro variantes: base (XOR completo), acoplamiento informacional al movimiento, intercambio parcial y combinación de ambos.

Medias comunicadas a 600 pasos (diez semillas):
- Base: 17,8 componentes; grupo mayor 8,7; 4,78 células receptoras por origen.
- Movimiento acoplado: 15,7 componentes; grupo mayor 9,2; 4,40 receptoras por origen.
- Intercambio parcial: 19,3 componentes; grupo mayor 8,5; 8,63 receptoras por origen.
- Combinada: 16,6 componentes; grupo mayor 9,0; 8,39 receptoras por origen.
- Hamming dentro de grupos permaneció cerca de ocho bits en las cuatro variantes.

Lectura: el acoplamiento alteró la organización geométrica y el intercambio parcial extendió la procedencia a más células. No se observó convergencia informacional dentro de grupos.

### 3.4 Observación prolongada 002

Informe: [Observación prolongada](OBSERVACION_PROLONGADA_CAMPO_002.md).

La campaña se prolongó hasta 1.200 pasos. En las cuatro variantes disminuyeron los componentes espaciales y aumentó ligeramente el grupo mayor. Las interacciones internas pasaron a superar las externas en el recuento acumulado. El Hamming interno siguió próximo a ocho bits. La organización espacial progresó, pero no apareció identidad informacional compartida.

### 3.5 Observación prolongada hasta 4.800 pasos y agrupaciones

En una campaña posterior se comunicó que, entre 600 y 4.800 pasos, las agrupaciones espaciales continuaban reorganizándose y finalmente se estabilizaban aproximadamente. En la variante combinada, el número medio de componentes comunicado descendió de 16,6 a 8,1; en la base, de 17,8 a 9,6.

También se comunicó:
- La coherencia de desplazamiento entre miembros de un mismo componente era prácticamente igual a la de controles aleatorios; no se detectó coordinación colectiva consistente.
- La retención de parejas dentro de un mismo grupo tras 100 pasos fue aproximadamente 74,8 % en base y 76,8 % en combinada.
- El Jaccard de grupos no unitarios fue aproximadamente 80,1 % y 83,3 %, respectivamente.
- Hamming dentro de componentes siguió próximo a ocho bits.

Estos resultados sugieren persistencia geométrica parcial, no una unidad funcional ni una identidad informacional compartida. Las cifras de esta campaña se conservan como resultados comunicados en la fase previa; el artefacto de ejecución y los datos por semilla deben acompañar cualquier reproducción futura.

## 4. Perturbación informacional: registro crítico y estado de validación

Se realizaron y discutieron pruebas exploratorias de perturbación: cambiar dos bits de una célula en una agrupación y comparar una continuación intervenida con otra de control.

La primera comparación comunicó una propagación extensa en la variante con acoplamiento información-movimiento. Después se identificó un posible artefacto: la selección de parejas dependía de los índices de una lista de candidatos, por lo que pequeños cambios geométricos podían alterar radicalmente qué parejas se elegían.

Una prueba posterior comunicó que, al estabilizar prioridades aleatorias por pareja, la perturbación se extendía principalmente dentro del grupo original y apenas alcanzaba células externas. También comunicó coincidencia del 100 % de las parejas seleccionadas durante esa prueba.

**Estado de evidencia: provisional, pendiente de reproducción independiente.** En el estado actual del repositorio no se ha localizado un script ni un conjunto de datos por semilla que reproduzca de extremo a extremo esas dos campañas de perturbación. Por ello:
- No se tratarán sus porcentajes como resultados consolidados.
- Se conserva la observación como antecedente y como advertencia metodológica.
- El nuevo programa de pruebas deberá incluir snapshots completos, RNG clonados, prioridades de interacción explícitas y controles emparejados.
- No se afirmará propagación causal a escala del campo hasta separar transmisión directa, cambios de movimiento y cambios en la selección de encuentros.

## 5. Conclusiones de la fase de construcción

El campo ha demostrado capacidad operacional para:
1. mantener células y estados diferenciados;
2. producir movimiento espacial e interacciones;
3. transformar estados informacionales;
4. generar agrupaciones geométricas parcialmente persistentes;
5. distribuir procedencias informacionales entre células y componentes;
6. responder a cambios en las reglas de movimiento e intercambio.

Todavía no ha demostrado:
- configuraciones localizadas con identidad funcional persistente;
- amplificación selectiva de fluctuaciones;
- retroacción capaz de reorganizar robustamente la dinámica;
- aparición espontánea de estructuras que interactúen como unidades;
- equivalencia entre agrupaciones geométricas y objetos físicos.

## 6. Decisiones de continuidad

- Mantener intactos `field.py`, `spatial_field.py` y los motores originales de Explorer.
- Usar población fija como banco de pruebas inicial para aislar mecanismos.
- Mantener XOR como referencia histórica, no como regla privilegiada.
- Crear una segunda transformación informacional independiente.
- Separar en los experimentos la producción de una fluctuación, su amplificación, la modificación de la dinámica y la aparición de estructuras.
- Conservar resultados negativos y controles.
- No imponer clústeres, partículas ni formas predefinidas.
- No actualizar el repositorio en cada iteración: archivar campañas completas con código, parámetros, semillas, resultados y límites.

## 7. Estado

**Fase de construcción básica: cerrada para iniciar experimentos dirigidos.**

Este cierre es operativo, no una afirmación de que el modelo represente ya un campo físico. La siguiente fase pregunta si una dinámica informacional puede amplificar fluctuaciones, retroactuar sobre su propia evolución y generar configuraciones localizadas persistentes.
