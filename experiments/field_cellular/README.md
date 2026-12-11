# Campo informacional celular — prototipo 0.1

**Autoría:** JMPR  
**Estado:** prototipo experimental inicial; reglas provisionales, no validadas.  
**Relación con Explorer:** línea experimental nueva. No modifica ni sustituye los motores fundacionales DIG Explorer v1.0.

## Propósito

Explorar un campo completo formado por celdas que poseen estado, memoria y una variable local de entropía DIG. Cada celda evoluciona y se comunica con sus vecinas. No se introducen partículas, núcleos, atractores ni estructuras esperadas como condiciones iniciales.

## Modelo operativo mínimo

- Matriz bidimensional configurable.
- Cada celda mantiene tres magnitudes propias: estado informacional, memoria y entropía DIG provisional.
- Comunicación local con las ocho celdas vecinas.
- La memoria de cada celda sigue gradualmente su propio estado.
- La variable de entropía local responde a la actividad de la celda y se relaja.
- La perturbación local se modula por esa variable.
- Las reglas y parámetros son modificables desde `FieldConfig`.
- El motor registra observaciones globales por ventanas y permite guardar/restaurar instantáneas.

La variable denominada entropía en este prototipo es una definición operacional provisional de DIG. No equivale a la entropía de Shannon, von Neumann ni a la entropía termodinámica.

## Qué se observa

Cada ventana registra actividad media y máxima, dispersión del estado, entropía media y su dispersión, y correlación con el entorno inmediato. Son descriptores, no detectores de estructuras ni pruebas de emergencia.

## Decisiones provisionales explícitas

1. Vecindad de Moore (ocho vecinas).
2. Condición de borde periódica por defecto; también se admite reflexión.
3. Estado acotado entre -1 y 1; entropía local entre 0 y 1.
4. Semilla reproducible.
5. No hay entradas externas: se observa la dinámica interna del campo.

Estas elecciones permiten ejecutar el primer experimento, pero no se consideran principios físicos. Deben variarse y compararse. En particular, el resultado dependerá de la regla de comunicación, la evolución de memoria y entropía, la intensidad de perturbación y el tratamiento de los bordes.

## Ejecución

Requiere Python 3 y NumPy:

```bash
python field.py
```

El ejemplo ejecuta 2.000 pasos y muestra una observación cada 100. Las ventanas son instrumentos de observación; no detienen ni reinician el campo.

## Límites de esta primera versión

- No se ha demostrado que las reglas representen la física del universo.
- No se ha demostrado emergencia de unidades, núcleos ni estructuras persistentes.
- No se ha realizado todavía un barrido de parámetros ni una validación independiente.
- No se debe interpretar estabilidad numérica como equilibrio físico.

## Primera campaña sugerida

Ejecutar semillas reproducibles y variar por separado acoplamiento, tasa de memoria, tasa de entropía y perturbación. Comparar regímenes de quietud, actividad sostenida, propagación y posible organización espontánea, sin imponer de antemano qué resultado debe aparecer.
