# Experimento de campo espacial 001 — movilidad, atracción y repulsión

**Autoría:** JMPR  
**Estado:** prueba exploratoria inicial; reglas provisionales.  
**Rama:** `field-cellular-prototype-001`  
**Implementación:** `experiments/field_cellular/spatial_field.py`

## Objetivo

Ampliar el campo celular con una dimensión espacial dinámica. La finalidad no es estudiar biológicamente las células ni explicar por qué aparece una agrupación concreta. Se trata de comprobar que el campo puede alojar células móviles, interacción local, constitución de nuevas células y agrupaciones espontáneas.

## Qué faltaba

El motor matricial anterior tenía comunicación entre posiciones vecinas, pero las posiciones estaban ocupadas de forma fija. Los experimentos lógicos permitían constituir nuevas células, pero la población no tenía posiciones ni fuerzas espaciales. Por tanto, ninguno reunía movilidad, atracción/repulsión y constitución en un mismo campo.

## Reglas provisionales introducidas

1. Espacio bidimensional periódico, de tamaño unitario.
2. Cada célula tiene posición, configuración binaria de 16 bits y energía operacional.
3. Atracción suave entre células dentro de un radio configurable.
4. Repulsión de corto alcance para evitar la superposición.
5. Ruido de movimiento pequeño para permitir exploración espacial.
6. Células próximas pueden interactuar; se aplica XOR a sus configuraciones.
7. Si el resultado no se había visto y no se alcanzó la capacidad máxima, se constituye una célula nueva cerca del punto medio de sus progenitoras.
8. La energía y el límite poblacional son mecanismos experimentales provisionales, no propiedades asumidas de la naturaleza.
9. No existe una regla que ordene formar clústeres. Los tamaños de componente se calculan solo como diagnóstico posterior.

## Ejecución exploratoria

Diez semillas: 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55.  
Parámetros comunes: 40 células iniciales, capacidad máxima 128, 600 pasos, atracción 0.004, repulsión 5.0, ruido de movimiento 0.002, radio de atracción 0.15, radio de repulsión 0.04 e interacción a distancia 0.13.

### Resultados

- Las diez ejecuciones alcanzaron 128 células.
- Nacimientos constituidos: 88 por simulación (40 células iniciales hasta el límite de 128).
- Interacciones registradas: entre 2.344 y 2.363; media 2.356.
- No hubo extinción.
- El análisis de componentes espaciales con radio diagnóstico 0.04 encontró varias agrupaciones en todas las semillas, junto con células o grupos pequeños.
- La distribución no fue idéntica entre semillas: hubo casos con varios grupos medianos y otros con un grupo dominante.

La capacidad máxima de 128 limita el crecimiento; alcanzar ese techo no demuestra estabilidad poblacional ilimitada.

## Veredicto operativo

**La integración espacial funciona como prototipo:** las células se desplazan, se atraen y repelen según reglas explícitas, interactúan localmente y pueden constituir nuevas células en el espacio. Aparecen agrupaciones sin imponer una forma ni un número de clústeres.

No se concluye que el régimen actual sea el adecuado. Los parámetros están ajustados para obtener un campo operativo inicial y deben poder cambiarse o retirarse.

## Limitaciones

- XOR sigue siendo una regla de constitución provisional.
- La energía es una regla de permanencia artificial y sencilla.
- El campo usa condiciones periódicas y dos dimensiones.
- El análisis de clúster depende del radio elegido; no define una identidad organizativa.
- No se ha comparado todavía un control sin atracción ni se ha buscado un régimen óptimo.
- Los resultados son simulaciones exploratorias, no evidencia biológica ni física.

## Siguiente paso

Continuar construyendo el campo. La siguiente modificación debe permitir que las reglas espaciales y de interacción se puedan combinar o sustituir con facilidad. No abrir una investigación separada sobre los clústeres: por ahora basta con que el campo pueda producir agrupaciones, dispersión, nacimientos y actividad.
