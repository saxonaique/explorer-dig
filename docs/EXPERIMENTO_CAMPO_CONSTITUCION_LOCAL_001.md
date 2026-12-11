# Experimento — campo con constitución local de nuevas células 001

**Autoría:** JMPR  
**Documentación:** ChatGPT  
**Fecha:** 2026-12-11  
**Rama:** `field-cellular-constitution-001`  
**Estado:** prototipo ejecutable; primera ejecución completada; reglas provisionales.

## 1. Objetivo

Dar el primer paso desde la prueba conceptual de constitución hacia un campo espacial de población variable. La pregunta es si una interacción local puede producir una configuración que no existía, incorporarla como célula adicional y permitir que esa célula intervenga después en nuevas interacciones.

## 2. Arquitectura implementada

Se creó `experiments/field_cellular_constitution/constitution.py`, separado del motor escalar 0.1.

Cada entidad tiene:
- Identificador propio.
- Configuración binaria de 12 componentes.
- Posición continua bidimensional en un espacio periódico.
- Paso de nacimiento y referencias a sus progenitoras.

El campo no tiene una matriz de ocupación fija: almacena una población dinámica de entidades.

## 3. Regla experimental

Se utiliza XOR componente a componente como operador sustituible. Solo se constituye una célula si la configuración resultante no está ya presente en el campo. Las células progenitoras permanecen. La nueva entidad se ubica cerca del punto medio de sus progenitoras, con un pequeño desplazamiento aleatorio.

Las interacciones son locales: solo se consideran pares dentro de un radio configurable. Una célula participa como máximo en un intento por paso. Se establece un máximo de nacimientos por paso y un máximo total de células como protecciones computacionales.

## 4. Primera ejecución de referencia

Configuración por defecto, semilla 42, 24 células iniciales, 12 bits por configuración, radio 0,22, probabilidad de interacción 0,35, máximo de 8 nacimientos por paso, máximo de 1.000 células y 100 pasos.

| Paso | Células totales | Nacimientos en ese paso | Células nacidas reutilizadas como progenitoras | Profundidad máxima |
|---:|---:|---:|---:|---:|
| 1 | 28 | 4 | 0 | 1 |
| 2 | 31 | 3 | 1 | 2 |
| 5 | 36 | 1 | 4 | 2 |
| 10 | 55 | 3 | 14 | 3 |
| 20 | 111 | 6 | 51 | 6 |
| 30 | 191 | 8 | 107 | 10 |
| 50 | 351 | 8 | 227 | 11 |
| 75 | 551 | 8 | 362 | 14 |
| 100 | 751 | 8 | 478 | 16 |

Al paso 100:
- 727 células nuevas constituidas.
- 751 configuraciones únicas registradas.
- 1.053 interacciones intentadas.
- 326 resultados rechazados porque su configuración ya existía.
- 478 células nacidas durante la ejecución ya habían vuelto a intervenir como progenitoras.
- La cadena de constitución más profunda alcanzó 16 generaciones.

Los valores son los de una ejecución reproducible de la lógica del motor con semilla 42; no son resultados de CI ni una validación independiente.

## 4.1. Comprobación con diez semillas

Se repitió la campaña de 100 pasos con las semillas 3, 7, 21, 42, 99, 2024, 11, 17, 31 y 55, manteniendo los parámetros por defecto.

| Semilla | Células finales | Nacimientos | Células nacidas reutilizadas | Profundidad máxima |
|---:|---:|---:|---:|---:|
| 3 | 775 | 751 | 501 | 15 |
| 7 | 731 | 707 | 493 | 21 |
| 21 | 761 | 737 | 485 | 17 |
| 42 | 751 | 727 | 478 | 16 |
| 99 | 768 | 744 | 508 | 20 |
| 2024 | 761 | 737 | 490 | 19 |
| 11 | 764 | 740 | 489 | 17 |
| 17 | 689 | 665 | 464 | 19 |
| 31 | 758 | 734 | 502 | 19 |
| 55 | 796 | 772 | 516 | 19 |

