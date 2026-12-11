# Experimento — campo con constitución local de nuevas células 001

**Autoría:** JMPR  
**Documentación:** ChatGPT  
**Fecha:** 2026-12-11  
**Rama:** `field-cellular-constitution-001`  
**Estado:** primer prototipo ejecutable; pendiente de campaña reproducible de resultados.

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

## 4. Qué se ha separado

- **Constitución:** una interacción puede añadir una entidad con configuración nueva.
- **Reproducción por copia:** no está implementada en este motor.
- **Evolución colectiva:** no se han añadido todavía fusión, disolución, muerte ni clústeres.
- **Persistencia:** las nuevas células permanecen en esta primera versión; esto permite que participen de nuevo, pero no prueba persistencia frente a mecanismos de desaparición, que aún no existen.

## 5. Instrumentos de observación

El motor registra población total, configuraciones únicas, nacimientos por paso y acumulados, pares candidatos, interacciones exitosas, resultados repetidos rechazados, células nacidas reutilizadas como progenitoras y profundidad máxima de la cadena de constitución.

## 6. Limitaciones y riesgos

1. XOR es una regla de prueba escogida por el investigador; no se deriva de DIG.
2. El criterio de novedad global (resultado no presente previamente) es una decisión operacional.
3. La localización cerca del punto medio es provisional.
4. No hay muerte ni pérdida de entidades, por lo que la población solo puede crecer.
5. La configuración binaria es una representación inicial simple, no una afirmación sobre la naturaleza de la información.
6. La dinámica espacial y la tasa de nacimiento dependen de parámetros que deberán someterse a pruebas de sensibilidad.

## 7. Veredicto inicial

La arquitectura ya representa los elementos necesarios para ensayar constitución local: identidad de célula, configuración, localización, incorporación sin consumir progenitores y reutilización posterior. Esto es un avance de implementación, no todavía evidencia de que la regla sea adecuada ni de que el campo produzca organizaciones emergentes.

El resultado empírico debe establecerse ejecutando el código y sus pruebas. No se atribuyen aquí cifras de simulación que no hayan sido verificadas.

## 8. Siguiente trabajo

Ejecutar pruebas reproducibles con varias semillas, medir el crecimiento de población y la reutilización de células nuevas, comprobar saturación del espacio de configuraciones y observar cómo cambian los resultados al sustituir el operador o modificar la regla de localización. Mantener esta variante aislada del motor anterior.
