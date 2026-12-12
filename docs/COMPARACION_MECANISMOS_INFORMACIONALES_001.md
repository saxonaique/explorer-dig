# Comparación de mecanismos informacionales en población fija — 001

**Proyecto:** campo informacional celular experimental  
**Responsable documental:** JMPR  
**Rama:** `field-cellular-prototype-001`  
**Estado:** comparación exploratoria reproducible; no es una validación de principios naturales.

## Objetivo

Conservar un punto de referencia antes de ampliar la duración de las simulaciones. Se comparan cuatro variantes sin modificar el motor espacial original ni introducir nacimientos o muertes.

## Diseño

- Población fija: 40 células.
- Estado de cada célula: 16 bits.
- Espacio bidimensional periódico.
- 600 pasos por simulación.
- Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.
- Movimiento espacial de referencia: atracción dentro de 0,15; repulsión dentro de 0,04; escala 0,004; ruido 0,002.
- Interacciones entre células a distancia inferior a 0,13; máximo dos pares por paso.
- Procedencia informacional por bit, propagada mediante XOR.
- Sin reproducción ni mortalidad.

### Variantes

1. **base:** movimiento original e intercambio XOR completo en una célula participante.
2. **move:** añade una atracción débil al movimiento proporcional a la semejanza Hamming de los estados.
3. **partial:** movimiento original; en cada interacción actualiza una fracción de los bits de una célula objetivo con los bits correspondientes del XOR de ambas células. Fracción: 15–50 %, según la distancia Hamming.
4. **combined:** combina el acoplamiento informacional al movimiento y el intercambio parcial.

En las variantes parcial y combinada se usan generadores aleatorios separados para movimiento e interacción, evitando que el número de bits seleccionados altere accidentalmente el ruido espacial. Por ello, las semillas y estados iniciales están controlados, pero no todos los flujos aleatorios son idénticos entre variantes.

## Resultados

Medias de diez semillas al paso 600:

| Medición | Base | Movimiento acoplado | Intercambio parcial | Combinada |
|---|---:|---:|---:|---:|
| Componentes espaciales | 17,8 | 15,7 | 19,3 | 16,6 |
| Tamaño del grupo mayor | 8,7 | 9,2 | 8,5 | 9,0 |
| Interacciones dentro de componentes por semilla | 531,2 | 613,4 | 524,9 | 614,9 |
| Interacciones entre componentes por semilla | 668,8 | 586,6 | 675,1 | 585,1 |
| Células receptoras por origen | 4,7775 | 4,4000 | 8,6250 | 8,3875 |
| Componentes alcanzados por origen | 2,3125 | 1,8325 | 3,4600 | 2,7250 |
| Orígenes representados | 40 | 40 | 40 | 40 |
| Hamming medio dentro del componente | 7,9386 | 8,0004 | 7,9654 | 7,9304 |
| Hamming medio entre componentes | 8,0299 | 8,0311 | 8,0118 | 7,9533 |

## Interpretación

- El acoplamiento entre semejanza informacional y movimiento favorece cierta concentración geométrica: menos componentes y más interacciones dentro de componentes que en la referencia.
- El intercambio parcial distribuye la procedencia de cada origen a más células y a más componentes que el XOR completo.
- La variante combinada conserva buena parte de ambos efectos: mayor circulación de procedencias que la referencia y mayor concentración espacial.
- No aparece una reducción clara de la distancia Hamming dentro de los grupos. Por tanto, concentración espacial no equivale todavía a identidad informacional compartida.
- Los 40 orígenes iniciales siguen representados en las cuatro variantes.

## Límites

Son medias descriptivas de diez semillas. No se ha estimado significación estadística. Las reglas son decisiones experimentales provisionales, no leyes del campo ni afirmaciones sobre sistemas biológicos. La comparación de cuatro variantes sirve para orientar la siguiente observación, no para declarar un mecanismo ganador.

## Siguiente etapa

Mantener las cuatro reglas sin cambios y prolongar las simulaciones, registrando la evolución temporal. La pregunta inmediata es si las diferencias observadas son transitorias, persistentes o cambian de dirección con el tiempo.

**Integridad:** no se modifica `spatial_field.py` ni el motor Explorer original.