La población final osciló entre 708 y 812 células (media: 755,4). Los nacimientos oscilaron entre 665 y 772 (media: 731,4). En todas las semillas hubo reutilización de células nacidas como progenitoras; la profundidad máxima osciló entre 15 y 21.

La tendencia al crecimiento rápido no depende únicamente de la semilla. Se reproduce de forma consistente bajo esta configuración. Esta prueba confirma robustez del comportamiento del modelo, no validez natural del operador XOR.

## 5. Comprobaciones funcionales

Se comprobaron cuatro propiedades:
1. Misma semilla y parámetros producen el mismo historial de nacimientos.
2. Las células constituidas tienen configuraciones que no estaban presentes previamente.
3. Células nuevas pueden volver a actuar como progenitoras y producir cadenas de más de una generación.
4. El límite máximo de población se respeta y las posiciones permanecen dentro del espacio periódico.

Las cinco comprobaciones (incluida la localización correcta del punto medio al cruzar el borde periódico) pasaron en la ejecución de verificación. Esto no sustituye una campaña amplia de pruebas ni una revisión independiente del código.

## 6. Qué se ha separado

- **Constitución:** una interacción puede añadir una entidad con configuración nueva.
- **Reproducción por copia:** no está implementada en este motor.
- **Evolución colectiva:** no se han añadido todavía fusión, disolución, muerte ni clústeres.
- **Persistencia:** las nuevas células permanecen en esta primera versión; esto permite que participen de nuevo, pero no prueba persistencia frente a mecanismos de desaparición, que aún no existen.

## 7. Interpretación y problemas detectados

El resultado cambia cualitativamente respecto al campo escalar 0.1: la población aumenta, aparecen configuraciones nuevas y algunas de las células constituidas vuelven a intervenir en interacciones posteriores. La constitución ya no es una operación aislada de dos pasos; puede encadenarse.

También aparece un crecimiento rápido: la tasa llega al límite de ocho nacimientos por paso en fases posteriores. Como todavía no hay desaparición, fusión ni coste asociado a mantener entidades, la población se acumula.

Además, la búsqueda de pares candidatos compara todas las parejas de células. En el paso 100 se registraron 214.891 pares candidatos. Este coste computacional crecerá con la población y deberá optimizarse antes de ampliar mucho las simulaciones.

## 8. Limitaciones y riesgos

1. XOR es una regla de prueba escogida por el investigador; no se deriva de DIG.
2. El criterio de novedad global (resultado no presente previamente) es una decisión operacional.
3. La localización cerca del punto medio es provisional.
4. No hay muerte ni pérdida de entidades, por lo que la población solo puede crecer.
5. La configuración binaria es una representación inicial simple, no una afirmación sobre la naturaleza de la información.
6. La dinámica espacial y la tasa de nacimiento dependen de parámetros que deberán someterse a pruebas de sensibilidad.
7. La alta tasa de constitución puede reflejar tanto la regla elegida como la ausencia de mecanismos de limitación; no debe interpretarse como una propiedad del campo natural.

## 9. Veredicto

**Avance de implementación y comportamiento observado:** el campo ya puede constituir células adicionales mediante interacciones locales, mantener las células progenitoras y permitir que las nuevas células participen en interacciones posteriores. La primera ejecución muestra una cadena de constitución y un crecimiento sustancial de configuraciones.

**No demostrado:** que XOR sea una regla adecuada, que este mecanismo describa la naturaleza, que las configuraciones formen organizaciones estables o que exista un equilibrio poblacional. El crecimiento sin desaparición es una consecuencia esperable de las reglas actuales.

## 10. Siguiente trabajo

El siguiente experimento debe investigar el crecimiento excesivo sin introducir todavía clústeres predefinidos: comparar alternativas de interacción y de admisión de nuevas configuraciones, y medir si puede aparecer una dinámica de constitución menos saturante. Mantener esta variante aislada del motor anterior. No añadir muerte, fusión ni disolución sin separar y medir primero sus efectos.
