# Experimento — constitución de célula nueva frente a reproducción 001

**Autoría:** JMPR  
**Responsable de documentación:** ChatGPT  
**Fecha:** 2026-12-11  
**Rama:** `field-cellular-prototype-001`  
**Estado:** prueba conceptual computacional; no modifica el motor celular 0.1.

## 1. Objetivo

Comparar dos mecanismos distintos:

1. **Constitución por interacción:** dos células interactúan y el campo incorpora una tercera célula, C, con una configuración informacional que no estaba presente en A ni en B. Se comprueba además si C puede intervenir en una interacción posterior.
2. **Reproducción:** una célula existente genera otra célula mediante copia de su configuración. Se comprueba si aumenta el número de células y si aparece novedad informacional.

La comparación busca separar la aparición de una nueva entidad de la aparición de una nueva configuración.

## 2. Método

Se utilizó un modelo mínimo de configuraciones binarias de cuatro componentes. Cada célula contiene un vector de cuatro bits. Se partió de:

- A = 1010
- B = 0110
- D = 1110

### Modelo 1: constitución por interacción

Se aplicó XOR como regla de interacción, únicamente como operador de prueba:

- C = A XOR B = 1100
- E = C XOR D = 0010

Después de cada operación, el resultado se incorporó como una nueva célula al conjunto del campo. No se sustituyeron las células progenitoras.

### Modelo 2: reproducción

A generó una descendiente mediante copia exacta. Después, esa descendiente generó otra copia:

- A = 1010
- A' = 1010
- A'' = 1010

Las descendientes reciben identidades individuales distintas, pero conservan exactamente la configuración de su progenitora.

## 3. Resultados

| Indicador | Constitución por interacción | Reproducción por copia |
|---|---:|---:|
| Células iniciales | 3 | 3 |
| Células finales | 5 | 5 |
| Configuraciones distintas al final | 5 | 3 |
| Aparece una entidad nueva | Sí | Sí |
| Aparece una configuración nueva | Sí | No |
| El resultado puede intervenir en otra interacción | Sí, E se obtuvo desde C y D | Sí, las copias pueden volver a interactuar |
| Novedad espontánea demostrada | No | No |

En el primer modelo:
- C = 1100 difiere de A y B en dos posiciones.
- C se conserva como célula adicional.
- C interviene después con D y produce E = 0010.
- E no coincide con ninguna configuración previa.

En el segundo modelo:
- El número de entidades aumenta de tres a cinco.
- Solo existen tres configuraciones distintas: 1010, 0110 y 1110.
- La reproducción exacta multiplica entidades, pero no genera por sí misma una configuración informacional nueva.

## 4. Interpretación

**Resultado principal:** constitución por interacción y reproducción no son el mismo fenómeno.

La reproducción exacta puede aumentar el número de células sin aumentar la diversidad informacional. En cambio, una regla de interacción puede producir una configuración distinta y añadirla al campo como una entidad adicional.

La prueba también muestra que una célula resultante puede participar en una interacción posterior. Por tanto, es posible representar una secuencia de constituciones: A y B producen C; C y D producen E.

## 5. Veredicto

- **Demostrado dentro del modelo de prueba:** una regla de interacción no trivial puede producir una configuración distinta de las configuraciones de entrada y añadirla como nueva entidad; esa entidad puede reutilizarse en otra interacción.
- **Demostrado dentro del modelo de reproducción:** la copia exacta aumenta el número de células, pero no genera novedad de configuración.
- **No demostrado:** que el campo informacional genere espontáneamente nuevas células o configuraciones sin que el mecanismo generador haya sido especificado previamente.
- **No demostrado:** que XOR sea una regla adecuada para DIG. Se eligió por su sencillez y por hacer visible la dependencia conjunta de dos entradas.

## 6. Interpretación conceptual y limitaciones

Esta prueba separa tres cuestiones que no deben confundirse:

1. **Novedad de entidad:** aparece una célula con identidad propia dentro del conjunto.
2. **Novedad de configuración:** aparece un patrón informacional no presente en las entradas.
3. **Reproducción:** una célula genera otra entidad que puede ser una copia de sí misma.

En el modelo de constitución, la aparición de C se hizo explícita mediante una regla programada y una operación de incorporación. Por ello, el experimento demuestra que la arquitectura puede representar ese proceso, no que la novedad emerja espontáneamente de las reglas actuales del campo.

El modelo usa vectores binarios abstractos, no las variables escalares del prototipo 0.1. Tampoco resuelve dónde se ubica C en la matriz espacial, qué ocurre si no hay posiciones disponibles, cómo se determina la identidad persistente de una célula ni qué condiciones hacen que una configuración se mantenga.

## 7. Próximas preguntas de investigación

1. ¿Qué determina que una interacción constituya una célula adicional en vez de modificar una célula existente?
2. ¿Cómo se asigna a la nueva célula una posición en el campo sin imponer de antemano una estructura?
3. ¿Qué hace que la configuración resultante sea autónoma y persistente?
4. ¿Puede el propio campo generar el mecanismo de constitución, en lugar de recibir una operación externa fijada por el investigador?
5. ¿Qué relación existe entre constitución de nuevas células y reproducción?

## 8. Estado

**Prueba conceptual completada.** No se modificó `field.py`, no se alteraron los parámetros del prototipo 0.1 y no se añadieron reglas al motor original. El siguiente paso debe abordar la constitución autónoma y la localización de nuevas células en el campo, sin confundirla con reproducción por copia.
