# Campo informacional — variante de constitución 0.1

**Autoría:** JMPR  
**Estado:** prototipo experimental; reglas provisionales y sustituibles.  
**Base:** rama aislada `field-cellular-constitution-001`.  
**No modifica:** `field-cellular-prototype-001` ni el Explorer original.

## Objetivo

Probar un campo espacial de población variable en el que interacciones locales puedan constituir células adicionales con configuraciones nuevas. Las células resultantes conservan identidad, permanecen en el campo y pueden participar en interacciones posteriores.

## Regla de interacción inicial

Cada célula contiene una configuración binaria de 12 componentes. Como primer operador de prueba se usa XOR componente a componente. No se considera una regla fundamental ni una propuesta canónica: se ha elegido únicamente porque permite producir y reconocer configuraciones distintas de sus entradas, y se puede reemplazar.

Una interacción solo constituye una célula cuando el resultado no existe ya en el campo. La nueva célula se sitúa cerca del punto medio de las dos células progenitoras, con un pequeño desplazamiento aleatorio. El espacio es periódico y continuo; no hay una cuadrícula con capacidad fija.

## Dinámica

- Solo interactúan pares dentro de un radio local.
- Cada célula participa como máximo en un intento por paso.
- La probabilidad de interacción, radio, límite de nacimientos y tamaño máximo son configurables.
- Las células originales no se consumen al constituir una nueva.
- Las nuevas células entran en la población y pueden ser progenitoras en pasos posteriores.
- En esta primera prueba no hay muerte, fusión ni descomposición: se aíslan para no confundir constitución con evolución posterior.
- La población puede crecer, hasta un límite de seguridad configurable.

## Qué mide

Número total de células, configuraciones únicas, nacimientos por paso, interacciones, resultados rechazados por existir ya, reutilización de células nacidas como progenitoras y profundidad de descendencia informacional.

## Límites deliberados

El operador XOR, el espacio toroidal, la proximidad, la probabilidad y el criterio de novedad son decisiones experimentales. No se afirma que sean propiedades de la naturaleza ni de DIG. La ausencia de muerte permite aislar la constitución, pero impide estudiar todavía equilibrio poblacional o persistencia frente a desaparición. La posición del resultado es una regla provisional de localización, no una estructura impuesta al campo.

## Ejecución

Requiere Python 3; solo utiliza la biblioteca estándar:

```bash
python constitution.py
python -m unittest -v
```
